# mackevicius-2020 · author · run 49299134088

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea84da41-dfbc-4669-9001-1e980e49a590/tool-results/bhkyubmsh.txt

Preview (first 2KB):
Mon Dec 14 13:48:11 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea84da41-dfbc-4669-9001-1e980e49a590/tool-results/bhkyubmsh.txt"
}
```

```
1	Mon Dec 14 13:48:11 UTC 2026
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
[... 830 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mackevicius-2020.yaml; ls paper; cat docs/archives/crcns.md; cat papers/datasets/mackevicius-2020.yaml
```

```
<persisted-output>
Output too large (48.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea84da41-dfbc-4669-9001-1e980e49a590/tool-results/b0aea2ckl.txt

Preview (first 2KB):
# Claims for Mackevicius, Happ & Fee (2020), "An avian cortical circuit for chunking tutor song
# syllables into simple vocal-motor units", Nature Communications 11, 5029,
# doi:10.1038/s41467-020-18732-x, tested on CRCNS am-4 ("Single unit electrophysiological
# recordings in Nucleus Interface in juvenile birds singing and listening to a tutor, including
# HVC-projectors").
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read. The version of record (PMC7538968, Europe PMC full-text XML, flattened, in
# paper/10.1038-s41467-020-18732-x.txt): main text, figure legends, Methods, Data and Code
# availability. Supplement: the Supplementary Information PDF (Supplementary Figs. 1 to 5, legends
# only) and the Description of Additional Supplementary Files, both extracted into the same text
# file. Supplementary Movie 1 and the Peer Review File were not read; no claim rests on them. No
# figure needed the PDF: every number used is in the text or a legend.
#
# Code. (1) Analysis code. The paper says the analysis code and the code that makes the data
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea84da41-dfbc-4669-9001-1e980e49a590/tool-results/b0aea2ckl.txt"
}
```

```
1	# Claims for Mackevicius, Happ & Fee (2020), "An avian cortical circuit for chunking tutor song
2	# syllables into simple vocal-motor units", Nature Communications 11, 5029,
3	# doi:10.1038/s41467-020-18732-x, tested on CRCNS am-4 ("Single unit electrophysiological
4	# recordings in Nucleus Interface in juvenile birds singing and listening to a tutor, including
5	# HVC-projectors").
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
7	# protocol pilot-20 as stated in docs/protocol.md.
8	#
9	# Text read. The version of record (PMC7538968, Europe PMC full-text XML, flattened, in
10	# paper/10.1038-s41467-020-18732-x.txt): main text, figure legends, Methods, Data and Code
11	# availability. Supplement: the Supplementary Information PDF (Supplementary Figs. 1 to 5, legends
12	# only) and the Description of Additional Supplementary Files, both extracted into the same text
13	# file. Supplementary Movie 1 and the Peer Review File were not read; no claim rests on them. No
14	# figure needed the PDF: every number used is in the text or a legend.
15	#
16	# Code. (1) Analysis code. The paper says the analysis code and the code that makes the data
17	# figures are "posted alongside the raw data on the CRCNS data sharing platform". It is among the
18	# dataset's files, so it was not read here (the reader does not look at the dataset's files). It
19	# may settle the details named as open below (PSTH smoothing kernel, raster extent, number of
20	# shuffles, the statistic compared in the tutoring test); the author should read it and follow it
[... 788 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/am-4.data-description.txt; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=am-4/" | python3 -c "
import sys,re
s=sys.stdin.read()
for k,sz in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>',s): print(sz,k)
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
B=https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live; curl -s $B/filelist.txt; curl -s $B/checksums.md5; date -u; curl -s -r 0-200000000 -o /dev/null -w "%{speed_download}\n" $B/data.tar.gz; date -u
```

```
# CRCNS.org 'am-4' dataset files
# To use this for fetching files, comment out files that are
# not needed by putting a '#' as the first character on the line (default mode)
# or put a '+' as the first character to specifiy files to be fetched (+ mode).
# mode='default' (change to '+' for + mode).
 code.zip	4625161 (4.4 MB)
 data.tar.gz	18009903589 (16.7 GB)
 docs/crcns_am-4_data_description.docx	25302 (24.7 KB)
 docs/crcns_am-4_data_description.pdf	74501 (72.7 KB)
 checksums.md5	279
d54e945f85337f120b43a5316b4aa066  code.zip
c3b518f1afbf380800b607ca35ba0726  data.tar.gz
f157d0e0244f08b9b390224ded0d23e7  docs/crcns_am-4_data_description.docx
92980c31d874768cce41faca485ea21b  docs/crcns_am-4_data_description.pdf
80b96065c2ab7dbf533b6fac6c89e50f  filelist.txt
Mon Dec 14 13:48:23 UTC 2026
53272773
Mon Dec 14 13:48:27 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import fsspec,zipfile
f=fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/code.zip',block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.file_size,i.filename)
" ; python3 -c "
import fsspec,tarfile
f=fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/data.tar.gz',block_size=2**22).open()
t=tarfile.open(fileobj=f,mode='r|gz')
for n,m in enumerate(t):
    print(m.size,m.name)
    if n>60: break
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import fsspec,zipfile
ModuleNotFoundError: No module named 'fsspec'
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import fsspec,tarfile
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q fsspec aiohttp requests numpy scipy pandas openpyxl h5py matplotlib statsmodels 2>&1 | tail -2; python -c "
import fsspec,zipfile
f=fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/code.zip',block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.file_size,i.filename)
"
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea84da41-dfbc-4669-9001-1e980e49a590/tool-results/bxnzf6lhh.txt

Preview (first 2KB):
0 code/
343 code/README.txt
9376 code/Figure6.m
5250 code/NIfFig_supp_song_all_pop.m
10629 code/RasterAndPSTH.asv
10714 code/Figure5_revised.m
6928 code/FirstOnsetsLastOffsets.m
2117 code/spectrogramELM.m
6904 code/calculate_SAP_features.m
5800 code/AllOnsetsTest.m
0 code/chronux/
0 code/chronux/spectral_analysis/
0 code/chronux/spectral_analysis/specscope/
5158 code/chronux/spectral_analysis/specscope/rtf.m
141 code/chronux/spectral_analysis/specscope/start_display.m
20341 code/chronux/spectral_analysis/specscope/specscopepp.m
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v chronux /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea84da41-dfbc-4669-9001-1e980e49a590/tool-results/bxnzf6lhh.txt | grep -v "SAT\|sat/"
```

```
0 code/
343 code/README.txt
9376 code/Figure6.m
5250 code/NIfFig_supp_song_all_pop.m
10629 code/RasterAndPSTH.asv
10714 code/Figure5_revised.m
6928 code/FirstOnsetsLastOffsets.m
2117 code/spectrogramELM.m
6904 code/calculate_SAP_features.m
5800 code/AllOnsetsTest.m
9241 code/FirstOnsetsLastOffsets_1.m
8126 code/DEMO.m
3333 code/SpecgramAndUnits.m
5249 code/NIfFig_supp_tut_all_pop.m
12081 code/PSTH_elm.m
10938 code/Figure6_revised.m
8093 code/OffsetsSummaryPlot.m
11138 code/Figure4_revised.m
9425 code/Figure5.m
8093 code/analyzeRow.m
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/am4 && cd $TMPDIR && cat > scan.py <<'EOF'
import fsspec,tarfile,time,pickle,sys
t0=time.time()
f=fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/data.tar.gz',block_size=2**24).open()
t=tarfile.open(fileobj=f,mode='r|gz')
names=[];keep={}
for n,m in enumerate(t):
    names.append((m.name,m.size,m.isfile()))
    b=m.name.split('/')[-1]
    if m.isfile() and not (b.startswith('Audio_') or b.startswith('Neural_')) and m.size<50e6:
        keep[m.name]=t.extractfile(m).read()
    if n%200==0: print(n,round(time.time()-t0),f.loc/1e9 if hasattr(f,'loc') else '',m.name,flush=True)
pickle.dump((names,keep),open('am4/scan.pkl','wb'))
print('done',time.time()-t0,len(names),len(keep))
EOF
. dev/bin/activate; timeout 3000 python scan.py 2>&1 | tail -40
```

```
11200 514 11.09669888 data/row73_4327_2014-01-14-NIf_s394_s_47dph/Neural_4327_d000079_20140114T093946chan4.mat
11400 518 11.22530304 data/row37_4202_2013-12-04-NIf_s525_s_t_53dph/Neural_4202_d000510_20131204T095419chan2.mat
11600 530 11.5035648 data/row79_4327_2014-01-08-NIf_s376_s_t_41dph/Audio_4327_d000170_20140108T125730chan0.mat
11800 535 11.60173568 data/row79_4327_2014-01-08-NIf_s376_s_t_41dph/Audio_4327_d000168_20140108T125656chan0.mat
12000 546 11.86633728 data/row68_4238_2013-12-16-NIf_s306_t_47dph/Neural_4238_d000157_20131215T123455chan4.mat
12200 553 12.03769344 data/row182_5709_2015-04-19-NIf_s889_s_t_56dph/Audio_5709_d000558_20150419T162327chan0.mat
12400 559 12.19304448 data/row131_5530_2015-02-11-NIf_s1022_s_60dph/Neural_5530_d002083_20150211T130544chan2.mat
12600 567 12.3851264 data/row193_5739_2015-04-25-NIf_s1471_s_53dph/Neural_5739_d000598_20150425T121438chan4.mat
12800 574 12.55721984 data/row24_4202_2013-12-18-NIf_s309_s_67dph/Audio_4202_d000759_20131218T122453chan0.mat
13000 584 12.79133696 data/row217_5739_2015-04-26-NIf_s637_s_54dph/Audio_5739_d000042_20150426T103140chan0.mat
13200 593 13.01443584 data/row270_6540_2016-02-11-NIf_s960_t_42dph/Neural_6540_d000307_20160211T160347chan1.mat
13400 604 13.2732928 data/row34_4202_2013-12-04-NIf_s337_s_t_53dph/Audio_4202_d000466_20131204T094344chan0.mat
13600 612 13.4766592 data/row42_4202_2013-12-04-NIf_s69_s_t_53dph/Neural_4202_d000344_20131204T092347chan4.mat
13800 619 13.61458176 data/row159_5614_2015-03-25-NIf_s459_s_72dph_CTEST/Neural_5614_d000258_20150325T153853chan2.mat
14000 624 13.73381632 data/row17_4202_2013-12-05-NIf_s410_s_t_54dph_putproj/Neural_4202_d000394_20131205T104702chan3.mat
14200 632 13.92910336 data/row71_4238_2013-12-17-NIf_s213_t_48dph/Neural_4238_d000011_20131217T134846chan4.mat
14400 642 14.18010624 data/row125_5476_2015-01-09-NIf_s1614_t_44dph/Audio_5476_d000079_20150109T111729chan0.mat
14600 650 14.30756352 data/row80_4327_2014-01-08-NIf_s376_s_t_41dph/Neural_4327_d000125
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,collections
names,keep=pickle.load(open('am4/scan.pkl','rb'))
dirs=collections.Counter(n.split('/')[1] if n.count('/')>1 else '' for n,s,i in names)
print(len(dirs))
for k,v in keep.items():
  if not k.endswith('analysis.mat'): print(len(v),k)
an=[k for k in keep if k.endswith('analysis.mat')]
print(len(an), an[:5])
print(sum(len(keep[k]) for k in an)/1e6)
import re
print(sorted(set(n.split('/')[1] for n,s,i in names if n.count('/')>1))[:20])
"
```

```
Mon Dec 14 14:06:11 UTC 2026
311
15271 data/row21_4202_2013-12-02-NIf_s340_s_t_51dph_putproj/analysis_old.mat
20112 data/row26_4202_2013-12-18-NIf_s408_s_t_67dph_putproj/analysis_old.mat
94075 data/NIfUnits1.xlsx
12835 data/row309_6540_2016-02-18-NIf_s91_t_49dph_putproj_CTEST/analysis_old.mat
11455 data/row288_6540_2016-02-15-NIf_s50_t_46dph_putproj_CTEST/analysis_old.mat
85082 data/row243_6293_2015-11-01-NIf_s576_s_t_49dph_putproj_CTEST/analysis_old.mat
1125 data/NIfPaperDataScript.m
310 ['data/row103_5182_2014-10-04-NIf_s1303_s_47dph/analysis.mat', 'data/row230_5739_2015-04-28-NIf_s1051_s_t_56dph/analysis.mat', 'data/row161_5614_2015-03-27-NIf_s543_s_74dph/analysis.mat', 'data/row296_6540_2016-02-15-NIf_s893_t_46dph/analysis.mat', 'data/row186_5709_2015-04-20-NIf_s1106_s_57dph/analysis.mat']
16.374161
['row100_4636_2014-04-19-NIf_s324_t_43dph', 'row101_4636_2014-04-20-NIf_s12_t_44dph', 'row102_5182_2014-10-01-NIf_s1083_s_44dph', 'row103_5182_2014-10-04-NIf_s1303_s_47dph', 'row104_5182_2014-09-29-NIf_s1394_t_42dph', 'row105_5182_2014-09-29-NIf_s1292_t_42dph', 'row106_5183_2014-10-05-NIf_s476_48dph', 'row107_5223_2014-10-31-NIf_s674_s_59dph', 'row108_5223_2014-10-31-NIf_s755_s_59dph', 'row109_5223_2014-11-01-NIf_s785_s_60dph', 'row10_4108_2013-10-24-NIf_s559_t_44dph', 'row110_5223_2014-11-01-NIf_s817_s_60dph', 'row111_5223_2014-11-01-NIf_s942_s_60dph', 'row112_5223_2014-11-01-NIf_s1033_s_60dph', 'row113_5223_2014-11-01-NIf_s1116_s_60dph_putproj', 'row114_5223_2014-11-01-NIf_s777_s_60dph', 'row115_5223_2014-11-01-NIf_s810_s_60dph_putproj', 'row116_5223_2014-11-02-NIf_s1204_s_61dph', 'row117_5223_2014-11-02-NIf_s1233_s_61dph', 'row118_5223_2014-11-02-NIf_s1259_s_61dph']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import fsspec,zipfile,pickle
f=fsspec.open('https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/code.zip',block_size=2**20).open()
z=zipfile.ZipFile(f)
import os
os.makedirs('code',exist_ok=True)
for i in z.infolist():
  if i.filename.endswith(('.m','.txt')) and 'chronux' not in i.filename and 'SAT' not in i.filename:
    open('code/'+i.filename.split('/')[-1],'wb').write(z.read(i))
names,keep=pickle.load(open('am4/scan.pkl','rb'))
print(keep['data/NIfPaperDataScript.m'].decode())
import pandas as pd, io
x=pd.read_excel(io.BytesIO(keep['data/NIfUnits1.xlsx']),sheet_name=None)
for k,d in x.items():
  print(k,d.shape); print(list(d.columns))
"; cat code/README.txt
```

```
%% Save each NIf row into a folder

[XLS, Columns] = loadNIfSpreadsheet_elm(); 
%%
SavDir = 'Z:\NIfDataForPosting'; 
%%
for row = 2:311
    try
    [dbase rowstr pathname filename] = getDbase_elm(row, XLS, Columns);
    chanNum = XLS.data.Sheet1(row,strmatch('electrode #', Columns))+1*(row<245);

    MyFolder = fullfile(SavDir, rowstr); 
    mkdir(MyFolder)
    save(fullfile(MyFolder, 'analysis.mat'), 'dbase'); 
    for fi = 1:length(dbase.SoundFiles)
        % extract the sound trace
        [song fs dateandtime label props]  = egl_AA_daq(fullfile(pathname,dbase.SoundFiles(fi).name),1);
        save(fullfile(MyFolder,['Audio_' dbase.SoundFiles(fi).name(1:end-4) '.mat']), 'song','fs')
        % extract the neural trace
        [units fs dateandtime label props]  = egl_AA_daq(fullfile(pathname, dbase.ChannelFiles{chanNum}(fi).name),1);
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat getDbase.m; grep -v "^\s*%" CalculatingSignificanceNeuronByNeuron.m | grep -v "^\s*$" | head -400
```

```
function rowstr = getDbase(row, XLS, Columns)

% getting the relevant info from NIfUnits spreadsheet
bird = num2str(XLS.data.Sheet1(row,strmatch('bird', Columns)));
day = XLS.textdata.Sheet1{row,strmatch('day', Columns)};
depth = XLS.textdata.Sheet1{row,strmatch('folder', Columns)};
feeboxFolder = XLS.textdata.Sheet1{row,strmatch('which feebox', Columns)};
% Age
birthday = [0; cellfun(@(X) datenum(X), XLS.textdata.Sheet1(2:end,strmatch('birthday', Columns)))];
Recdays = [0; cellfun(@(X) datenum(X(1:10)), XLS.textdata.Sheet1(2:end,strmatch('day', Columns)))];
Age = Recdays - birthday; 

if sum(strmatch('feebox4',feeboxFolder))||sum(strmatch('feebox6',feeboxFolder)) % feebox 4 is actually on feebox 6 now
    feeboxFolder = '\\feebox6\shared\emackev\AcqGui\';
end
if strmatch('feebox5',feeboxFolder)
    feeboxFolder = '\\feebox5\emily\AcqGui\';
end
filename = ['analysis' depth(2:end)];

[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat PSTH_elm.m | grep -v "^\s*$" | head -250
```

```
function [PSTH plotX plotY allDur]  = PSTH_elm(dbase, p)
% makes a PSTH, with option to plot, from a dbase.
% Outputs: 
% PSTH                  alignment, bin size, etc set using p (see below)
% plotX                 for plotting rasters, see below
% plotY                 for plotting rasters, see below
% allDur                list of durations of all the syllables
% 
% plot(plotX, plotY, 'k') to get raster plot
%   Third row of plotX and plotY are NaNs, 
%   so there are no lines between spikes. 
%   plotX(1,:) will be all the spike times. plotY(1,:) will be the
%   syllable number that each spike happened on. 
% 
% Options to set:
% p.eventNum            spike event number in dbase
% p.sylType             'tutor' 'song' 'artificialsubsong' or 'specified'
% p.sylName             specify syllable(s) to align to, Only used when p.sylType = 'specified'
% p.sortBy              'syldur' or 'gapdur'
% p.alignTo             'onset' or 'offset'
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -v "^\s*$" Figure2_revised.m | grep -v "^\s*%" | head -220
```

```
PathToData = 'Z:\Emily\NIfFigures\NIfDataForPosting\NIfDataForPosting'; 
SavePath = 'C:\Users\arono\Downloads\NIfDataForPosting\FigPdfs';
p.PathToData = PathToData;
XLS = importdata(fullfile(PathToData, 'NIfUnits1.xlsx'));
XLS.data.Sheet1 = [NaN*ones(1, size(XLS.data.Sheet1,2)); XLS.data.Sheet1]; % add row corresponding to title row, so indices line up./
Columns = XLS.textdata.Sheet1(1,:);
RecPath = fullfile(PathToData, 'row16_4202_2013-12-05-NIf_s369_s_t_54dph');
filenum = 29; 
tlims = [2.56 3.3]; 
ColorSyls = 0;
SpecgramAndUnits(RecPath, filenum, tlims, ColorSyls)
saveas(gcf, fullfile(SavePath, 'Fig2A.pdf'))
rowstr = 'row16_4202_2013-12-05-NIf_s369_s_t_54dph'
RecPath = fullfile(PathToData, rowstr);
isunderscore = strfind(rowstr, '_'); 
row = str2num(rowstr(4:(isunderscore(1)-1))); 
p.eventNum = XLS.data.Sheet1(row,strmatch('spikeEventNum', Columns)); 
p.chanNum = XLS.data.Sheet1(row,strmatch('electrode #', Columns))+1*(row<245); % channel indices are different on my rig and on tots'
p.TutorSylNames = eval(XLS.textdata.Sheet1{row,strmatch('T syl names', Columns)});
p.SongSylNames = eval(XLS.textdata.Sheet1{row,strmatch('song syl names', Columns)});
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -v "^\s*$" NIfFig_supp_song_all_pop.m | grep -v "^\s*%" ; grep -n "shuff\|Shuff\|nShuff\|circshift\|prctile\|ThisDataset\|INCLUDE" PopulationPlots.m Figure5_revised.m Figure3_revised.m Figure4_revised.m Figure6_revised.m SupfigOffsets.m OffsetsSummaryPlot.m NIfFig3_supp_position_revised.m | head -80
```

```
PathToData = 'C:\Users\arono\Downloads\NIfDataForPosting\NIfDataForPosting'; 
SavePath = 'C:\Users\arono\Downloads\NIfDataForPosting\FigPdfs';
p.PathToData = PathToData;
XLS = importdata(fullfile(PathToData, 'NIfUnits1.xlsx'));
XLS.data.Sheet1 = [NaN*ones(1, size(XLS.data.Sheet1,2)); XLS.data.Sheet1]; % add row corresponding to title row, so indices line up./
Columns = XLS.textdata.Sheet1(1,:);
ThisDataset = 'SINGING&HASH&SINGLEUNIT';
sylType = 'song'; 
SINGING = XLS.data.Sheet1(:,strmatch('singing?', Columns))==1; 
TUTORING = XLS.data.Sheet1(:,strmatch('tutoring?', Columns))==1;
ASUBSONG = XLS.data.Sheet1(:,strmatch('art subsong?', Columns))==1;
SINGLEUNIT = XLS.data.Sheet1(:,strmatch('quality (1 = bad multi, 2 = ok, 3 = single, 4 = good single)', Columns))>=3; 
CTEST = XLS.data.Sheet1(:,strmatch('ctest?', Columns))==1;
PUTPROJ = XLS.data.Sheet1(:,strmatch('Put Proj?', Columns))==1;
HASH = XLS.data.Sheet1(:,strmatch('hash? (2  = unit)', Columns))>0;
birdID = XLS.data.Sheet1(:,strmatch('bird', Columns)); 
[~,~,birdnum] = unique(birdID); 
birdColors = lines(length(unique(birdnum))); 
figure(1)
rows = find(eval([ThisDataset]));% '&(Age<=70)']));
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && date -u && sed -n 100,260p Figure5_revised.m | grep -v "^\s*$" | grep -v "set(gca\|plot(\|ylabel\|xlabel\|colormap\|CMAP\|patch\|saveas\|papersize"
```

```
Mon Dec 14 14:06:39 UTC 2026
p.PSTHaxisMax = []; % [] to leave automatic
p.alignTo = 'onset'; 
p.sortBy = 'syldur'; % syldur or gapdur
p.XLS = XLS; 
p.Columns = Columns; 
RasterAndPSTH(RecPath, p)
set(gcf, 'renderer', 'painters')
%% Figure 5E
ThisDataset = 'TUTORING&HASH&SINGLEUNIT&PUTPROJ';
sylType = 'tutor'; 
SINGING = XLS.data.Sheet1(:,strmatch('singing?', Columns))==1; 
TUTORING = XLS.data.Sheet1(:,strmatch('tutoring?', Columns))==1;
ASUBSONG = XLS.data.Sheet1(:,strmatch('art subsong?', Columns))==1;
SINGLEUNIT = XLS.data.Sheet1(:,strmatch('quality (1 = bad multi, 2 = ok, 3 = single, 4 = good single)', Columns))>=3; 
CTEST = XLS.data.Sheet1(:,strmatch('ctest?', Columns))==1;
PUTPROJ = XLS.data.Sheet1(:,strmatch('Put Proj?', Columns))==1;
HASH = XLS.data.Sheet1(:,strmatch('hash? (2  = unit)', Columns))>0;
SONG_LOCKED = XLS.data.Sheet1(:,strmatch('SONG_LOCKED', Columns))==1;
TUTOR_LOCKED = XLS.data.Sheet1(:,strmatch('TUTOR_LOCKED', Columns))==1;
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -v "^\s*$" analyzeRow.m | grep -v "^\s*%" | head -120
```

```
function Result = analyzeRow(row, p, task)
XLS = p.XLS; 
Columns = p.Columns;
rowstr = getDbase(row, XLS, Columns);
load(fullfile(p.PathToData, rowstr, 'analysis.mat'))
fs = dbase.Fs;
eventNum = XLS.data.Sheet1(row,strmatch('spikeEventNum', Columns)); 
chanNum = XLS.data.Sheet1(row,strmatch('electrode #', Columns))+1*(row<245); % channel indices are different on my rig and on tots'
TutorSylNames = eval(XLS.textdata.Sheet1{row,strmatch('T syl names', Columns)});
SongSylNames = eval(XLS.textdata.Sheet1{row,strmatch('song syl names', Columns)});
ASubSylNames = eval(XLS.textdata.Sheet1{row,strmatch('AS syl names', Columns)}); 
p.eventNum = eventNum; 
p.TutorSylNames = TutorSylNames; 
p.SongSylNames = SongSylNames;
p.ASubSylNames = ASubSylNames; 
p.rowstr = rowstr; 
switch task
    case 'PSTH' % doesn't need rasterMatrix
        [PSTH plotX plotY allDur]  = PSTH_elm(dbase, p);
        Result = PSTH; 
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 120,163p Figure3_revised.m | grep -v "^\s*$"; echo ======; sed -n 150,260p Figure4_revised.m | grep -v "^\s*$" | grep -v "set(gca\|ylabel\|xlabel\|saveas\|papersize"
```

```
%% Latency histograms for each case
rows = find(eval([ThisDataset '&(Age<=50)'])); % subsong
% rows = find(eval([ThisDataset '&(Age>50)&(Age<60)'])); % protosyllable
% rows = find(eval([ThisDataset '&(Age>=60)'])); % multisyllable
% 
p.Nsigma = 3; % must exceed mean by Nsigma*sigma to be considered 'reliable'
p.latMethod = 'peakTime'; % 'peakTime' or 'thresCrossing'. Thres is Nsigma above mean.
reliable = zeros(1,length(rows)); 
latency = zeros(1,length(rows)); 
tic
p.relThres = 4; 
for rowi = 1:length(rows)
    Result = analyzeRow(rows(rowi),p,'relLat'); 
    reliable(rowi) = Result.reliable; 
    latency(rowi) = Result.latency; 
end
toc
% % discard unreliable rows... or not if I want figs for all of them
% relInd = find(reliable); %find(relDKL<p.relThres); 
% display([num2str(numel(relInd)) ' reliable of ' num2str(length(rows)) ' total units'])
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n -A12 "case 'forANOVA'" analyzeRow.m; cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,io,scipy.io as sio
names,keep=pickle.load(open('am4/scan.pkl','rb'))
k='data/row16_4202_2013-12-05-NIf_s369_s_t_54dph/analysis.mat'
m=sio.loadmat(io.BytesIO(keep[k]),squeeze_me=True,struct_as_record=False)
d=m['dbase']
print(d._fieldnames)
for f in d._fieldnames:
  v=getattr(d,f); print(f,type(v), getattr(v,'shape',None))
print(d.EventTimes.shape, type(d.EventTimes[0]), d.EventTimes[0].shape if hasattr(d.EventTimes[0],'shape') else '')
print(d.SegmentTimes[0][:3], d.SegmentTitles[0][:5], d.SegmentIsSelected[0][:5])
print(d.EventFunctions, d.Fs, d.FileLength[:3])
"
```

```
184:    case 'forANOVA'
185-        [PSTH plotX plotY allDur]  = PSTH_elm(dbase, p);
186-        bins = p.rasterRange(1):p.psthdt:p.rasterRange(2); 
187-        nSyls = max(plotY(1,:));
188-        cnt = 0; 
189-        for syli = 1:nSyls
190-            cnt(syli) = sum(plotY(1,:)==syli); % how many times did it spike during this syllable
191-            if (cnt(syli)==1)&isnan(plotX(1,plotY(1,:)==syli)); % If cnt is 1, might just be empty row with no spikes. check for nans.
192-                cnt(syli) = 0; 
193-            end
194-        end
195-        Result = cnt;
196-end
['PathName', 'Times', 'FileLength', 'SoundFiles', 'ChannelFiles', 'SoundLoader', 'ChannelLoader', 'Fs', 'SegmentThresholds', 'SegmentTimes', 'SegmentTitles', 'SegmentIsSelected', 'EventSources', 'EventFunctions', 'EventDetectors', 'EventThresholds', 'EventTimes', 'EventIsSelected', 'Properties', 'AnalysisState']
PathName <class 'str'> None
Times <class 'numpy.ndarray'> (43,)
FileLength <class 'numpy.ndarray'> (43,)
SoundFiles <class 'numpy.ndarray'> (43,)
ChannelFiles <class 'numpy.ndarray'> (7,)
SoundLoader <class 'str'> None
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,io,pandas as pd,numpy as np,re
names,keep=pickle.load(open('am4/scan.pkl','rb'))
x=pd.read_excel(io.BytesIO(keep['data/NIfUnits1.xlsx']))
pd.set_option('display.width',250); pd.set_option('display.max_columns',60)
x['row']=np.arange(len(x))+2
print((x.rowID-x.row).value_counts())
print(x.iloc[:3].T)
q=x['quality (1 = bad multi, 2 = ok, 3 = single, 4 = good single)']
h=x['hash? (2  = unit)']
S=(x['singing?']==1)&(h>0)&(q>=3); T=(x['tutoring?']==1)&(h>0)&(q>=3); P=x['Put Proj?']==1
print('sing',S.sum(),(S&P).sum(),'tut',T.sum(),(T&P).sum(),'both',(S&T).sum(),(S&T&P).sum())
print('birds sing',x.bird[S].nunique(),'tut',x.bird[T].nunique(),'all',x.bird[S|T].nunique())
for c in ['SONG_LOCKED','TUTOR_LOCKED','SONGSIG','TUTONSIG','TUTLOFFSIG','TUTONDIPSIG','TUTLOFFDIPSIG','isolate','song stage','ctest?']:
  print(c, x[c].value_counts(dropna=False).to_dict())
fold=set(n.split('/')[1] for n,s,i in names if n.count('/')>1)
nums=sorted(int(re.match(r'row(\d+)_',f).group(1)) for f in fold)
print(len(nums), set(range(2,312))-set(nums))
"
```

```
0    310
Name: count, dtype: int64
                                                                                0                                  1                                                  2
bird                                                                         4032                               4032                                               4032
birthday                                                      2013-08-14 00:00:00                2013-08-14 00:00:00                                2013-08-14 00:00:00
isolate                                                                         1                                  1                                                  1
cage#                                                                         E54                                E54                                                E54
date downstairs                                               2012-09-18 00:00:00                2012-09-18 00:00:00                                2012-09-18 00:00:00
surgery date                                                  2013-09-23 00:00:00                2013-09-23 00:00:00                                2013-09-23 00:00:00
hist. confidence                                                          [1 1 1]                            [1 1 1]                                            [1 1 1]
[D_E1, D_E2, D_E3]                                       [1136.96 1075.69 906.53]           [1136.96 1075.69 906.53]                           [1136.96 1075.69 906.53]
which feebox                                        feebox4\shared\emackev\AcqGui      feebox4\shared\emackev\AcqGui                      feebox4\shared\emackev\AcqGui
day                                                                2013-09-27-NIf                     2013-09-27-NIf                                     2013-09-27-NIf
tutoring?                                                                       1                                  1 
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025/; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -150; ls questions | head; ls tools
```

```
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
  runtime_minutes: 6
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
which octave matlab; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=am-3/" | python3 -c "
import sys,re
s=sys.stdin.read()
for k,sz in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>',s): print(sz,k)
"; ls paper/; grep -n "ref. 40\|^40\.\|Okubo" paper/10.1038-s41467-020-18732-x.txt | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q xlrd && python -c "
import pandas as pd
for f in ['List_of_HVC_neurons.xls','List_of_birds.xls']:
  x=pd.read_excel('https://crcnsarchive.s3-us-west-2.amazonaws.com/am-3/live/docs/'+f,sheet_name=None)
  for k,d in x.items(): print(f,k,d.shape); print(d.head(3).T)
"; date -u
```

```
<string>:4: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
<string>:4: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
List_of_HVC_neurons.xls HVC-RA (169, 8)
           0                    1                    2
Bird    Name               to2309               to2309
Date     NaT  2011-04-19 00:00:00  2011-04-20 00:00:00
Age    (dph)                   60                   61
Stage    NaN           multi syll           multi syll
Name     NaN             HVC-RA-1             HVC-RA-1
Ch         #                    1                    2
Iso    qual.                    3                    1
File       #              140-142                36-45
List_of_HVC_neurons.xls HVC-X (745, 23)
                 0                    1                    2
Bird          Name               to2331               to2331
Date           NaT  2011-04-10 00:00:00  2011-04-13 00:00:00
Age          (dph)                   44                   47
Stage          NaN              subsong              subsong
Name           NaN              HVC-X-1              HVC-X-1
Ch               #                    2                    2
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "rasterRange\|ThisDataset =\|anova1\|ttest2" Figure6_revised.m | head; grep -v "^\s*$" NIfFig3_supp_position_revised.m | grep -v "^\s*%" | sed -n 60,140p | grep -v "set(gca\|saveas\|papersize\|xlabel\|ylabel"
```

```
73:p.rasterRange = [-.5 .5];
78:bins = p.rasterRange(1):p.psthdt:p.rasterRange(2); 
94:        p1.rasterRange = [-.05 .02]; 
121:      [h,p] = ttest2(forANOVACounts(strmatch('P', forANOVAIDs)), forANOVACounts(strmatch('S', forANOVAIDs)))
123:ThisDataset = 'TUTORING&HASH&SINGLEUNIT&PUTPROJ&TUTONSIG';
156:p.rasterRange = [-.5 .5];
161:bins = p.rasterRange(1):p.psthdt:p.rasterRange(2); 
196:p.rasterRange = [-.5 .5];
201:bins = p.rasterRange(1):p.psthdt:p.rasterRange(2); 
237:            p1.rasterRange = [-.025 .025]; 
p.plotRange = [-.2 .3]; 
p.psthdt = .002; % previously doing 1ms bins, 19bin smoothing
smoothwin = 9; %boxcar smoothing window. smoothwin must be odd. 1 is no smoothing.
p.smoothwin = smoothwin; 
bins = p.rasterRange(1):p.psthdt:p.rasterRange(2); 
p.figNum = 1;
p.fontsize = 10; 
p.Nsigma = 3; % must exceed mean by Nsigma*sigma to be considered 'reliable'
p.latMethod = 'peakTime'; % 'peakTime' or 'thresCrossing'. Thres is Nsigma above mean.
latency = SONGLAT(rows)';
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 210,260p Figure6_revised.m | grep -v "^\s*$"
```

```
Fstat = []; 
pval = []; 
for rowi = 1:numel(rows) 
    row = rows(rowi); 
    sylType = p.sylType; 
    p.sylType = 'specified'; 
    switch sylType
        case 'song'
            stypes = eval(XLS.textdata.Sheet1{row,strmatch('song syl names', Columns)});
        case 'tutor'
            stypes = eval(XLS.textdata.Sheet1{row,strmatch('T syl names', Columns)});
        otherwise
            stypes = [eval(XLS.textdata.Sheet1{row,strmatch('song syl names', Columns)})...
                eval(XLS.textdata.Sheet1{row,strmatch('T syl names', Columns)})]; 
            warning('using all syllable types')
    end
    forANOVACounts = []; 
    forANOVAIDs = {}; 
    for stypei = 1:length(stypes)
        clf
[... 26 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/mackevicius-2020/nif.py",
 "content": "\"\"\"Loading and measures for CRCNS am-4 (Mackevicius, Happ & Fee 2020, NIf recordings).\n\nThe data set is one 16.7 GB tar.gz (``am-4/live/data.tar.gz``) on the public S3 bucket\ncrcnsarchive. A tar.gz cannot be read at random, so ``stream_dataset`` reads it once, in\norder, over HTTP, keeps only the annotation files (``analysis.mat``, one per unit), the unit\nspreadsheet ``NIfUnits1.xlsx`` and the posting script, and counts the raw ``Audio_*``/``Neural_*``\nfiles of each unit folder without reading them. Nothing is written to disk.\n\nWhere each parameter comes from (the analysis code is the dataset's ``code.zip``; its files are\ncited by name):\n\n- Units. Singing units are rows with ``singing? == 1``, ``hash? > 0`` and quality >= 3; tutoring\n  units the same with ``tutoring? == 1`` (CalculatingSignificanceNeuronByNeuron.m, ``TestMe``).\n  Projectors are ``Put Proj? == 1``. Spikes are ``EventTimes{spikeEventNum}`` (first row of the\n  cell), selected spikes only (PSTH_elm.m).\n- Syllables. Reading \"code\": selected segments whose label is in the row's ``song syl names``\n  (singing) or ``T syl names`` (tutoring), ``[]`` matching an unlabelled segment (PSTH_elm.m).\n  Reading \"all\": every segment of the file. Reading \"selected\": every selected segment. The\n  claims file's header names \"selected\" and \"all\"; \"code\" is what the paper's code does.\n- Raster and PSTH. 1 ms bins centred on whole ms; a spike belongs to a syllable's raster when it\n  lies within the raster extent plus half a bin (PSTH_elm.m). Extent +-500 ms in the code;\n  +-100 and +-200 ms are the claims file's readings.\n- Smoothing. \"box19\": MATLAB ``smooth(y, 19)``, a centred 19-bin moving average with shrinking\n  span at the edges (the code: \"smoothwin = 19\"). \"box20\": a 20-bin moving average (Methods,\n  \"smoothed over 20 bins\", claims header reading a). \"gauss20\": a Gaussian over 20 bins with\n  sigma 4 bins, the window/5 convention of MATLAB's ``smoothdata`` (claims header reading b; the\n  sigma is a standard choice made here).\n- Latency. Time of the smoothed PSTH maximum over bins strictly inside -100 to +100 ms (code\n  ``indElig``; Methods).\n- Single-unit controls. Each syllable's spikes shifted by its own uniform random amount in\n  -100 to +100 ms, wrapped circularly within the raster extent (code; Fig. 2e legend). p is\n  max(1/n, fraction of controls >= the true statistic) (code); significant when\n  p <= 0.05 / number of units tested (Bonferroni; code ``SONGSIG>=(1-.05/sum(TestMe))``).\n  Singing statistic in the code: the maximum of the unsmoothed PSTH over bins strictly inside\n  -50 to +25 ms, against the same in controls. Tutoring statistic in the code: spikes in\n  [0, 25] ms per syllable / 25 ms, upper tail for an increase, lower tail for a dip.\n- Number of controls per unit: 10,000, the claims file's standard choice.\n- Population. Each unit's smoothed PSTH is z-scored; in the code by the mean and SD of bins\n  outside +-100 ms of the +-500 ms PSTH (Figure2_revised.m, ``indBaseline``); in the claims\n  header readings over the whole extent. The population mean's maximum within -100 to +100 ms is\n  compared with that of controls in which each unit's z-scored PSTH is shifted circularly by its\n  own uniform integer shift of -100 to +100 bins (Fig. 2e legend).\n\"\"\"\nimport io\nimport re\nimport tarfile\nimport zlib\n\nimport numpy as np\nimport pandas as pd\nimport scipy.io as sio\nfrom scipy import stats\nfrom scipy.ndimage import convolve1d\n\nURL = \"https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/\"\nDT = 0.001\n\n\n# ---------------------------------------------------------------- loading\n\ndef stream_dataset(url=URL + \"data.tar.gz\", block_size=2**24, progress=None):\n    \"\"\"Read data.tar.gz once as a stream; return (members, kept bytes by name).\"\"\"\n    import fsspec\n    members, keep = [], {}\n    with fsspec.open(url, block_size=block_size).open() as f:\n        with tarfile.open(fileobj=f, mode=\"r|gz\") as t:\n            for n, m in enumerate(t):\n                base = m.name.split(\"/\")[-1]\n                members.append((m.name, m.size, m.isfile()))\n                if m.isfile() and (base == \"analysis.mat\" or base.endswith(\".xlsx\")\n                                   or base.endswith(\".m\") or base == \"analysis_old.mat\"):\n                    keep[m.name] = t.extractfile(m).read()\n                if progress and n % 2000 == 0:\n                    progress(n, m.name)\n    return members, keep\n\n\ndef parse_names(s):\n    \"\"\"MATLAB cell string such as \"{'a' 'b' []}\" to a list ('' for []).\"\"\"\n    if not isinstance(s, str):\n        return []\n    return [a if a is not None else \"\" for a in\n            [m.group(1) if m.group(1) is not None else None\n             for m in re.finditer(r\"'([^']*)'|\\[\\]\", s)]]\n\n\ndef load_table(xlsx_bytes):\n    x = pd.read_excel(io.BytesIO(xlsx_bytes))\n    x[\"row\"] = np.arange(len(x)) + 2          # MATLAB row (title row is row 1)\n    q = x[\"quality (1 = bad multi, 2 = ok, 3 = single, 4 = good single)\"]\n    h = x[\"hash? (2  = unit)\"]\n    x[\"single\"] = q >= 3\n    x[\"hash\"] = h > 0\n    x[\"SING\"] = (x[\"singing?\"] == 1) & x[\"hash\"] & x[\"single\"]\n    x[\"TUT\"] = (x[\"tutoring?\"] == 1) & x[\"hash\"] & x[\"single\"]\n    x[\"PROJ\"] = x[\"Put Proj?\"] == 1\n    day = pd.to_datetime(x[\"day\"].astype(str).str[:10])\n    x[\"age\"] = (day - pd.to_datetime(x[\"birthday\"])).dt.days\n    x[\"song_names\"] = x[\"song syl names\"].map(parse_names)\n    x[\"tutor_names\"] = x[\"T syl names\"].map(parse_names)\n    return x.set_index(\"row\", drop=False)\n\n\ndef _s(v):\n    if isinstance(v, str):\n        return v\n    return \"\"\n\n\ndef parse_unit(mat_bytes, event_num):\n    \"\"\"Reduce one analysis.mat to the per-file segments and the unit's selected spikes (s).\"\"\"\n    d = sio.loadmat(io.BytesIO(mat_bytes), squeeze_me=True, struct_as_record=False)[\"dbase\"]\n    fs = float(d.Fs)\n    st = np.atleast_1d(d.SegmentTimes)\n    nfiles = len(np.atleast_1d(d.FileLength))\n    ev = np.atleast_1d(d.EventTimes)[event_num - 1]\n    evs = np.atleast_1d(d.EventIsSelected)[event_num - 1]\n    files = []\n    for i in range(nfiles):\n        seg = np.asarray(st[i], dtype=float).reshape(-1, 2) if np.size(st[i]) else np.zeros((0, 2))\n        tit = np.atleast_1d(d.SegmentTitles[i]) if np.size(d.SegmentTitles[i]) else []\n        tit = [_s(v) for v in tit][: len(seg)]\n        sel = np.atleast_1d(np.asarray(d.SegmentIsSelected[i])).astype(int)\n        sp = np.atleast_1d(np.asarray(ev[0, i] if ev.ndim == 2 else ev[i], dtype=float)).ravel()\n        ss = np.atleast_1d(np.asarray(evs[0, i] if evs.ndim == 2 else evs[i])).ravel()\n        if len(sel) != len(seg):\n            sel = np.zeros(len(seg), int) if len(sel) == 0 else sel\n        files.append(dict(on=seg[:, 0] / fs, off=seg[:, 1] / fs, label=tit, sel=sel,\n                          spikes=np.sort(sp[ss == 1] / fs) if len(sp) else np.zeros(0),\n                          nspk_all=len(sp), length=float(np.atleast_1d(d.FileLength)[i]) / fs))\n    return dict(fs=fs, files=files, nfiles=nfiles,\n                event_functions=[str(v) for v in np.atleast_1d(d.EventFunctions)])\n\n\ndef build(members, keep):\n    \"\"\"Spreadsheet plus one reduced unit per row; folder of each row from its name.\"\"\"\n    tab = load_table(keep[\"data/NIfUnits1.xlsx\"])\n    folders = {}\n    for name in keep:\n        m = re.match(r\"data/(row(\\d+)_[^/]+)/analysis\\.mat$\", name)\n        if m:\n            folders[int(m.group(2))] = m.group(1)\n    units = {}\n    for row in tab.index:\n        if row in folders:\n            units[row] = parse_unit(keep[f\"data/{folders[row]}/analysis.mat\"],\n                                    int(tab.loc[row, \"spikeEventNum\"]))\n    return tab, folders, units\n\n\n# ---------------------------------------------------------------- syllables and rasters\n\ndef syllables(unit, names, mode=\"code\", align=\"onset\"):\n    \"\"\"List of (file, time, label, gap_after) for the syllables of a reading.\n\n    gap_after: to the next syllable of the same reading in the file, or to the file end\n    (PSTH_elm.m, 'gapdur' for offsets).\"\"\"\n    out = []\n    for fi, f in enumerate(unit[\"files\"]):\n        n = len(f[\"on\"])\n        if n == 0:\n            continue\n        lab = f[\"label\"] + [\"\"] * (n - len(f[\"label\"]))\n        sel = f[\"sel\"] if len(f[\"sel\"]) == n else np.zeros(n, int)\n        if mode == \"code\":\n            keep = [(sel[i] == 1) and (lab[i] in names) for i in range(n)]\n        elif mode == \"selected\":\n            keep = [sel[i] == 1 for i in range(n)]\n        else:\n            keep = [True] * n\n        idx = [i for i in range(n) if keep[i]]\n        for j, i in enumerate(idx):\n            nxt = f[\"on\"][idx[j + 1]] if j + 1 < len(idx) else f[\"length\"]\n            t = f[\"on\"][i] if align == \"onset\" else f[\"off\"][i]\n            out.append((fi, t, lab[i], nxt - f[\"off\"][i]))\n    return out\n\n\ndef raster(unit, syls, extent=0.5):\n    \"\"\"Spike times relative to each syllable within +-extent (+ half a bin); (t, syl index, n).\"\"\"\n    ts, ids = [], []\n    for k, (fi, t0, _, _) in enumerate(syls):\n        sp = unit[\"files\"][fi][\"spikes\"]\n        lo, hi = np.searchsorted(sp, [t0 - extent - DT / 2, t0 + extent + DT / 2])\n        r = sp[lo:hi] - t0\n        r = r[(r > -extent - DT / 2) & (r < extent + DT / 2)]\n        ts.append(r)\n        ids.append(np.full(len(r), k))\n    if ts:\n        return np.concatenate(ts), np.concatenate(ids), len(syls)\n    return np.zeros(0), np.zeros(0, int), 0\n\n\ndef bin_index(t, extent):\n    \"\"\"Bin (centres every ms from -extent to +extent) of each time, as MATLAB hist does.\"\"\"\n    nb = int(round(2 * extent / DT)) + 1\n    i = np.floor((t + extent) / DT + 0.5).astype(int)\n    return np.clip(i, 0, nb - 1), nb\n\n\ndef psth(t, nsyl, extent):\n    i, nb = bin_index(t, extent)\n    return np.bincount(i, minlength=nb) / max(nsyl, 1) / DT\n\n\ndef centres(extent):\n    nb = int(round(2 * extent / DT)) + 1\n    return np.round(np.linspace(-extent, extent, nb), 6)\n\n\ndef smooth(y, how):\n    \"\"\"Smooth along the last axis.\"\"\"\n    y = np.asarray(y, float)\n    if how == \"none\":\n        return y\n    if how == \"box19\":                        # MATLAB smooth(y,19)\n        span = 19\n        k = np.ones(span) / span\n        out = convolve1d(y, k, axis=-1, mode=\"constant\")\n        n = y.shape[-1]\n        h = span // 2\n        cs = np.cumsum(np.concatenate([np.zeros(y.shape[:-1] + (1,)), y], axis=-1), axis=-1)\n        for i in range(h):                    # shrinking odd span at the edges\n            w = 2 * i + 1\n            out[..., i] = (cs[..., w] - cs[..., 0]) / w\n            out[..., n - 1 - i] = (cs[..., n] - cs[..., n - w]) / w\n        return out\n    if how == \"box20\":\n        return convolve1d(y, np.ones(20) / 20, axis=-1, mode=\"nearest\", origin=0)\n    if how == \"gauss20\":\n        x = np.arange(20) - 9.5\n        k = np.exp(-0.5 * (x / 4.0) ** 2)\n        return convolve1d(y, k / k.sum(), axis=-1, mode=\"nearest\")\n    raise ValueError(how)\n\n\ndef latency(sm, extent):\n    c = centres(extent)\n    w = np.where((c > -0.1) & (c < 0.1))[0]\n    return c[w[np.argmax(sm[..., w], axis=-1)]]\n\n\n# ---------------------------------------------------------------- single-unit tests\n\ndef _control_hists(t, ids, nsyl, extent, rng, n, b0, b1, chunk=500):\n    \"\"\"Histograms (counts) over bins b0..b1 of n control rasters.\"\"\"\n    nb_win = b1 - b0 + 1\n    L = 2 * extent\n    out = np.empty((n, nb_win), np.float32)\n    for s in range(0, n, chunk):\n        m = min(chunk, n - s)\n        sh = rng.uniform(-0.1, 0.1, size=(m, nsyl))\n        tt = np.mod(t[None, :] + sh[:, ids] + extent, L) - extent\n        bi, _ = bin_index(tt, extent)\n        ok = (bi >= b0) & (bi <= b1)\n        rows = np.broadcast_to(np.arange(m)[:, None], bi.shape)\n        flat = rows[ok] * nb_win + (bi[ok] - b0)\n        out[s:s + m] = np.bincount(flat, minlength=m * nb_win).reshape(m, nb_win)\n    return out\n\n\ndef singing_test(t, ids, nsyl, rng, n=10000, extent=0.5, how=\"code\", window=\"a\",\n                 win=(-0.05, 0.025)):\n    \"\"\"Peak test. how='code': unsmoothed max in the window (code); otherwise the smoothing\n    named. window 'a': max within win vs controls' max within win; 'b': max over the latency\n    window (-100, 100) vs controls' max there, latency required inside win.\"\"\"\n    c = centres(extent)\n    margin = 0 if how in (\"code\", \"none\") else 12\n    sm_how = \"none\" if how == \"code\" else how\n    if window == \"a\":\n        w = np.where((c > win[0] - 1e-9) & (c < win[1] + 1e-9))[0] if how != \"code\" else \\\n            np.where((c > win[0]) & (c < win[1]))[0]\n    else:\n        w = np.where((c > -0.1) & (c < 0.1))[0]\n    b0, b1 = max(w[0] - margin, 0), min(w[-1] + margin, len(c) - 1)\n    # restrict spikes to those that can reach b0..b1 after a shift of up to 100 ms\n    if extent >= 0.3:\n        keep = (t > c[b0] - 0.1 - DT) & (t < c[b1] + 0.1 + DT)\n        tt, ii = t[keep], ids[keep]\n    else:\n        tt, ii = t, ids\n    real = psth(t, nsyl, extent)\n    real_sm = smooth(real, sm_how)\n    stat = real_sm[w].max()\n    H = _control_hists(tt, ii, nsyl, extent, rng, n, b0, b1) / max(nsyl, 1) / DT\n    if sm_how != \"none\":\n        H = smooth(H, sm_how)\n    ctrl = H[:, (w - b0)].max(axis=1)\n    p = max(1.0 / n, np.mean(ctrl >= stat))\n    return p, stat\n\n\ndef tutoring_test(t, ids, nsyl, rng, n=10000, extent=0.5, how=\"code\", stat=\"count\",\n                  tail=\"up\", win=(0.0, 0.025)):\n    \"\"\"Window test after onset (or offset). stat='count': spikes in [win] per syllable per s\n    (code). 'mean'/'max': mean or maximum of the smoothed PSTH over bin centres in win.\"\"\"\n    c = centres(extent)\n    L = 2 * extent\n    if stat == \"count\":\n        def f(x):\n            return np.sum((x >= win[0]) & (x <= win[1]), axis=-1) / max(nsyl, 1) / (win[1] - win[0])\n        real = f(t)\n        keep = (t > win[0] - 0.1 - DT) & (t < win[1] + 0.1 + DT) if extent >= 0.3 else \\\n            np.ones(len(t), bool)\n        tt, ii = t[keep], ids[keep]\n        ctrl = np.empty(n)\n        for s in range(0, n, 500):\n            m = min(500, n - s)\n            sh = rng.uniform(-0.1, 0.1, size=(m, nsyl))\n            x = np.mod(tt[None, :] + sh[:, ii] + extent, L) - extent\n            ctrl[s:s + m] = f(x)\n    else:\n        w = np.where((c >= win[0] - 1e-9) & (c <= win[1] + 1e-9))[0]\n        b0, b1 = max(w[0] - 12, 0), min(w[-1] + 12, len(c) - 1)\n        if extent >= 0.3:\n            keep = (t > c[b0] - 0.1 - DT) & (t < c[b1] + 0.1 + DT)\n            tt, ii = t[keep], ids[keep]\n        else:\n            tt, ii = t, ids\n        red = np.mean if stat == \"mean\" else np.max\n        real = red(smooth(psth(t, nsyl, extent), how)[w])\n        H = smooth(_control_hists(tt, ii, nsyl, extent, rng, n, b0, b1) / max(nsyl, 1) / DT, how)\n        ctrl = red(H[:, w - b0], axis=1)\n    if tail == \"up\":\n        p = max(1.0 / n, np.mean(ctrl >= real))\n    else:\n        p = max(1.0 / n, np.mean(ctrl <= real))\n    return p, real, float(np.mean(ctrl))\n\n\n# ---------------------------------------------------------------- population\n\ndef zscore(sm, extent, how=\"code\"):\n    \"\"\"z-score each row: code, by bins outside +-100 ms; header, over the whole extent.\"\"\"\n    c = centres(extent)\n    base = (c < -0.1) | (c > 0.1) if how == \"code\" else np.ones(len(c), bool)\n    mu = sm[:, base].mean(axis=1, keepdims=True)\n    sd = sm[:, base].std(axis=1, ddof=1, keepdims=True)\n    return (sm - mu) / sd\n\n\ndef population_test(Z, extent, rng, n=100000, chunk=2000):\n    \"\"\"Peak of the mean z-scored PSTH in (-100,100) ms against circularly shifted controls.\n\n    Returns latency (s), peak, p, controls' peak maxima summary, and the pooled control values'\n    0.5 and 99.5 percentiles within the window (the p = 0.01 two-sided band).\"\"\"\n    c = centres(extent)\n    w = np.where((c > -0.1) & (c < 0.1))[0]\n    pop = Z.mean(axis=0)\n    peak = pop[w].max()\n    lat = c[w[np.argmax(pop[w])]]\n    nu, nb = Z.shape\n    shifts = np.arange(-100, 101)\n    # rolled[u, k, :] = Z[u] rolled by shifts[k], at window bins\n    rolled = np.stack([np.stack([np.roll(Z[u], s)[w] for s in shifts]) for u in range(nu)])\n    cnt = 0\n    maxima = []\n    band_samples = []\n    for s in range(0, n, chunk):\n        m = min(chunk, n - s)\n        K = rng.integers(0, len(shifts), size=(m, nu))\n        acc = np.zeros((m, len(w)))\n        for u in range(nu):\n            acc += rolled[u][K[:, u]]\n        acc /= nu\n        mx = acc.max(axis=1)\n        cnt += int(np.sum(mx >= peak))\n        maxima.append(mx)\n        if s < 20000:\n            band_samples.append(acc)\n    maxima = np.concatenate(maxima)\n    bs = np.concatenate(band_samples)\n    return dict(latency=lat, peak=peak, n_exceed=cnt, n=n, p=max(cnt, 1) / n if cnt else 0.0,\n                ctrl_max=float(maxima.max()), band=(float(np.percentile(bs, 0.5)),\n                                                    float(np.percentile(bs, 99.5))), pop=pop)\n\n\n# ---------------------------------------------------------------- selectivity\n\ndef counts_by_type(unit, names, align_win=(-0.05, 0.02)):\n    \"\"\"Spike counts per labelled syllable (code selection) in a window around onset, by type.\n    Unlabelled syllables are left out (Figure4_revised.m).\"\"\"\n    out = {}\n    for nm in names:\n        if nm == \"\":\n            continue\n        syls = syllables(unit, [nm], \"code\")\n        if not syls:\n            continue\n        cnt = []\n        for fi, t0, _, _ in syls:\n            sp = unit[\"files\"][fi][\"spikes\"] - t0\n            cnt.append(int(np.sum((sp > align_win[0] - DT / 2) & (sp < align_win[1] + DT / 2))))\n        out[nm] = np.array(cnt)\n    return out\n\n\ndef anova(groups):\n    g = [v for v in groups.values() if len(v) > 0]\n    if len(g) < 2:\n        return np.nan, np.nan, sum(len(v) for v in g)\n    F, p = stats.f_oneway(*g)\n    return float(F), float(p), sum(len(v) for v in g)\n\n\ndef seed(key):\n    return zlib.crc32(key.encode())\n"
}
```

```
File created successfully at: entries/mackevicius-2020/nif.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cp ~/work/encore-registry/encore-registry/entries/mackevicius-2020/nif.py . && python -c "
import pickle,time,nif,numpy as np
names,keep=pickle.load(open('am4/scan.pkl','rb'))
t0=time.time()
tab,folders,units=nif.build(names,keep)
print(time.time()-t0,len(units))
pickle.dump((tab,folders,units),open('am4/units.pkl','wb'))
S=tab.index[tab.SING]; T=tab.index[tab.TUT]
for r in list(S[:3])+list(T[:3]):
  u=units[r]
  sy=nif.syllables(u,tab.loc[r,'song_names'] if r in S else tab.loc[r,'tutor_names'])
  t,i,n=nif.raster(u,sy)
  print(r,u['nfiles'],u['event_functions'],len(sy),len(t), sum(len(f['spikes']) for f in u['files']))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 5, in <module>
    tab,folders,units=nif.build(names,keep)
                      ~~~~~~~~~^^^^^^^^^^^^
  File "/tmp/claude-1001/nif.py", line 146, in build
    units[row] = parse_unit(keep[f"data/{folders[row]}/analysis.mat"],
                 ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                            int(tab.loc[row, "spikeEventNum"]))
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/nif.py", line 112, in parse_unit
    d = sio.loadmat(io.BytesIO(mat_bytes), squeeze_me=True, struct_as_record=False)["dbase"]
        ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/io/matlab/_mio.py", line 241, in loadmat
    MR, _ = mat_reader_factory(f, **kwargs)
            ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/io/matlab/_mio.py", line 76, in mat_reader_factory
    raise NotImplementedError('Please use HDF reader for matlab v7.3 '
                              'files, e.g. h5py')
NotImplementedError: Please use HDF reader for matlab v7.3 files, e.g. h5py
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,io,h5py
names,keep=pickle.load(open('am4/scan.pkl','rb'))
h=[k for k,v in keep.items() if k.endswith('analysis.mat') and v[:20].startswith(b'MATLAB 7.3')]
h=[k for k,v in keep.items() if k.endswith('analysis.mat') and b'7.3' in v[:120]]
print(len(h),h[:5])
f=h5py.File(io.BytesIO(keep[h[0]]),'r')
d=f['dbase']
for k in d: print(k,d[k].shape,d[k].dtype)
st=d['SegmentTimes']; r=st[0,0]; print(f[r].shape, f[r][()][:,:3] if f[r].size else None)
tt=d['SegmentTitles']; r=f[tt[0,0]]; print(r.shape,r.dtype); 
rr=r[0,0] if r.ndim==2 else r[0]; print(f[rr][()], f[rr].attrs.items() if hasattr(f[rr],'attrs') else '')
et=d['EventTimes']; print(et.shape); e=f[et[0,0]]; print(e.shape, e.dtype); print(f[e[0,0]][()].shape)
print(d['Fs'][()], d['SegmentIsSelected'].shape, f[d['SegmentIsSelected'][0,0]][()].ravel()[:10])
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 9, in <module>
    for k in d: print(k,d[k].shape,d[k].dtype)
                        ^^^^^^^^^^
AttributeError: 'Group' object has no attribute 'shape'
5 ['data/row21_4202_2013-12-02-NIf_s340_s_t_51dph_putproj/analysis.mat', 'data/row26_4202_2013-12-18-NIf_s408_s_t_67dph_putproj/analysis.mat', 'data/row309_6540_2016-02-18-NIf_s91_t_49dph_putproj_CTEST/analysis.mat', 'data/row288_6540_2016-02-15-NIf_s50_t_46dph_putproj_CTEST/analysis.mat', 'data/row243_6293_2015-11-01-NIf_s576_s_t_49dph_putproj_CTEST/analysis.mat']
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,io,h5py
names,keep=pickle.load(open('am4/scan.pkl','rb'))
k='data/row21_4202_2013-12-02-NIf_s340_s_t_51dph_putproj/analysis.mat'
print(len(keep[k]), len(keep[k.replace('analysis.mat','analysis_old.mat')]))
f=h5py.File(io.BytesIO(keep[k]),'r')
def show(n,o):
  print(n, getattr(o,'shape',''), getattr(o,'dtype',''), dict(o.attrs) if hasattr(o,'attrs') else '')
f.visititems(show)
" 2>&1 | head -60
```

```
581376 15271
#refs#   {}
#refs#/0 (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0b (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0b'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0c (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0c'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0d (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0d'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0e (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0e'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0f (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0f'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0g (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0g'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0h (1, 1) float64 {'H5PATH': np.bytes_(b'/#refs#/0h'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0i (1, 1) uint16 {'H5PATH': np.bytes_(b'/#refs#/0i'), 'MATLAB_class': np.bytes_(b'char'), 'MATLAB_int_decode': np.int32(2)}
#refs#/0j (1, 1) uint16 {'H5PATH': np.bytes_(b'/#refs#/0j'), 'MATLAB_class': np.bytes_(b'char'), 'MATLAB_int_decode': np.int32(2)}
#refs#/0k (2,) uint64 {'H5PATH': np.bytes_(b'/#refs#/0k'), 'MATLAB_class': np.bytes_(b'double'), 'MATLAB_empty': np.uint8(1)}
#refs#/0l (1, 1) uint16 {'H5PATH': np.bytes_(b'/#refs#/0l'), 'MATLAB_class': np.bytes_(b'char'), 'MATLAB_int_decode': np.int32(2)}
#refs#/0m (1, 1) uint16 {'H5PATH': np.bytes_(b'/#refs#/0m'), 'MATLAB_class': np.bytes_(b'char'), 'MATLAB_int_decode': np.int32(2)}
#refs#/0n (1, 1) uint16 {'H5PATH': np.bytes_(b'/#refs#/0n'), 'MATLAB_class': np.bytes_(b'char'), 'MATLAB_int_decode': np.int32(2)}
#refs#/0o (1, 1) uint16 {'H5PATH': np.bytes_(b'/#refs#/0o'), 'MATLAB_class': np.bytes_(b'char'), 'MATLAB_int_decode': np.int32(2)}
#refs#/0p (1, 1) uint16 {'H5PATH': np.bytes_(b'/#refs#/0p'), 'MATLAB_class': np.bytes_(b'char'), 'MATLAB_int_decode': np.int32(2)}
#refs#/0q (1, 81) float64 {'H5PATH': np.bytes_(b'/#refs#/0q'), 'MATLAB_class': np.bytes_(b'double')}
#refs#/0r (28, 1) float64 {'H5PAT
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/mackevicius-2020 && python3 - <<'EOF'
s=open('nif.py').read()
s=s.replace('''def parse_unit(mat_bytes, event_num):
    """Reduce one analysis.mat to the per-file segments and the unit's selected spikes (s)."""
    d = sio.loadmat(io.BytesIO(mat_bytes), squeeze_me=True, struct_as_record=False)["dbase"]
''','''class _Struct:
    def __init__(self, d):
        self.__dict__.update(d)
        self._fieldnames = list(d)


def _h5(f, o):
    """MATLAB 7.3 (HDF5) object to the shapes scipy.io.loadmat(squeeze_me=True) gives."""
    import h5py
    cls = o.attrs.get("MATLAB_class", b"")
    cls = cls.decode() if isinstance(cls, bytes) else cls
    if isinstance(o, h5py.Group):
        return _Struct({k: _h5(f, o[k]) for k in o if not k.startswith("#")})
    if o.attrs.get("MATLAB_empty", 0):
        return np.zeros(0) if cls != "char" else ""
    v = o[()]
    if cls == "cell" or v.dtype == h5py.ref_dtype:
        out = np.empty(v.shape, object)
        for idx in np.ndindex(v.shape):
            out[idx] = _h5(f, f[v[idx]])
        out = out.T
        return out.squeeze() if out.size != 1 else out.reshape(-1)[0]
    if cls == "char":
        return "".join(chr(c) for c in v.T.ravel())
    v = v.T
    return v.squeeze() if v.size != 1 else v.reshape(-1)[0]


def read_dbase(mat_bytes):
    """dbase from analysis.mat, MATLAB 5 (scipy) or 7.3 (HDF5) format."""
    if b"MATLAB 7.3" in mat_bytes[:128]:
        import h5py
        f = h5py.File(io.BytesIO(mat_bytes), "r")
        return _h5(f, f["dbase"])
    return sio.loadmat(io.BytesIO(mat_bytes), squeeze_me=True, struct_as_record=False)["dbase"]


def parse_unit(mat_bytes, event_num):
    """Reduce one analysis.mat to the per-file segments and the unit's selected spikes (s)."""
    d = read_dbase(mat_bytes)
''')
open('nif.py','w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && cp ~/work/encore-registry/encore-registry/entries/mackevicius-2020/nif.py . && python -c "
import pickle,time,nif,numpy as np
names,keep=pickle.load(open('am4/scan.pkl','rb'))
k='data/row21_4202_2013-12-02-NIf_s340_s_t_51dph_putproj/analysis.mat'
d=nif.read_dbase(keep[k])
print(d._fieldnames)
print(type(d.EventTimes), d.EventTimes.shape, d.EventTimes[0].shape, d.SegmentTimes[0].shape if hasattr(d.SegmentTimes[0],'shape') else d.SegmentTimes[0], d.SegmentTitles[0], d.SegmentIsSelected[0], d.Fs, d.EventFunctions)
d2=nif.read_dbase(keep[k.replace('analysis.mat','analysis_old.mat')]); print(d2._fieldnames)
"
```

```
['AnalysisState', 'ChannelFiles', 'ChannelLoader', 'EventDetectors', 'EventFunctions', 'EventIsSelected', 'EventSources', 'EventThresholds', 'EventTimes', 'FileLength', 'Fs', 'PathName', 'Properties', 'SegmentIsSelected', 'SegmentThresholds', 'SegmentTimes', 'SegmentTitles', 'SoundFiles', 'SoundLoader', 'Times']
<class 'numpy.ndarray'> (2,) (2, 25) (27, 2) ['i' 'i' 'i' 'i' 'a' 'b' 'c' 'b' 'c' 'b' 'c' 'd' 'd' 'd' 'a' 'b' 'c' 'd'
 'i' 'a' 'b' 'c' 'd' 'd' 'd' 'd' 'd'] [1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1.
 1. 1. 1.] 39999.99999995937 ['(Raw)' '(Raw)']
['PathName', 'Times', 'FileLength', 'SoundFiles', 'ChannelFiles', 'SoundLoader', 'ChannelLoader', 'Fs', 'SegmentThresholds', 'SegmentTimes', 'SegmentTitles', 'SegmentIsSelected', 'EventSources', 'EventFunctions', 'EventDetectors', 'EventThresholds', 'EventTimes', 'EventIsSelected', 'Properties', 'AnalysisState', 'SegWarning']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cp ~/work/encore-registry/encore-registry/entries/mackevicius-2020/nif.py . && python -c "
import pickle,time,nif,numpy as np
names,keep=pickle.load(open('am4/scan.pkl','rb'))
t0=time.time()
tab,folders,units=nif.build(names,keep)
print(time.time()-t0,len(units))
pickle.dump((tab,folders,units),open('am4/units.pkl','wb'))
S=tab.index[tab.SING]; T=tab.index[tab.TUT]
for r in list(S[:3])+list(T[:3])+[21,243]:
  u=units[r]
  sy=nif.syllables(u,tab.loc[r,'song_names'] if r in S else tab.loc[r,'tutor_names'])
  t,i,n=nif.raster(u,sy)
  print(r,u['nfiles'],u['event_functions'],len(sy),len(t), sum(len(f['spikes']) for f in u['files']), sum(f['nspk_all'] for f in u['files']))
"
```

```
2.5421388149261475 310
16 43 ['(Raw)', '(Raw)', '(Raw)'] 393 7146 1570 4598
17 30 ['(Raw)', '(Raw)'] 512 8376 1893 3995
18 45 ['(Raw)', '(Raw)'] 505 6600 1540 1587
4 53 ['(Raw)', '(Raw)'] 958 9894 6687 6855
5 44 ['(Raw)', '(Raw)'] 987 57271 23816 24101
6 45 ['(Raw)', '(Raw)'] 992 18261 4041 4041
21 25 ['(Raw)', '(Raw)'] 155 2348 817 820
243 152 ['(Raw)', 'HanningHighPass'] 2179 30198 6941 7096
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev1.py <<'EOF'
import pickle,time,nif,numpy as np,resource
tab,folders,units=pickle.load(open('am4/units.pkl','rb'))
S=tab.index[tab.SING]
rng=np.random.default_rng(1)
t0=time.time(); res=[]
for r in S:
    u=units[r]; sy=nif.syllables(u,tab.loc[r,'song_names'])
    t,i,n=nif.raster(u,sy)
    p,st=nif.singing_test(t,i,n,rng,n=10000)
    lat=nif.latency(nif.smooth(nif.psth(t,n,0.5),'box19'),0.5)
    res.append((r,n,p,lat,tab.loc[r,'SONGSIG'],tab.loc[r,'SONGLAT'],tab.loc[r,'PROJ']))
print('time',time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
import pandas as pd
d=pd.DataFrame(res,columns=['row','nsyl','p','lat','SIG','LAT','proj'])
d['sig']=d.p<=0.05/89
print(d.sig.sum(), d[d.proj].sig.sum(), (~d[~d.proj].sig).sum())
print(pd.crosstab(d.sig,d.SIG))
print((d.lat-d.LAT).abs().describe())
print(d[(d.sig!=(d.SIG==1))|((d.lat-d.LAT).abs()>0.0015)])
EOF
python dev1.py
```

```
time 65.92127871513367 0.856504
53 19 26
SIG     0   1
sig          
False  35   1
True    0  53
count    89.000000
mean      0.000472
std       0.001109
min       0.000000
25%       0.000000
50%       0.000000
75%       0.000000
max       0.006000
dtype: float64
    row  nsyl       p    lat  SIG    LAT   proj    sig
11   36    62  0.0001 -0.030    1 -0.026  False   True
13  103   210  0.0001 -0.034    1 -0.030  False   True
20  139    26  0.0155 -0.017    0 -0.019   True  False
28  158   210  0.0001 -0.032    1 -0.034  False   True
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/mackevicius-2020 && grep -n "def tutoring_test" -A45 nif.py | head -5; date -u
```

```
330:def tutoring_test(t, ids, nsyl, rng, n=10000, extent=0.5, how="code", stat="count",
331-                  tail="up", win=(0.0, 0.025)):
332-    """Window test after onset (or offset). stat='count': spikes in [win] per syllable per s
333-    (code). 'mean'/'max': mean or maximum of the smoothed PSTH over bin centres in win."""
334-    c = centres(extent)
Mon Dec 14 14:12:09 UTC 2026
```

**Agent**

Now I'll rewrite the test functions to return both tails, add a subset-extent helper, and a parallel runner.

**Agent calls Bash**

```bash
python3 - <<'EOF'
s=open('nif.py').read()
a=s.index('def tutoring_test(')
b=s.index('# ---------------------------------------------------------------- population')
new='''def tutoring_test(t, ids, nsyl, rng, n=10000, extent=0.5, how="code", stat="count",
                  win=(0.0, 0.025)):
    """Window test after onset (or offset). stat='count': spikes in [win] per syllable per s
    (code). 'mean'/'max': mean or maximum of the smoothed PSTH over bin centres in win.
    Returns p for an increase (upper tail), p for a dip (lower tail), the true statistic and
    the mean of the controls' statistic."""
    c = centres(extent)
    L = 2 * extent
    if stat == "count":
        def f(x):
            return np.sum((x >= win[0]) & (x <= win[1]), axis=-1) / max(nsyl, 1) / (win[1] - win[0])
        real = f(t)
        keep = (t > win[0] - 0.1 - DT) & (t < win[1] + 0.1 + DT) if extent >= 0.3 else \\
            np.ones(len(t), bool)
        tt, ii = t[keep], ids[keep]
        ctrl = np.empty(n)
        for s in range(0, n, 500):
            m = min(500, n - s)
            sh = rng.uniform(-0.1, 0.1, size=(m, nsyl))
            x = np.mod(tt[None, :] + sh[:, ii] + extent, L) - extent
            ctrl[s:s + m] = f(x)
    else:
        w = np.where((c >= win[0] - 1e-9) & (c <= win[1] + 1e-9))[0]
        b0, b1 = max(w[0] - 12, 0), min(w[-1] + 12, len(c) - 1)
        if extent >= 0.3:
            keep = (t > c[b0] - 0.1 - DT) & (t < c[b1] + 0.1 + DT)
            tt, ii = t[keep], ids[keep]
        else:
            tt, ii = t, ids
        red = np.mean if stat == "mean" else np.max
        real = red(smooth(psth(t, nsyl, extent), how)[w])
        H = smooth(_control_hists(tt, ii, nsyl, extent, rng, n, b0, b1) / max(nsyl, 1) / DT, how)
        ctrl = red(H[:, w - b0], axis=1)
    p_up = max(1.0 / n, np.mean(ctrl >= real))
    p_dn = max(1.0 / n, np.mean(ctrl <= real))
    return p_up, p_dn, float(real), float(np.mean(ctrl))


def cut(t, ids, extent):
    """The raster of a smaller extent, from a +-500 ms one."""
    k = (t > -extent - DT / 2) & (t < extent + DT / 2)
    return t[k], ids[k]


def _job(args):
    kind, row, t, ids, nsyl, cfg, seed_, n = args
    rng = np.random.default_rng([seed_, row, cfg["index"]])
    tt, ii = cut(t, ids, cfg["extent"])
    out = dict(row=row, nsyl=nsyl, nspk=len(tt), **{k: v for k, v in cfg.items()})
    if nsyl == 0:
        return out
    sm = smooth(psth(tt, nsyl, cfg["extent"]), "box19" if cfg["how"] == "code" else cfg["how"])
    out["latency"] = float(latency(sm, cfg["extent"]))
    if kind == "sing":
        p, st = singing_test(tt, ii, nsyl, rng, n=n, extent=cfg["extent"], how=cfg["how"],
                             window=cfg["window"], win=cfg["win"])
        out.update(p=p, stat=st)
    else:
        pu, pd_, st, cm = tutoring_test(tt, ii, nsyl, rng, n=n, extent=cfg["extent"],
                                        how=cfg["how"], stat=cfg["stat"], win=cfg["win"])
        out.update(p_up=pu, p_dn=pd_, stat=st, ctrl_mean=cm)
    return out


def run_tests(kind, rasters, configs, seed_, n=10000, workers=3):
    """Run single-unit tests for every unit and config, in parallel processes.

    rasters: {row: (t, ids, nsyl)} at +-500 ms. Each unit and config draws from its own
    generator, seeded by [claim seed, row, config index], so results do not depend on order."""
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(kind, r, t, i, ns, cfg, seed_, n) for cfg in configs
            for r, (t, i, ns) in rasters.items()]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_job, jobs, chunksize=4))
    return pd.DataFrame(res)


'''
s=s[:a]+new+s[b:]
open('nif.py','w').write(s)
EOF
date -u
```

```
Mon Dec 14 14:12:23 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cp ~/work/encore-registry/encore-registry/entries/mackevicius-2020/nif.py . && cat > dev2.py <<'EOF'
import pickle,time,nif,numpy as np,pandas as pd
tab,folders,units=pickle.load(open('am4/units.pkl','rb'))
S=tab.index[tab.SING]
R={}
for r in S:
    u=units[r]; R[r]=nif.raster(u,nif.syllables(u,tab.loc[r,'song_names']),0.5)
cfgs=[]
def add(**k):
    k['index']=len(cfgs); k['name']=f"{k['how']}/{int(k['extent']*1000)}/{k['window']}{'' if k['window']=='b' else int(k['win'][0]*1000)}"; cfgs.append(k)
add(how='code',extent=0.5,window='a',win=(-0.05,0.025))
add(how='code',extent=0.5,window='a',win=(-0.1,0.025))
add(how='box19',extent=0.5,window='b',win=(-0.05,0.025))
for e in (0.1,0.2):
    for h in ('box20','gauss20'):
        add(how=h,extent=e,window='a',win=(-0.05,0.025))
        add(how=h,extent=e,window='a',win=(-0.1,0.025))
        add(how=h,extent=e,window='b',win=(-0.05,0.025))
t0=time.time()
d=nif.run_tests('sing',R,cfgs,123,n=10000,workers=4)
print('time',time.time()-t0)
d['proj']=tab.loc[d.row,'PROJ'].values
d.to_pickle('am4/sing.pkl')
EOF
python dev2.py
```

```
time 461.4394519329071
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd,numpy as np
d=pd.read_pickle('am4/sing.pkl')
d['sig']=d.p<=0.05/89
w=d.win.map(lambda x:x)
def inwin(r): return (r.latency>=r.win[0]-1e-9)&(r.latency<=r.win[1]+1e-9)
d['inw']=d.apply(inwin,axis=1)
d['lock']=np.where(d.window=='b', d.sig&d.inw, d.sig)
for n,g in d.groupby('name',sort=False):
  P=g[g.proj]; N=g[~g.proj]
  lp=P[P.lock].latency*1000; ln=N[N.lock].latency*1000
  print(f'{n:22s} projL={P.lock.sum():2d} med={lp.median():6.1f} rng=[{lp.min():.0f},{lp.max():.0f}]  nonidL={N.lock.sum():2d} post0-25={((ln>=0)&(ln<=25)).sum()} pre={(ln<0).sum()} ; nonid sig@60={(N.p<=0.05/60).sum() if True else 0}')
"
```

```
code/500/a-50          projL=19 med= -15.0 rng=[-42,26]  nonidL=34 post0-25=17 pre=15 ; nonid sig@60=34
code/500/a-100         projL=21 med= -27.0 rng=[-65,26]  nonidL=35 post0-25=17 pre=15 ; nonid sig@60=36
box19/500/b            projL=21 med= -17.0 rng=[-42,22]  nonidL=34 post0-25=19 pre=15 ; nonid sig@60=44
box20/100/a-50         projL=25 med= -27.0 rng=[-65,26]  nonidL=40 post0-25=21 pre=16 ; nonid sig@60=41
box20/100/a-100        projL=25 med= -27.0 rng=[-65,26]  nonidL=38 post0-25=19 pre=16 ; nonid sig@60=40
box20/100/b            projL=20 med= -22.5 rng=[-42,21]  nonidL=34 post0-25=20 pre=14 ; nonid sig@60=43
gauss20/100/a-50       projL=25 med= -21.0 rng=[-67,26]  nonidL=40 post0-25=22 pre=16 ; nonid sig@60=40
gauss20/100/a-100      projL=25 med= -21.0 rng=[-67,26]  nonidL=39 post0-25=21 pre=17 ; nonid sig@60=40
gauss20/100/b          projL=22 med= -21.0 rng=[-42,19]  nonidL=35 post0-25=21 pre=14 ; nonid sig@60=42
box20/200/a-50         projL=25 med= -27.0 rng=[-65,26]  nonidL=41 post0-25=22 pre=16 ; nonid sig@60=41
box20/200/a-100        projL=24 med= -22.5 rng=[-65,26]  nonidL=39 post0-25=19 pre=17 ; nonid sig@60=42
box20/200/b            projL=21 med= -18.0 rng=[-42,21]  nonidL=33 post0-25=19 pre=14 ; nonid sig@60=44
gauss20/200/a-50       projL=25 med= -21.0 rng=[-67,26]  nonidL=40 post0-25=22 pre=16 ; nonid sig@60=40
gauss20/200/a-100      projL=24 med= -21.0 rng=[-67,26]  nonidL=40 post0-25=22 pre=17 ; nonid sig@60=40
gauss20/200/b          projL=22 med= -21.0 rng=[-42,19]  nonidL=36 post0-25=21 pre=15 ; nonid sig@60=42
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev3.py <<'EOF'
import pickle,time,nif,numpy as np,pandas as pd
tab,folders,units=pickle.load(open('am4/units.pkl','rb'))
S=tab.index[tab.SING]
R={}
for r in S:
    u=units[r]; R[r]=nif.raster(u,nif.syllables(u,tab.loc[r,'song_names']),0.5)
for grp,rows in [('proj',[r for r in S if tab.loc[r,'PROJ']]),('nonid',[r for r in S if not tab.loc[r,'PROJ']])]:
  for how,ext,z in [('box19',0.5,'code'),('box20',0.1,'h'),('gauss20',0.1,'h'),('box20',0.2,'h'),('gauss20',0.2,'h')]:
    M=[]
    for r in rows:
        t,i,n=R[r]; tt,ii=nif.cut(t,i,ext)
        M.append(nif.smooth(nif.psth(tt,n,ext),how))
    Z=nif.zscore(np.array(M),ext,z)
    t0=time.time()
    out=nif.population_test(Z,ext,np.random.default_rng(5),n=100000)
    print(grp,how,ext,round(out['latency']*1000),round(out['peak'],2),out['n_exceed'],round(out['ctrl_max'],2),np.round(out['band'],2),round(time.time()-t0,1))
EOF
python dev3.py
```

```
proj box19 0.5 -19 3.51 15 3.78 [-0.73  2.15] 0.3
proj box20 0.1 -24 0.92 26 1.11 [-0.44  0.52] 0.3
proj gauss20 0.1 -23 0.89 47 1.16 [-0.43  0.52] 0.3
proj box20 0.2 -24 1.24 13 1.39 [-0.46  0.69] 0.3
proj gauss20 0.2 -23 1.19 32 1.4 [-0.45  0.69] 0.3
nonid box19 0.5 15 4.35 0 3.3 [-0.17  1.83] 0.5
nonid box20 0.1 15 0.73 2 0.77 [-0.32  0.35] 0.6
nonid gauss20 0.1 9 0.81 0 0.78 [-0.32  0.35] 0.5
nonid box20 0.2 15 1.08 0 0.94 [-0.3   0.47] 0.5
nonid gauss20 0.2 9 1.19 0 0.96 [-0.31  0.47] 0.6
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -o "[^.]*shuffl[^.]*\.\|[^.]*control[^.]*10 6[^.]*\.\|[^.]*randomly shifted[^.]*\." paper/10.1038-s41467-020-18732-x.txt | sort -u | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -o -i "[^.]*\(control\|shift\)[^.]*\." paper/10.1038-s41467-020-18732-x.txt | sort -u | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev4.py <<'EOF'
import pickle,time,nif,numpy as np,pandas as pd
tab,folders,units=pickle.load(open('am4/units.pkl','rb'))
T=tab.index[tab.TUT]
R={}
for r in T:
    u=units[r]; R[r]=nif.raster(u,nif.syllables(u,tab.loc[r,'tutor_names']),0.5)
print(sum(v[2] for v in R.values()), sum(len(v[0]) for v in R.values()))
cfgs=[]
def add(**k):
    k['index']=len(cfgs); k['name']=f"{k['how']}/{int(k['extent']*1000)}/{k['stat']}"; k['win']=(0.0,0.025); cfgs.append(k)
add(how='code',extent=0.5,stat='count')
for e in (0.1,0.2):
    for h in ('box20','gauss20'):
        for s in ('mean','max'):
            add(how=h,extent=e,stat=s)
t0=time.time()
d=nif.run_tests('tut',R,cfgs,7,n=10000,workers=4)
print('time',time.time()-t0)
d['proj']=tab.loc[d.row,'PROJ'].values
d.to_pickle('am4/tut.pkl')
EOF
python dev4.py
```

```
46839 1002832
time 172.73211550712585
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd,numpy as np,pickle
tab,_,_=pickle.load(open('am4/units.pkl','rb'))
d=pd.read_pickle('am4/tut.pkl')
a=0.05/103
for n,g in d.groupby('name',sort=False):
  up=g.p_up<=a; dn=g.p_dn<=a
  print(f'{n:20s} up={up.sum()} proj={(up&g.proj).sum()} med={g[up].latency.median()*1000:.1f} dips={dn.sum()} dproj={(dn&g.proj).sum()} rateUp={(g[up].stat-g[up].ctrl_mean).mean():.1f} rateDn={(g[dn].stat-g[dn].ctrl_mean).mean():.1f}')
g=d[d.name=='code/500/count'].set_index('row')
print(pd.crosstab(g.p_up<=a, tab.loc[g.index,'TUTONSIG']), pd.crosstab(g.p_dn<=a, tab.loc[g.index,'TUTONDIPSIG']))
print((g.latency-tab.loc[g.index,'TUTONLAT']).abs().describe())
print((g.stat-tab.loc[g.index,'TUTONRATE']).abs().describe())
"
```

```
code/500/count       up=51 proj=8 med=13.0 dips=7 dproj=1 rateUp=33.4 rateDn=-5.8
box20/100/mean       up=49 proj=7 med=13.0 dips=8 dproj=2 rateUp=30.0 rateDn=-4.1
box20/100/max        up=50 proj=6 med=13.0 dips=1 dproj=0 rateUp=44.4 rateDn=-7.7
gauss20/100/mean     up=51 proj=8 med=12.0 dips=8 dproj=2 rateUp=31.0 rateDn=-5.0
gauss20/100/max      up=52 proj=7 med=12.0 dips=1 dproj=0 rateUp=55.9 rateDn=-8.2
box20/200/mean       up=51 proj=8 med=13.0 dips=9 dproj=2 rateUp=29.4 rateDn=-4.4
box20/200/max        up=53 proj=8 med=13.0 dips=3 dproj=0 rateUp=42.4 rateDn=-3.2
gauss20/200/mean     up=51 proj=8 med=12.0 dips=8 dproj=1 rateUp=31.3 rateDn=-4.8
gauss20/200/max      up=53 proj=8 med=12.0 dips=1 dproj=0 rateUp=55.1 rateDn=-8.3
TUTONSIG   0   1
p_up            
False     52   0
True       0  51 TUTONDIPSIG   0  1
p_dn              
False        96  0
True          1  6
count    1.030000e+02
mean     2.271845e-03
std      1.411451e-02
min      0.000000e+00
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd,numpy as np,pickle
tab,_,units=pickle.load(open('am4/units.pkl','rb'))
d=pd.read_pickle('am4/sing.pkl'); g=d[d.name=='code/500/a-50'].set_index('row')
S=tab[tab.SING].copy(); S['lock']=g.p<=0.05/89; S['lat']=g.latency
print('age<=50', (S.age<=50).sum(), (S[S.age<=50].PROJ).sum(), S[S.age<=50][['age','song stage','PROJ','lock','lat','bird']])
print(pd.crosstab(S['song stage'].fillna('na'), pd.cut(S.age,[0,50,59,200])))
print('iso',S.groupby('isolate').lock.agg(['sum','count']))
S['ntypes']=S.song_names.map(lambda l: len([x for x in l if x]))
print(S.groupby('bird').agg(nt=('ntypes','max'),n=('row','count'),proj=('PROJ','sum')))
print('multi&proj&lock', S[(S.ntypes>1)&S.PROJ&S.lock][['bird','ntypes','song stage']])
print('multi&proj', S[(S.ntypes>1)&S.PROJ][['bird','ntypes','song stage','lock']])
print('DIFF', S[(S['song stage']=='diff')&S.PROJ&S.lock][['bird','ntypes']])
import re
def pos(r):
  v=[float(x) for x in re.findall(r'[-\d.]+',str(r['[D_E1, D_E2, D_E3]']))]; h=[float(x) for x in re.findall(r'[-\d.]+',str(r['hist. confidence']))]
  e=int(r['electrode #'])
  return pd.Series({'pos':v[e-1] if len(v)>=e else np.nan,'hc':h[e-1] if len(h)>=e else np.nan, 'nv':len(v)})
P=S.apply(pos,axis=1); S=S.join(P)
sel=S[S.lock&(S.age<=70)&(S.hc==1)&(S.row<246)]
print(len(sel), sel.PROJ.sum(), sel.bird.nunique())
print(S[['electrode #','nv']].value_counts().head())
"
```

```
age<=50 17 6      age     song stage   PROJ   lock    lat  bird
row                                               
47    45        subsong   True  False  0.022  4202
103   47        subsong  False   True -0.034  5182
139   48  protosyllable   True  False -0.017  5530
140   50  protosyllable   True   True -0.031  5530
144   49        subsong   True   True -0.029  5530
168   50        subsong  False   True  0.015  5709
237   46  protosyllable   True   True -0.042  6006
238   46  protosyllable  False  False  0.014  6006
242   46  protosyllable  False   True -0.020  6293
243   49  protosyllable   True   True  0.026  6293
282   44            NaN  False   True -0.031  6540
283   44            NaN  False   True  0.018  6540
284   44            NaN  False  False  0.040  6540
287   44            NaN  False   True  0.007  6540
306   47            NaN  False  False -0.098  6540
310   50            NaN  False  False -0.069  6540
311   50            NaN  False  False -0.098  6540
age            (0, 50]  (50, 59]  (59, 200]
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd,pickle
tab,_,units=pickle.load(open('am4/units.pkl','rb'))
S=tab[tab.SING]
print(S[S['song stage']=='subsong'][['age','PROJ','bird']])
"; sed -n 1,60p ~/work/encore-registry/encore-registry/tools/entry.py | head -80; python3 ~/work/encore-registry/encore-registry/tools/entry.py --help 2>&1 | head
```

```
Mon Dec 14 14:24:47 UTC 2026
     age   PROJ  bird
row                  
47    45   True  4202
103   47  False  5182
144   49   True  5530
151   57   True  5564
152   57   True  5564
168   50  False  5709
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/README.md | head -40; ls questions | grep macke; head -30 questions/adams-2017.yaml; ls schemas
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q nbformat nbclient ipykernel statsmodels pyyaml jsonschema 2>&1|tail -1; python -c "
import pickle,collections,re
names,keep=pickle.load(open('am4/scan.pkl','rb'))
c=collections.Counter(); 
for n,s,i in names:
  p=n.split('/')
  if len(p)==3: c[(p[1],p[2].split('_')[0])]+=1
print(sorted(set(k[1] for k in c)))
" ; python -c "
import pickle; tab,_,_=pickle.load(open('$TMPDIR/am4/units.pkl','rb'))
print(tab.loc[246:252,['[D_E1, D_E2, D_E3]','hist. confidence','electrode #']])"
```

```
['Audio', 'Neural', 'analysis', 'analysis.mat']
    [D_E1, D_E2, D_E3] hist. confidence  electrode #
row                                                 
246            [0 0 0]          [0 0 0]            2
247            [0 0 0]          [0 0 0]            1
248            [0 0 0]          [0 0 0]            1
249            [0 0 0]          [0 0 0]            1
250            [0 0 0]          [0 0 0]            2
251            [0 0 0]          [0 0 0]            1
252            [0 0 0]          [0 0 0]            2
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/nbsrc.py",
 "content": "# %% [markdown]\n# # Mackevicius, Happ & Fee (2020) on CRCNS am-4\n#\n# Paper: Mackevicius EL, Happ MTL, Fee MS. \"An avian cortical circuit for chunking tutor song\n# syllables into simple vocal-motor units.\" Nature Communications 11, 5029 (2020),\n# doi:10.1038/s41467-020-18732-x. Claims: `claims/mackevicius-2020.yaml`, written from the version\n# of record (PMC7538968) with its Supplementary Information.\n#\n# Dataset: CRCNS am-4, \"Single unit electrophysiological recordings in Nucleus Interface in juvenile\n# birds singing and listening to a tutor, including HVC-projectors\", doi:10.6080/K0GQ6W0K, read from\n# the public bucket at `https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/`.\n#\n# Version. CRCNS data sets are not versioned (docs/archives/crcns.md), so the version is\n# `unversioned`: the only one published, which is what the paper names (its Data availability\n# points to CRCNS). Its data descriptor is version 0.6 (Aug 20, 2020), \"Initial version\", with no\n# later change listed. The files read and their MD5 sums from the data set's `checksums.md5`:\n#\n# | file | MD5 |\n# |---|---|\n# | data.tar.gz | c3b518f1afbf380800b607ca35ba0726 |\n# | code.zip (read for methods, not executed) | d54e945f85337f120b43a5316b4aa066 |\n#\n# The data are one 16.7 GB tar.gz. A tar.gz can only be read in order, so the loading cell streams\n# it once over HTTP (about 17 minutes) and keeps only the annotation file of each unit\n# (`analysis.mat`: syllable segments, labels and spike times) and the unit spreadsheet\n# `NIfUnits1.xlsx`. The raw audio and voltage traces are counted, not read: no claim needs them.\n#\n# The paper's analysis code is in the data set (`code.zip`). Methods the claims file leaves open\n# are taken from it where it settles them, cited by file in `nif.py` and below.\n#\n# | Claim | Tested here |\n# |---|---|\n# | fig2e-projector-population-peak | yes |\n# | fig2e-projectors-song-locked | yes |\n# | fig2e-projector-latencies | yes |\n# | figs2-nonidentified-population-peak | yes |\n# | figs2-nonidentified-song-locked | yes |\n# | fig3-subsong-onset-bursts | yes |\n# | fig3c-latencies-before-onset | yes |\n# | fig3cd-nif-earlier-tighter-than-hvc | blocked: the HVC recordings (CRCNS am-3, about 50 GB) were not processed |\n# | figs3-no-latency-position-correlation | yes |\n# | methods-isolate-vs-raised | yes |\n# | fig4-singing-syllable-selectivity | yes |\n# | fig4e-example-neuron-singing | yes |\n# | fig5g-tutoring-population-peak | yes |\n# | fig5-tutor-locked-neurons | yes |\n# | fig5-tutor-dips | yes |\n# | overlap-singing-and-tutoring | yes |\n# | figs4-no-offset-response | yes |\n# | fig6-tutoring-syllable-selectivity | yes |\n# | fig6d-example-neuron-tutoring | yes |\n# | model-ensemble-formation-success, fig8a-combined-model-chain-splitting, fig8bc-model-syllable-durations, fig9-model-failure-modes | blocked: MATLAB simulations (Supplementary Code 1), not run |\n\n# %%\nimport time, zlib, re, resource\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport statsmodels.formula.api as smf\nimport nif\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\nKEY = \"mackevicius-2020\"\ndef seed(claim):\n    return zlib.crc32(f\"{KEY}/{claim}\".encode())\nT0 = time.time()\n\n# %% [markdown]\n# ## Loading\n#\n# One pass over `am-4/live/data.tar.gz`, streamed with fsspec; nothing is written to disk.\n\n# %%\nt0 = time.time()\nmembers, keep = nif.stream_dataset(progress=lambda n, name: print(n, round(time.time() - t0), name[:60]) if n % 6000 == 0 else None)\nprint(f\"{len(members)} members read in {time.time() - t0:.0f} s; kept {len(keep)} small files\")\ntab, folders, units = nif.build(members, keep)\nprint(len(tab), \"spreadsheet rows,\", len(folders), \"unit folders,\", len(units), \"units parsed\")\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=[\"sanity\"]\n# files per unit folder\nfold = {}\nfor name, size, isfile in members:\n    p = name.split(\"/\")\n    if len(p) == 3 and isfile:\n        kind = p[2].split(\"_\")[0].replace(\".mat\", \"\")\n        fold.setdefault(p[1], {}).setdefault(kind, [0, 0])\n        fold[p[1]][kind][0] += 1\n        fold[p[1]][kind][1] += size\nff = pd.DataFrame({f: {k: v[0] for k, v in d.items()} for f, d in fold.items()}).T.fillna(0).astype(int)\nff[\"row\"] = [int(re.match(r\"row(\\d+)_\", f).group(1)) for f in ff.index]\nff[\"dbase_files\"] = [units[r][\"nfiles\"] for r in ff.row]\nprint(\"top-level members:\", sorted({m[0] for m in members if m[0].count(\"/\") == 1}))\nprint(\"file kinds per folder (totals):\", ff.drop(columns=[\"row\", \"dbase_files\"]).sum().to_dict())\nprint(\"folders where Audio, Neural and dbase file counts differ:\",\n      int(((ff.Audio != ff.Neural) | (ff.Audio != ff.dbase_files)).sum()))\nprint(\"total size of raw traces (GB):\", round(sum(s for n, s, i in members if \"/Audio_\" in n or \"/Neural_\" in n) / 1e9, 2))\nv73 = [r for r in units if b\"MATLAB 7.3\" in keep[f\"data/{folders[r]}/analysis.mat\"][:128]]\nprint(\"analysis.mat files in MATLAB 7.3 (HDF5) format, rows:\", v73,\n      \"; folders with an extra analysis_old.mat:\", sorted(int(re.match(r\"data/row(\\d+)_\", k).group(1)) for k in keep if k.endswith(\"analysis_old.mat\")))\n\n# folder names against the spreadsheet (the posting script names them from it)\nmism = []\nfor r, f in folders.items():\n    x = tab.loc[r]\n    parts = f.split(\"_\")\n    if parts[1] != str(x.bird) or not f\"_{x.age}dph\" in f or ((\"_s_\" in f + \"_\") != bool(x[\"singing?\"] == 1)):\n        mism.append((r, f, x.bird, x.age))\nprint(\"folders whose bird, age or singing flag disagrees with the spreadsheet:\", mism)\n\nfs = pd.Series({r: u[\"fs\"] for r, u in units.items()})\nprint(\"sampling rate (Hz): min\", fs.min(), \"max\", fs.max())\n\nS = tab[tab.SING].copy(); T = tab[tab.TUT].copy()\nprint(f\"singing units {len(S)} ({S.PROJ.sum()} projectors) from {S.bird.nunique()} birds, age {S.age.min()} to {S.age.max()} dph\")\nprint(f\"tutoring units {len(T)} ({T.PROJ.sum()} projectors) from {T.bird.nunique()} birds, age {T.age.min()} to {T.age.max()} dph\")\nprint(f\"both: {(tab.SING & tab.TUT).sum()} units ({(tab.SING & tab.TUT & tab.PROJ).sum()} projectors); all: {(tab.SING | tab.TUT).sum()} units from {tab[tab.SING | tab.TUT].bird.nunique()} birds\")\nprint(\"units per bird (singing, tutoring):\")\nprint(pd.DataFrame({\"sing\": S.groupby(\"bird\").size(), \"tut\": T.groupby(\"bird\").size(),\n                    \"isolate\": tab.groupby(\"bird\").isolate.first()}).fillna(0).astype(int).T)\nprint(\"song stage labels of singing units:\", S[\"song stage\"].fillna(\"none\").value_counts().to_dict())\nprint(\"rows excluded by quality < 3 or no antidromic test:\", int(((tab[\"singing?\"] == 1) | (tab[\"tutoring?\"] == 1)).sum() - (tab.SING | tab.TUT).sum()))\n\n# spikes, segments and files on one clock\nbad_spk = bad_seg = 0; nspk = nseg = 0\nfor r in (S.index.union(T.index)):\n    for f in units[r][\"files\"]:\n        sp = f[\"spikes\"]; nspk += len(sp); nseg += len(f[\"on\"])\n        bad_spk += int(np.sum((sp < 0) | (sp > f[\"length\"])))\n        bad_seg += int(np.sum((f[\"on\"] >= f[\"off\"]) | (f[\"off\"] > f[\"length\"] + 1e-6) | (f[\"on\"] < 0)))\nprint(f\"spikes outside their file: {bad_spk} of {nspk}; segments with onset >= offset or outside the file: {bad_seg} of {nseg}\")\nprint(\"spreadsheet columns:\", list(tab.columns[:47]))\nprint(\"columns the figure code reads that are not in the spreadsheet:\",\n      [c for c in [\"SONG_INCLUDE_KS\", \"TUTOR_INCLUDE_KS\", \"maybe Syl selective?\"] if c not in tab.columns])\n\n# %% [markdown]\n# Duplicates. Rows that share bird, day, recording site and electrode could be the same unit\n# deposited twice. Each unit's selected spike train is hashed and compared.\n\n# %%\nimport hashlib\nh = {}\nfor r in S.index.union(T.index):\n    sp = np.concatenate([np.round(f[\"spikes\"] * 40000).astype(np.int64) + 10**10 * i for i, f in enumerate(units[r][\"files\"])])\n    h[r] = hashlib.md5(sp.tobytes()).hexdigest()\nhs = pd.Series(h)\ndup = hs[hs.duplicated(keep=False)]\nprint(\"units analysed:\", len(hs), \"; identical spike trains:\", dup.groupby(dup).apply(lambda s: list(s.index)).tolist())\nkey = tab.loc[hs.index, [\"bird\", \"day\", \"folder\", \"electrode #\"]].astype(str).agg(\"|\".join, axis=1)\nsame_site = key[key.duplicated(keep=False)]\nprint(\"analysed rows sharing bird, day, folder and electrode:\", same_site.groupby(same_site).apply(lambda s: list(s.index)).tolist())\n\n# %% [markdown]\n# ## Single-unit tests and latencies\n#\n# Every singing unit (89) and tutoring unit (103) is tested under each reading of the method. The\n# reading of the paper's code (`CalculatingSignificanceNeuronByNeuron.m`) is listed first: syllables\n# as the code selects them, +-500 ms rasters, the unsmoothed PSTH maximum over -50 to +25 ms\n# (singing) or the spike rate in 0 to 25 ms (tutoring) against shifted controls, and latencies from\n# a 19-bin boxcar. The others are the claims file's readings: 20-bin boxcar or Gaussian smoothing,\n# +-100 or +-200 ms rasters, and how the window enters the test. All singing units share one\n# generator family (seed of fig2e-projectors-song-locked) and all tutoring units another (seed of\n# fig5-tutor-locked-neurons); each unit and reading draws from its own child generator.\n\n# %%\ndef rasters(rows, kind, mode=\"code\", align=\"onset\"):\n    out = {}\n    for r in rows:\n        names = tab.loc[r, \"song_names\"] if kind == \"sing\" else tab.loc[r, \"tutor_names\"]\n        out[r] = nif.raster(units[r], nif.syllables(units[r], names, mode, align), 0.5)\n    return out\n\nRS = rasters(S.index, \"sing\")\nRT = rasters(T.index, \"tut\")\nprint(\"singing: syllables per unit\", pd.Series({r: v[2] for r, v in RS.items()}).describe().round(0).to_dict())\nprint(\"tutoring: syllables per unit\", pd.Series({r: v[2] for r, v in RT.items()}).describe().round(0).to_dict())\nprint(\"units with no syllable:\", [r for r, v in {**RS, **RT}.items() if v[2] == 0])\n\nsing_cfgs = []\ndef add_s(**k):\n    k[\"index\"] = len(sing_cfgs)\n    k[\"name\"] = f\"{k['how']}/{int(k['extent']*1000)}/\" + (k[\"window\"] if k[\"window\"] == \"b\" else f\"a{int(k['win'][0]*1000)}\")\n    sing_cfgs.append(k)\nadd_s(how=\"code\", extent=0.5, window=\"a\", win=(-0.05, 0.025))\nadd_s(how=\"code\", extent=0.5, window=\"a\", win=(-0.1, 0.025))\nadd_s(how=\"box19\", extent=0.5, window=\"b\", win=(-0.05, 0.025))\nfor e in (0.1, 0.2):\n    for hw in (\"box20\", \"gauss20\"):\n        add_s(how=hw, extent=e, window=\"a\", win=(-0.05, 0.025))\n        add_s(how=hw, extent=e, window=\"a\", win=(-0.1, 0.025))\n        add_s(how=hw, extent=e, window=\"b\", win=(-0.05, 0.025))\nt0 = time.time()\nSING = nif.run_tests(\"sing\", RS, sing_cfgs, seed(\"fig2e-projectors-song-locked\"), n=10000, workers=4)\nprint(f\"singing tests: {len(sing_cfgs)} readings x {len(RS)} units in {time.time()-t0:.0f} s\")\n\ntut_cfgs = []\ndef add_t(**k):\n    k[\"index\"] = len(tut_cfgs); k[\"win\"] = (0.0, 0.025)\n    k[\"name\"] = f\"{k['how']}/{int(k['extent']*1000)}/{k['stat']}\"\n    tut_cfgs.append(k)\nadd_t(how=\"code\", extent=0.5, stat=\"count\")\nfor e in (0.1, 0.2):\n    for hw in (\"box20\", \"gauss20\"):\n        for st in (\"mean\", \"max\"):\n            add_t(how=hw, extent=e, stat=st)\nt0 = time.time()\nTUT = nif.run_tests(\"tut\", RT, tut_cfgs, seed(\"fig5-tutor-locked-neurons\"), n=10000, workers=4)\nprint(f\"tutoring tests: {len(tut_cfgs)} readings x {len(RT)} units in {time.time()-t0:.0f} s\")\nfor D, tb in ((SING, S), (TUT, T)):\n    D[\"proj\"] = tb.loc[D.row, \"PROJ\"].values\n    D[\"bird\"] = tb.loc[D.row, \"bird\"].values\n    D[\"age\"] = tb.loc[D.row, \"age\"].values\nSING[\"sig89\"] = SING.p <= 0.05 / 89\nSING[\"sig60\"] = SING.p <= 0.05 / 60\nSING[\"sig29\"] = SING.p <= 0.05 / 29\nSING[\"inwin\"] = (SING.latency >= SING.win.map(lambda w: w[0]) - 1e-9) & (SING.latency <= SING.win.map(lambda w: w[1]) + 1e-9)\nTUT[\"up\"] = TUT.p_up <= 0.05 / 103\nTUT[\"dip\"] = TUT.p_dn <= 0.05 / 103\nprint(\"peak memory (GB):\", round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2))\n\n# %% [markdown]\n# The same tests on the other syllable readings of the claims header (every selected segment;\n# every segment), under the code's reading only, and the code's reading under four more seeds.\n\n# %%\nRS_sel = rasters(S.index, \"sing\", \"selected\"); RS_all = rasters(S.index, \"sing\", \"all\")\nRT_sel = rasters(T.index, \"tut\", \"selected\"); RT_all = rasters(T.index, \"tut\", \"all\")\nalt = {}\nfor lab, R, kind, cfg in ((\"sing/selected\", RS_sel, \"sing\", sing_cfgs[:2]), (\"sing/all\", RS_all, \"sing\", sing_cfgs[:2]),\n                          (\"tut/selected\", RT_sel, \"tut\", tut_cfgs[:1]), (\"tut/all\", RT_all, \"tut\", tut_cfgs[:1])):\n    alt[lab] = nif.run_tests(kind, R, cfg, seed(\"fig2e-projectors-song-locked\" if kind == \"sing\" else \"fig5-tutor-locked-neurons\"), n=10000, workers=4)\n    print(lab, \"syllables:\", sum(v[2] for v in R.values()), \"against\", sum(v[2] for v in (RS if kind == \"sing\" else RT).values()), \"in the code's selection\")\nseeds_s, seeds_t = {}, {}\nfor k in (1000, 2000, 3000, 4000):\n    seeds_s[k] = nif.run_tests(\"sing\", RS, sing_cfgs[:2], seed(\"fig2e-projectors-song-locked\") + k, n=10000, workers=4)\n    seeds_t[k] = nif.run_tests(\"tut\", RT, tut_cfgs[:1], seed(\"fig5-tutor-locked-neurons\") + k, n=10000, workers=4)\nprint(\"done\", round(time.time() - T0), \"s since start\")\n\n# %% [markdown]\n# Clock check. Spikes and syllable segments are both stored in samples of the same file, so they\n# share a clock by construction. As a contrast, the code's singing test is run with every\n# syllable onset displaced by +300 ms: an onset-locked response should vanish.\n\n# %%\nRS_shift = {r: (t, i, n) for r, (t, i, n) in RS.items()}\nRS_shift = {}\nfor r in S.index:\n    syl = nif.syllables(units[r], tab.loc[r, \"song_names\"])\n    syl = [(fi, t + 0.3, lab, g) for fi, t, lab, g in syl]\n    RS_shift[r] = nif.raster(units[r], syl, 0.5)\nsh = nif.run_tests(\"sing\", RS_shift, sing_cfgs[:1], seed(\"fig2e-projectors-song-locked\") + 7, n=2000, workers=4)\nprint(\"song-locked units with true onsets:\", int(SING[SING.name == sing_cfgs[0][\"name\"]].sig89.sum()),\n      \"; with onsets displaced by +300 ms:\", int((sh.p <= 0.05 / 89).sum()), \"of\", len(sh))\n\n# %% [markdown]\n# The spreadsheet holds the authors' own per-unit results (`SONGSIG`, `SONGLAT`, `TUTONSIG`,\n# `TUTONLAT`, `TUTONDIPSIG`, `TUTLOFFSIG`). They are compared here with the code's reading, as a\n# check of this implementation; no outcome uses them.\n\n# %%\ncode_s = SING[SING.name == sing_cfgs[0][\"name\"]].set_index(\"row\")\ncode_t = TUT[TUT.name == tut_cfgs[0][\"name\"]].set_index(\"row\")\nprint(\"singing, mine x SONGSIG:\"); print(pd.crosstab(code_s.sig89, tab.loc[code_s.index, \"SONGSIG\"]))\ndl = (code_s.latency - tab.loc[code_s.index, \"SONGLAT\"]).abs() * 1000\nprint(\"singing latency |mine - SONGLAT| (ms): median\", dl.median(), \"max\", dl.max(), \"; units differing by > 1 ms:\", int((dl > 1).sum()))\nprint(\"tutoring, mine x TUTONSIG:\"); print(pd.crosstab(code_t.up, tab.loc[code_t.index, \"TUTONSIG\"]))\nprint(\"tutoring dips, mine x TUTONDIPSIG:\"); print(pd.crosstab(code_t.dip, tab.loc[code_t.index, \"TUTONDIPSIG\"]))\ndl = (code_t.latency - tab.loc[code_t.index, \"TUTONLAT\"]).abs() * 1000\nprint(\"tutoring latency |mine - TUTONLAT| (ms): median\", dl.median(), \"max\", dl.max(), \"; units differing by > 1 ms:\", int((dl > 1).sum()))\nprint(\"rows where the significance differs:\",\n      sorted(set(code_s.index[code_s.sig89 != (tab.loc[code_s.index, \"SONGSIG\"] == 1)]) | set(code_t.index[code_t.up != (tab.loc[code_t.index, \"TUTONSIG\"] == 1)]) | set(code_t.index[code_t.dip != (tab.loc[code_t.index, \"TUTONDIPSIG\"] == 1)])))\nprint(code_s.loc[code_s.sig89 != (tab.loc[code_s.index, \"SONGSIG\"] == 1), [\"p\", \"latency\"]], \"threshold\", 0.05 / 89)\nprint(code_t.loc[code_t.dip != (tab.loc[code_t.index, \"TUTONDIPSIG\"] == 1), [\"p_dn\", \"latency\"]], \"threshold\", 0.05 / 103)\n\n# %% [markdown]\n# ## Population tests\n#\n# Smoothed PSTHs are z-scored and averaged over units. Readings: the code's (19-bin boxcar,\n# +-500 ms PSTH, z-scored on bins outside +-100 ms, `Figure2_revised.m`) and the claims header's\n# four (20-bin boxcar or Gaussian, +-100 or +-200 ms, z-scored over the whole extent). Controls\n# shift each unit's z-scored PSTH circularly by its own uniform integer shift in -100 to +100 ms\n# (Fig. 2e legend; Methods). 5 x 10^6 controls under the code's reading and 10^6 under the others;\n# the peak is compared with each control's peak in -100 to +100 ms, as the claims file says. The\n# code's own comparison (each unit shifted by any amount within the plotted -200 to +300 ms, 1000\n# shuffles, the peak against every bin of every shuffle, `Figure5_revised.m`) is shown as a variant.\n\n# %%\nPOP_READ = [(\"code\", \"box19\", 0.5, \"code\"), (\"box20/100\", \"box20\", 0.1, \"h\"), (\"gauss20/100\", \"gauss20\", 0.1, \"h\"),\n            (\"box20/200\", \"box20\", 0.2, \"h\"), (\"gauss20/200\", \"gauss20\", 0.2, \"h\")]\n\ndef zmat(R, rows, how, ext, z):\n    M = []\n    for r in rows:\n        t, i, n = R[r]; tt, ii = nif.cut(t, i, ext)\n        M.append(nif.smooth(nif.psth(tt, n, ext), how))\n    return nif.zscore(np.array(M), ext, z)\n\ndef code_pop_test(Z, rng, nshuff=1000):\n    c = nif.centres(0.5); keep = (c > -0.2) & (c < 0.3)\n    Zp = Z[:, keep]; pop = Zp.mean(0); peak = pop.max()\n    acc = np.empty((nshuff, Zp.shape[1]))\n    for s in range(nshuff):\n        k = rng.integers(1, Zp.shape[1] + 1, size=len(Zp))\n        acc[s] = np.mean([np.roll(Zp[u], k[u]) for u in range(len(Zp))], axis=0)\n    cnt = int(np.sum(np.abs(acc) >= peak))\n    return max(cnt, 1) / acc.size, cnt, acc.size, c[keep][np.argmax(pop)]\n\ndef pop_all(R, rows, claim, label):\n    out = []\n    for j, (name, how, ext, z) in enumerate(POP_READ):\n        Z = zmat(R, rows, how, ext, z)\n        rng = np.random.default_rng(seed(claim) + j)\n        res = nif.population_test(Z, ext, rng, n=5_000_000 if name == \"code\" else 1_000_000)\n        out.append(dict(group=label, reading=name, n_units=len(rows), latency_ms=round(res[\"latency\"] * 1000),\n                        peak=round(res[\"peak\"], 3), controls=res[\"n\"], exceeding=res[\"n_exceed\"],\n                        max_control=round(res[\"ctrl_max\"], 3)))\n    Z = zmat(R, rows, \"box19\", 0.5, \"code\")\n    p, cnt, tot, lat = code_pop_test(Z, np.random.default_rng(seed(claim) + len(POP_READ)))\n    out.append(dict(group=label, reading=\"code's pooled test\", n_units=len(rows), latency_ms=round(lat * 1000),\n                    peak=round(Z[:, (nif.centres(0.5) > -0.2) & (nif.centres(0.5) < 0.3)].mean(0).max(), 3),\n                    controls=tot, exceeding=cnt, max_control=np.nan))\n    # five seeds, code's reading, 10^6 controls\n    sd = []\n    for k in (0, 1000, 2000, 3000, 4000):\n        res = nif.population_test(Z, 0.5, np.random.default_rng(seed(claim) + k), n=1_000_000)\n        sd.append(res[\"n_exceed\"])\n    return pd.DataFrame(out), sd\n\n# %% [markdown]\n# ## fig2e-projector-population-peak\n#\n# > During singing, the population average of the z-scored onset-aligned PSTHs of the 29\n# > identified NIfHVC neurons peaks 19 ms before syllable onset, above all circularly shifted\n# > controls.\n\n# %% tags=[\"claim:fig2e-projector-population-peak\"]\nrows_p = list(S.index[S.PROJ]); rows_n = list(S.index[~S.PROJ])\nt0 = time.time()\npop_p, sd_p = pop_all(RS, rows_p, \"fig2e-projector-population-peak\", \"29 projectors, singing\")\nprint(pop_p.to_string(index=False))\nprint(\"controls exceeding the peak, code's reading, 10^6 controls, five seeds:\", sd_p)\nprint(f\"({time.time()-t0:.0f} s)\")\nprint(\"latency within -19 +- 1.9 ms and no control above the peak:\",\n      [(r.reading, abs(r.latency_ms + 19) <= 1.9 and r.exceeding == 0) for r in pop_p.itertuples()])\nfor b, g in S[S.PROJ].groupby(\"bird\"):\n    Z = zmat(RS, list(g.index), \"box19\", 0.5, \"code\"); c = nif.centres(0.5); w = (c > -0.1) & (c < 0.1)\n    print(f\"bird {b}: {len(g)} projectors, population peak at {c[w][np.argmax(Z.mean(0)[w])]*1000:.0f} ms, z {Z.mean(0)[w].max():.2f}\")\n\n# %% [markdown]\n# ## fig2e-projectors-song-locked\n#\n# > Of the 29 identified NIfHVC neurons, 19 (66%) have a significant firing-rate peak in a window\n# > from 50 ms before to 25 ms after syllable onset during singing.\n#\n# Reading (a): the peak inside -50 to +25 ms against controls in that window. Reading (b): the\n# latency inside the window and the peak over -100 to +100 ms against controls there. Bonferroni\n# for 29 (the claim) and, as a variant, for 89 (the code's `sum(TestMe)`).\n\n# %% tags=[\"claim:fig2e-projectors-song-locked\"]\ndef lock(D, alpha_col, window_win=None):\n    return np.where(D.window == \"b\", D[alpha_col] & D.inwin, D[alpha_col])\nSING[\"lock29\"] = lock(SING, \"sig29\"); SING[\"lock89\"] = lock(SING, \"sig89\"); SING[\"lock60\"] = lock(SING, \"sig60\")\nP = SING[SING.proj & SING.name.str.match(r\".*(a-50|/b)$\")]\ntabp = P.groupby(\"name\", sort=False).agg(locked_bonf29=(\"lock29\", \"sum\"), locked_bonf89=(\"lock89\", \"sum\"), units=(\"row\", \"count\"))\nprint(tabp)\nprint(\"readings within 17 to 21:\", list(tabp.index[(tabp.locked_bonf29 >= 17) & (tabp.locked_bonf29 <= 21)]))\nfor k, d in seeds_s.items():\n    d = d[d.name == sing_cfgs[0][\"name\"]].set_index(\"row\")\n    print(f\"seed +{k}: code reading, projectors locked (Bonferroni 29) {int((d.loc[rows_p].p <= 0.05/29).sum())}, (89) {int((d.loc[rows_p].p <= 0.05/89).sum())}\")\nfor lab in (\"sing/selected\", \"sing/all\"):\n    d = alt[lab]; d = d[d.name == sing_cfgs[0][\"name\"]].set_index(\"row\")\n    print(f\"syllables {lab.split('/')[1]}: projectors locked (29) {int((d.loc[rows_p].p <= 0.05/29).sum())}, (89) {int((d.loc[rows_p].p <= 0.05/89).sum())}\")\ncs = SING[(SING.name == sing_cfgs[0][\"name\"]) & SING.proj]\nprint(\"by bird, code reading (locked/recorded):\", cs.groupby(\"bird\").lock29.agg(lambda s: f\"{int(s.sum())}/{len(s)}\").to_dict())\n\n# %% [markdown]\n# ## fig2e-projector-latencies\n#\n# > Peak latencies of the song-locked NIfHVC neurons range from 41 ms before to 25 ms after\n# > syllable onset, with a median 16 ms before onset.\n\n# %% tags=[\"claim:fig2e-projector-latencies\"]\nrowsL = []\nfor name, g in P.groupby(\"name\", sort=False):\n    for bon in (\"lock29\", \"lock89\"):\n        L = g[g[bon]].latency * 1000\n        rowsL.append(dict(reading=name, bonferroni=bon[4:], n=len(L), median=L.median(), min=L.min(), max=L.max(),\n                          holds=bool(abs(L.median() + 16) <= 1.6 and L.min() >= -45.1 and L.max() <= 27.5)))\nprint(pd.DataFrame(rowsL).to_string(index=False))\nL = cs[cs.lock29].sort_values(\"latency\")\nprint(\"code reading, latencies (ms) of the locked projectors:\", (L.latency * 1000).round().astype(int).tolist())\n\n# %% [markdown]\n# ## figs2-nonidentified-population-peak\n#\n# > During singing, the population average PSTH of the 60 neurons not identified as HVC\n# > projectors peaks 15 ms after syllable onset, above all shifted controls.\n\n# %% tags=[\"claim:figs2-nonidentified-population-peak\"]\npop_n, sd_n = pop_all(RS, rows_n, \"figs2-nonidentified-population-peak\", \"60 non-identified, singing\")\nprint(pop_n.to_string(index=False))\nprint(\"controls exceeding the peak, code's reading, 10^6 controls, five seeds:\", sd_n)\nprint(\"latency within 15 +- 1.5 ms and no control above the peak:\",\n      [(r.reading, abs(r.latency_ms - 15) <= 1.5 and r.exceeding == 0) for r in pop_n.itertuples()])\n\n# %% [markdown]\n# ## figs2-nonidentified-song-locked\n#\n# > Of the 60 non-identified neurons, 35 have a significant firing-rate peak between 100 ms before\n# > and 25 ms after syllable onset; 19 of them peak 0 to 25 ms after onset and 16 before onset.\n#\n# Window -100 to +25 ms entering as (a) or (b); Bonferroni for (i) 60 or (ii) 89. The code's test\n# (window -50 to +25 ms for every unit, Bonferroni 89) is shown too.\n\n# %% tags=[\"claim:figs2-nonidentified-song-locked\"]\nN = SING[~SING.proj].copy()\nN[\"inwin100\"] = (N.latency >= -0.1) & (N.latency <= 0.025)\nrowsN = []\nfor name, g in N.groupby(\"name\", sort=False):\n    for bon in (\"sig60\", \"sig89\"):\n        sel = g[bon] & (g.inwin100 if g.window.iloc[0] == \"b\" else True)\n        lat = g[sel].latency * 1000\n        a, b_, c_ = int(sel.sum()), int(((lat >= 0) & (lat <= 25)).sum()), int((lat < 0).sum())\n        rowsN.append(dict(reading=name, bonferroni=bon[3:], significant=a, peak_0_25=b_, peak_before=c_,\n                          holds=bool(abs(a - 35) <= 3.5 and abs(b_ - 19) <= 1.9 and abs(c_ - 16) <= 1.6)))\ndN = pd.DataFrame(rowsN)\nprint(dN.to_string(index=False))\nprint(\"readings where all three counts hold:\", dN[dN.holds][[\"reading\", \"bonferroni\"]].values.tolist())\nfor k, d in seeds_s.items():\n    d = d[d.name == sing_cfgs[1][\"name\"]].set_index(\"row\").loc[rows_n]\n    sel = d.p <= 0.05 / 89; lat = d[sel].latency * 1000\n    print(f\"seed +{k}, code/500/a-100, Bonferroni 89: {int(sel.sum())}, 0-25: {int(((lat>=0)&(lat<=25)).sum())}, before: {int((lat<0).sum())}\")\n\n# %% [markdown]\n# ## fig3-subsong-onset-bursts\n#\n# > NIf neurons already burst at syllable onset during subsong, the earliest stage of vocal\n# > development; six neurons, four of them NIfHVC, were recorded at that stage.\n#\n# Subsong as the criterion defines it (50 dph or younger), and, as a variant, the spreadsheet's\n# `song stage` label \"subsong\". Locking under the code's reading (Bonferroni 89), and under the\n# window readings of the two claims it names (projectors -50 to +25 ms, Bonferroni 29; others\n# -100 to +25 ms, Bonferroni 60).\n\n# %% tags=[\"claim:fig3-subsong-onset-bursts\"]\ncs_all = SING[SING.name == sing_cfgs[0][\"name\"]].set_index(\"row\")\ncs_100 = SING[SING.name == sing_cfgs[1][\"name\"]].set_index(\"row\")\ndef claim_lock(r):\n    return bool(cs_all.loc[r, \"p\"] <= 0.05 / 29) if tab.loc[r, \"PROJ\"] else bool(cs_100.loc[r, \"p\"] <= 0.05 / 60)\nfor lab, rows in ((\"50 dph or younger\", S.index[S.age <= 50]), (\"song stage 'subsong'\", S.index[S[\"song stage\"] == \"subsong\"])):\n    sub = pd.DataFrame({\"bird\": S.loc[rows, \"bird\"], \"age\": S.loc[rows, \"age\"], \"stage\": S.loc[rows, \"song stage\"],\n                        \"proj\": S.loc[rows, \"PROJ\"], \"latency_ms\": (cs_all.loc[rows, \"latency\"] * 1000).round(),\n                        \"locked_code\": cs_all.loc[rows, \"sig89\"], \"locked_claims\": [claim_lock(r) for r in rows]})\n    print(f\"{lab}: {len(sub)} units, {int(sub.proj.sum())} projectors; locked (code) {int(sub.locked_code.sum())}, locked (claims' readings) {int(sub.locked_claims.sum())}\")\n    print(sub.to_string())\nbest = []\nfor name, g in SING[SING.name.str.match(r\".*(a-50|/b)$\")].groupby(\"name\", sort=False):\n    g = g.set_index(\"row\"); r50 = S.index[S.age <= 50]\n    best.append((name, int(g.loc[r50, \"lock89\"].sum())))\nprint(\"locked units of the 17 (50 dph or younger), Bonferroni 89, by reading:\", best)\n\n# %% [markdown]\n# ## fig3c-latencies-before-onset\n#\n# > The latencies of song-locked NIf neurons are clustered before syllable onset at all stages of\n# > song learning; 80%, 79% and 83% of them peak before onset in the subsong, protosyllable and\n# > multi-syllable stages.\n#\n# Stages by age on the recording day (50 or younger, 51 to 59, 60 or older). Sets: (a) the locked\n# projectors; (b) those plus the locked non-identified units that peak before onset; (c) all locked\n# units. Locking from each singing reading (Bonferroni 89 as in the code, and 29/60 as the claims).\n\n# %% tags=[\"claim:fig3c-latencies-before-onset\"]\nstage = pd.cut(S.age, [0, 50, 59, 1000], labels=[\"subsong\", \"protosyllable\", \"multi-syllable\"])\nrowsC = []\nfor name, g in SING.groupby(\"name\", sort=False):\n    g = g.set_index(\"row\")\n    for bon in (\"89\", \"claims\"):\n        if bon == \"89\":\n            lk = g[\"lock89\"]\n        else:\n            lk = pd.Series(np.where(g.proj, g.sig29, g.sig60), index=g.index)\n            if g.window.iloc[0] == \"b\":\n                lk = lk & g.inwin\n        for setname in (\"a\", \"b\", \"c\"):\n            if setname == \"a\":\n                m = lk & g.proj\n            elif setname == \"b\":\n                m = lk & (g.proj | (g.latency < 0))\n            else:\n                m = lk\n            row = dict(reading=name, bonferroni=bon, set=setname)\n            ok = True\n            for st, exp in ((\"subsong\", 80), (\"protosyllable\", 79), (\"multi-syllable\", 83)):\n                idx = m.index[m & (stage.loc[m.index] == st)]\n                pct = 100 * np.mean(g.loc[idx, \"latency\"] < 0) if len(idx) else np.nan\n                row[st] = f\"{pct:.0f}% of {len(idx)}\"\n                ok = ok and len(idx) > 0 and abs(pct - exp) <= exp * 0.1\n            row[\"all_within\"] = ok\n            rowsC.append(row)\ndC = pd.DataFrame(rowsC)\nprint(dC.to_string(index=False))\nprint(\"readings with all three within tolerance:\", len(dC[dC.all_within]), \"of\", len(dC))\nprint(dC[dC.all_within].to_string(index=False))\n\n# %% [markdown]\n# ## figs3-no-latency-position-correlation\n#\n# > Recordings sampled the whole extent of NIf, and response latency is not significantly\n# > correlated with the recording site's position along NIf's long axis (R2 = 0.15, 33 neurons\n# > including 11 projectors from 6 birds).\n#\n# Selection from `NIfFig3_supp_position_revised.m`: song-locked units, 70 dph or younger, whose\n# electrode's histology confidence is 1 (rows of the second rig, 246 on, have no histology and are\n# left out there). Position: the electrode's entry of `[D_E1, D_E2, D_E3]`.\n\n# %% tags=[\"claim:figs3-no-latency-position-correlation\"]\ndef parse_vec(s):\n    return [float(v) for v in re.findall(r\"-?\\d+\\.?\\d*\", str(s))]\nS[\"pos\"] = [parse_vec(tab.loc[r, \"[D_E1, D_E2, D_E3]\"])[int(tab.loc[r, \"electrode #\"]) - 1] if r < 246 else np.nan for r in S.index]\nS[\"hist\"] = [parse_vec(tab.loc[r, \"hist. confidence\"])[int(tab.loc[r, \"electrode #\"]) - 1] if r < 246 else 0 for r in S.index]\nprint(\"positions (um), units with histology confidence 1:\", S[S.hist == 1].pos.describe().round(0).to_dict())\nfor name in (sing_cfgs[0][\"name\"], sing_cfgs[2][\"name\"], \"box20/100/a-50\", \"gauss20/200/a-50\"):\n    g = SING[SING.name == name].set_index(\"row\")\n    sel = S.index[(g.loc[S.index, \"lock89\"]) & (S.age <= 70) & (S.hist == 1)]\n    d = pd.DataFrame({\"lat\": g.loc[sel, \"latency\"] * 1000, \"pos\": S.loc[sel, \"pos\"], \"bird\": S.loc[sel, \"bird\"].astype(str)})\n    r_, p_ = stats.pearsonr(d.lat, d.pos)\n    fit = smf.ols(\"pos ~ lat + C(bird)\", d).fit()\n    print(f\"{name}: n = {len(d)} ({int(S.loc[sel,'PROJ'].sum())} projectors, {d.bird.nunique()} birds); R2 = {r_**2:.3f}, \"\n          f\"Pearson r = {r_:.2f}, p = {p_:.3f}; with bird as a factor, latency coefficient {fit.params['lat']:.2f} um/ms, p = {fit.pvalues['lat']:.3f}\")\nprint(\"position range of all analysed units with histology (um):\", S[S.hist == 1].pos.min(), \"to\", S[S.hist == 1].pos.max())\n\n# %% [markdown]\n# ## methods-isolate-vs-raised\n#\n# > Isolate birds and birds raised by both parents do not differ significantly; 17 of 21 neurons\n# > were song-locked in isolates (latency -21 +/- 18 ms) and 37 of 68 in the others (-1 +/- 27 ms);\n# > 27 of 48 were tutor-locked in isolates (15 +/- 7 ms) and 24 of 55 in the others (10 +/- 29 ms).\n#\n# `isolate` is a spreadsheet column. Locking under the code's readings.\n\n# %% tags=[\"claim:methods-isolate-vs-raised\"]\niso_s = S.isolate == 1; iso_t = T.isolate == 1\nls = cs_all.loc[S.index, \"sig89\"]; lt = code_t.loc[T.index, \"up\"]\nout = []\nfor grp, ms, mt in ((\"isolate\", iso_s, iso_t), (\"non-isolate\", ~iso_s, ~iso_t)):\n    Ls = cs_all.loc[S.index[ms & ls], \"latency\"] * 1000; Lt = code_t.loc[T.index[mt & lt], \"latency\"] * 1000\n    out.append(dict(group=grp, song_locked=f\"{int((ms & ls).sum())}/{int(ms.sum())}\", song_lat_mean=round(Ls.mean(), 1), song_lat_sd=round(Ls.std(), 1), song_lat_median=Ls.median(),\n                    tutor_locked=f\"{int((mt & lt).sum())}/{int(mt.sum())}\", tut_lat_mean=round(Lt.mean(), 1), tut_lat_sd=round(Lt.std(), 1), tut_lat_median=Lt.median()))\nprint(pd.DataFrame(out).to_string(index=False))\na = [[int((iso_s & ls).sum()), int((iso_s & ~ls).sum())], [int((~iso_s & ls).sum()), int((~iso_s & ~ls).sum())]]\nb = [[int((iso_t & lt).sum()), int((iso_t & ~lt).sum())], [int((~iso_t & lt).sum()), int((~iso_t & ~lt).sum())]]\nLsi = cs_all.loc[S.index[iso_s & ls], \"latency\"] * 1000; Lsn = cs_all.loc[S.index[~iso_s & ls], \"latency\"] * 1000\nLti = code_t.loc[T.index[iso_t & lt], \"latency\"] * 1000; Ltn = code_t.loc[T.index[~iso_t & lt], \"latency\"] * 1000\nprint(\"Fisher, song-locked fraction: odds ratio %.2f, p = %.4f\" % stats.fisher_exact(a))\nprint(\"Fisher, tutor-locked fraction: odds ratio %.2f, p = %.4f\" % stats.fisher_exact(b))\nprint(\"song latency: t = %.2f, p = %.4f; Mann-Whitney U = %.0f, p = %.4f\" % (*stats.ttest_ind(Lsi, Lsn), *stats.mannwhitneyu(Lsi, Lsn)))\nprint(\"tutor latency: t = %.2f, p = %.4f; Mann-Whitney U = %.0f, p = %.4f\" % (*stats.ttest_ind(Lti, Ltn), *stats.mannwhitneyu(Lti, Ltn)))\nprint(\"isolate birds:\", sorted(tab[tab.isolate == 1].bird.unique()), \"; raised by both parents:\", sorted(tab[(tab.isolate == 0) & (tab.SING | tab.TUT)].bird.unique()))\n\n# %% [markdown]\n# ## fig4-singing-syllable-selectivity\n#\n# > Of the song-locked putative HVC projection neurons recorded in juveniles singing several\n# > syllable types, most (6 of 8, from two birds) fire at significantly different rates for\n# > different syllable types.\n#\n# Sets: (a) locked projectors in birds whose song has more than one labelled type; (b) all\n# projectors in such birds; (c) the code's set (`Figure4_revised.m`: locked projectors whose\n# `song stage` is \"diff\"). Counts from -50 to +20 ms (Methods, the criterion) and, as a variant,\n# -50 to +25 ms (the code's `rasterRange = [-.05 .025]`). Unlabelled syllables left out.\n\n# %% tags=[\"claim:fig4-singing-syllable-selectivity\"]\nS[\"ntypes\"] = S.song_names.map(lambda l: len([x for x in l if x]))\nlocked = cs_all.loc[S.index, \"sig89\"]\nsets4 = {\"a\": S.index[(S.ntypes > 1) & S.PROJ & locked], \"b\": S.index[(S.ntypes > 1) & S.PROJ],\n         \"c\": S.index[(S[\"song stage\"] == \"diff\") & S.PROJ & locked]}\nF4 = {}\nfor k, rows in sets4.items():\n    res = []\n    for r in rows:\n        for wn, w in ((\"-50..+20\", (-0.05, 0.02)), (\"-50..+25\", (-0.05, 0.025))):\n            grp = nif.counts_by_type(units[r], tab.loc[r, \"song_names\"], w)\n            F, p, n = nif.anova(grp)\n            res.append(dict(row=r, bird=tab.loc[r, \"bird\"], window=wn, types=len(grp), n=n, F=F, p=p))\n    d = pd.DataFrame(res); F4[k] = d\n    for wn, g in d.groupby(\"window\"):\n        sel = g.p < 0.05 / len(rows)\n        print(f\"set ({k}) {len(rows)} units from {g.bird.nunique()} birds, window {wn}: {int(sel.sum())} pass at 0.05/{len(rows)}\")\nprint(F4[\"c\"].round(4).to_string(index=False))\n\n# %% [markdown]\n# ## fig4e-example-neuron-singing\n#\n# > An example NIfHVC neuron's spike counts at onset differ strongly across six syllable types\n# > during singing (one-way ANOVA F = 83.6, p = 2 x 10^-65), and it fires more before syllable M\n# > than syllable H.\n\n# %% tags=[\"claim:fig4e-example-neuron-singing\"]\nfor k in (\"c\", \"a\"):\n    d = F4[k][(F4[k].window == \"-50..+20\")]\n    six = d[d.types == 6]\n    print(f\"set ({k}): units with six labelled types:\", six[[\"row\", \"bird\", \"n\", \"F\", \"p\"]].to_string(index=False) if len(six) else \"none\")\nd = F4[\"c\"][F4[\"c\"].window == \"-50..+20\"]\ncand = d[d.types == 6] if (d.types == 6).any() else d\nex = cand.iloc[np.argmin(np.abs(cand.F - 83.6))]\nprint(\"example: row\", int(ex.row), \"F =\", round(ex.F, 1), \"p =\", ex.p, \"n =\", int(ex.n), \"types\", int(ex.types))\ngrp = nif.counts_by_type(units[int(ex.row)], tab.loc[int(ex.row), \"song_names\"], (-0.05, 0.02))\nprint(\"mean count per type:\", {k: round(v.mean(), 2) for k, v in grp.items()}, \"; syllables per type:\", {k: len(v) for k, v in grp.items()})\npairs = []\nfor a_ in grp:\n    for b_ in grp:\n        if a_ != b_ and grp[a_].mean() > grp[b_].mean():\n            pairs.append((a_, b_, stats.ttest_ind(grp[a_], grp[b_]).pvalue))\npairs.sort(key=lambda x: x[2])\nprint(\"pairs (more, less, t-test p), smallest p first:\", [(a_, b_, f\"{p_:.2e}\") for a_, b_, p_ in pairs[:5]])\nif \"M\" in grp and \"H\" in grp:\n    print(\"M against H: means\", grp[\"M\"].mean().round(2), grp[\"H\"].mean().round(2), \"p =\", stats.ttest_ind(grp[\"M\"], grp[\"H\"]).pvalue)\n\n# %% [markdown]\n# ## fig5g-tutoring-population-peak\n#\n# > During tutoring, the population average PSTH of all 103 NIf neurons peaks 14 ms after tutor\n# > syllable onset; the peak is also present in the projectors alone (2 ms) and in the\n# > non-identified neurons alone (15 ms).\n\n# %% tags=[\"claim:fig5g-tutoring-population-peak\"]\npops5 = []\nfor lab, rows, j in ((\"all 103\", list(T.index), 0), (\"29 projectors\", list(T.index[T.PROJ]), 100), (\"74 non-identified\", list(T.index[~T.PROJ]), 200)):\n    d, sd = pop_all(RT, rows, \"fig5g-tutoring-population-peak\", lab)\n    pops5.append(d)\n    print(lab, \"controls exceeding, code's reading, 10^6 controls, five seeds:\", sd)\npop5 = pd.concat(pops5)\nprint(pop5.to_string(index=False))\n\n# %% [markdown]\n# ## fig5-tutor-locked-neurons\n#\n# > During tutoring, 51 of 103 neurons (8 of 29 projectors) have significantly elevated firing 0\n# > to 25 ms after tutor syllable onset, with a median latency of 14 ms among them.\n\n# %% tags=[\"claim:fig5-tutor-locked-neurons\"]\nd5 = TUT.groupby(\"name\", sort=False).apply(lambda g: pd.Series(dict(\n    elevated=int(g.up.sum()), projectors=int((g.up & g.proj).sum()), median_latency_ms=g[g.up].latency.median() * 1000)))\nd5[\"holds\"] = (abs(d5.elevated - 51) <= 5.1) & (abs(d5.projectors - 8) <= 0.8) & (abs(d5.median_latency_ms - 14) <= 1.4)\nprint(d5)\nfor k, d in seeds_t.items():\n    up = d.p_up <= 0.05 / 103; pr = tab.loc[d.row, \"PROJ\"].values\n    print(f\"seed +{k}: code reading {int(up.sum())} elevated, {int((up & pr).sum())} projectors, median latency {d[up].latency.median()*1000:.0f} ms\")\nfor lab in (\"tut/selected\", \"tut/all\"):\n    d = alt[lab]; up = d.p_up <= 0.05 / 103\n    print(f\"syllables {lab.split('/')[1]}: {int(up.sum())} elevated, {int((up & tab.loc[d.row,'PROJ'].values).sum())} projectors, median latency {d[up].latency.median()*1000:.0f} ms\")\nprint(\"by bird (code reading, elevated/recorded):\", code_t.groupby(tab.loc[code_t.index, \"bird\"]).up.agg(lambda s: f\"{int(s.sum())}/{len(s)}\").to_dict())\n\n# %% [markdown]\n# ## fig5-tutor-dips\n#\n# > A small subset of neurons (6 of 103, one projector) show a dip in firing 0 to 25 ms after\n# > tutor syllable onset, averaging -7 Hz, against +22 Hz for the 51 neurons with an increase.\n#\n# Rate change readings: (a) rate in 0 to 25 ms minus the mean rate over the raster; (b) minus the\n# controls' mean in 0 to 25 ms; (c) minus the rate in -25 to 0 ms.\n\n# %% tags=[\"claim:fig5-tutor-dips\"]\ndef rate(t, n, lo, hi):\n    return np.sum((t >= lo) & (t <= hi)) / max(n, 1) / (hi - lo)\nrowsD = []\nfor name, g in TUT.groupby(\"name\", sort=False):\n    ext = g.extent.iloc[0]\n    def change(r, base):\n        t, i, n = RT[r]; tt, _ = nif.cut(t, i, ext)\n        if g.stat.iloc[0] == \"count\":\n            w = rate(tt, n, 0, 0.025)\n            return {\"a\": w - len(tt) / n / (2 * ext), \"b\": w - g.set_index(\"row\").loc[r, \"ctrl_mean\"], \"c\": w - rate(tt, n, -0.025, -1e-9)}[base]\n        sm = nif.smooth(nif.psth(tt, n, ext), g.how.iloc[0]); c = nif.centres(ext)\n        w = sm[(c >= 0) & (c <= 0.025)].mean()\n        return {\"a\": w - sm.mean(), \"b\": w - g.set_index(\"row\").loc[r, \"ctrl_mean\"] if g.stat.iloc[0] == \"mean\" else np.nan,\n                \"c\": w - sm[(c >= -0.025) & (c < 0)].mean()}[base]\n    dips = g[g.dip].row.tolist(); ups = g[g.up].row.tolist()\n    for base in \"abc\":\n        dv = np.mean([change(r, base) for r in dips]) if dips else np.nan\n        uv = np.mean([change(r, base) for r in ups]) if ups else np.nan\n        rowsD.append(dict(reading=name, baseline=base, dips=len(dips), dip_projectors=int(tab.loc[dips, \"PROJ\"].sum()),\n                          dip_change_Hz=round(dv, 1), increases=len(ups), up_change_Hz=round(uv, 1),\n                          counts_hold=len(dips) == 6 and int(tab.loc[dips, \"PROJ\"].sum()) == 1,\n                          rates_hold=bool(abs(dv + 7) <= 0.7 and abs(uv - 22) <= 2.2)))\ndD = pd.DataFrame(rowsD)\nprint(dD.to_string(index=False))\nfor k, d in seeds_t.items():\n    dn = d.p_dn <= 0.05 / 103\n    print(f\"seed +{k}: code reading {int(dn.sum())} dips, {int((dn & tab.loc[d.row,'PROJ'].values).sum())} projectors\")\nprint(\"code reading, dip units:\", code_t[code_t.dip][[\"p_dn\", \"stat\", \"ctrl_mean\"]].round(5).to_string())\n\n# %% [markdown]\n# ## overlap-singing-and-tutoring\n#\n# > Of 24 neurons recorded during both singing and tutoring, 12 were locked only to singing (7 of\n# > 10 projectors), 8 to both (1 projector), 2 only to tutoring (1 projector) and 2 to neither; the\n# > 8 locked in both had singing latencies from -6 to +18 ms (mean 9.6) and tutoring latencies from\n# > +6 to +45 ms (mean 20.3).\n#\n# A unit recorded in both contexts is one spreadsheet row with both flags (same spike sorting).\n\n# %% tags=[\"claim:overlap-singing-and-tutoring\"]\nboth = tab.index[tab.SING & tab.TUT]\nprint(len(both), \"units in both contexts,\", int(tab.loc[both, \"PROJ\"].sum()), \"projectors\")\ndef overlap(sl, tl, label):\n    d = pd.DataFrame({\"proj\": tab.loc[both, \"PROJ\"], \"sing\": sl.loc[both], \"tut\": tl.loc[both],\n                      \"slat\": cs_all.loc[both, \"latency\"] * 1000, \"tlat\": code_t.loc[both, \"latency\"] * 1000})\n    cat = np.select([d.sing & ~d.tut, d.sing & d.tut, ~d.sing & d.tut], [\"sing only\", \"both\", \"tutor only\"], \"neither\")\n    d[\"cat\"] = cat\n    c = d.groupby(\"cat\").agg(n=(\"proj\", \"size\"), projectors=(\"proj\", \"sum\"))\n    B = d[d.cat == \"both\"]\n    print(label); print(c.T.to_string())\n    print(f\"  locked in both: singing latencies {B.slat.min():.0f} to {B.slat.max():.0f} ms (mean {B.slat.mean():.1f}); tutoring {B.tlat.min():.0f} to {B.tlat.max():.0f} ms (mean {B.tlat.mean():.1f}); projector(s) in both:\", B[B.proj][[\"slat\", \"tlat\"]].values.tolist())\n    return d\nd_ov = overlap(cs_all[\"sig89\"], code_t[\"up\"], \"code readings (singing Bonferroni 89, tutoring 103):\")\ncl = pd.Series({r: claim_lock(r) for r in S.index})\noverlap(cl, code_t[\"up\"], \"claims' singing readings (projectors -50..+25 Bonferroni 29, others -100..+25 Bonferroni 60):\")\nprint(d_ov.sort_values(\"cat\").round(1).to_string())\n\n# %% [markdown]\n# ## figs4-no-offset-response\n#\n# > As a population, NIf neurons show no significant modulation after the offset of the last\n# > syllable of a tutor song bout; only 2 of 103 neurons, neither a projector, show a significant\n# > increase 0 to 25 ms after it, and both also respond to syllable onsets.\n#\n# Last syllable of a bout: a tutor syllable followed by at least 300 ms without another tutor\n# syllable, or by the end of the file (`CalculatingSignificanceNeuronByNeuron.m`,\n# `IndFirst = allDur(plotY(1,:))>=.3` with offsets sorted by the following gap).\n\n# %% tags=[\"claim:figs4-no-offset-response\"]\nRO = {}\nfor r in T.index:\n    syl = [s for s in nif.syllables(units[r], tab.loc[r, \"tutor_names\"], \"code\", \"offset\") if s[3] >= 0.3]\n    RO[r] = nif.raster(units[r], syl, 0.5)\nprint(\"last syllables per unit:\", pd.Series({r: v[2] for r, v in RO.items()}).describe().round(0).to_dict())\nOFF = nif.run_tests(\"tut\", RO, tut_cfgs, seed(\"figs4-no-offset-response\"), n=10000, workers=4)\nOFF[\"up\"] = OFF.p_up <= 0.05 / 103; OFF[\"dip\"] = OFF.p_dn <= 0.05 / 103\nfor name, g in OFF.groupby(\"name\", sort=False):\n    rows_up = g[g.up].row.tolist()\n    print(f\"{name}: increase {len(rows_up)} {rows_up} (projectors {int(tab.loc[rows_up,'PROJ'].sum())}, onset-locked {int(code_t.loc[rows_up,'up'].sum())}); dips {int(g.dip.sum())}\")\nprint(\"spreadsheet TUTLOFFSIG rows (authors' result, for comparison):\", list(tab.index[tab.TUTLOFFSIG == 1]))\nfor j, (name, how, ext, z) in enumerate(POP_READ):\n    Z = zmat(RO, list(T.index), how, ext, z)\n    res = nif.population_test(Z, ext, np.random.default_rng(seed(\"figs4-no-offset-response\") + 1 + j), n=1_000_000)\n    c = nif.centres(ext); w = (c >= 0) & (c <= 0.025)\n    lo, hi = res[\"band\"]\n    print(f\"population {name}: mean z in 0..25 ms from {res['pop'][w].min():.3f} to {res['pop'][w].max():.3f}; p = 0.01 band [{lo:.3f}, {hi:.3f}]; \"\n          f\"outside: {bool((res['pop'][w] < lo).any() or (res['pop'][w] > hi).any())}; peak in -100..100 at {res['latency']*1000:.0f} ms, controls above it {res['n_exceed']} of {res['n']}\")\n\n# %% [markdown]\n# ## fig6-tutoring-syllable-selectivity\n#\n# > Of the 8 putative projectors with significant responses to tutor syllable onsets, 6 fire at\n# > different rates for different tutor syllable types; for these the F statistic averages 13.\n#\n# Counts from -50 to +20 ms (criterion), and the code's windows as variants (-25 to +25 ms in\n# `Figure6_revised.m` for Fig. 6e).\n\n# %% tags=[\"claim:fig6-tutoring-syllable-selectivity\"]\nrows6 = list(code_t.index[code_t.up & tab.loc[code_t.index, \"PROJ\"]])\nres6 = []\nfor r in rows6:\n    for wn, w in ((\"-50..+20\", (-0.05, 0.02)), (\"-25..+25\", (-0.025, 0.025))):\n        grp = nif.counts_by_type(units[r], tab.loc[r, \"tutor_names\"], w)\n        F, p, n = nif.anova(grp)\n        res6.append(dict(row=r, bird=tab.loc[r, \"bird\"], window=wn, types=len(grp), n=n, F=F, p=p))\nd6 = pd.DataFrame(res6)\nprint(d6.round(6).to_string(index=False))\nfor wn, g in d6.groupby(\"window\"):\n    sel = g.p < 0.05 / len(rows6)\n    print(f\"window {wn}: {int(sel.sum())} of {len(rows6)} pass at 0.05/{len(rows6)}; mean F of those {g[sel].F.mean():.1f}\")\n\n# %% [markdown]\n# ## fig6d-example-neuron-tutoring\n#\n# > An example NIfHVC neuron's spike counts at tutor syllable onsets differ across syllable types\n# > (351 syllables; one-way ANOVA F = 8.5, p = 1.5 x 10^-6), and it fires more before syllable P\n# > than syllable S.\n\n# %% tags=[\"claim:fig6d-example-neuron-tutoring\"]\ng = d6[(d6.window == \"-50..+20\") & (d6.p < 0.05 / len(rows6))].copy()\ng[\"dist\"] = np.abs(g.n - 351) / 351 + np.abs(g.F - 8.5) / 8.5\nprint(g.sort_values(\"dist\").round(6).to_string(index=False))\nex6 = g.sort_values(\"dist\").iloc[0]\ngrp = nif.counts_by_type(units[int(ex6.row)], tab.loc[int(ex6.row), \"tutor_names\"], (-0.05, 0.02))\nprint(\"example row\", int(ex6.row), \"; mean count per type:\", {k: round(v.mean(), 2) for k, v in grp.items()}, \"; n per type:\", {k: len(v) for k, v in grp.items()})\npairs = sorted([(a_, b_, stats.ttest_ind(grp[a_], grp[b_]).pvalue) for a_ in grp for b_ in grp if a_ != b_ and grp[a_].mean() > grp[b_].mean()], key=lambda x: x[2])\nprint(\"pairs (more, less, p):\", [(a_, b_, f\"{p_:.2e}\") for a_, b_, p_ in pairs[:5]])\nif \"P\" in grp and \"S\" in grp:\n    print(\"P against S:\", grp[\"P\"].mean().round(2), grp[\"S\"].mean().round(2), \"p =\", stats.ttest_ind(grp[\"P\"], grp[\"S\"]).pvalue)\nallex = []\nfor r in tab.index[tab.TUT & tab.PROJ]:\n    grp = nif.counts_by_type(units[r], tab.loc[r, \"tutor_names\"], (-0.05, 0.02))\n    if \"P\" in grp and \"S\" in grp:\n        F, p, n = nif.anova(grp)\n        allex.append((r, n, round(F, 2), p, round(grp[\"P\"].mean(), 2), round(grp[\"S\"].mean(), 2), stats.ttest_ind(grp[\"P\"], grp[\"S\"]).pvalue))\nprint(\"tutoring projectors with tutor types P and S (row, n, F, p, mean P, mean S, t-test p):\", allex)\n\n# %% [markdown]\n# ## Summary\n#\n# Placeholder.\n\n# %%\nprint(f\"notebook ran in {(time.time() - T0)/60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/nbsrc.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > mk.py <<'EOF'
import nbformat, re, sys
src = open(sys.argv[1]).read()
dev = len(sys.argv) > 3
cells = []
for block in re.split(r"^# %%", src, flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    body = body.strip("\n")
    if "[markdown]" in head:
        txt = "\n".join(l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.splitlines())
        cells.append(nbformat.v4.new_markdown_cell(txt))
    else:
        m = re.search(r"tags=\[(.*)\]", head)
        tags = [t.strip().strip('"') for t in m.group(1).split(",")] if m else []
        if dev and "members, keep = nif.stream_dataset" in body:
            body = body.replace("members, keep = nif.stream_dataset(", "import pickle; members, keep = pickle.load(open('am4/scan.pkl','rb')) #")
        c = nbformat.v4.new_code_cell(body)
        if tags: c.metadata["tags"] = tags
        cells.append(c)
nb = nbformat.v4.new_notebook(cells=cells)
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbformat.write(nb, sys.argv[2])
EOF
. dev/bin/activate && python mk.py nbsrc.py dev.ipynb dev && cp ~/work/encore-registry/encore-registry/entries/mackevicius-2020/nif.py . && date -u && timeout 3500 jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -5; date -u
```

```
Mon Dec 14 14:28:18 UTC 2026

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust

Jupyter command `jupyter-nbconvert` not found.
Mon Dec 14 14:28:18 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > runnb.py <<'EOF'
import nbformat, sys
from nbclient import NotebookClient
nb = nbformat.read(sys.argv[1], 4)
c = NotebookClient(nb, timeout=3000, kernel_name="python3", allow_errors=True)
try:
    c.execute()
finally:
    nbformat.write(nb, sys.argv[2])
for i, cell in enumerate(nb.cells):
    if cell.cell_type == "code":
        for o in cell.get("outputs", []):
            if o.output_type == "error":
                print("CELL", i, o.ename, o.evalue)
EOF
. dev/bin/activate && python -m ipykernel install --user --name python3 >/dev/null 2>&1; timeout 3500 python runnb.py dev.ipynb dev_out.ipynb 2>&1 | tail -20; date -u
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
CELL 33 KeyError False
CELL 45 ValueError code
Mon Dec 14 14:53:06 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' > dev_out.txt
import nbformat
nb=nbformat.read('dev_out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': 
        print(f"--- [{i}] MD: {c.source[:80]!r}"); continue
    print(f"--- [{i}] {c.metadata.get('tags','')}")
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[-6000:])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue, ''.join(o.traceback)[-1500:])
        elif 'data' in o and 'text/plain' in o.data: print(o.data['text/plain'][-3000:])
EOF
wc -l dev_out.txt; sed -n 1,200p dev_out.txt
```

```
560 dev_out.txt
--- [0] MD: '# Mackevicius, Happ & Fee (2020) on CRCNS am-4\n\nPaper: Mackevicius EL, Happ MTL,'
--- [1] 
--- [2] MD: '## Loading\n\nOne pass over `am-4/live/data.tar.gz`, streamed with fsspec; nothing'
--- [3] 
18816 members read in 0 s; kept 317 small files

310 spreadsheet rows, 310 unit folders, 310 units parsed

--- [4] MD: '## Data check'
--- [5] ['sanity']
4-NIf_s337_s_t_53dph', 'data/row35_4202_2013-12-06-NIf_s408_s_t_55dph', 'data/row36_4202_2013-12-06-NIf_s448_s_t_55dph', 'data/row37_4202_2013-12-04-NIf_s525_s_t_53dph', 'data/row38_4202_2013-12-04-NIf_s525_s_t_53dph', 'data/row39_4202_2013-12-04-NIf_s495_s_t_53dph', 'data/row3_4032_2013-09-27-NIf_s3XXa_t_44dph', 'data/row40_4202_2013-12-18-NIf_s444_s_67dph', 'data/row41_4202_2013-12-03-NIf_s11_s_t_52dph', 'data/row42_4202_2013-12-04-NIf_s69_s_t_53dph', 'data/row43_4202_2013-12-03-NIf_s74_s_t_52dph', 'data/row44_4202_2013-12-04-NIf_s94_s_t_53dph', 'data/row45_4202_2013-12-12-NIf_s99_s_61dph', 'data/row46_4202_2013-12-18-NIf_s175_s_67dph', 'data/row47_4202_2013-11-26-NIf_s510_s_t_45dph_putproj', 'data/row48_4202_2013-11-26-NIf_s217_s_t_45dph', 'data/row49_4202_2013-11-26-NIf_s511_t_45dph', 'data/row4_4032_2013-09-27-NIf_s3XX_t_44dph_putproj', 'data/row50_4202_2013-11-24-NIf_s748-1_t_43dph', 'data/row51_4202_2013-11-24-NIf_s748-3_t_43dph', 'data/row52_4202_2013-11-23-NIf_s830_t_42dph_putproj', 'data/row53_4202_2013-11-23-NIf_s830_t_42dph', 'data/row54_4202_2013-11-25-NIf_s597_t_44dph', 'data/row55_4202_2013-11-27-NIf_s781_t_46dph', 'data/row56_4238_2013-12-19-NIf_s393_t_50dph', 'data/row57_4238_2013-12-19-NIf_s301_t_50dph', 'data/row58_4238_2013-12-12-NIf_s11a_t_43dph', 'data/row59_4238_2013-12-12-NIf_s226_t_43dph', 'data/row5_4032_2013-09-27-NIf_s466_t_44dph', 'data/row60_4238_2013-12-12-NIf_s408_t_43dph_putproj', 'data/row61_4238_2013-12-12-NIf_s258_t_43dph', 'data/row62_4238_2013-12-13-NIf_s233_t_44dph', 'data/row63_4238_2013-12-13-NIf_s276_t_44dph', 'data/row64_4238_2013-12-13-NIf_s576_t_4
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 200,560p dev_out.txt | cut -c1-400
```

```
box20/200/a-100         60           42         22           17  False
  box20/200/a-100         89           40         20           17  False
      box20/200/b         60           37         20           17   True
      box20/200/b         89           37         20           17   True
 gauss20/200/a-50         60           40         22           16  False
 gauss20/200/a-50         89           39         22           16  False
gauss20/200/a-100         60           41         22           17  False
gauss20/200/a-100         89           40         22           17  False
    gauss20/200/b         60           39         22           17  False
    gauss20/200/b         89           38         21           17  False
readings where all three counts hold: [['code/500/a-50', '60'], ['code/500/a-50', '89'], ['box19/500/b', '60'], ['box19/500/b', '89'], ['box20/100/b', '60'], ['box20/100/b', '89'], ['gauss20/100/b', '89'], ['box20/200/b', '60'], ['box20/200/b', '89']]
seed +1000, code/500/a-100, Bonferroni 89: 35, 0-25: 17, before: 16
seed +2000, code/500/a-100, Bonferroni 89: 35, 0-25: 17, before: 16
seed +3000, code/500/a-100, Bonferroni 89: 35, 0-25: 17, before: 15
seed +4000, code/500/a-100, Bonferroni 89: 36, 0-25: 17, before: 16

--- [28] MD: '## fig3-subsong-onset-bursts\n\n> NIf neurons already burst at syllable onset duri'
--- [29] ['claim:fig3-subsong-onset-bursts']
50 dph or younger: 17 units, 6 projectors; locked (code) 10, locked (claims' readings) 11
     bird  age          stage   proj  latency_ms  locked_code  locked_claims
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && grep -n "rowstr = \|row = \|RecPath = " Figure6_revised.m Figure4_revised.m | head; sed -n 80,122p Figure6_revised.m
```

```
Figure6_revised.m:10:RecPath = fullfile(PathToData, 'row60_4238_2013-12-12-NIf_s408_t_43dph_putproj');
Figure6_revised.m:22:rowstr = 'row60_4238_2013-12-12-NIf_s408_t_43dph_putproj'
Figure6_revised.m:23:RecPath = fullfile(PathToData, rowstr);
Figure6_revised.m:26:row = str2num(rowstr(4:(isunderscore(1)-1))); 
Figure6_revised.m:48:rowstr = 'row60_4238_2013-12-12-NIf_s408_t_43dph_putproj'
Figure6_revised.m:49:RecPath = fullfile(PathToData, rowstr);
Figure6_revised.m:52:row = str2num(rowstr(4:(isunderscore(1)-1))); 
Figure6_revised.m:213:    row = rows(rowi); 
Figure4_revised.m:10:RecPath = fullfile(PathToData, 'row31_4202_2013-12-02-NIf_s325_s_51dph');
Figure4_revised.m:59:rowstr = 'row31_4202_2013-12-02-NIf_s325_s_51dph'
p.papersize = [4 3]; 
% p.fontsize = 10; 
p.MaxToPlot = 100;
stypes = eval(XLS.textdata.Sheet1{row,strmatch('T syl names', Columns)});
p.sylType = 'specified'; 
forANOVACounts = []; 
forANOVAIDs = {}; 
for stypei = 1:length(stypes)
    clf
    p.sylName = (stypes(stypei)); 
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pickle,nif,numpy as np
from scipy import stats
tab,_,units=pickle.load(open('am4/units.pkl','rb'))
r=31; print(tab.loc[r,['bird','age','SING','PROJ','song syl names','song stage','SONGSIG','hash? (2  = unit)','quality (1 = bad multi, 2 = ok, 3 = single, 4 = good single)']].to_dict())
for w in [(-0.05,0.02),(-0.05,0.025)]:
  g=nif.counts_by_type(units[r],tab.loc[r,'song_names'],w); print(w,nif.anova(g),{k:(len(v),round(v.mean(),2)) for k,v in g.items()})
  if 'M' in g and 'H' in g: print(stats.ttest_ind(g['M'],g['H']))
r=60
u=units[r]
for mode in ['selected','all']:
  out={}
  for nm in tab.loc[r,'tutor_names']:
    if not nm: continue
    sy=[s for s in nif.syllables(u,tab.loc[r,'tutor_names'],mode) if s[2]==nm]
    c=[]
    for fi,t0,_,_ in sy:
      sp=u['files'][fi]['spikes']-t0; c.append(np.sum((sp>-0.0505)&(sp<0.0205)))
    out[nm]=np.array(c)
  print(mode,nif.anova(out),{k:len(v) for k,v in out.items()})
"
```

```
{'bird': 4202, 'age': 51, 'SING': True, 'PROJ': False, 'song syl names': "{'S' 'T' 'H' 'L' 'M' 'B' []}", 'song stage': 'diff', 'SONGSIG': 1, 'hash? (2  = unit)': 1, 'quality (1 = bad multi, 2 = ok, 3 = single, 4 = good single)': 4}
(-0.05, 0.02) (83.67601446448224, 1.8281631849494813e-65, 562) {'S': (96, np.float64(19.19)), 'T': (21, np.float64(19.81)), 'H': (95, np.float64(8.22)), 'L': (65, np.float64(26.82)), 'M': (220, np.float64(19.98)), 'B': (65, np.float64(31.89))}
TtestResult(statistic=np.float64(13.705327989866037), pvalue=np.float64(8.219517896958854e-34), df=np.float64(313.0))
(-0.05, 0.025) (89.19402912512402, 8.205406697737828e-69, 562) {'S': (96, np.float64(19.86)), 'T': (21, np.float64(20.57)), 'H': (95, np.float64(8.73)), 'L': (65, np.float64(28.18)), 'M': (220, np.float64(20.23)), 'B': (65, np.float64(33.14))}
TtestResult(statistic=np.float64(13.3176903095425), pvalue=np.float64(2.286726191757215e-32), df=np.float64(313.0))
selected (14.364082914414585, 7.349051834317687e-11, 351) {'R': 117, 'S': 65, 'C': 65, 'M': 39, 'P': 65}
all (14.364082914414585, 7.349051834317687e-11, 351) {'R': 117, 'S': 65, 'C': 65, 'M': 39, 'P': 65}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/mackevicius-2020 && python3 - <<'EOF'
s=open('nif.py').read()
s=s.replace('''        out.update(p=p, stat=st)''','''        out.update(p=p, value=st)''')
s=s.replace('''        out.update(p_up=pu, p_dn=pd_, stat=st, ctrl_mean=cm)''','''        out.update(p_up=pu, p_dn=pd_, value=st, ctrl_mean=cm)''')
s=s.replace('''def zscore(sm, extent, how="code"):
    """z-score each row: code, by bins outside +-100 ms; header, over the whole extent."""''','''def zscore(sm, extent, how="code"):
    """z-score each row: code, by bins outside +-100 ms; header, over the whole extent.
    A unit with no spike in the baseline has no SD and gives NaN; callers drop it."""''')
open('nif.py','w').write(s)
EOF
grep -n "value=st" nif.py
```

```
386:        out.update(p=p, value=st)
390:        out.update(p_up=pu, p_dn=pd_, value=st, ctrl_mean=cm)
```

**Agent**

Now the notebook source fixes.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nbsrc.py').read()
rep=[
('''T0 = time.time()
''','''T0 = time.time()
N_UNIT = 10000            # controls per unit (claims header, standard choice)
N_POP_MAIN, N_POP = 5_000_000, 1_000_000   # population controls: code's reading, other readings
'''),
('''print("top-level members:", sorted({m[0] for m in members if m[0].count("/") == 1}))
''','''print("top-level files:", sorted(m[0] for m in members if m[0].count("/") == 1 and m[2]), "; unit folders:", len(ff))
'''),
('''print("folders where Audio, Neural and dbase file counts differ:",
      int(((ff.Audio != ff.Neural) | (ff.Audio != ff.dbase_files)).sum()))''','''print("folders where Audio, Neural and dbase file counts differ:")
print(ff[(ff.Audio != ff.Neural) | (ff.Audio != ff.dbase_files)])'''),
('n=10000', 'n=N_UNIT'),
('n=5_000_000 if name == "code" else 1_000_000', 'n=N_POP_MAIN if name == "code" else N_POP'),
('n=1_000_000', 'n=N_POP'),
('''def zmat(R, rows, how, ext, z):
    M = []
    for r in rows:
        t, i, n = R[r]; tt, ii = nif.cut(t, i, ext)
        M.append(nif.smooth(nif.psth(tt, n, ext), how))
    return nif.zscore(np.array(M), ext, z)''','''def zmat(R, rows, how, ext, z, report=False):
    M = []
    for r in rows:
        t, i, n = R[r]; tt, ii = nif.cut(t, i, ext)
        M.append(nif.smooth(nif.psth(tt, n, ext), how))
    Z = nif.zscore(np.array(M), ext, z)
    ok = np.isfinite(Z).all(axis=1)
    if report or not ok.all():
        print(f"  {how}/{int(ext*1000)}: {int((~ok).sum())} of {len(ok)} units dropped, no spike in the z-score baseline: {[r for r, o in zip(rows, ok) if not o]}")
    return Z[ok]'''),
('''S["hist"] = [''','''S["histconf"] = ['''),
('S[S.hist == 1]','S[S.histconf == 1]'),
('(S.hist == 1)','(S.histconf == 1)'),
('''        if g.stat.iloc[0] == "count":''','''        if g["stat"].iloc[0] == "count":'''),
('''        return {"a": w - sm.mean(), "b": w - g.set_index("row").loc[r, "ctrl_mean"] if g.stat.iloc[0] == "mean" else np.nan,''','''        return {"a": w - sm.mean(), "b": w - g.set_index("row").loc[r, "ctrl_mean"] if g["stat"].iloc[0] == "mean" else np.nan,'''),
('''code_t[code_t.dip][["p_dn", "stat", "ctrl_mean"]]''','''code_t[code_t.dip][["p_dn", "value", "ctrl_mean"]]'''),
('''d_ov = overlap(cs_all["sig89"], code_t["up"], "code readings (singing Bonferroni 89, tutoring 103):")
cl = pd.Series({r: claim_lock(r) for r in S.index})
overlap(cl, code_t["up"], "claims' singing readings (projectors -50..+25 Bonferroni 29, others -100..+25 Bonferroni 60):")
print(d_ov.sort_values("cat").round(1).to_string())''','''d_ov = overlap(cs_all["sig89"], code_t["up"], "code readings (singing Bonferroni 89, tutoring 103):")
print(d_ov.sort_values("cat").round(1).to_string())
cl = pd.Series({r: claim_lock(r) for r in S.index})
rowsO = []
for sname, sl in (("code", cs_all["sig89"]), ("claims", cl)):
    for tname, g in TUT.groupby("name", sort=False):
        g = g.set_index("row"); tl = g["up"]
        d = pd.DataFrame({"proj": tab.loc[both, "PROJ"], "sing": sl.loc[both].astype(bool), "tut": tl.loc[both].astype(bool)})
        B = d.sing & d.tut
        sl_ = cs_all.loc[both[B], "latency"] * 1000; tl_ = g.loc[both[B], "latency"] * 1000
        r_ = dict(singing=sname, tutoring=tname, sing_only=int((d.sing & ~d.tut).sum()), both=int(B.sum()), tutor_only=int((~d.sing & d.tut).sum()),
                  neither=int((~d.sing & ~d.tut).sum()), sing_lat_mean=round(sl_.mean(), 1), tut_lat_mean=round(tl_.mean(), 1),
                  sing_lat_range=f"{sl_.min():.0f}..{sl_.max():.0f}", tut_lat_range=f"{tl_.min():.0f}..{tl_.max():.0f}")
        r_["counts_hold"] = abs(r_["sing_only"] - 12) <= 1.2 and abs(r_["both"] - 8) <= 0.8 and abs(r_["tutor_only"] - 2) <= 0.2 and abs(r_["neither"] - 2) <= 0.2
        r_["means_hold"] = abs(r_["sing_lat_mean"] - 9.6) <= 0.96 and abs(r_["tut_lat_mean"] - 20.3) <= 2.03
        rowsO.append(r_)
print(pd.DataFrame(rowsO).to_string(index=False))
for k, d in seeds_t.items():
    tl = d.set_index("row").p_up <= 0.05 / 103
    d2 = pd.DataFrame({"sing": cs_all.loc[both, "sig89"].astype(bool), "tut": tl.loc[both]})
    B = d2.sing & d2.tut
    print(f"seed +{k} (tutoring, code reading): both {int(B.sum())}, sing only {int((d2.sing & ~d2.tut).sum())}, tutor only {int((~d2.sing & d2.tut).sum())}, neither {int((~d2.sing & ~d2.tut).sum())}; "
          f"means {cs_all.loc[both[B], 'latency'].mean()*1000:.1f} and {d.set_index('row').loc[both[B], 'latency'].mean()*1000:.1f} ms")'''),
('''print("spreadsheet TUTLOFFSIG rows (authors' result, for comparison):", list(tab.index[tab.TUTLOFFSIG == 1]))''','''print("spreadsheet TUTLOFFSIG rows (authors' result, for comparison):", list(tab.index[tab.TUTLOFFSIG == 1]))
for k in (1000, 2000, 3000, 4000):
    d = nif.run_tests("tut", RO, tut_cfgs[:1], seed("figs4-no-offset-response") + k, n=N_UNIT, workers=4)
    print(f"seed +{k}, code reading: increase {d[d.p_up <= 0.05/103].row.tolist()}")'''),
('''    Z = zmat(RO, list(T.index), how, ext, z)
    res''','''    Z = zmat(RO, list(T.index), how, ext, z, report=True)
    res'''),
('''if "M" in grp and "H" in grp:
    print("M against H: means", grp["M"].mean().round(2), grp["H"].mean().round(2), "p =", stats.ttest_ind(grp["M"], grp["H"]).pvalue)''','''if "M" in grp and "H" in grp:
    print("M against H: means", grp["M"].mean().round(2), grp["H"].mean().round(2), "p =", stats.ttest_ind(grp["M"], grp["H"]).pvalue)
# variant: the unit the paper's code plots for Fig. 4d,e (Figure4_revised.m, rowstr = 'row31_...')
r = 31
print("variant, row 31 (named in Figure4_revised.m):", tab.loc[r, ["bird", "age", "song stage", "PROJ", "hash? (2  = unit)"]].to_dict(),
      "; singing p", cs_all.loc[r, "p"], "latency", cs_all.loc[r, "latency"])
for wn, w in (("-50..+20", (-0.05, 0.02)), ("-50..+25", (-0.05, 0.025))):
    grp = nif.counts_by_type(units[r], tab.loc[r, "song_names"], w)
    F, p, n = nif.anova(grp)
    tt = stats.ttest_ind(grp["M"], grp["H"])
    print(f"  window {wn}: types {len(grp)}, n {n}, F = {F:.1f}, p = {p:.2e}; M {grp['M'].mean():.2f} against H {grp['H'].mean():.2f}, t-test p = {tt.pvalue:.2e}")'''),
('''print("example row", int(ex6.row),''','''print("the criterion's choice is row", int(ex6.row), "(Figure6_revised.m plots row 60 for Fig. 6b-d)",'''),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
open('nbsrc.py','w').write(s)
EOF
grep -n "N_UNIT\|N_POP" nbsrc.py | head -30
```

```
69:N_UNIT = 10000            # controls per unit (claims header, standard choice)
70:N_POP_MAIN, N_POP = 5_000_000, 1_000_000   # population controls: code's reading, other readings
200:SING = nif.run_tests("sing", RS, sing_cfgs, seed("fig2e-projectors-song-locked"), n=N_UNIT, workers=4)
214:TUT = nif.run_tests("tut", RT, tut_cfgs, seed("fig5-tutor-locked-neurons"), n=N_UNIT, workers=4)
238:    alt[lab] = nif.run_tests(kind, R, cfg, seed("fig2e-projectors-song-locked" if kind == "sing" else "fig5-tutor-locked-neurons"), n=N_UNIT, workers=4)
242:    seeds_s[k] = nif.run_tests("sing", RS, sing_cfgs[:2], seed("fig2e-projectors-song-locked") + k, n=N_UNIT, workers=4)
243:    seeds_t[k] = nif.run_tests("tut", RT, tut_cfgs[:1], seed("fig5-tutor-locked-neurons") + k, n=N_UNIT, workers=4)
324:        res = nif.population_test(Z, ext, rng, n=N_POP_MAIN if name == "code" else N_POP)
336:        res = nif.population_test(Z, 0.5, np.random.default_rng(seed(claim) + k), n=N_POP)
778:OFF = nif.run_tests("tut", RO, tut_cfgs, seed("figs4-no-offset-response"), n=N_UNIT, workers=4)
785:    d = nif.run_tests("tut", RO, tut_cfgs[:1], seed("figs4-no-offset-response") + k, n=N_UNIT, workers=4)
789:    res = nif.population_test(Z, ext, np.random.default_rng(seed("figs4-no-offset-response") + 1 + j), n=N_POP)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/both\[B\]/both[B.values]/g' nbsrc.py && python3 - <<'EOF'
s=open('mk.py').read()
s=s.replace('''        c = nbformat.v4.new_code_cell(body)''','''        if dev and "N_UNIT = 10000" in body:
            body = body.replace("N_UNIT = 10000", "N_UNIT = 300").replace("5_000_000, 1_000_000", "20_000, 20_000")
        c = nbformat.v4.new_code_cell(body)''')
open('mk.py','w').write(s)
EOF
. dev/bin/activate && python mk.py nbsrc.py dev.ipynb dev && cp ~/work/encore-registry/encore-registry/entries/mackevicius-2020/nif.py . && date -u && timeout 3000 python runnb.py dev.ipynb dev_out.ipynb 2>&1 | grep -v WARNING | tail; date -u
```

```
Mon Dec 14 14:55:00 UTC 2026
CELL 33 ValueError `x` and `y` must have length at least 2.
CELL 37 KeyError 'window'
CELL 39 KeyError 'c'
CELL 51 KeyError 'window'
CELL 53 AttributeError 'DataFrame' object has no attribute 'window'
Mon Dec 14 14:56:02 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/"N_UNIT = 300"/"N_UNIT = 2500"/' mk.py && . dev/bin/activate && python mk.py nbsrc.py dev.ipynb dev && timeout 3000 python runnb.py dev.ipynb dev_out.ipynb 2>&1 | grep -v WARNING | tail; date -u
```

```
Mon Dec 14 15:01:08 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020 && cat > requirements.in <<'EOF'
aiohttp
fsspec
h5py
numpy
openpyxl
pandas
requests
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: mackevicius-2020
type: reproduction
title: NIf activity during singing and tutoring in juvenile zebra finches (Mackevicius, Happ and Fee 2020)
description: Tests the recorded-data findings of Mackevicius, Happ and Fee (2020) on CRCNS am-4, which
  holds 310 sorted units from Nucleus Interface of juvenile zebra finches with syllable annotations, of
  which 89 single units were recorded during singing and 103 during tutor song playback. It tests the
  onset-locked firing of HVC-projecting and other NIf neurons, its latencies across song stages, its
  syllable selectivity, the tutoring responses and the offset control. The model simulations and the
  HVC comparison data are not tested.
license: Apache-2.0
notebooks:
- path: reproduce_mackevicius_2020.ipynb
  title: Reproducing Mackevicius et al. (2020) from CRCNS am-4
  runtime_minutes: 45
helpers:
- nif.py
related:
- id: crcns:am-4/unversioned
  relation: uses_data
- id: doi:10.1038/s41467-020-18732-x
  relation: reproduces
EOF
cd ../.. && uv venv -q $TMPDIR/tools && . $TMPDIR/tools/bin/activate && uv pip install -q nbformat pyyaml jsonschema && python tools/entry.py lock entries/mackevicius-2020 2>&1 | tail -3; cat entries/mackevicius-2020/entry.yaml | grep python
```

```
wrote mackevicius-2020/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/        if dev and "N_UNIT = 10000" in body:/        if len(sys.argv) > 4 and "N_UNIT = 10000" in body:/' mk.py && . dev/bin/activate && python mk.py nbsrc.py dev.ipynb dev && grep -c "N_UNIT = 10000" dev.ipynb && date -u && timeout 3500 python runnb.py dev.ipynb dev_full.ipynb 2>&1 | grep -v WARNING | tail; date -u
```

```
1
Mon Dec 14 15:01:23 UTC 2026
Mon Dec 14 15:26:07 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' > full.txt
import nbformat
nb=nbformat.read('dev_full.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print(f"--- [{i}] {c.metadata.get('tags','')}")
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[-8000:])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
grep -n "^--- \[" full.txt | head -50; sed -n '/--- \[5\]/,/--- \[9\]/p' full.txt | cut -c1-300 | head -60
```

```
1:--- [1] 
2:--- [3] 
7:--- [5] ['sanity']
31:--- [7] 
35:--- [9] 
45:--- [11] 
56:--- [13] 
59:--- [15] 
86:--- [17] 
87:--- [19] ['claim:fig2e-projector-population-peak']
109:--- [21] ['claim:fig2e-projectors-song-locked']
131:--- [23] ['claim:fig2e-projector-latencies']
155:--- [25] ['claim:figs2-nonidentified-population-peak']
166:--- [27] ['claim:figs2-nonidentified-song-locked']
204:--- [29] ['claim:fig3-subsong-onset-bursts']
236:--- [31] ['claim:fig3c-latencies-before-onset']
334:--- [33] ['claim:figs3-no-latency-position-correlation']
342:--- [35] ['claim:methods-isolate-vs-raised']
352:--- [37] ['claim:fig4-singing-syllable-selectivity']
379:--- [39] ['claim:fig4e-example-neuron-singing']
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 35,130p full.txt | cut -c1-250
```

```
--- [9] 
singing: syllables per unit {'count': 89.0, 'mean': 442.0, 'std': 423.0, 'min': 8.0, '25%': 174.0, '50%': 301.0, '75%': 582.0, 'max': 2179.0}
tutoring: syllables per unit {'count': 103.0, 'mean': 455.0, 'std': 300.0, 'min': 27.0, '25%': 263.0, '50%': 389.0, '75%': 592.0, 'max': 1825.0}
units with no syllable: []

singing tests: 15 readings x 89 units in 465 s

tutoring tests: 9 readings x 103 units in 185 s
peak memory (GB): 0.33

--- [11] 
sing/selected syllables: 47687 against 39320 in the code's selection

sing/all syllables: 58186 against 39320 in the code's selection

tut/selected syllables: 63861 against 46839 in the code's selection

tut/all syllables: 80903 against 46839 in the code's selection

done 1108 s since start
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 236,250p full.txt; sed -n 328,620p full.txt | cut -c1-260 | grep -v "^ *box20\|^ *gauss20"
```

```
--- [31] ['claim:fig3c-latencies-before-onset']
 claims   b  86% of 7     93% of 14      92% of 13       False
    code/500/a-50     claims   c 60% of 10     42% of 31      92% of 13       False
   code/500/a-100         89   a  75% of 4      89% of 9       88% of 8       False
   code/500/a-100         89   b  88% of 8     93% of 14      93% of 15       False
   code/500/a-100         89   c 64% of 11     43% of 30      88% of 16       False
   code/500/a-100     claims   a  75% of 4      89% of 9       88% of 8       False
   code/500/a-100     claims   b  88% of 8     93% of 14      93% of 15       False
   code/500/a-100     claims   c 64% of 11     43% of 30      88% of 16       False
      box19/500/b         89   a 100% of 4     90% of 10       86% of 7       False
      box19/500/b         89   b 100% of 7     94% of 16      92% of 13       False
      box19/500/b         89   c 70% of 10     48% of 31      86% of 14       False
      box19/500/b     claims   a 100% of 4     90% of 10       86% of 7       False
      box19/500/b     claims   b 100% of 7     94% of 16      92% of 13       False
      box19/500/b     claims   c 70% of 10     48% of 31      86% of 14       False

--- [33] ['claim:figs3-no-latency-position-correlation']
positions (um), units with histology confidence 1: {'count': 50.0, 'mean': 80.0, 'std': 244.0, 'min': -73.0, '25%': -73.0, '50%': -55.0, '75%': 157.0, 'max': 728.0}
code/500/a-50: n = 32 (11 projectors, 6 birds); R2 = 0.144, Pearson r = -0.38, p = 0.032; with bird as a factor, latency coefficient -5.35 um/ms, p = 0.006
box19/500/b: n = 35 (12 projectors, 6 birds); R2 = 0.111, Pearson r = -0.33, p = 0.050; with bird as a factor, latency coefficient -3.79 um/ms, p = 0.018
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "code/500/a-50 " full.txt | head; sed -n '/--- \[45\]/,/seed +1000/p' full.txt | head -32; date -u
```

```
112:code/500/a-50                19             19     29
133:   code/500/a-50         29 19   -15.0 -42.0 26.0   True
134:   code/500/a-50         89 19   -15.0 -42.0 26.0   True
168:    code/500/a-50         60           35         18           15   True
169:    code/500/a-50         89           35         18           15   True
238:    code/500/a-50     claims   c 60% of 10     42% of 31      92% of 13       False
--- [45] ['claim:fig5-tutor-dips']
         reading baseline  dips  dip_projectors  dip_change_Hz  increases  up_change_Hz  counts_hold  rates_hold
  code/500/count        a     6               1           -6.0         50          34.2         True       False
  code/500/count        b     6               1           -6.4         50          33.8         True       False
  code/500/count        c     6               1           -9.3         50          34.3         True       False
  box20/100/mean        a     9               3           -3.7         51          29.3        False       False
  box20/100/mean        b     9               3           -3.8         51          29.1        False       False
  box20/100/mean        c     9               3           -2.8         51          28.6        False       False
   box20/100/max        a     3               0           -3.9         52          28.7        False       False
   box20/100/max        b     3               0            NaN         52           NaN        False       False
   box20/100/max        c     3               0           -1.0         52          27.9        False       False
gauss20/100/mean        a     8               2           -4.9         51          31.2        False       False
gauss20/100/mean        b     8               2           -5.0         51          31.0        False       False
gauss20/100/mean        c     8               2           -5.9         51          31.4        False       False
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 236,240p full.txt; grep -n "code/500/a-50 \+89\|code/500/a-50 \+claims" full.txt
```

```
--- [31] ['claim:fig3c-latencies-before-onset']
 claims   b  86% of 7     93% of 14      92% of 13       False
    code/500/a-50     claims   c 60% of 10     42% of 31      92% of 13       False
   code/500/a-100         89   a  75% of 4      89% of 9       88% of 8       False
   code/500/a-100         89   b  88% of 8     93% of 14      93% of 15       False
134:   code/500/a-50         89 19   -15.0 -42.0 26.0   True
169:    code/500/a-50         89           35         18           15   True
238:    code/500/a-50     claims   c 60% of 10     42% of 31      92% of 13       False
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nbsrc.py').read()
s=s.replace('''    seeds_s[k] = nif.run_tests("sing", RS, sing_cfgs[:2], seed("fig2e-projectors-song-locked") + k, n=N_UNIT, workers=4)''','''    seeds_s[k] = nif.run_tests("sing", RS, sing_cfgs[:3], seed("fig2e-projectors-song-locked") + k, n=N_UNIT, workers=4)''')
s=s.replace('''    print(f"seed +{k}, code/500/a-100, Bonferroni 89: {int(sel.sum())}, 0-25: {int(((lat>=0)&(lat<=25)).sum())}, before: {int((lat<0).sum())}")''','''    print(f"seed +{k}, code/500/a-100, Bonferroni 89: {int(sel.sum())}, 0-25: {int(((lat>=0)&(lat<=25)).sum())}, before: {int((lat<0).sum())}")
    d = seeds_s[k]; d = d[d.name == sing_cfgs[2]["name"]].set_index("row").loc[rows_n]
    sel = (d.p <= 0.05 / 60) & (d.latency >= -0.1) & (d.latency <= 0.025); lat = d[sel].latency * 1000
    print(f"seed +{k}, box19/500/b, Bonferroni 60: {int(sel.sum())}, 0-25: {int(((lat>=0)&(lat<=25)).sum())}, before: {int((lat<0).sum())}")''')
R={}
R["fig2e-projector-population-peak"]='''**Result: partially reproduced.** Under the code's reading the population peak of the 29 projectors is at -19 ms, as in the paper, but 610 of 5 x 10^6 shifted controls reach it (p about 1.2 x 10^-4; 102 to 133 of 10^6 under the five seeds). The claims header's four readings put the peak at -23 or -24 ms, outside -19 +- 1.9 ms, with 93 to 484 of 10^6 controls above it. The paper's code compares the peak with every bin of 1000 shuffles (499,000 values), and by that comparison none reaches it, which is the paper's p < 2 x 10^-6. The peak is significant, at a weaker level than the claim states under the comparison the criterion names.'''
R["fig2e-projectors-song-locked"]='''**Result: reproduced.** The code's reading finds 19 of the 29 projectors locked (Bonferroni 29 or 89), under all five seeds. Readings (b) with the code's smoothing or a 20-bin boxcar give 19 to 21; reading (a) with the claims header's smoothing gives 25 or 26, out of tolerance.'''
R["fig2e-projector-latencies"]='''**Result: reproduced.** Under the code's reading the 19 locked projectors peak from -42 to +26 ms, median -15 ms, within -45.1 to +27.5 ms and -16 +- 1.6 ms. Reading (b) with the code's smoothing also holds (21 units, -42 to +22 ms, median -17 ms); the other readings give medians of -18 to -27 ms.'''
R["figs2-nonidentified-population-peak"]='''**Result: reproduced.** Under the code's reading the population of the 60 non-identified units peaks at +15 ms and no control of 5 x 10^6 reaches it (none of 10^6 under the five seeds). The header's 20-bin boxcar readings also give +15 ms (with 0 or 7 of 10^6 controls above it); the Gaussian readings give +9 ms.'''
R["figs2-nonidentified-song-locked"]='''**Result: reproduced.** With the window -100 to +25 ms entering as reading (b), the code's 19-bin smoothing gives 36 significant units, 19 peaking 0 to 25 ms after onset and 17 before (Bonferroni 60 or 89), and a 20-bin boxcar on +-100 ms gives 35, 19 and 16. Reading (a) gives 36 to 42 significant units with 17 to 22 peaking after onset, and only 17 after onset under the code's smoothing, outside 19 +- 1.9. The code's own test (window -50 to +25 ms for every unit) gives 35, 18 and 15.'''
R["fig3-subsong-onset-bursts"]='''**Result: partially reproduced.** By the criterion's definition (50 dph or younger) there are 17 singing units, 6 of them projectors, not six; 10 are locked under the code's reading and 11 under the claims' readings, more than half. The spreadsheet's song stage label "subsong" marks exactly 6 units, 4 of them projectors, as the paper states, and 5 of them are locked. Whether the criterion's age rule is the paper's definition for this count is asked of a reader.'''
R["fig3c-latencies-before-onset"]='''**Result: reproduced.** Under the Gaussian readings with set (a), the locked projectors, 80% of 5, 80% of 10 and 89% or 90% of 9 or 10 units peak before onset in the three stages, all within tolerance (8 of 90 reading combinations). Under the code's reading and set (a) the subsong share is 75% of 4 (outside 80 +- 8). Set (c), all locked units, gives 41% to 48% in the protosyllable stage under every reading, as the claims file expected.'''
R["figs3-no-latency-position-correlation"]='''**Result: partially reproduced.** The selection of the paper's code gives 32 locked units (11 projectors, 6 birds) against the paper's 33, 11 and 6, and R2 = 0.144, within 0.15 +- 0.015. Both tests find a correlation: Pearson r = -0.38, p = 0.032, and with bird as a factor p = 0.006 for latency. The paper's own R2 over 33 units implies a Pearson p of about 0.03, so the R2 is reproduced and the absence of a significant correlation is not shown by either test.'''
R["methods-isolate-vs-raised"]='''**Result: not reproduced.** All eight numbers match: 17 of 21 and 37 of 68 units song-locked, 26 of 48 and 24 of 55 tutor-locked, mean latencies -21.2, -0.3, 14.3 and 10.3 ms. But the song-locked fraction differs between the groups (Fisher p = 0.040) and so do the song latencies (t-test p = 0.0063, Mann-Whitney p = 0.0031), under both readings. The tutoring measures do not differ (Fisher p = 0.33, t-test p = 0.50, Mann-Whitney p = 0.11).'''
R["fig4-singing-syllable-selectivity"]='''**Result: reproduced, resting on the selection of the paper's code.** The code's set, locked projectors whose song stage is "diff", is 8 units from 2 birds, and 6 of them pass the ANOVA at 0.05/8 with counts from -50 to +20 ms (and -50 to +25 ms). The criterion's readings give other sets: (a) 10 units from 4 birds, 7 pass; (b) 12 units from 4 birds, 9 pass.'''
R["fig4e-example-neuron-singing"]='''**Result: not reproduced.** No unit of the 8 has six labelled syllable types (bird 4202's song has five labels and none is H or M); the nearest F among them is 72.5 (row 17), outside 83.6 +- 8.36. The unit the paper's code plots for Fig. 4d,e (row 31) matches the paper: six types, F = 83.7, p = 1.8 x 10^-65, and M above H with t-test p = 8.2 x 10^-34. The spreadsheet marks row 31 as not a putative projector (antidromic hash only), so it is not among the 8. This is asked of a reader.'''
R["fig5g-tutoring-population-peak"]='''**Result: partially reproduced.** All 103 units peak at +14 ms and the 74 non-identified units at +15 ms, with no control of 5 x 10^6 above either. The 29 projectors peak at +2 ms, as the paper says, but 53,837 of 5 x 10^6 controls reach that peak (p about 0.011, 10,624 to 10,972 of 10^6 under the five seeds), short of the paper's p < 10^-4; by the code's comparison with every bin of 1000 shuffles, 12 of 499,000 values reach it (p about 2.4 x 10^-5).'''
R["fig5-tutor-locked-neurons"]='''**Result: reproduced.** The code's reading finds 50 of 103 units with elevated firing, 8 of them projectors, with a median latency of 13 ms (51 or 50 units, 8 projectors and 13 ms under the four other seeds). Two of the header's readings (20-bin boxcar, mean in the window) give 51, 8 and 13 ms.'''
R["fig5-tutor-dips"]='''**Result: partially reproduced.** The code's reading finds 6 units with a dip, one of them a projector, the paper's counts; under the other seeds 6, 7, 7 and 6. The rate changes do not match under any baseline: the dips average -6.0, -6.4 or -9.3 Hz (against -7 +- 0.7) and the increases +33.8 to +34.3 Hz (against +22 +- 2.2). The header's readings give 1 to 9 dips.'''
R["overlap-singing-and-tutoring"]='''**Result: partially reproduced.** All 24 units recorded in both contexts are found. Under the code's reading with the claim's own seed, 7 units are locked in both and 13 to singing only (row 23 misses the tutoring threshold); under the 20-bin boxcar mean readings, and under the code's reading with three of the four other seeds, the counts are the paper's 12, 8, 2 and 2. The singing latencies of the 8 then average 9.8 ms (within 9.6 +- 0.96) and the tutoring latencies 17.8 ms (boxcar readings) or 18.4 ms (code, other seeds), against 20.3 +- 2.03. The projector locked in both has singing latency -2 ms, as in the paper, and tutoring latency +13 ms, not +26.'''
R["figs4-no-offset-response"]='''**Result: partially reproduced.** Under the code's reading the population mean stays inside the p = 0.01 band 0 to 25 ms after the last syllable's offset (-0.133 to 0.170 within -0.170 to 0.362), so no modulation is found by the paper's test; three of the header's four readings dip just below their band (minimum -0.261 against -0.250). The count is 1 (row 54) under the claim's own seed and 2 (rows 54 and 93, the spreadsheet's two) under the four other seeds and under the Gaussian mean reading on +-100 ms; neither is a projector and both are tutor-locked.'''
R["fig6-tutoring-syllable-selectivity"]='''**Result: reproduced.** Of the 8 tutor-locked projectors, 6 pass the ANOVA at 0.05/8 with counts from -50 to +20 ms, and their F averages 13.9 (within 13 +- 1.3); the code's -25 to +25 ms window gives 6 and 13.5.'''
R["fig6d-example-neuron-tutoring"]='''**Result: partially reproduced.** The criterion picks row 60, the unit the paper's code plots for Fig. 6b-d: 351 syllables, as the paper says, P above S with t-test p = 9.5 x 10^-5 (the paper's bound p < 9.5 x 10^-5), and an ANOVA p far below 0.05/8. Its F is 14.4, not 8.5 +- 0.85; the -25 to +25 ms window gives 13.4.'''
import re
for cid, txt in R.items():
    tag=f'# %% tags=["claim:{cid}"]'
    i=s.index(tag)
    j=s.index('\n# %% [markdown]', i)
    s=s[:j]+'\n\n# %% [markdown]\n'+'\n'.join('# '+l for l in txt.split('\n'))+'\n'+s[j:]
open('nbsrc.py','w').write(s)
EOF
grep -c "Result:" nbsrc.py
```

```
18
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import nbformat
nb=nbformat.read('dev_full.ipynb',4)
for c in nb.cells:
  if 'claim:fig3c-latencies-before-onset' in c.metadata.get('tags',[]):
    t=''.join(o.get('text','') for o in c.outputs)
    print('\n'.join(l for l in t.splitlines()[:16]))
"
```

```
reading bonferroni set   subsong protosyllable multi-syllable  all_within
    code/500/a-50         89   a  75% of 4      89% of 9       83% of 6       False
    code/500/a-50         89   b  86% of 7     93% of 14      92% of 13       False
    code/500/a-50         89   c 60% of 10     42% of 31      92% of 13       False
    code/500/a-50     claims   a  75% of 4      89% of 9       83% of 6       False
    code/500/a-50     claims   b  86% of 7     93% of 14      92% of 13       False
    code/500/a-50     claims   c 60% of 10     42% of 31      92% of 13       False
   code/500/a-100         89   a  75% of 4      89% of 9       88% of 8       False
   code/500/a-100         89   b  88% of 8     93% of 14      93% of 15       False
   code/500/a-100         89   c 64% of 11     43% of 30      88% of 16       False
   code/500/a-100     claims   a  75% of 4      89% of 9       88% of 8       False
   code/500/a-100     claims   b  88% of 8     93% of 14      93% of 15       False
   code/500/a-100     claims   c 64% of 11     43% of 30      88% of 16       False
      box19/500/b         89   a 100% of 4     90% of 10       86% of 7       False
      box19/500/b         89   b 100% of 7     94% of 16      92% of 13       False
      box19/500/b         89   c 70% of 10     48% of 31      86% of 14       False
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nbsrc.py').read()
rep=[("Under the code's reading and set (a) the subsong share is 75% of 4 (outside 80 +- 8).","Under the code's reading and set (a) the shares are 75% of 4, 89% of 9 and 83% of 6: the protosyllable share is outside 79 +- 7.9."),
("Readings (b) with the code's smoothing or a 20-bin boxcar give 19 to 21; reading (a) with the claims header's smoothing gives 25 or 26, out of tolerance.","Readings (b) with the code's smoothing or a 20-bin boxcar give 19 to 21 and with a Gaussian 22; reading (a) with the claims header's smoothing gives 25 or 26, out of tolerance."),
("No unit of the 8 has six labelled syllable types (bird 4202's song has five labels and none is H or M); the nearest F among them is 72.5 (row 17), outside 83.6 +- 8.36.","No unit of the 8 has six labelled syllable types (they have five or two); the nearest F among them is 72.5 (row 17, types O, Y, L, G and B, none H or M), outside 83.6 +- 8.36."),
("under the 20-bin boxcar mean readings, and under the code's reading with three of the four other seeds, the counts are the paper's 12, 8, 2 and 2.","under the four mean-in-window readings, and under the code's reading with three of the four other seeds, the counts are the paper's 12, 8, 2 and 2."),
("and the tutoring latencies 17.8 ms (boxcar readings) or 18.4 ms (code, other seeds), against 20.3 +- 2.03.","and the tutoring latencies 17.8 ms (boxcar), 13.8 ms (Gaussian) or 18.4 ms (code, other seeds), against 20.3 +- 2.03, so the code's reading under those three seeds meets every value (18.4 is inside 18.27 to 22.33)."),
]
for a,b in rep:
    assert a in s, a[:50]; s=s.replace(a,b)
summary='''# %% [markdown]
# ## Summary
#
# | Claim | Outcome |
# |---|---|
# | fig2e-projector-population-peak | partially reproduced: peak at -19 ms, but 610 of 5 x 10^6 controls reach it |
# | fig2e-projectors-song-locked | reproduced: 19 of 29 |
# | fig2e-projector-latencies | reproduced: -42 to +26 ms, median -15 ms |
# | figs2-nonidentified-population-peak | reproduced: +15 ms, no control above it |
# | figs2-nonidentified-song-locked | reproduced under reading (b): 36, 19 and 17 (35, 19, 16 with a 20-bin boxcar) |
# | fig3-subsong-onset-bursts | partially reproduced: 17 units at 50 dph or younger; 6 (4 projectors) by the stage label |
# | fig3c-latencies-before-onset | reproduced under the Gaussian readings, set (a): 80%, 80%, 89 to 90% |
# | fig3cd-nif-earlier-tighter-than-hvc | blocked (too large): the HVC recordings of CRCNS am-3 were not processed |
# | figs3-no-latency-position-correlation | partially reproduced: R2 = 0.144, but both tests find a correlation |
# | methods-isolate-vs-raised | not reproduced: every number matches, but the groups differ in song locking and latency |
# | fig4-singing-syllable-selectivity | reproduced on the code's selection: 6 of 8 from 2 birds |
# | fig4e-example-neuron-singing | not reproduced as the criterion selects; the unit the code plots (row 31) matches exactly |
# | fig5g-tutoring-population-peak | partially reproduced: 14, 2 and 15 ms; the projector peak at p about 0.011 |
# | fig5-tutor-locked-neurons | reproduced: 50, 8 projectors, 13 ms |
# | fig5-tutor-dips | partially reproduced: 6 dips, 1 projector; rate changes differ |
# | overlap-singing-and-tutoring | partially reproduced: counts match under several readings; tutoring mean 17.8 ms |
# | figs4-no-offset-response | partially reproduced: no population modulation; 1 unit under the own seed, 2 under the others |
# | fig6-tutoring-syllable-selectivity | reproduced: 6 of 8, mean F 13.9 |
# | fig6d-example-neuron-tutoring | partially reproduced: 351 syllables, P above S; F 14.4 against 8.5 |
# | four model claims (Figs. 7 to 9) | blocked (not runnable): MATLAB simulations of Supplementary Code 1, not run |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# How the analysis differs from the paper's. Every method the claims file leaves open is taken
# from the paper's analysis code in the data set (`CalculatingSignificanceNeuronByNeuron.m`,
# `PSTH_elm.m`, `Figure2_revised.m` to `Figure6_revised.m`), and the claims file's own readings are
# run beside it. The controls are drawn in Python, not MATLAB, so p-values near a threshold can
# differ: 3 of 192 unit tests disagree with the authors' own results in the spreadsheet (rows 23,
# 175 and 188, all within a factor of 2.5 of the threshold). Per-unit tests use 10,000 controls
# in place of the code's adaptive count. Population tests compare the peak with each control's
# peak, as the claims file says; the paper's code compares it with every bin of every control,
# shown as a variant.
#
# What was found about the data set. Its units, counts and the authors' per-unit results agree
# with the paper (89 and 103 single units, 29 projectors each, 24 in both contexts, 20 birds). The
# spreadsheet lacks the columns `SONG_INCLUDE_KS` and `TUTOR_INCLUDE_KS` that the figure code for
# Figs. 2e and 3c selects on, so those scripts cannot run as posted. Five `analysis.mat` files are
# in MATLAB 7.3 format, each beside an undocumented `analysis_old.mat`. Row 311 has 24 neural files
# for 12 audio files. The rows from the second rig (246 on) have no histology positions, and rows of
# bird 6540 have no song stage label. The example neuron of Fig. 4d,e (row 31) is marked as not a
# putative projector in the spreadsheet, while the paper calls it an NIfHVC neuron.

# %%'''
a=s.index('# %% [markdown]\n# ## Summary')
b=s.index('\n# %%\n', a)
s=s[:a]+summary+s[b+len('\n# %%'):]
open('nbsrc.py','w').write(s)
EOF
tail -5 nbsrc.py; . dev/bin/activate && python mk.py nbsrc.py ~/work/encore-registry/encore-registry/entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb && python mk.py nbsrc.py dev2.ipynb dev && date -u
```

```
# bird 6540 have no song stage label. The example neuron of Fig. 4d,e (row 31) is marked as not a
# putative projector in the spreadsheet, while the paper calls it an NIfHVC neuron.

# %%
print(f"notebook ran in {(time.time() - T0)/60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB")
Mon Dec 14 15:28:17 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nbsrc.py').read()
rep=[("differ: 3 of 192 unit tests disagree with the authors' own results in the spreadsheet (rows 23,\n# 175 and 188, all within a factor of 2.5 of the threshold).","differ: 3 of 192 unit tests disagree with the authors' own results in the spreadsheet (rows 23,\n# 175 and 188; the two singing ones have p = 0.0014 and 0.0005 against a threshold of 0.00056)."),
("The rows from the second rig (246 on) have no histology positions, and rows of\n# bird 6540 have no song stage label.","The rows from the second rig (246 on) have no histology positions, and 8 singing\n# units have no song stage label.")]
for a,b in rep:
    assert a in s, a[:50]; s=s.replace(a,b)
open('nbsrc.py','w').write(s)
EOF
. dev/bin/activate && python mk.py nbsrc.py ~/work/encore-registry/encore-registry/entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb && cd ~/work/encore-registry/encore-registry && . $TMPDIR/tools/bin/activate && python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -15
```

```
error: entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb: neither the notebook nor a helper names version unversioned of dataset am-4, which entry.yaml pins
1 error(s)
```

**Agent calls Bash**

```bash
grep -n "names version\|def _names_dataset\|unversioned" tools/entry.py | head
```

```
247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
```

**Agent calls Bash**

```bash
sed -n 215,250p tools/entry.py
```

```
name = re.split(r"[=<>!~\[ ;]", line.strip(), maxsplit=1)[0].lower().replace("_", "-")
            if name and not name.startswith("#") and name not in pinned:
                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")

    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
    used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
            if not v:
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
[... 16 more lines not kept]
```

**Agent**

Add a dataset/version constant in the helper.

**Agent calls Bash**

```bash
cd entries/mackevicius-2020 && python3 - <<'EOF'
s=open('nif.py').read()
s=s.replace('''URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/"''','''DATASET = "crcns:am-4/unversioned"     # CRCNS data sets are not versioned; data.tar.gz MD5 c3b518f1afbf380800b607ca35ba0726
URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/"''')
open('nif.py','w').write(s)
EOF
cd ../.. && . $TMPDIR/tools/bin/activate && python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -5; date -u
```

```
0 error(s)
Mon Dec 14 15:28:42 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/tools/bin/activate && time python tools/entry.py all entries/mackevicius-2020 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-mackevicius-2020 in executed/mackevicius-2020/.venv/share/jupyter/kernels/registry-mackevicius-2020
0 error(s)
pass  reproduce_mackevicius_2020.ipynb  (2549 s)

real	42m37.739s
user	79m7.820s
sys	9m45.971s
Mon Dec 14 16:11:22 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' > exec.txt
import nbformat
nb=nbformat.read('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print(f"--- [{c.metadata.get('tags','')}]")
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[-8000:])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
grep -n "ERROR\|members read\|seed +\|notebook ran" exec.txt | head -40; diff <(grep -v "s)$\|in [0-9]* s\|since start\|^(" full.txt | sed 's/--- \[[0-9]*\] //') <(grep -v "s)$\|in [0-9]* s\|since start\|^(" exec.txt | sed 's/--- //') | head -60
```

```
11:18816 members read in 895 s; kept 317 small files
131:seed +1000: code reading, projectors locked (Bonferroni 29) 19, (89) 19
132:seed +2000: code reading, projectors locked (Bonferroni 29) 19, (89) 19
133:seed +3000: code reading, projectors locked (Bonferroni 29) 19, (89) 19
134:seed +4000: code reading, projectors locked (Bonferroni 29) 19, (89) 19
207:seed +1000, code/500/a-100, Bonferroni 89: 35, 0-25: 17, before: 16
208:seed +1000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
209:seed +2000, code/500/a-100, Bonferroni 89: 35, 0-25: 17, before: 16
210:seed +2000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
211:seed +3000, code/500/a-100, Bonferroni 89: 35, 0-25: 17, before: 15
212:seed +3000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
213:seed +4000, code/500/a-100, Bonferroni 89: 36, 0-25: 17, before: 16
214:seed +4000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
439:seed +1000: code reading 51 elevated, 8 projectors, median latency 13 ms
440:seed +2000: code reading 51 elevated, 8 projectors, median latency 13 ms
441:seed +3000: code reading 50 elevated, 8 projectors, median latency 13 ms
442:seed +4000: code reading 51 elevated, 8 projectors, median latency 13 ms
476:seed +1000: code reading 6 dips, 1 projectors
477:seed +2000: code reading 7 dips, 1 projectors
478:seed +3000: code reading 7 dips, 1 projectors
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && diff <(grep -v "s)$\|in [0-9]* s\|since start\|^(\|^--- \|^\[\]$\|^$\|peak memory\|notebook ran" full.txt) <(grep -v "s)$\|in [0-9]* s\|since start\|^(\|^--- \|^\[\]$\|^$\|peak memory\|notebook ran\|^[0-9]* [0-9]* data/\|^0 1 data" exec.txt) | head -40
```

```
161a162
> seed +1000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
162a164
> seed +2000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
163a166
> seed +3000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
164a168
> seed +4000, box19/500/b, Bonferroni 60: 36, 0-25: 19, before: 17
488c492
< /tmp/claude-1001/nif.py:416: RuntimeWarning: invalid value encountered in divide
---
> entries/mackevicius-2020/nif.py:417: RuntimeWarning: invalid value encountered in divide
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
def show(d,ind=0,depth=0):
  if depth>3: return
  for k,v in d.get('properties',{}).items():
    print(' '*ind+k, v.get('type',''), v.get('enum',''), ('REQ' if k in d.get('required',[]) else ''))
    if v.get('type')=='object': show(v,ind+2,depth+1)
    if v.get('type')=='array' and isinstance(v.get('items'),dict): show(v['items'],ind+2,depth+1)
show(s)
print(s.get('required'))
" | head -120; sed -n '/^findings:/,$p' attempts/fouke-2025-01.yaml | head -40
```

```
schema_version   REQ
id string  REQ
datasets array  REQ
  archive string  REQ
  id string  REQ
  version string  REQ
  modified string  
  doi string  
  relation  ['primary', 'reuses'] REQ
missing_datasets array  
  archive string  
  id string  
  name string  
  why string  REQ
paper string  REQ
date string  REQ
entry string  
deprecated object  
  date string  REQ
  reason string  REQ
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
s=open('nbsrc.py').read()
anchor='''# %% [markdown]
# Duplicates.'''
add='''# %% [markdown]
# Problems in the data, one cell each.

# %% tags=["finding-missing-selection-columns"]
need = {"Figure2_revised.m and Figure3_revised.m": ["SONG_INCLUDE_KS", "SONG_LOCKED"], "CalculatingSignificanceNeuronByNeuron.m": ["maybe Syl selective?"],
        "Figure3_revised.m (tutoring)": ["TUTOR_INCLUDE_KS"]}
for script, cols in need.items():
    print(script, {c: c in tab.columns for c in cols})

# %% tags=["finding-annotation-formats"]
for r in v73:
    k = f"data/{folders[r]}/analysis.mat"
    print(r, folders[r], "| analysis.mat header:", keep[k][:20], "| analysis_old.mat present:", k.replace("analysis.mat", "analysis_old.mat") in keep)

# %% tags=["finding-row311-files"]
print(ff.loc[ff.row == 311, ["Audio", "Neural", "dbase_files"]])
print(sorted(n.split("/")[-1] for n, size, i in members if "/row311_" in n and "/Neural_" in n)[:6])

# %% tags=["finding-no-histology-second-rig"]
r2 = tab[(tab.row >= 246) & (tab.SING | tab.TUT)]
print(len(r2), "analysed units in rows 246 on;", r2["[D_E1, D_E2, D_E3]"].value_counts().to_dict(), r2["hist. confidence"].value_counts().to_dict())

# %% tags=["finding-example-unit-not-projector"]
print(tab.loc[31, ["bird", "age", "singing?", "Put Proj?", "hash? (2  = unit)", "latency (ms)", "LatJitt (us)", "ctest?", "song syl names"]].to_dict())
print("folder name:", folders[31])

'''
s=s.replace(anchor, add+anchor)
open('nbsrc.py','w').write(s)
EOF
. dev/bin/activate && python mk.py nbsrc.py dev3.ipynb dev fast && python - <<'EOF'
# quick test of the new cells only, using cached data
import nbformat, pickle
nb=nbformat.read('dev3.ipynb',4)
cells=[c for c in nb.cells if c.cell_type=='code']
src="\n".join(cells[i].source for i in range(0,4))
src=src.replace("import nif","import nif")
import os
g={}
exec(compile(src,'x','exec'),g)
for c in cells:
    if any(t.startswith('finding-') for t in c.metadata.get('tags',[])):
        print('##',c.metadata['tags']); exec(c.source,g)
EOF
```

```
18816 members read in 0 s; kept 317 small files
310 spreadsheet rows, 310 unit folders, 310 units parsed
top-level files: ['data/NIfPaperDataScript.m', 'data/NIfUnits1.xlsx'] ; unit folders: 310
file kinds per folder (totals): {'analysis': 315, 'Audio': 9088, 'Neural': 9100}
folders where Audio, Neural and dbase file counts differ:
                                               analysis  Audio  Neural  row  dbase_files
row311_6540_2016-02-19-NIf_s528_s_50dph_CTEST         1     12      24  311           12
total size of raw traces (GB): 18.05
analysis.mat files in MATLAB 7.3 (HDF5) format, rows: [21, 26, 243, 288, 309] ; folders with an extra analysis_old.mat: [21, 26, 243, 288, 309]
folders whose bird, age or singing flag disagrees with the spreadsheet: []
sampling rate (Hz): min 39999.99999979221 max 40000.00000052468
singing units 89 (29 projectors) from 13 birds, age 44 to 92 dph
tutoring units 103 (29 projectors) from 14 birds, age 41 to 67 dph
both: 24 units (10 projectors); all: 168 units from 20 birds
units per bird (singing, tutoring):
bird     4032  4108  4202  4238  4327  4358  4484  4503  4620  4636  5182  5183  5223  5476  5530  5564  5614  5709  5739  6006  6293  6330  6443  6540
sing        0     0    13     0     0     0     0     0     0     0     1     0     4     0     5     2     5    13    25     2     3     5     4     7
tut         2     5    14     9     0     0     1     4     1     0     2     0     0     6     0     0     0     2     7     4     2     0     0    44
isolate     1     1     1     1     1     1     1     1     1     1     1     1     0     1     1     0     0     0     0     1     0     0     0     0
song stage labels of singing units: {'protosyllable': 37, 'diff': 27, 'motif': 11, 'none': 8, 'subsong': 6}
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python mk.py nbsrc.py ~/work/encore-registry/encore-registry/entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb && cd ~/work/encore-registry/encore-registry && . $TMPDIR/tools/bin/activate && date -u && python tools/entry.py all entries/mackevicius-2020 2>&1 | tail -4; date -u
```

```
Mon Dec 14 16:12:04 UTC 2026
Installed kernelspec registry-mackevicius-2020 in executed/mackevicius-2020/.venv/share/jupyter/kernels/registry-mackevicius-2020
0 error(s)
pass  reproduce_mackevicius_2020.ipynb  (2667 s)
Mon Dec 14 16:56:42 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' > exec2.txt
import nbformat
nb=nbformat.read('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print(f"--- {c.metadata.get('tags','')}")
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[-8000:])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
diff <(grep -v "s)$\|in [0-9]* s\|since start\|^(\|^--- \|^\[\]$\|^$\|peak memory\|notebook ran\|^[0-9]* [0-9]* data/\|^0 [0-9]* data\|RuntimeWarning" exec.txt) <(grep -v "s)$\|in [0-9]* s\|since start\|^(\|^--- \|^\[\]$\|^$\|peak memory\|notebook ran\|^[0-9]* [0-9]* data/\|^0 [0-9]* data\|RuntimeWarning" exec2.txt) | head; grep "notebook ran\|ERROR" exec2.txt
```

```
23a24,37
> Figure2_revised.m and Figure3_revised.m {'SONG_INCLUDE_KS': False, 'SONG_LOCKED': True}
> CalculatingSignificanceNeuronByNeuron.m {'maybe Syl selective?': False}
> Figure3_revised.m (tutoring) {'TUTOR_INCLUDE_KS': False}
> 21 row21_4202_2013-12-02-NIf_s340_s_t_51dph_putproj | analysis.mat header: b'MATLAB 7.3 MAT-file,' | analysis_old.mat present: True
> 26 row26_4202_2013-12-18-NIf_s408_s_t_67dph_putproj | analysis.mat header: b'MATLAB 7.3 MAT-file,' | analysis_old.mat present: True
> 243 row243_6293_2015-11-01-NIf_s576_s_t_49dph_putproj_CTEST | analysis.mat header: b'MATLAB 7.3 MAT-file,' | analysis_old.mat present: True
> 288 row288_6540_2016-02-15-NIf_s50_t_46dph_putproj_CTEST | analysis.mat header: b'MATLAB 7.3 MAT-file,' | analysis_old.mat present: True
> 309 row309_6540_2016-02-18-NIf_s91_t_49dph_putproj_CTEST | analysis.mat header: b'MATLAB 7.3 MAT-file,' | analysis_old.mat present: True
>                                                Audio  Neural  dbase_files
notebook ran in 44.4 min; peak memory 0.70 GB
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "questions/mackevicius-2020.yaml",
 "content": "# Questions from attempt mackevicius-2020-01 (author, 2026-12-14) about the claims file\n# claims/mackevicius-2020.yaml. Each is asked under docs/protocol.md, \"Author\", step 1.6. The\n# attempt applied the criteria as written and showed the paper's reading as a variant.\ndataset: crcns:am-4\npaper: doi:10.1038/s41467-020-18732-x\nquestions:\n- claim: fig3-subsong-onset-bursts\n  asked: 2026-12-14\n  question: The criterion defines subsong for this count as singing at 50 dph or younger, from the\n    Fig. 3c legend. The sentence that gives the count of six neurons does not define subsong by\n    age, and the Fig. 3c legend's age bins are for the latency histogram. Should the count of six\n    use the song stage the paper assigns to each recording (the Results' \"subsong, the earliest\n    stage of vocal development\") in place of the age rule?\n  passage: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 3, \"we\n    recorded six NIf neurons (including four NIf HVC neurons) during subsong\"; Fig. 3c legend,\n    \"subsong (50 dph or younger), protosyllable (51-59 dph), and multi-syllable (60 dph or older)\n    stages\".\n  why: By age there are 17 singing units at 50 dph or younger (6 projectors), so the count fails and\n    the claim is partially reproduced. By the data set's song stage label there are exactly 6 units,\n    4 of them projectors, and 5 are locked, which would reproduce the claim.\n- claim: fig4e-example-neuron-singing\n  asked: 2026-12-14\n  question: The criterion looks for the example among the 8 neurons of Fig. 4f. The Fig. 4d,e\n    legend says only \"an example NIfHVC neuron\", and the paper's figure code (Figure4_revised.m,\n    in the data set's code.zip) plots row 31 for Fig. 4d,e, a unit with six labelled syllable\n    types that is not among the 8. Should the example be the unit the paper's code names?\n  passage: Figure 4d,e legend, \"A one-way ANOVA was run to assess whether different syllable types\n    had significantly different mean spike counts (F = 83.6; p = 2 x 10-65)\"; Figure4_revised.m,\n    rowstr = 'row31_4202_2013-12-02-NIf_s325_s_51dph'.\n  why: None of the 8 has six labelled types and the nearest F among them is 72.5, so the claim is\n    not reproduced as written. Row 31 gives F = 83.7, p = 1.8 x 10^-65 and M above H with t-test\n    p = 8.2 x 10^-34, the paper's values, which would reproduce it.\n- claim: fig2e-projector-population-peak\n  asked: 2026-12-14\n  question: The claims header compares the population peak with each control's peak. The paper\n    says the peak \"exceeded all 5 x 10^6 random controls; here p-values are stated as p < 2 x\n    10^-6\", but 1 in 5 x 10^6 is 2 x 10^-7; 2 x 10^-6 is 1 in 5 x 10^5. The paper's figure code\n    (Figure5_revised.m) compares the peak with every bin of 1000 shuffled population averages, about\n    5 x 10^5 values. Should the criterion accept that comparison (the peak against every control\n    value) as the paper's test? The same question bears on fig5g-tutoring-population-peak.\n  passage: Methods, Analysis of neural data, \"In several cases, the peak exceeded all 5 x 10 6\n    random controls; here p-values are stated as p < 2 x 10 -6\"; \"Random controls are also used to\n    assess the p-value of the peak population response\".\n  why: Against each control's peak, 610 of 5 x 10^6 controls reach the projectors' singing peak\n    (p about 1.2 x 10^-4) and 53,837 reach the projectors' tutoring peak (p about 0.011), so both\n    claims are partially reproduced. Against every control value, none of 499,000 reaches the\n    singing peak (p < 2 x 10^-6) and 12 reach the tutoring peak (p about 2.4 x 10^-5 < 10^-4),\n    which would reproduce both.\n"
}
```

```
File created successfully at: questions/mackevicius-2020.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "content": "schema_version: 3\nid: mackevicius-2020-01\ndatasets:\n- archive: crcns\n  id: am-4\n  version: unversioned\n  doi: 10.6080/K0GQ6W0K\n  relation: primary\npaper: doi:10.1038/s41467-020-18732-x\ndate: 2026-12-14\nentry: mackevicius-2020\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49299134088\ninputs:\n- what: The paper's analysis and figure code (CalculatingSignificanceNeuronByNeuron.m, PSTH_elm.m,\n    analyzeRow.m, Figure2_revised.m to Figure6_revised.m, NIfFig3_supp_position_revised.m), read\n    for method details the claims file leaves open; not executed. It is part of the data set, file\n    code.zip (MD5 d54e945f85337f120b43a5316b4aa066).\n  source: CRCNS am-4, doi 10.6080/K0GQ6W0K, am-4/live/code.zip\noutcomes:\n- claim: fig2e-projector-population-peak\n  outcome: partially_reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig2e-projector-population-peak\n  measured: -19\n  seed_sensitive: false\n  notes: Under the code's reading (19-bin boxcar, +-500 ms PSTHs z-scored on bins outside +-100\n    ms) the population mean of the 29 projectors peaks at -19 ms, but 610 of 5 x 10^6 controls\n    reach the peak (p about 1.2 x 10^-4); under the five seeds 102 to 133 of 10^6. The claims\n    header's four readings peak at -23 or -24 ms with 93 to 484 of 10^6 controls above. The\n    paper's code compares the peak with every bin of 1000 shuffles; by that comparison none of\n    499,000 values reaches it, matching p < 2 x 10^-6. The peak is significant at a weaker level\n    than stated under the comparison the criterion names. Per bird the peak ranges from -65 to -4\n    ms. Asked of a reader (questions/mackevicius-2020.yaml).\n  deviations:\n  - Smoothing, PSTH extent and z-score baseline from the paper's code (Figure2_revised.m,\n    smoothwin = 19, rasterRange [-.5 .5], indBaseline outside +-100 ms); the claims header's four\n    readings are shown too.\n  - The code's pooled comparison and full-range circular shifts (Figure5_revised.m) are shown as a\n    variant, not used for the outcome.\n- claim: fig2e-projectors-song-locked\n  outcome: reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig2e-projectors-song-locked\n  measured: 19\n  notes: The code's test (unsmoothed PSTH maximum over -50 to +25 ms against 10,000 controls\n    shifted by up to +-100 ms within +-500 ms) finds 19 of 29 projectors locked at Bonferroni 29\n    and 89, under all five seeds. Reading (b) gives 19 to 22 depending on smoothing; reading (a)\n    with the header's smoothing gives 25 or 26. With every selected syllable or every segment, 20\n    or 21. By bird, 0 of 2 to 7 of 8 locked.\n  deviations:\n  - The test statistic (unsmoothed PSTH peak strictly inside -50 to +25 ms), the syllables (selected\n    and labelled with the row's song syllable names) and the +-500 ms wrap are from\n    CalculatingSignificanceNeuronByNeuron.m and PSTH_elm.m.\n  - Controls are 10,000 per unit (claims header) in place of the code's adaptive count; shifts are\n    drawn by numpy, not MATLAB.\n  - All 89 singing units share one generator family, seeded from this claim's key; figs2 and the\n    claims that depend on locking use the same draws.\n- claim: fig2e-projector-latencies\n  outcome: reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig2e-projector-latencies\n  measured:\n  - -15\n  - -42\n  - 26\n  notes: Under the code's reading the 19 locked projectors peak from -42 to +26 ms, median -15 ms,\n    within -45.1 to +27.5 ms and -16 +- 1.6 ms. Reading (b) with the code's smoothing also holds\n    (21 units, -42 to +22 ms, median -17). Other readings give medians of -18 to -27 ms.\n  deviations:\n  - Latency from a 19-bin boxcar on 1 ms bins (the code's smooth(PSTH,19)), the claims header's\n    readings shown too.\n- claim: figs2-nonidentified-population-peak\n  outcome: reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:figs2-nonidentified-population-peak\n  measured: 15\n  notes: Under the code's reading the 60 non-identified units peak at +15 ms with none of 5 x 10^6\n    controls above (none of 10^6 under the five seeds). The 20-bin boxcar readings also give +15 ms\n    (0 or 7 of 10^6 controls above); the Gaussian readings give +9 ms.\n  deviations:\n  - Readings as in fig2e-projector-population-peak.\n- claim: figs2-nonidentified-song-locked\n  outcome: reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:figs2-nonidentified-song-locked\n  measured:\n  - 36\n  - 19\n  - 17\n  notes: With the window -100 to +25 ms entering as reading (b), the code's smoothing gives 36\n    significant units, 19 peaking 0 to 25 ms after onset and 17 before (Bonferroni 60 or 89), the\n    same under all five seeds; a 20-bin boxcar on +-100 ms gives 35, 19 and 16. Reading (a) gives\n    36 to 42 units with 17 to 22 after onset; under the code's smoothing 17 after onset, outside\n    tolerance. The code itself tests every unit over -50 to +25 ms, which gives 35, 18 and 15.\n  deviations:\n  - The code applies one window (-50 to +25 ms) to all units; the claim's -100 to +25 ms window is\n    applied as the criterion says, with the code's other choices.\n  - Draws shared with fig2e-projectors-song-locked (one generator family for all singing units).\n- claim: fig3-subsong-onset-bursts\n  outcome: partially_reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig3-subsong-onset-bursts\n  measured: 17\n  notes: By the criterion's rule (50 dph or younger) 17 singing units, 6 of them projectors, were\n    recorded, not six; 10 are locked under the code's reading and 11 under the claims' readings,\n    more than half. The spreadsheet's song stage label \"subsong\" marks exactly 6 units, 4 of them\n    projectors, as the paper states; 5 of them are locked (two of these are 57 dph). Asked of a\n    reader whether the count should use the stage label.\n  deviations:\n  - Locking under the code's reading and under the readings of the two claims named in the\n    criterion.\n- claim: fig3c-latencies-before-onset\n  outcome: reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig3c-latencies-before-onset\n  measured:\n  - 80\n  - 80\n  - 90\n  notes: Under the Gaussian readings with set (a), the locked projectors, 80% of 5, 80% of 10 and\n    89% or 90% of 9 or 10 units peak before onset in the three age stages, within tolerance (8 of\n    90 reading combinations). Under the code's reading and set (a) the shares are 75% of 4, 89% of\n    9 and 83% of 6, the protosyllable share outside 79 +- 7.9. Set (b) gives 86% to 100% and set\n    (c) 41% to 48% in the protosyllable stage under every reading.\n  deviations:\n  - The outcome rests on the Gaussian smoothing reading of the claims header (sigma 4 bins, a\n    standard choice), not on the code's 19-bin boxcar, under which the claim does not hold.\n- claim: fig3cd-nif-earlier-tighter-than-hvc\n  outcome: blocked\n  blocked_by: too_large\n  notes: The HVC latencies come from Okubo et al. 2015 (ref. 40). The public CRCNS data set am-3\n    holds those recordings, about 50 GB of per-bird tar.gz files, with neuron lists but no\n    latencies or song stages by syllable duration. Computing them needs streaming all of it and the\n    HVC paper's own latency and staging methods; the five-hour run (a 45-minute notebook on am-4\n    already) left no time for this. The NIf side is computed in fig3c-latencies-before-onset.\n- claim: figs3-no-latency-position-correlation\n  outcome: partially_reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:figs3-no-latency-position-correlation\n  measured: 0.144\n  notes: The selection of NIfFig3_supp_position_revised.m (locked singing units, 70 dph or younger,\n    histology confidence 1 for their electrode) gives 32 units, 11 projectors, 6 birds, against the\n    paper's 33, 11 and 6, and R2 = 0.144. Both tests find a correlation, Pearson r = -0.38 (p =\n    0.032) and, with bird as a factor, p = 0.006 for latency. The paper's own R2 over 33 units\n    implies a Pearson p of about 0.03. The R2 is reproduced; the absence of a significant\n    correlation is not shown by either test. With reading (b) locking, 35 units and R2 = 0.111.\n  deviations:\n  - Selection and position (the electrode's entry of D_E) from NIfFig3_supp_position_revised.m;\n    latencies are this attempt's, not the spreadsheet's SONGLAT.\n- claim: methods-isolate-vs-raised\n  outcome: not_reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:methods-isolate-vs-raised\n  measured:\n  - 17\n  - 37\n  - 26\n  - 24\n  - -21.2\n  - -0.3\n  - 14.3\n  - 10.3\n  notes: Every number matches (17/21, 37/68, 26/48, 24/55; mean latencies -21.2 +- 18.1, -0.3 +-\n    27.5, 14.3 +- 7.0 and 10.3 +- 29.3 ms; medians -29, 14, 14.5 and 9.5). The groups differ in the\n    song-locked fraction (Fisher odds ratio 3.56, p = 0.040) and in song latency (t-test p =\n    0.0063, Mann-Whitney p = 0.0031), so the absence of a difference is not reproduced under either\n    reading. The tutoring measures do not differ (Fisher p = 0.33, t-test p = 0.50, Mann-Whitney p\n    = 0.11). Isolate status is the spreadsheet's isolate column.\n  deviations:\n  - Locking under the code's readings (Bonferroni 89 singing, 103 tutoring).\n- claim: fig4-singing-syllable-selectivity\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig4-singing-syllable-selectivity\n  measured: 6\n  notes: The code's set (Figure4_revised.m, locked projectors whose song stage is \"diff\") is 8 units\n    from 2 birds, the paper's count, and 6 pass the ANOVA at 0.05/8 with counts from -50 to +20 ms\n    (also -50 to +25 ms). The criterion's readings give other sets, (a) 10 units from 4 birds with\n    7 passing and (b) 12 units from 4 birds with 9 passing.\n  deviations:\n  - The set is taken from the paper's code (ThisDataset = 'SINGING&HASH&SINGLEUNIT&DIFF&SONGSIG&PUTPROJ'),\n    the only reading that gives 8 neurons from two birds, which the criterion prefers; this is an\n    assumption, since the criterion names readings (a) and (b) only.\n- claim: fig4e-example-neuron-singing\n  outcome: not_reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig4e-example-neuron-singing\n  measured: 72.5\n  notes: No unit of the 8 has six labelled syllable types (they have five or two). The nearest F\n    among them is 72.5 (row 17, types O, Y, L, G and B), outside 83.6 +- 8.36. The unit the paper's\n    code plots for Fig. 4d,e (row 31, Figure4_revised.m) has six types, F = 83.7, p = 1.8 x 10^-65,\n    and M above H with t-test p = 8.2 x 10^-34, matching the paper; the spreadsheet marks it as not\n    a putative projector, so it is not among the 8. Asked of a reader.\n- claim: fig5g-tutoring-population-peak\n  outcome: partially_reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig5g-tutoring-population-peak\n  measured:\n  - 14\n  - 2\n  - 15\n  notes: All 103 units peak at +14 ms and the 74 non-identified at +15 ms, with no control of 5 x\n    10^6 above either. The 29 projectors peak at +2 ms, but 53,837 of 5 x 10^6 controls reach the\n    peak (p about 0.011; 10,624 to 10,972 of 10^6 under the five seeds), short of p < 10^-4. By\n    the code's comparison with every bin of 1000 shuffles, 12 of 499,000 values reach it (p about\n    2.4 x 10^-5). The header's readings put the peaks at 12 or 13, 2 or 4 and 12 or 15 ms. Asked of\n    a reader with fig2e-projector-population-peak.\n  deviations:\n  - Readings as in fig2e-projector-population-peak.\n- claim: fig5-tutor-locked-neurons\n  outcome: reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig5-tutor-locked-neurons\n  measured:\n  - 50\n  - 8\n  - 13\n  notes: The code's test (spikes in 0 to 25 ms per syllable against 10,000 shifted controls,\n    Bonferroni 103) finds 50 units, 8 projectors, median latency 13 ms; 50 or 51, 8 and 13 ms under\n    the other seeds. The 20-bin boxcar mean readings give 51, 8 and 13 ms; the Gaussian readings a\n    median of 12 ms. With every selected syllable 53, 9 and 14 ms. The spreadsheet's TUTONSIG\n    has 51; the one unit that differs (row 23) is near the threshold.\n  deviations:\n  - The test statistic is the code's spike count in [0, 25] ms (CalculatingSignificanceNeuronByNeuron.m);\n    the header's mean and maximum readings are shown too.\n  - All 103 tutoring units share one generator family seeded from this claim's key; the dips use\n    the same draws.\n- claim: fig5-tutor-dips\n  outcome: partially_reproduced\n  seed_sensitive: true\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig5-tutor-dips\n  measured:\n  - 6\n  - 1\n  - -6.0\n  - 34.2\n  notes: The code's reading finds 6 units with a dip, 1 of them a projector (the spreadsheet's six);\n    under the four other seeds 6, 7, 7 and 6. No baseline reading gives the rate changes; the dips\n    average -6.0, -6.4 or -9.3 Hz (readings a, b, c) and the increases +33.8 to +34.3 Hz. The\n    header's readings give 1 to 9 dips.\n- claim: overlap-singing-and-tutoring\n  outcome: partially_reproduced\n  seed_sensitive: true\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:overlap-singing-and-tutoring\n  measured:\n  - 24\n  - 12\n  - 8\n  - 2\n  - 2\n  - 9.8\n  - 17.8\n  notes: All 24 units recorded in both contexts are found (10 projectors). Under the code's reading\n    with the claim's own seed, 13 are singing-only and 7 locked in both, because row 23 misses the\n    tutoring threshold. Under the four mean-in-window readings, and under the code's reading with\n    three of the four other seeds, the counts are 12, 8, 2 and 2. The 8 then have singing latencies\n    of -5 to +18 ms (mean 9.8) and tutoring latencies with a mean of 17.8 ms (boxcar), 13.8 ms\n    (Gaussian) or 18.4 ms (code, other seeds); 18.4 is within 20.3 +- 2.03, so the code's reading\n    under those seeds meets every value. The measured values are those of the first matching\n    reading (20-bin boxcar mean on +-100 ms). The projector locked in both has singing latency -2\n    ms, as in the paper, and tutoring latency +13 ms, not +26.\n  deviations:\n  - A unit recorded in both contexts is one spreadsheet row with both flags.\n- claim: figs4-no-offset-response\n  outcome: partially_reproduced\n  seed_sensitive: true\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:figs4-no-offset-response\n  measured: 1\n  notes: Under the code's reading the population mean stays within the p = 0.01 band 0 to 25 ms\n    after the last syllable's offset (-0.133 to 0.170 within -0.170 to 0.362); one unit without a\n    spike in its baseline is dropped. Three of the header's four readings dip just below their band\n    (lowest -0.261 against -0.250). The count is 1 (row 54) under the claim's own seed and 2 (rows\n    54 and 93, the spreadsheet's TUTLOFFSIG) under the four other seeds and under the Gaussian mean\n    reading on +-100 ms; neither is a projector and both are tutor-locked.\n  deviations:\n  - Last syllable of a bout taken from the code, a tutor syllable followed by at least 300 ms\n    without another one or by the end of the file (CalculatingSignificanceNeuronByNeuron.m,\n    IndFirst = allDur >= .3 with offsets sorted by the following gap); the data set marks no bouts.\n- claim: fig6-tutoring-syllable-selectivity\n  outcome: reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig6-tutoring-syllable-selectivity\n  measured:\n  - 6\n  - 13.9\n  notes: Of the 8 tutor-locked projectors, 6 pass the ANOVA at 0.05/8 with counts from -50 to +20\n    ms, mean F 13.9; the code's -25 to +25 ms window (Figure6_revised.m) gives 6 and 13.5.\n- claim: fig6d-example-neuron-tutoring\n  outcome: partially_reproduced\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: claim:fig6d-example-neuron-tutoring\n  measured:\n  - 14.4\n  - 351\n  notes: The criterion picks row 60, the unit Figure6_revised.m plots for Fig. 6b-d. It has 351\n    syllables, P above S with t-test p = 9.48 x 10^-5 (the paper's bound 9.5 x 10^-5) and an ANOVA\n    p far below 0.05/8, but F = 14.4, not 8.5 +- 0.85 (13.4 with -25 to +25 ms). With the same\n    counts window and syllables as the code, the F differs; the reason was not found.\n- claim: model-ensemble-formation-success\n  outcome: blocked\n  blocked_by: not_runnable\n  notes: The model is MATLAB code (Supplementary Code 1). MATLAB cannot be installed in the entry's\n    locked Python environment and no port was written in the time of this run.\n- claim: fig8a-combined-model-chain-splitting\n  outcome: blocked\n  blocked_by: not_runnable\n  notes: As model-ensemble-formation-success, MATLAB simulations not run.\n- claim: fig8bc-model-syllable-durations\n  outcome: blocked\n  blocked_by: not_runnable\n  notes: As model-ensemble-formation-success, MATLAB simulations not run.\n- claim: fig9-model-failure-modes\n  outcome: blocked\n  blocked_by: not_runnable\n  notes: As model-ensemble-formation-success, MATLAB scripts and saved outputs not run.\nfindings:\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: The spreadsheet NIfUnits1.xlsx lacks the columns SONG_INCLUDE_KS and TUTOR_INCLUDE_KS,\n    which Figure2_revised.m and Figure3_revised.m select on, and \"maybe Syl selective?\", which\n    CalculatingSignificanceNeuronByNeuron.m reads. The figure scripts for Figs. 2e and 3c cannot run\n    on the posted data; the selection can be rebuilt from SONGSIG.\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: finding-missing-selection-columns\n- kind: other\n  about: data\n  severity: minor\n  statement: Five annotation files (rows 21, 26, 243, 288, 309) are in MATLAB 7.3 (HDF5) format, the\n    others in MATLAB 5 format, and each of the five sits beside an analysis_old.mat that the data\n    description does not mention. A reader using scipy.io.loadmat alone fails on them.\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: finding-annotation-formats\n- kind: other\n  about: data\n  severity: minor\n  statement: The folder of row 311 holds 24 neural files for 12 audio files and 12 annotated files,\n    from two channels (chan2 and chan5), where the description says the Audio and Neural files are\n    paired.\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: finding-row311-files\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: The 55 analysed units of rows 246 on (the second rig) have recording-site positions and\n    histology confidence of [0 0 0], so they cannot enter the position analysis of Supplementary\n    Fig. 3; the paper's code marks this as a to-do. Eight singing units have no song stage label.\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: finding-no-histology-second-rig\n- kind: other\n  about: data\n  severity: minor\n  statement: The unit the paper's code plots as the example NIfHVC neuron of Fig. 4d,e (row 31)\n    has \"Put Proj?\" 0 and antidromic hash 1 (not a unit response) in the spreadsheet, so by the data\n    set's labels it is not a putative projector, while the paper calls it one.\n  notebook: reproduce_mackevicius_2020.ipynb\n  output: finding-example-unit-not-projector\n- kind: paper_inconsistency\n  about: paper\n  statement: The Methods state that a peak above all 5 x 10^6 random controls is reported as p < 2 x\n    10^-6; 1 in 5 x 10^6 is 2 x 10^-7. The paper's code compares the peak with every bin of 1000\n    shuffles, about 5 x 10^5 values, which gives the stated bound.\n- kind: paper_inconsistency\n  about: paper\n  statement: The six subsong neurons of the Results are the units the data set labels \"subsong\",\n    two of them at 57 dph, while the Fig. 3c legend defines subsong as 50 dph or younger, which\n    covers 17 singing units.\n- kind: methods_unavailable\n  about: paper\n  statement: For the example neuron of Fig. 6b-d (row 60 in the paper's code), the counts from -50\n    to +20 ms give 351 syllables and the paper's P against S t-test p, but F = 14.4 where the legend\n    gives 8.5. Could the authors say how the ANOVA of Fig. 6d was computed?\n- kind: methods_unavailable\n  about: paper\n  statement: The Results do not say how isolate and parent-raised birds were compared. Fisher's\n    test on the song-locked fractions (17/21 against 37/68) gives p = 0.040 and a t-test on their\n    latencies p = 0.006. Could the authors say which test found no difference?\n"
}
```

```
File created successfully at: attempts/mackevicius-2020-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; cat > entries/mackevicius-2020/README.md <<'EOF'
# Mackevicius, Happ & Fee (2020) from CRCNS am-4

Tests the findings of [Mackevicius et al. (2020)](https://doi.org/10.1038/s41467-020-18732-x) that
can be tested on [CRCNS am-4](https://doi.org/10.6080/K0GQ6W0K), which holds 310 sorted units from
Nucleus Interface of juvenile zebra finches with syllable annotations and the unit spreadsheet: 89
single units recorded during singing and 103 during tutoring, 29 HVC projectors in each, as the paper
reports. The model simulations (Figs. 7 to 9) and the HVC data of Fig. 3d are not tested.

| Claim | Outcome |
|---|---|
| Projector population peak 19 ms before onset, above all controls (Fig. 2e) | Partially reproduced |
| 19 of 29 projectors song-locked (Fig. 2e) | Reproduced |
| Projector latencies -41 to +25 ms, median -16 ms (Fig. 2e) | Reproduced |
| Non-identified population peak at +15 ms (Supp. Fig. 2) | Reproduced |
| 35 of 60 non-identified neurons locked, 19 after and 16 before onset (Supp. Fig. 2) | Reproduced |
| Six neurons, four projectors, recorded in subsong, bursting at onset (Fig. 3a-c) | Partially reproduced |
| 80%, 79% and 83% of latencies before onset by stage (Fig. 3c) | Reproduced |
| NIf latencies earlier and tighter than HVC (Fig. 3c,d) | Blocked: too large |
| No correlation of latency with position, R2 = 0.15 (Supp. Fig. 3) | Partially reproduced |
| Isolate and parent-raised birds do not differ (Methods) | Not reproduced |
| 6 of 8 locked projectors syllable-selective during singing (Fig. 4f) | Reproduced |
| Example neuron, F = 83.6 across six syllable types (Fig. 4d,e) | Not reproduced |
| Tutoring population peaks at 14, 2 and 15 ms (Fig. 5g) | Partially reproduced |
| 51 of 103 neurons (8 projectors) tutor-locked, median 14 ms (Fig. 5) | Reproduced |
| 6 neurons with a dip, -7 Hz against +22 Hz (Fig. 5) | Partially reproduced |
| Locking of the 24 neurons recorded in both contexts | Partially reproduced |
| No offset response; 2 of 103 neurons (Supp. Fig. 4) | Partially reproduced |
| 6 of 8 tutor-locked projectors syllable-selective, mean F 13 (Fig. 6e) | Reproduced |
| Example neuron, F = 8.5 over 351 tutor syllables (Fig. 6d) | Partially reproduced |
| Model claims (Figs. 7 to 9, four claims) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's analysis code is in the data set (`code.zip`), and the method details the claims file
leaves open are taken from it; the claims file's own readings are run beside it. The authors' own
per-unit results in the spreadsheet agree with this attempt's for 189 of 192 tests. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/mackevicius-2020-01.yaml`](../../attempts/mackevicius-2020-01.yaml).

Checks made on the data: counts of units, projectors, birds and units in both contexts against the
paper; folder names against the spreadsheet; audio, neural and annotation file counts per folder;
sampling rates; spikes and segments inside their files; duplicate spike trains (none); syllable
locking with true and displaced onsets (54 against 4 units); the authors' per-unit results.

- `reproduce_mackevicius_2020.ipynb`: the analysis. It takes about 45 minutes, of which about 15
  stream the 16.7 GB data.tar.gz once to read the annotation files.
- `nif.py`: streaming and reading the annotation files (MATLAB 5 and 7.3), syllable selection,
  rasters, PSTHs, the single-unit and population tests and the ANOVA counts. Other notebooks on
  this data set can import it.
EOF
sed -i 's/  runtime_minutes: 45/  runtime_minutes: 45/' entries/mackevicius-2020/entry.yaml
. $TMPDIR/tools/bin/activate && python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -5
```

```
Mon Dec 14 16:58:23 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
grep -n "def _hash\|def entry_hash\|README\|rglob\|\.md" tools/entry.py | head -20
```

```
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
219:    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
304:        # tested on may already have been replaced (docs/pipeline.md), so it is not held to the current one.
319:        # reach main ahead of the repeat attempt: the checkpoint in docs/pipeline.md) are the next attempt's to test.
330:        # names the datasets it is about (docs/protocol.md, the attempt record).
340:        # by listing none: the latest attempt names each note that was there when it was made (docs/protocol.md,
363:            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
367:                                    f"or none, as docs/protocol.md defines them)")
372:            # finding rated `none` (docs/protocol.md, the attempt record).
375:                                    f"to the notebook and the README, and remove it from `findings`")
377:            # dataset's data (docs/protocol.md, the attempt record).
483:# from one run to the next (docs/protocol.md, Author, step 3).
490:        report.error(where, "draws random numbers without a seed; take the seed from the claim (docs/protocol.md)")
601:def entry_hash(entry_dir: Path) -> str:
607:    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
```

**Agent calls Bash**

```bash
sed -n 600,625p tools/entry.py
```

```
def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
    try:
        stamp = json.loads((output_dir / STAMP).read_text())
        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/tools/bin/activate && python tools/entry.py handover entries/mackevicius-2020 2>&1 | tail -3; ls executed/mackevicius-2020/handover/; sed -i 's/it once over HTTP (about 17 minutes)/it once over HTTP (about 15 minutes)/' $TMPDIR/nbsrc.py && cd $TMPDIR && . dev/bin/activate && python mk.py nbsrc.py ~/work/encore-registry/encore-registry/entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb && grep -c "about 15 minutes" ~/work/encore-registry/encore-registry/entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb; date -u
```

```
wrote executed/mackevicius-2020/handover
mackevicius-2020.yaml
nif.py
reproduce_mackevicius_2020.ipynb
1
Mon Dec 14 16:58:56 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/tools/bin/activate && python tools/entry.py all entries/mackevicius-2020 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-mackevicius-2020 in executed/mackevicius-2020/.venv/share/jupyter/kernels/registry-mackevicius-2020
0 error(s)
pass  reproduce_mackevicius_2020.ipynb  (2633 s)
Mon Dec 14 17:43:00 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' > exec3.txt
import nbformat
nb=nbformat.read('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print(f"--- {c.metadata.get('tags','')}")
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[-8000:])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
F='s)$\|in [0-9]* s\|since start\|^(\|^--- \|^\[\]$\|^$\|peak memory\|notebook ran\|^[0-9]* [0-9]* data/\|^0 [0-9]* data\|RuntimeWarning\|members read'
diff <(grep -v "$F" exec2.txt) <(grep -v "$F" exec3.txt) | head; grep "notebook ran" exec3.txt
cd ~/work/encore-registry/encore-registry && . $TMPDIR/tools/bin/activate && python tools/entry.py handover entries/mackevicius-2020 2>&1 | tail -1 && python tools/entry.py check entries/mackevicius-2020 | tail -1; git status --short; date -u
```

```
notebook ran in 43.8 min; peak memory 0.70 GB
wrote executed/mackevicius-2020/handover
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
?? attempts/mackevicius-2020-01.yaml
?? entries/mackevicius-2020/
?? questions/mackevicius-2020.yaml
?? scripts
Mon Dec 14 17:43:28 UTC 2026
```

**Agent calls Bash**

```bash
ls -la entries/mackevicius-2020/; ls scripts | head; git check-ignore -v entries/mackevicius-2020/__pycache__ 2>/dev/null
```

```
total 260
drwxr-xr-x   4 runner runner   4096 Dec 14 16:58 .
drwxr-xr-x 444 runner runner  20480 Dec 14 14:09 ..
drwxr-xr-x   3 runner runner   4096 Dec 14 14:12 .claude
-rw-r--r--   1 runner runner   3600 Dec 14 16:58 README.md
drwxr-xr-x   2 runner runner   4096 Dec 14 15:28 __pycache__
-rw-r--r--   1 runner runner   1026 Dec 14 16:58 entry.yaml
-rw-r--r--   1 runner runner  20958 Dec 14 15:28 nif.py
-rw-r--r--   1 runner runner  80014 Dec 14 16:58 reproduce_mackevicius_2020.ipynb
-rw-r--r--   1 runner runner     69 Dec 14 15:01 requirements.in
-rw-r--r--   1 runner runner 113427 Dec 14 15:01 requirements.lock.txt
scripts
.gitignore:1:__pycache__/	entries/mackevicius-2020/__pycache__
```

**Agent calls Bash**

```bash
find entries/mackevicius-2020/.claude scripts -type f | head;
```

```
(Bash completed with no output)
```

**Agent**

I finished steps 1 to 5 and ran the handover. 12 of the 19 recorded-data claims were tested: 8 reproduced, 9 partially reproduced and 2 not reproduced; 5 claims are blocked. The checks pass (`entry.py check` gives 0 errors), the notebook passed `entry.py all` in 44 minutes, and the handover is in `executed/mackevicius-2020/handover/`. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2e-projector-population-peak | Partially reproduced: peak at -19 ms, but 610 of 5×10⁶ controls reach it |
| fig2e-projectors-song-locked | Reproduced: 19 of 29 locked, the same under all five seeds |
| fig2e-projector-latencies | Reproduced: median -15 ms, range -42 to +26 ms |
| figs2-nonidentified-population-peak | Reproduced: +15 ms, no control above the peak |
| figs2-nonidentified-song-locked | Reproduced under reading (b): 36 locked, 19 peaking after onset, 17 before |
| fig3-subsong-onset-bursts | Partially reproduced: 17 units are 50 dph or younger; the stage label gives exactly 6 (4 projectors) |
| fig3c-latencies-before-onset | Reproduced, only under the Gaussian-smoothing readings: 80%, 80%, 89–90% |
| fig3cd-nif-earlier-tighter-than-hvc | Blocked (too large): the HVC data are CRCNS am-3, about 50 GB, not processed |
| figs3-no-latency-position-correlation | Partially reproduced: R² = 0.144 matches, but both tests find a correlation |
| methods-isolate-vs-raised | Not reproduced: all 8 numbers match, but song locking differs between groups (Fisher p = 0.04, t-test p = 0.006) |
| fig4-singing-syllable-selectivity | Reproduced, as an assumption (set taken from the paper's code): 6 of 8 |
| fig4e-example-neuron-singing | Not reproduced as the criterion selects; the unit the paper's code plots (row 31) matches exactly |
| fig5g-tutoring-population-peak | Partially reproduced: peaks at 14, 2 and 15 ms; the projector peak has p ≈ 0.011 |
| fig5-tutor-locked-neurons | Reproduced: 50 neurons, 8 projectors, median 13 ms |
| fig5-tutor-dips | Partially reproduced, seed-sensitive: counts 6 and 1 match; rate changes do not |
| overlap-singing-and-tutoring | Partially reproduced, seed-sensitive: counts match; tutoring mean 17.8 ms |
| figs4-no-offset-response | Partially reproduced, seed-sensitive: no population modulation; 1 unit under the claim's own seed, 2 under the four others |
| fig6-tutoring-syllable-selectivity | Reproduced: 6 of 8, mean F 13.9 |
| fig6d-example-neuron-tutoring | Partially reproduced: 351 syllables and P above S match; F is 14.4, not 8.5 |
| 4 model claims (Figs. 7–9) | Blocked (not runnable): MATLAB simulations, not run |

### 2. Dataset, assumptions, questions
- **Version:** the data set is unversioned; I pinned it by DOI and the MD5 sums, and the notebook header says why.
- **Data:** the data are one 16.7 GB `data.tar.gz`, streamed once (about 15 minutes) to read the annotation files. Counts match the paper: 89 and 103 single units, 29 projectors in each, 24 units in both contexts, 20 birds.
- **Code:** the paper's analysis code is in `code.zip`, and I took the open method details from it. My per-unit results agree with the authors' own results in the spreadsheet for 189 of 192 tests.
- **Data findings (all minor):**
  - The spreadsheet lacks the `SONG_INCLUDE_KS` and `TUTOR_INCLUDE_KS` columns that the figure code selects on.
  - Five annotation files are in MATLAB 7.3 format, each beside an undocumented `analysis_old.mat`.
  - Row 311 has 24 neural files for 12 audio files.
  - The units recorded on the second rig have no histology positions.
  - The Fig. 4d,e example unit is not marked as a projector in the spreadsheet, though the paper calls it one.
- **Paper findings:**
  - "5×10⁶ controls" does not fit "p < 2×10⁻⁶"; 5×10⁵ would.
  - The paper's six subsong neurons do not fit the "50 dph or younger" definition in the Fig. 3c legend.
- **Assumptions:** one, on fig4 (the code's set). Two questions are recorded for the paper's authors: how the Fig. 6d F of 8.5 was computed, and which test found no isolate difference.
- **Questions to a reader** (`questions/mackevicius-2020.yaml`), on three claims:
  - the subsong rule (fig3-subsong-onset-bursts);
  - which unit is the Fig. 4e example (fig4e-example-neuron-singing);
  - which comparison the population test uses (fig2e-projector-population-peak, also bearing on fig5g).

### 3. Protocol gaps
1. **Tar.gz data sets:** `docs/archives/crcns.md` covers zip only, and a tar.gz cannot be opened in place. I streamed it with `tarfile` in `r|gz` mode over fsspec.
2. **Development cache:** the 15-minute streaming pass made it impractical to develop on the live stream. I kept reduced copies of the annotation files in `$TMPDIR` for development only; the entry streams.
3. **Shared tests:** the single-unit tests feed many claims, and the protocol assumes one generator per claim. I used one seed family per context (singing, tutoring) and recorded this as a deviation.
4. **Example units:** "Take from the code" and "the criterion binds" conflict when the paper's code names an example unit that the criterion's selection excludes. I followed the criterion and asked a reader.
5. **README invalidates the run:** the README is part of the run hash, so writing it after the run forced a third full 44-minute run. The protocol could say to write the README before the final run.
6. **Finding cells:** the rule giving each data finding its own tagged cell is easy to miss until late, and adding the cells cost a re-run.
7. **Questions file key:** the `dataset` key format for a CRCNS data set is not specified. I used `crcns:am-4`.

### 4. Runtime and failures
- **Notebook:** 44 minutes per run (about 15 minutes of it streaming the data), peak memory 0.7 GB. It ran three times; outputs were identical apart from the added cells.
- **Failures:** nothing failed in the final runs. The five MATLAB 7.3 annotation files first broke `scipy.io.loadmat`, so I added an h5py reader.
- **Not done:** the MATLAB model claims and the am-3 HVC comparison.
- **Stray files:** empty `.claude/` and `scripts/` folders and some dotfiles in the repository root appeared during the session; I did not create them and left them alone.

## End of run

89 turns, 236 minutes, $8.26 at API prices, result: success.
