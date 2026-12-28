# mughrabi-2023 · claims · run 52019337786

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; ls registry* papers* 2>/dev/null | head -30; grep -rl mughrabi . --include=* 2>/dev/null | grep -v '^./.git/' | head
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls papers/datasets | grep -i mughrabi; cat schemas/claims.schema.json; ls claims | grep -i sparc; grep -l "archive: sparc" claims/*.yaml | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 45000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1186-s12974-023-02902-x.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/mughrabi-2023.yaml; grep -n -A8 mughrabi papers/keys.yaml; mkdir -p $TMPDIR/s; cd $TMPDIR/s; unzip -qo $OLDPWD/paper/*.docx; ls -la word/media; python3 -c "
import re
d=open('word/document.xml',encoding='utf8').read()
d=re.sub(r'</w:p>','\n',d);d=re.sub(r'<a:blip[^>]*r:embed=\"(\w+)\"[^>]*>',r'[IMG \1]',d)
print(re.sub(r'<[^>]+>','',d))"; cat word/_rels/document.xml.rels | tr '>' '\n' | grep media
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --filter=blob:none --no-checkout https://github.com/mgerber000/SpleenFSCV.git code 2>&1 | tail -3; cd code && git log --format='%H %ad %s' | head; git ls-tree -r --name-only HEAD | awk -F/ '{print}' | grep -Ei '\.(m|md|txt|mlx)$|README' | head -100; echo; git ls-tree -r --name-only HEAD | sed 's/.*\.//' | sort | uniq -c
```

```
cc9ae17d6d8fc3cefdddf8adfaf273d64444f08c Fri Jul 21 10:05:58 2023 -0400 Fixed merge conflicts
b399b677e9029a7b8589b1b2b4310dbc26f8973f Fri Jul 21 09:56:29 2023 -0400 Fixing merge conflict
48c85733aacfa5a3d16248bb5aa1bec2178caa9d Fri Jul 21 09:52:15 2023 -0400 Added main script as template for data processing pipeline using root functions. Also added example data from figures 1 and 2
6bdb159a1ab162fedc9fd3f11bd7af14af5d5c3f Wed Mar 29 20:25:04 2023 -0400 Added all scripts for processing raw FSCV data. Raw data not yet added
0ec9c93428419cb70b1cd2e322000ef0ca3ca2f2 Fri Mar 24 10:31:43 2023 -0400 Initial commit
AddtoTable.m
dependents/LinePlotExplorer.m
dependents/LinePlotReducer.m
dependents/UTExperiment.m
dependents/WaveformParams.m
dependents/contains_.m
dependents/get_axes_width.m
dependents/multiselect.m
dependents/reduce_plot.m
dependents/reduce_to_width.m
main.m
root/FCSVCompare.m
root/FCSVExperiment.m
root/PhysioData.m
root/PhysioFCSV_Reg.m
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
from PIL import Image
im=Image.open('s/word/media/image1.tif');print(im.size);im.convert('RGB').save('s1.png')" ; which convert; mkdir -p pdf; curl -sSL -m 60 -o pdf/p.pdf -w '%{http_code} %{content_type}\n' https://jneuroinflammation.biomedcentral.com/counter/pdf/10.1186/s12974-023-02902-x.pdf; ls -la pdf; file pdf/p.pdf
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -60 claims/wang-2019.yaml; curl -sS -m 40 https://api.pennsieve.io/discover/datasets/418 | python3 -c "
import json,sys;d=json.load(sys.stdin)
for k in ('name','description','version','doi','tags','firstPublishedAt'):print(k,d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code && for f in main.m root/quantifyFSCV.m root/bounddetect.m root/bounddetect_v2.m root/fscv_peak2trough.m root/fcsvbounds.m root/avgboundbox.m root/boundtune.m AddtoTable.m; do echo "=== $f"; git show HEAD:$f; done
```

**Agent calls Bash**

```bash
cd $TMPDIR && for u in "https://europepmc.org/articles/PMC10583388?pdf=render" "https://link.springer.com/content/pdf/10.1186/s12974-023-02902-x.pdf"; do curl -sSL -m 90 -o pdf/q.pdf -w '%{http_code} %{content_type}\n' "$u"; file pdf/q.pdf; file pdf/q.pdf | grep -q PDF && break; done; which pdftoppm ffmpeg gs mutool; python3 -c "import fitz" ; python3 -c "import numpy, matplotlib"; file s/word/media/*
```

```
=== main.m
clearvars -except datatable
%% Add function paths
p = pwd;
addpath(strcat(p,'\root'))
addpath(strcat(p,'\dependents'))
%% Compile and pre-process FSCV
fdir = uigetdir('F:\FSCV');
inputdir = strsplit(fdir,'/');
fname = genvarname(inputdir{1,end});
fcsvdata = extract_fcsv(fdir,fname);
V = fcsvdata.voltage{1,1};
select = multiselect(fcsvdata.name)';
%% Trim to stim triggers and baseline subtract
total_t = 1800;
stmstart = 101;
stmend = 200;

imat = cell(1,length(fcsvdata.name));
for i = 1:length(fcsvdata.name)
[... 354 more lines not kept]
```

```
403 text/html; charset=UTF-8
pdf/q.pdf: HTML document, ASCII text, with very long lines (5147), with no line terminators
503 text/html; charset=utf-8
pdf/q.pdf: HTML document, ASCII text, with very long lines (6192)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, matplotlib
ModuleNotFoundError: No module named 'numpy'
s/word/media/image1.tif: TIFF image data, little-endian, direntries=15, width=2010, height=2040, bps=50984, compression=LZW, PhotometricInterpretation=RGB
s/word/media/image2.tif: TIFF image data, little-endian, direntries=15, width=2010, height=1200, bps=15632, compression=LZW, PhotometricInterpretation=RGB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && for f in root/dynamicband.m root/extract_fcsv.m root/readFCSV.m root/plotfscv.m root/filter_data1.m root/filter_imat.m root/FCSVCompare.m root/hrcalc2.m root/brcalc.m root/createPlot.m root/PhysioFCSV_Reg.m; do echo "=== $f"; git show HEAD:$f | head -330; done | cut -c1-220; git ls-tree -r --name-only HEAD | grep -E '\.(mat|fig|db3)$'; git ls-tree -r --name-only HEAD | grep tsv | xargs -d '\n' -n1 dirname | sort | uniq -c
```

**Agent calls Bash**

```bash
cd $TMPDIR && pip install -q --target pil pillow 2>&1 | tail -2; PYTHONPATH=pil python3 -c "
from PIL import Image
im=Image.open('s/word/media/image1.tif').convert('RGB');im.resize((1340,1360)).save('s1.png')"; ls -la s1.png
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e2043b9b-3264-4393-ae77-9ecbf76818b7/tool-results/b5hnr0g4e.txt

Preview (first 2KB):
=== root/dynamicband.m
function [bands,mxloc] = dynamicband(fwv)

% [pks,locs] = findpeaks(fwv);
% vpks = pks(find(locs > 350 & locs < 650));
% vlocs = locs(find(locs > 350 & locs < 650));
% maxpk = vlocs(find(vpks == max(vpks)));
% mxlocs = locs;
% 
% [~,locs] = findpeaks(-fwv);
% p2 = locs(diff(locs < maxpk) == -1);
% p1 = locs(find(diff(locs < maxpk) == -1) - 1);
% p3 = locs(find(diff(locs < maxpk) == -1) + 1);
% mxlocs = mxlocs(mxlocs > p1 & mxlocs < p2);
% bands{1,1} = p1:p2;
% bands{1,2} = p2:p3;
[... 60 more lines not kept]
```

```
-rw-r--r-- 1 runner runner 569238 Dec 26 22:54 s1.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; pwd; ls; cd code; sed -n '45,400p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e2043b9b-3264-4393-ae77-9ecbf76818b7/tool-results/b5hnr0g4e.txt | head -c 24000
```

```
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
code
pdf
pil
plugin-tool-staging
s
s1.png
%         minpeakprom = smpp;
%     else
%         slocs = locs;
%         smpp = minpeakprom;
%         minpeakprom = minpeakprom + d;
%         [~,locs] = findpeaks(-fwv,'MinPeakProminence',minpeakprom);
%     end
% end
% 
% bands{1,1} = locs(2):locs(3);
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e2043b9b-3264-4393-ae77-9ecbf76818b7/tool-results/b5hnr0g4e.txt; grep -n '^=== ' $F; tail -45 $F; cd $TMPDIR/code; for f in $(git ls-tree -r --name-only HEAD | grep '\.m$'); do git show HEAD:$f | grep -nHiE --label=$f 'ttest|anova|corr\(|spearman|fitlm|power2|fit\(|multcompare|movmean|smooth\(' ; done
```

```
Exit code 1
1:=== root/dynamicband.m
171:=== root/filter_data1.m
225:=== root/filter_imat.m
592:=== root/hrcalc2.m
% handles    structure with handles and user data (see GUIDATA)

% Hints: get(hObject,'String') returns contents of TrgStart as text
%        str2double(get(hObject,'String')) returns contents of TrgStart as a double


% --- Executes during object creation, after setting all properties.
function TrgStart_CreateFcn(hObject, eventdata, handles)
% hObject    handle to TrgStart (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
data_table.mat
dependents/NEID.mat
dependents/Vidx.mat
dependents/norms.mat
dependents/wvfilt.mat
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; git show HEAD:root/hrcalc2.m; echo; echo =====; git show HEAD:root/brcalc.m; echo =====; git show HEAD:root/PhysioFCSV_Reg.m | grep -nE 'hr|br|bsl|stm|filter|mean|trapz|AUC' | cut -c1-170 | head -90; git show HEAD:root/PhysioData.m | sed -n 1,90p | cut -c1-160
```

```
%----------------------------------------------------------------------
function [ecglocs2,hr] = hrcalc2(x1,y1,y2,evestm,fs,thresh,f,plotidx)
% Set parameters
mpp = 400;
% thresh = 0.005;
% f = 1.8;
upperfilt = 2500;
lowerfilt = 50;
maxhr = 900;
mindist = 1/(maxhr/60);

%Filter ecg
dy1 = filter_data1(y1,fs,'butter',1,lowerfilt,upperfilt);
dy2 = filter_data1(y2,fs,'butter',1,lowerfilt,upperfilt);
ecg = dy1 - dy2;

%Find position of stim artifact
[~,art] = model_artifact(x1,ecg,evestm,fs);
[~,locs,~,p] = findpeaks(art);
artloc = (locs(p == max(p))-1)/fs;
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in $(ls -t claims | head -400); do grep -q '^dataset:' claims/$f || echo $f; done | head; git status --short | head
```

```
zhu-2026.yaml
zheng-2024.yaml
zheng-2026.yaml
zhu-2023.yaml
zhong-2026.yaml
zhang-2022.yaml
zhang-2021.yaml
zhao-2024.yaml
zandvakili-2015.yaml
zeydabadinezhad-2023.yaml
grep: claims/yu-2016: Is a directory
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/mughrabi-2023.yaml <<'EOF'
# Claims for Mughrabi, Gerber et al. (2023), J Neuroinflammation, on SPARC dataset 418
# ("Spleen Fast-Scan Cyclic Voltammetry Recordings during stimulation of splenic splanchic and
# vagus nerves", version 1).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md (pilot-20), reader role.
#
# Text read: the version of record as served by Europe PMC (PMC10583388, open access), full
# text with Methods, Results, Discussion and legends, and Additional file 1 (Figures S1 and S2,
# Supplementary Methods), including the image of Figure S1. No PDF was supplied, so the main
# figures were not seen. The p-values and r2 values printed only inside Figures 2b to 2d, 3b,
# 3g, 4c to 4e, 5b and 5c are therefore not recorded, and each claim concerned says so.
#
# Code: https://github.com/mgerber000/SpleenFSCV at commit
# cc9ae17d6d8fc3cefdddf8adfaf273d64444f08c (2023-07-21), MATLAB files only. main.m is a template
# of the pipeline from raw sweeps to the Qo table. No file holds the paper's statistics, model
# fits or heart rate and breathing comparisons. The repository also has data_table.mat, example
# recordings in folders named for Figures 1 and 2, and the parameter files norms.mat, NEID.mat
# and wvfilt.mat. None of these was opened.
#
# Data the paper used. Mice, male and female, 8 to 16 weeks, C57BL/6, ChAT-ChR2-eYFP,
# Vglut2-ChR2-eYFP and ChAT-tdTomato, under isoflurane. Fast-scan cyclic voltammetry (FSCV) in
# the spleen with a 34 um carbon fiber and an Ag/AgCl reference, sweep -0.4 to 1.3 to -0.4 V at
# 400 V/s, 10 sweeps per second. Conditions:
# - in vitro NE at 0, 0.33 and 3.3 ug/mL in PBS and heparinized blood (n = 3 each);
# - 100 uL intravenous NE boluses of 0.2, 2 and 10 ug/mL, 10 min apart, that is 0.02, 0.2 and
#   1 ug, estimated peak blood concentration 0.01, 0.1 and 0.5 ug/mL in 2 mL of blood; saline;
# - splenic nerve stimulation (SpNS), 10 s, 500 us, 10 Hz, several intensities, and sham; after
#   reserpine or vehicle (5 per group); before and after lidocaine on the nerve (5 animals);
# - left cervical vagus nerve stimulation (VNS), 10 to 70 uA, 500 us, 10 Hz, 10 s, and sham;
#   before and after distal or proximal vagotomy (3 animals each); optogenetic VNS, 10 s, 10 ms,
#   30 Hz, in ChAT-ChR and Vglut2-ChR mice (3 each); ECG and nasal airflow recorded;
# - left splanchnic nerve stimulation, 500 uA, 100 us, 10 s, at 2, 4 and 30 Hz (n = 8, 8, 6);
# - SpNS for 3 min (300 to 500 uA, 500 us, 10 Hz) or sham, LPS 2 h later, plasma TNF 90 min
#   after LPS (17 stimulated animals; the number of sham animals is not in the text).
# Figure 4 pools saline (3 animals), NE (6), SpNS (11), splanchnic (9) and VNS (10).
#
# Method shared by the criteria, called "the paper's Qo algorithm" in them (Methods, Data
# analysis and statistics; Supplementary Methods; code where named):
# 1. Each sweep is smoothed with a 5 ms moving average, which readFCSV.m does as 50 samples of
#    a 1000-sample sweep, and background-subtracted; main.m subtracts the mean of sweeps 10 to
#    40, with stimulation at sweeps 101 to 200 of an 1800-sweep (180 s) segment.
# 2. The dot product of each sweep with the normalized standard NE voltammogram (the mean of 5
#    NE injection experiments; norms.mat) gives a trace. bounddetect_v2.m drops values beyond
#    its 0.5 and 99.5 percentiles and smooths it over 100 sweeps.
# 3. Peaks above a minimum prominence (the lowest found for 0.02 ug NE in 3 experiments; 2200 in
#    bounddetect_v2.m), above zero, between stimulus start and 1 min after stimulus end are
#    kept. Each must be bounded on both sides by a zero crossing (preferred) or a trough; the
#    stimulus start is also a valid bound. The window runs from the lowest to the highest bound.
# 4. Eo is the oxidation peak of the mean voltammogram in the window, sought within 4 SD of the
#    mean NE position (dynamicband.m, NEID.mat; filter wvfilt.mat), taken from the recording of
#    the session with the largest peak and used for all its recordings (main.m). io is the
#    current at Eo minus the current at the trough before it, per sweep (fscv_peak2trough.m).
# 5. Qo is the integral of io over the window (trapezoid, 0.1 s steps). With no valid window the
#    signal is sub-threshold and Qo is zero.
# The Supplementary Methods smooth io with a 10 s moving average before integrating, and
# quantifyFSCV.m does not. They set Qo to zero with no valid window, and the code returns NaN.
# The Methods are followed for the main result, and the code's choices are variants.
# The three .mat files are parameters of the paper's code, listed as inputs if they are used.
#
# Details the paper leaves open, with their readings in the criteria: which recording stands for
# an animal when it has several; the post hoc test after the ANOVA (all calculations were done in
# MATLAB, whose multcompare default is Tukey-Kramer); whether n in Figure 3g counts animals or
# recordings; the conditions entered in the Figure 4 ANOVAs; how a heart rate or breathing
# response is measured; the form of the power fit; what counts as similar, unchanged and within
# seconds; the variance assumption of the unpaired t tests (equal variances is the MATLAB
# default and the main result, Welch's test a variant).
schema_version: 2
paper: doi:10.1186/s12974-023-02902-x
claims:
- id: figs1a-eo-blood-above-pbs
  statement: In vitro, the oxidation potential of NE (3.3 ug/mL) is higher in blood (0.72 V) than
    in PBS (0.57 V).
  source: Results, A voltammetry signal in the spleen represents NE level, paragraph 1; Figure S1a
  quote: We found that the oxidation potential of NE (Eo) is 0.72 ± 0.05 V in blood (at 3.3 µg/mL NE
    concentration; n = 3), which is higher than what was found in PBS at 0.57 ± 0.02 V
  statistics:
  - test: ANOVA with multiple comparisons
    p: 0.026
    n: 3 blood and 3 PBS samples
  expected:
  - quantity: mean Eo in blood
    value: 0.72
    tolerance: 0.05
    unit: V
  - quantity: mean Eo in PBS
    value: 0.57
    tolerance: 0.02
    unit: V
  criterion: Eo is the voltage of the NE oxidation peak on the background-subtracted averaged
    voltammogram, with the vehicle well as background (Methods, Fast-scan cyclic voltammetry).
    Tolerances are the paper's standard errors. Reproduced when both means are within tolerance
    and the ANOVA over PBS, blood and spleen (Figure S1 legend) has blood above PBS at p < 0.05
    in the post hoc comparison. The post hoc test is not named; readings are (a) Tukey-Kramer,
    the MATLAB default, and (b) Bonferroni.
- id: figs1a-eo-spleen
  statement: In the spleen in vivo, the oxidation potential of injected NE is 0.88 V, higher than
    in blood in vitro.
  source: Results, A voltammetry signal in the spleen represents NE level, paragraph 1; Figure S1a
  quote: Injecting NE produces a voltammogram similar in shape to the in vitro in blood trace but
    with a higher Eo of 0.88 ± 0.02 V (n = 6 experiments)
  statistics:
  - test: ANOVA with multiple comparisons
    p: 0.01
    n: 6 spleen experiments and 3 blood samples
  expected:
    quantity: mean Eo in the spleen during NE injection
    value: 0.88
    tolerance: 0.02
    unit: V
  criterion: Eo from the mean voltammogram within the integration window (dynamicband.m), at an
    estimated 0.5 ug/mL peak NE (Figure S1 legend), averaged over the 6 experiments. The
    tolerance is the paper's standard error. Reproduced when the mean is within tolerance and
    spleen exceeds blood at p < 0.05 in the post hoc comparison of the ANOVA over PBS, blood and
    spleen (readings (a) Tukey-Kramer, (b) Bonferroni). Partially reproduced when only one of the
    two parts holds or can be tested.
- id: figs1bc-ne-transient-not-saline
  statement: An intravenous NE bolus makes the oxidation current in the spleen rise and return to
    baseline, while saline of the same volume leaves it without such a transient.
  source: Results, A voltammetry signal in the spleen represents NE level, paragraph 1; Figure 1C;
    Figure S1b and S1c
  quote: During NE bolus injections, io rises and then returns to baseline, as opposed to saline
    injections, where io remains unchanged
  criterion: Qo by the paper's Qo algorithm for the NE and the saline injection of each of the 3
    animals of Figure S1b. The paper gives no test. Figure S1c shows Qo of about 38 to 54 uC for
    NE and about 0 to 2 uC for saline (read by eye), so saline can give a small window.
    Reproduced when, in every animal, NE gives a valid window and a Qo above that of saline;
    partially reproduced when this holds in most animals.
- id: fig1c-io-dose
  statement: The oxidation current starts to increase at about 0.02 ug of injected NE and increases
    further with larger amounts.
  source: Results, A voltammetry signal in the spleen represents NE level, paragraph 1; Figure 1C
  quote: io starts increasing at approximately 0.02 µg NE injection and increases further with
    increasing injected amounts of NE
  criterion: Peak io in the integration window for the 0.02, 0.2 and 1 ug boluses of each animal
    (Methods, Intravenous infusions), by the paper's Qo algorithm. The paper shows a
    representative animal and gives no test. Reproduced when peak io rises at each step of dose in
    every animal and the 0.02 ug bolus gives a valid window in at least one; partially reproduced
    when the rise holds only between the lowest and highest dose.
- id: fig1d-qo-linear-in-ne
  statement: The total oxidation charge Qo is linearly proportional to the estimated peak NE
    concentration in blood (Pearson's r = 0.79).
  source: Results, A voltammetry signal in the spleen represents NE level, paragraph 1; Figure 1D
  quote: Qo is linearly proportional to the estimated peak NE concentration in blood
  statistics:
  - test: Pearson correlation
    statistic: r = 0.79
    p: 0.01
    n: 3 animals at several NE concentrations
  expected:
    quantity: Pearson's r of Qo against estimated peak NE concentration
    value: 0.79
    tolerance: 0.079
  criterion: Qo by the paper's Qo algorithm, against the estimated concentration (injected amount
    over 2 mL, Methods, Intravenous infusions), pooled over all injections of the 3 animals
    (Figure 1D legend). Reproduced when r is within tolerance and p < 0.05; partially reproduced
    when r is positive with p < 0.05 but outside tolerance. Whether sub-threshold injections enter
    is not said; readings are (a) entered as zero, as the Supplementary Methods define Qo, and (b)
    left out.
- id: fig1d-detection-threshold
  statement: The detection threshold of the NE voltammetry signal is an estimated 0.1 ug/mL of NE
    in blood or less.
  source: Results, A voltammetry signal in the spleen represents NE level, paragraph 1; Figure 1D;
    Discussion, paragraph 3
  quote: From this data, we estimate the detection threshold of Qo for NE to be 0.1 μg/mL or less
  criterion: The Discussion (paragraph 3) says that 0.01 ug/mL is the lowest concentration that
    produces a signal and that at 0.1 ug/mL a robust signal is always produced. A signal is a
    valid window under the paper's Qo algorithm. Reproduced when every injection at an estimated
    0.1 ug/mL gives Qo above zero; partially reproduced when most do. The fraction detected at
    0.01 ug/mL is reported.
- id: fig2a-spns-transient-not-sham
  statement: Electrical stimulation of the splenic nerve makes the oxidation current in the spleen
    rise and settle back to baseline, while sham stimulation leaves it unchanged.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the splenic
    nerve, paragraph 1; Figure 2A
  quote: During SpNS, io rises and then settles back to baseline, as opposed to sham stimulation,
    where io remains unchanged
  criterion: For each animal with both a sham and a 10 s SpNS recording, Qo by the paper's Qo
    algorithm. The paper gives no test; its algorithm decides whether a signal is present
    (Supplementary Methods). SpNS is taken at the animal's highest intensity, since low ones may
    be sub-threshold. Reproduced when SpNS gives a valid window and sham gives none (Qo zero) in
    every such animal; partially reproduced when sham gives a window in some but its Qo is below
    that of SpNS, or when the contrast holds in most animals.
- id: fig2a-spns-latency
  statement: The NE signal appears within seconds of the onset of splenic nerve stimulation and
    lasts from several seconds to several minutes.
  source: Discussion, paragraph 5; Figure 2A
  quote: The NE signal appears within seconds after the onset of SpNS and lasts from several seconds
    to several minutes, depending on stimulus intensity
  criterion: For 10 s SpNS recordings with a valid window, latency is the lower bound of the window
    minus stimulus onset and duration is the length of the window, by the paper's Qo algorithm.
    The paper sets no limit for "within seconds"; readings are (a) within the 10 s train and (b)
    under 60 s. Reproduced when, under one reading, the median latency is within the limit and
    durations span from under 60 s to over 60 s. Recordings whose window ends at the end of the
    recording are counted and reported.
- id: fig2a-magnitude-duration-intensity
  statement: The magnitude and the duration of the oxidation current response both increase with the
    intensity of splenic nerve stimulation.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the splenic
    nerve, paragraph 1; Figure 2A
  quote: The magnitude and duration of the io trace both increase with increasing intensity of the
    electrical stimulus
  criterion: Per animal with 10 s SpNS at several intensities, peak io in the window and the window
    length (zero when there is none), by the paper's Qo algorithm, each fitted by least squares
    against intensity as Figure 2B does for Qo. The paper gives no test. Reproduced when both
    slopes are positive in every animal; partially reproduced when only one measure does so, or
    both do in most animals.
- id: fig2b-qo-spns-intensity
  statement: Qo increases with the intensity of splenic nerve stimulation in each of 3 animals.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the splenic
    nerve, paragraph 1; Figure 2B
  quote: expectedly, Qo also increases with stimulus intensity
  criterion: Per animal, a least-squares line of Qo (the paper's Qo algorithm) on stimulation
    intensity, with its r2 (Figure 2B legend; Methods, Data analysis and statistics). The r2
    values are printed only in the figure, which was not available, so none is expected.
    Reproduced when the slope is positive in each of the 3 animals; partially reproduced when it is
    in two. If the 3 animals cannot be told apart from others, all animals with SpNS at three or
    more intensities are used, and most must have a positive slope. Sub-threshold recordings enter
    as Qo zero (Supplementary Methods); leaving them out is a variant.
- id: fig2c-reserpine-abolishes
  statement: The NE voltammetry signal evoked by splenic nerve stimulation is absent in
    reserpine-treated mice and present in vehicle-treated mice.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the splenic
    nerve, paragraph 2; Figure 2C
  quote: The NE voltammetry signal is absent in reserpine-treated animals; in contrast, it is evoked
    in vehicle-treated animals
  criterion: Qo by the paper's Qo algorithm, 5 reserpine and 5 vehicle animals, compared by an
    unpaired two-tailed t test (Figure 2C legend; Methods, Data analysis and statistics). The
    p-value is printed only in the figure. Reproduced when Qo is lower after reserpine at p < 0.05;
    partially reproduced when the mean is lower without p < 0.05. The number of animals in each
    group with Qo zero is reported, as it bears on "absent". The recording used for an animal with
    several is not stated; readings are (a) the highest intensity, (b) the mean over its SpNS
    recordings, and (c) the intensity common to both groups.
- id: fig2d-lidocaine-reduces
  statement: Lidocaine applied to the splenic nerve significantly reduces the NE voltammetry signal
    evoked by splenic nerve stimulation in the same animals.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the splenic
    nerve, paragraph 2; Figure 2D
  quote: The NE voltammetry signal after lidocaine application is significantly smaller compared to
    the signal before lidocaine
  criterion: Qo by the paper's Qo algorithm before and after lidocaine in 5 animals, compared by a
    paired two-tailed t test (Figure 2D legend; Methods, Data analysis and statistics). The p-value
    is printed only in the figure. Reproduced when Qo is lower after lidocaine at p < 0.05;
    partially reproduced when the mean is lower without p < 0.05. The pair used when an animal has
    several recordings is not stated; readings, always at the same intensity before and after, are
    (a) the last recording before and the first after lidocaine, and (b) the means before and
    after.
- id: fig3a-vns-transient-not-sham
  statement: Cervical vagus nerve stimulation makes the oxidation current in the spleen rise and
    settle back to baseline, while sham stimulation leaves it unchanged.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the efferent
    vagus and splanchnic nerves, paragraph 1; Figure 3A
  quote: During VNS, io rises and then settles back to baseline, as opposed to sham stimulation, where
    io remains unchanged
  criterion: As for fig2a-spns-transient-not-sham, with electrical VNS of the intact nerve (10 to 70
    uA, 500 us, 10 Hz, 10 s; Figure 3A legend) at the animal's highest intensity. Reproduced when
    VNS gives a valid window and sham gives none in every animal with both; partially reproduced
    when sham gives a window in some but its Qo is below that of VNS, or when the contrast holds in
    most animals.
- id: fig3b-qo-vns-intensity
  statement: The oxidation current and Qo increase with the intensity of vagus nerve stimulation, in
    3 animals.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the efferent
    vagus and splanchnic nerves, paragraph 1; Figure 3A and 3B
  quote: the magnitude of io, and of its derivative measure Qo, are dose-responsive to VNS intensity
  criterion: Per animal, least-squares lines of Qo and of peak io in the window (the paper's Qo
    algorithm) on VNS intensity, with r2 (Figure 3B legend; Methods, Data analysis and statistics).
    The r2 values are printed only in the figure, so none is expected. Reproduced when both slopes
    are positive in each of the 3 animals; partially reproduced when only Qo does so, or both do in
    two animals. If the 3 animals cannot be told apart from others, all animals with VNS at three
    or more intensities are used, and most must have positive slopes. Sub-threshold recordings
    enter as zero; leaving them out is a variant.
- id: fig3c-distal-vagotomy
  statement: After distal vagotomy, vagus nerve stimulation no longer changes heart rate and the NE
    voltammetry signal is diminished.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the efferent
    vagus and splanchnic nerves, paragraph 2; Figure 3C
  quote: When VNS is delivered after distal vagotomy, the heart rate response disappears, and the NE
    voltammetry signal is diminished
  criterion: Qo by the paper's Qo algorithm before and after distal vagotomy in 3 animals (Figure 3C
    legend), at the same VNS parameters. The text reports no test. Reproduced when Qo is lower
    after vagotomy in all 3 animals and the drop in heart rate during VNS is smaller after it in
    all 3; partially reproduced when only Qo is lower in all 3, or both hold in two. A paired
    two-tailed t test on Qo (Methods, for comparisons within an animal) is reported. The paper and
    its code do not say how the heart rate response is measured; readings are (a) mean heart rate
    during the 10 s train minus the mean over the 10 s before it, and (b) the largest departure
    from that baseline during the train.
- id: fig3d-proximal-vagotomy
  statement: After proximal vagotomy, vagus nerve stimulation no longer changes breathing but the NE
    voltammetry signal is not affected.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the efferent
    vagus and splanchnic nerves, paragraph 2; Figure 3D
  quote: when VNS is delivered after proximal vagotomy, the breathing response disappears but the NE
    voltammetry signal is not affected
  criterion: The part on the NE signal is a claim of absence and decides the outcome. The text and
    legend name no test for it; the Methods name a paired two-tailed t test for comparisons within
    an animal, significant at P < 0.05. Reproduced when that test on Qo (the paper's Qo algorithm)
    before and after proximal vagotomy in 3 animals gives p of 0.05 or more, and not reproduced
    when it gives less. The size of the change is given for each animal, as 3 pairs have little
    power. Whether the breathing rate response shrinks in each animal is reported, measured by the
    two readings of fig3c-distal-vagotomy applied to breathing rate.
- id: fig3e-efferent-not-afferent
  statement: Optogenetic stimulation of efferent vagal fibers (ChAT-ChR mice) elicits the NE signal in
    the spleen, and stimulation of afferent fibers (Vglut2-ChR mice) does not.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the efferent
    vagus and splanchnic nerves, paragraph 2; Figure 3E
  quote: selective activation of efferent vagal fibers by optogenetic VNS in ChAT–ChR mice, elicits
    the NE signal in the voltammogram. In contrast, selective activation of afferent vagal fibers,
    by optogenetic VNS in Vglut2–ChR mice, does not elicit a NE signal
  criterion: Qo by the paper's Qo algorithm in 3 ChAT-ChR and 3 Vglut2-ChR animals (Figure 3E
    legend). The text reports no test; the algorithm decides whether a signal is present.
    Reproduced when all ChAT-ChR animals give a valid window and no Vglut2-ChR animal does (Qo
    zero); partially reproduced when some Vglut2-ChR animals give one but every ChAT-ChR Qo is
    above every Vglut2-ChR Qo. The LED voltage used is not stated; readings are (a) each animal's
    highest and (b) the mean over its recordings, with a signal in any of them counted as present.
- id: fig3f-splanchnic-elicits
  statement: Electrical stimulation of the left splanchnic nerve elicits the NE voltammetry signal in
    the spleen.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the efferent
    vagus and splanchnic nerves, paragraph 3; Figure 3F
  quote: We found that stimulation of the splanchnic nerves elicits the NE voltammetry signal in the
    spleen
  criterion: Splanchnic recordings at 500 uA, 100 us, 10 s and 2, 4 or 30 Hz (Figure 3F legend). A
    signal is a valid window under the paper's Qo algorithm. The paper gives no test and no
    fraction of animals. Reproduced when every animal has a signal at one or more of the
    frequencies; partially reproduced when most do. The fraction at each frequency is reported.
- id: fig3g-splanchnic-frequency
  statement: Splanchnic nerve stimulation at 30 Hz produces higher Qo than at 2 Hz.
  source: Results, NE voltammetry signal is responsive to bioelectronic activation of the efferent
    vagus and splanchnic nerves, paragraph 3; Figure 3G
  quote: Splanchnic nerve stimulation at high pulsing frequency (30 Hz) consistently produces higher
    Qo than at low pulsing frequency (2 Hz)
  criterion: Qo by the paper's Qo algorithm at 2 (n = 8), 4 (n = 8) and 30 Hz (n = 6), by a one-way
    ANOVA with multiple comparisons (Figure 3G legend). The p-values are printed only in the
    figure. Reproduced when Qo at 30 Hz exceeds that at 2 Hz at p < 0.05 in the post hoc
    comparison; partially reproduced when the mean is higher without p < 0.05. The post hoc test
    is not named; readings are (a) Tukey-Kramer, the MATLAB default, and (b) Bonferroni. Whether
    n counts animals or recordings is not said; readings are (a) one mean value per animal and
    frequency and (b) every recording. The number of animals with both frequencies in which 30 Hz
    is higher is reported, as it bears on "consistently".
- id: fig4a-shape-consistent
  statement: Averaged voltammograms have qualitatively consistent shapes across NE injection and
    splenic, splanchnic and vagus nerve stimulation.
  source: Results, NE voltammetry signal maintains its shape across stimulation conditions,
    paragraph 1; Figure 4A
  quote: When overlaid, averaged raw voltammograms from all stimulation conditions have qualitatively
    consistent shapes
  criterion: The paper judges this by overlay and gives no measure. The features its code looks for
    are used. The voltammogram averaged over the integration window and then over animals, per
    condition (Figure 4A), must have an oxidation peak within 4 SD of the mean NE position with a
    trough on each side (dynamicband.m). Reproduced when every condition present has them, with at
    least two conditions; partially reproduced when most do. The pairwise Pearson correlations of
    the averages are reported. Saline is not a stimulation condition and is left out.
- id: fig4c-eo-similar
  statement: The NE oxidation potential is consistent among animals within a stimulation condition and
    similar across conditions.
  source: Results, NE voltammetry signal maintains its shape across stimulation conditions,
    paragraph 1; Figure 4C
  quote: Values for NE oxidation potential were consistent among animals within same stimulation
    condition, and similar across different stimulation conditions
  criterion: A claim of absence, judged on the ANOVA with multiple comparisons that the Figure 4
    legend names, at P < 0.05 (Methods). One Eo per animal (dynamicband.m, read off the recorded
    voltage), for NE injection (6 animals), SpNS (11), splanchnic (9) and VNS (10), without
    saline. Reproduced when the one-way ANOVA gives p of 0.05 or more; not reproduced when it gives
    less. The post hoc comparisons (Tukey-Kramer, the MATLAB default), the condition means and the
    SD within each condition are reported. The recording that stands for an animal is not stated;
    the main result takes the one with the largest peak, as main.m does for Eo, and the mean over
    recordings is a variant.
- id: fig4de-ranges
  statement: Across all modalities, peak oxidation currents range from 21.5 to 688.3 nA and Qo from 2.3
    to 121.7 uC.
  source: Results, NE voltammetry signal maintains its shape across stimulation conditions,
    paragraph 1; Figure 4D and 4E
  quote: Peak oxidation currents ranged from 21.5 to 688.3 nA, while Qo ranged from 2.3 to 121.7 µC
    across all modalities
  expected:
  - quantity: lowest peak oxidation current
    value: 21.5
    tolerance: 2.15
    unit: nA
  - quantity: highest peak oxidation current
    value: 688.3
    tolerance: 68.83
    unit: nA
  - quantity: lowest Qo
    value: 2.3
    tolerance: 0.23
    unit: uC
  - quantity: highest Qo
    value: 121.7
    tolerance: 12.17
    unit: uC
  criterion: Peak oxidation current and Qo by the paper's Qo algorithm, over recordings with a valid
    window, since the reported minimum is above zero. Two details are open. The peak can be (a) the
    maximum of io, trough to peak (Methods), or (b) the current at Eo, which the code stores as
    io_max (quantifyFSCV.m, AddtoTable.m). The values can be (a) one per animal and condition, as
    Figure 4 counts animals, taking the recording with the largest Qo, (b) the mean over an
    animal's recordings, or (c) every recording. Reproduced when all four bounds are within
    tolerance under one combination of readings; partially reproduced when, under one combination,
    all values lie inside the two reported ranges widened by 10% of each bound but a bound is not
    reached.
- id: fig4de-vns-below-spns
  statement: Vagus nerve stimulation produces lower Qo and lower peak oxidation current than splenic
    nerve stimulation.
  source: Results, NE voltammetry signal maintains its shape across stimulation conditions,
    paragraph 1; Figure 4D and 4E
  quote: even though VNS parameters were relatively lower than SpNS, VNS produced lower Qo and peak io
    (Fig. 4d, e) despite causing significant drops in heart rate and changes in breathing
  criterion: Peak oxidation current and Qo per animal, SpNS (11 animals) and VNS (10), by an ANOVA
    over the conditions of Figure 4 with multiple comparisons (Figure 4 legend). The p-values are
    printed only in the figure. Reproduced when both measures are lower for VNS than for SpNS at
    p < 0.05 in the post hoc comparison; partially reproduced when both means are lower but one or
    both lack p < 0.05. Open details and their readings are the conditions entered, (a) NE, SpNS,
    splanchnic and VNS, or (b) these and saline; the post hoc test, (a) Tukey-Kramer, the MATLAB
    default, or (b) Bonferroni; and the value for an animal, (a) its recording with the largest Qo
    or (b) the mean over its recordings. The peak is the maximum of io, with the code's io_max as a
    variant.
- id: vns-heart-rate-drop
  statement: The vagus nerve stimulation used caused significant drops in heart rate and changes in
    breathing.
  source: Results, NE voltammetry signal maintains its shape across stimulation conditions,
    paragraph 1
  quote: VNS produced lower Qo and peak io (Fig. 4d, e) despite causing significant drops in heart rate
    and changes in breathing
  criterion: The paper names no test or measure for this statement. The Methods name a paired
    two-tailed t test for comparisons within an animal, significant at P < 0.05. Per animal, heart
    rate and breathing rate during electrical VNS of the intact nerve at its highest intensity
    against the 10 s before it. Readings of the response are (a) the mean over the 10 s train and
    (b) the lowest heart rate, and the largest departure of breathing rate, during the train.
    Reproduced when heart rate is lower at p < 0.05 and breathing rate changes in most animals;
    partially reproduced when only the heart rate part holds. No size is given for a change in
    breathing; it is counted when it exceeds 2 SD of the breathing rate before stimulation, a
    choice the paper does not make.
- id: fig5b-spns-suppresses-tnf
  statement: Splenic nerve stimulation before LPS lowers plasma TNF compared with sham stimulation.
  source: Results, NE voltammetry signal during splenic nerve stimulation is predictive of subsequent
    TNF suppression in LPS endotoxemia, paragraph 1; Figure 5B
  quote: we found that, overall, SpNS elicits suppression of TNF compared to sham stimulation
  criterion: Plasma TNF 90 min after LPS, animals with 3 min of SpNS (17, Discussion, paragraph 9)
    against sham animals, by an unpaired two-tailed t test (Figure 5B legend; Methods). The p-value
    is printed only in the figure. Reproduced when TNF is lower after SpNS at p < 0.05; partially
    reproduced when the mean is lower without p < 0.05.
- id: fig5b-non-responders
  statement: Of 17 stimulated animals, at least 3 had TNF values similar to those of sham-stimulated
    controls.
  source: Discussion, paragraph 9; Figure 5B
  quote: out of 17 stimulated animals, at least 3 have TNF values similar to those of sham-stimulated
    controls
  criterion: The number of stimulated animals whose TNF is similar to sham. "Similar" is not
    defined; readings are (a) at or above the lowest sham value and (b) at or above the sham mean
    minus one SD. Reproduced when at least 3 of the stimulated animals qualify under one reading.
- id: fig5c-qo-tnf-correlation
  statement: Qo during splenic nerve stimulation is inversely related to later TNF suppression. Small
    Qo goes with low TNF, and large Qo with TNF close to that of sham animals.
  source: Results, NE voltammetry signal during splenic nerve stimulation is predictive of subsequent
    TNF suppression in LPS endotoxemia, paragraph 1; Figure 5C
  quote: smaller values of Qo are associated with TNF suppression, whereas greater values of Qo are
    associated with TNF values comparable to sham stimulation
  criterion: Spearman's rank correlation of Qo during the 3 min SpNS with plasma TNF in the same
    stimulated animals (Figure 5C legend; Methods, Data analysis and statistics). The p-value is
    printed only in the figure. Qo is by the paper's Qo algorithm, with the stimulus end at 3 min
    and the whole recording used (at least 10 min after stimulation, Methods, Endotoxemia model)
    in place of the 180 s segment of main.m, which would end with the train. Reproduced when rho
    is positive (higher Qo, higher TNF) at p < 0.05; partially reproduced when rho is positive
    without p < 0.05.
- id: fig5c-variance-explained
  statement: Qo explains about 40% of the variance in TNF values.
  source: Results, NE voltammetry signal during splenic nerve stimulation is predictive of subsequent
    TNF suppression in LPS endotoxemia, paragraph 1; Figure 5C
  quote: about 40% of the variance in TNF values is explained by Qo
  expected:
    quantity: variance in TNF explained by Qo
    value: 40
    tolerance: 4
    unit: "%"
  criterion: Qo and TNF of the stimulated animals, as in fig5c-qo-tnf-correlation. The Methods fit a
    power model with MATLAB's model fitting package, and the Figure 5C legend calls it a
    second-order power fit. The equation is not given; readings are the r2 of (a) TNF = a*Qo^b + c,
    MATLAB's two-term power model, (b) TNF = a*Qo^b, and (c) the square of Spearman's rho.
    Reproduced when one reading is within tolerance.
EOF
python tools/claims_check.py claims/mughrabi-2023.yaml paper/10.1186-s12974-023-02902-x.txt
grep -nE '—|[Rr]ather' claims/mughrabi-2023.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/mughrabi-2023.yaml'))['claims']
print(len(d),sum('quote' in c for c in d),sum('statistics' in c for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d))
E
grep -n 'Discussion' -A0 paper/*.txt | head -3; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mughrabi-2023.yaml` with 28 claims. The quote checker found every quote and reported one problem, so it exits non-zero. The problem is p = 0.026 (blood against PBS), which is printed only inside the Figure S1a image; I confirmed it by reading that image.

**Text read**
- I read the version of record from Europe PMC (PMC10583388), including Methods, legends and the Discussion.
- I also read Additional file 1: the Supplementary Methods and the Figure S1 image.
- I read the MATLAB files of the linked repository, `mgerber000/SpleenFSCV`, at commit cc9ae17. It holds the pipeline from raw sweeps to oxidation charge (Qo), but no code for the statistics, the fits or the vagotomy comparisons.
- I did not open the SPARC files, or the data and parameter files in that repository.

**Counts**

| Field | Claims |
|---|---|
| Quote | 28 |
| Criterion | 28 |
| Expected values | 5 |
| Statistics | 3 |

The p = 0.010 for spleen against blood was also read from the Figure S1a image. The checker passes it only because the text prints 0.01 for another test.

**Missing from what was supplied**
- **Main figures:** there was no PDF, and my attempts to fetch one from the publisher and Europe PMC failed (503 and 403). Any p and r² values printed only in Figures 2b–d, 3b, 3g, 4c–e, 5b and 5c are therefore not recorded. The criteria use the tests the paper names, and none depends on those values.
- **Sham animals in Figure 5b:** the text does not give their number.

**Details the paper leaves open, with the readings named**
- **Recording that stands for an animal:** highest intensity or largest signal, the mean over recordings, or (for reserpine) the intensity common to both groups. For lidocaine, the recordings next to the application or the means before and after.
- **Post hoc test after ANOVA:** Tukey-Kramer (the MATLAB default) or Bonferroni.
- **Unpaired t test:** equal variances (the MATLAB default), with Welch as a variant.
- **n in Figure 3g:** animals or recordings.
- **Conditions in the Figure 4 ANOVA** (peak current and Qo): with or without saline.
- **Peak oxidation current:** the maximum trough-to-peak current (Methods) or the current at the oxidation potential (code).
- **Sub-threshold injections in Figure 1d:** entered as zero or left out.
- **Heart rate and breathing responses:** the mean change or the largest change during the 10 s train.
- **"Within seconds":** under 10 s or under 60 s.
- **TNF "similar to sham":** at or above the lowest sham value, or at or above the sham mean minus one SD.
- **Power fit for the 40% of variance:** a·Qo^b + c, a·Qo^b, or the square of Spearman's rho.

**Points for the second reader**
- **Method and code disagree:** the supplement smooths the current over 10 s before integrating and sets Qo to zero when no signal is found. The code does not smooth, and returns NaN. The criteria follow the supplement, with the code's choices as variants.
- **My own choices:** the paper gives no fraction of animals for several claims, so the "most animals" rules are mine. So is the 2 SD rule for a change in breathing, which the file marks as such.

## End of run

22 turns, 4 minutes, $1.67 at API prices, result: success.
