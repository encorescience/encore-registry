# nwakamma-2024 · claims · run 52943929355

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; wc docs/protocol.md; ls claims/nwak* papers/*nwak* entries/*3522* targets/*3522* 2>/dev/null; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1089-neur.2024.0004.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers | head; cat papers/datasets/nwakamma-2024.yaml papers/nwakamma* 2>/dev/null; which pdftotext; pdftotext -layout paper/*.pdf - || python -c "
import glob
try:
 import pypdf
except ImportError: import fitz as pypdf
print(pypdf.__name__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ln "ds003522" claims/*.yaml claims/*/* 2>/dev/null | head; grep -lE "FOOOF|specparam" claims/*.yaml | head; python - <<'E'
from math import sqrt
try:
  from scipy import stats as s
  print(s.ttest_ind_from_stats(29.25,10.82,56,30.21,11.25,32,equal_var=False),s.ttest_ind_from_stats(29.25,10.82,56,30.21,11.25,32))
  print(s.ttest_ind_from_stats(13.48,2.16,56,14.62,2.76,32,equal_var=False),s.ttest_ind_from_stats(13.48,2.16,56,14.62,2.76,32))
  print(s.chi2_contingency([[22,34],[15,17]])[:2],s.chi2_contingency([[22,34],[15,17]],correction=False)[:2])
  def w(m1,s1,m2,s2,n1=56,n2=32):
    a,b=s1*s1/n1,s2*s2/n2;se=sqrt(a+b);df=(a+b)**2/(a*a/(n1-1)+b*b/(n2-1));t=s.t.ppf(.975,df);return m1-m2-t*se,m1-m2+t*se
  for x in [(29.25,10.82,30.21,11.25),(13.48,2.16,14.62,2.76),(120.12,5.19,116.81,15.01),(60.92,2.13,59.81,4.01),(95.2,3.34,93.45,6.26)]: print(x,w(*x),s.ttest_ind_from_stats(x[0],x[1],56,x[2],x[3],32,equal_var=False).pvalue)
  for b,l,h in [(-.832,-2.928,1.168),(-.926,-3.307,1.423),(-1.045,-2.763,.553),(-1.026,-3.297,1.166),(.407,-.049,.916),(.592,.131,1.136),(1.06,.233,1.964),(1.14,.131,2.253),(.049,.002,.096),(.045,-.077,.168),(-12.104,-22.453,-3.249),(9.183,.871,18.238),(.556,.042,1.124),(.529,.029,1.082)]:
    se=(h-l)/3.92; print(b,2*s.norm.sf(abs(b/se)))
except ImportError as e: print(e)
E
cd "$TMPDIR" && for u in PINE-Lab/HAPPE; do timeout 90 git clone -q --depth 1 https://github.com/$u happe && (cd happe; git log -1 --format='%H %cd'; ls; ls scripts* 2>/dev/null| head -80); done
```

**Agent calls Bash**

```bash
f=$(grep -lE "FOOOF|specparam" claims/*.yaml | head -1); echo $f; head -150 $f
```

```
claims/harris-2026.yaml
claims/manea-2024.yaml
claims/ribeiro-2022.yaml
claims/sennesh-2025.yaml
claims/vered-2026.yaml
No module named 'scipy'
217e646aec2fe9a5159eed43f1131af34d6d39fc Thu Mar 26 19:08:56 2026 -0700
1. pre-process
2. check
3. generate
4. validate
HAPPE Change Log (General).docx
HAPPE User Guide.docx
LICENSE
Packages
README.md
files
scripts
change_row_to_column.m
checkTapers.m
[... 18 more lines not kept]
```

```
claims/harris-2026.yaml
# Claims for Harris & Gong (2026), "Nested spatiotemporal theta-gamma waves organize hierarchical
# processing across the mouse visual cortex", Nature Communications, doi:10.1038/s41467-026-68893-4,
# tested on DANDI:000713 (Allen Institute Visual Behavior Neuropixels), which the paper reuses.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-18 as stated in docs/protocol.md.
#
# Text read. paper/10.1038-s41467-026-68893-4.txt, the version of record from PubMed Central
# (PMC13004855, JATS flattened): main text, figure legends, Methods, Table 1, Data and Code
# availability, followed by the text extracted from the Supplementary Information PDF
# (41467_2026_68893_MOESM1_ESM.pdf, Supplementary Figures 1 to 16 with legends). Equations survive
# as LaTeX. The Source Data file, the Transparent Peer Review file and Supplementary Movie 1 were
# not supplied; no claim needs them. No figure image was opened.
#
# Code read. SpatiotemporalMotifs.jl, the package the Code availability names (v0.4.0, Zenodo
# doi:10.5281/zenodo.14550386), read from github.com/brendanjohnharris/SpatiotemporalMotifs.jl at
# tag v0.4.0, commit 2acf9b4e29ce8d94e4eb054894d2807e91e296dc. It holds the session selection
# (scripts/calculations/session_selection.jl, posthoc_session_filter.jl), the per-session
# calculations (src/Calculations.jl, scripts/calculations/), shared utilities and statistics
# (src/Utils.jl) and one plotting script per figure (scripts/plots/fig2.jl to fig6.jl, figS1.jl
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/happe" && (git fetch -q --unshallow; git tag | tail; git log --format='%h %ad %s' --date=short | grep -v '^$' | head -60; git log --all -i --grep='3\.3' --format='%H %ad %s' --date=short | head; ls "1. pre-process" scripts/pipeline_steps scripts/ui scripts/support; grep -rniE "version" README.md | head; grep -rnE "HAPPE_?v?3|3\.3|happever|HAPPE ?[Vv]er" --include=*.m . | head -20)
```

```
217e646 2026-03-26 Merge branch 'master' of https://github.com/PINE-Lab/HAPPE
11139fa 2026-03-26 adding GSN 128 locs
238efe6 2025-01-21 Merge branch 'master' of https://github.com/PINE-Lab/HAPPE
6e1e382 2025-01-15 Merge pull request #16 from PINE-Lab/bos_working_branch
8db1a37 2024-12-13 Update paths for EEGLAB 2024
089978f 2024-12-06 Merge branch 'bos_working_branch' of https://github.com/PINE-Lab/HAPPE
af8a44d 2024-12-06 Condition onsetTag check
60e839c 2024-12-06 Fix Whitespace
dd0e9d5 2024-11-20 Merge branch 'master' of https://github.com/PINE-Lab/HAPPE
e8d792d 2024-10-24 Forces data as double
f446c52 2024-10-21 READIE Update
6b18f4d 2024-07-03 generateERPs hotfix
d21e81a 2024-07-03 eeglab update
fe78383 2024-06-27 uncomment
679a5c8 2024-06-27 Merge branch 'master' of https://github.com/PINE-Lab/HAPPE
e24b4b2 2024-06-27 update EEGLAB
bc10050 2024-04-23 Correct typo
e53acdd 2024-04-10 Merge branch 'master' of https://github.com/PINE-Lab/HAPPE Syncing versions
35fbfa3 2024-04-10 add READIE
3d37b7e 2024-04-04 Set loading bad channels table to comma delimiters.
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
from math import *
def tcdf_sf2(t,df,n=20000):
    # two-sided p by Simpson on theta substitution
    c=exp(lgamma((df+1)/2)-lgamma(df/2))/sqrt(df*pi)
    a,b=atan(abs(t)/sqrt(df)),pi/2
    f=lambda th: cos(th)**(df-1)
    h=(b-a)/n; S=f(a)+f(b-1e-12)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n))
    return 2*c*sqrt(df)*S*h/3
def tcrit(df):
    lo,hi=1.5,4
    for _ in range(50):
        m=(lo+hi)/2
        if tcdf_sf2(m,df,2000)>.05: lo=m
        else: hi=m
    return lo
for nm,m1,s1,m2,s2 in [("age",29.25,10.82,30.21,11.25),("edu",13.48,2.16,14.62,2.76),("len",120.12,5.19,116.81,15.01),("ch",60.92,2.13,59.81,4.01),("pct",95.2,3.34,93.45,6.26)]:
    n1,n2=56,32;a,b=s1*s1/n1,s2*s2/n2
    for k,se,df in [("welch",sqrt(a+b),(a+b)**2/(a*a/(n1-1)+b*b/(n2-1))),("pooled",sqrt(((n1-1)*s1**2+(n2-1)*s2**2)/86*(1/n1+1/n2)),86)]:
        d=m1-m2;t=tcrit(df);print(nm,k,round(d-t*se,3),round(d+t*se,3),"p",round(tcdf_sf2(d/se,df),4))
a,b,c,d=22,34,15,17;N=88
for y in (0,N/2):
    x=N*(max(abs(a*d-b*c)-y,0))**2/((a+b)*(c+d)*(a+c)*(b+d));print("chi",x,erfc(sqrt(x/2)))
p1,p2=22/56,15/32;se=sqrt(p1*(1-p1)/56+p2*(1-p2)/32);cc=.5*(1/56+1/32);print(p1-p2-1.96*se-cc,p1-p2+1.96*se+cc)
for b,l,h,p in [(-.832,-2.928,1.168,.421),(-.926,-3.307,1.423,.4374),(-1.045,-2.763,.553,.212),(-1.026,-3.297,1.166,.362),(.407,-.049,.916,.094),(.592,.131,1.136,.02),(.042,-.118,.201,.594),(.555,-.654,1.822,.374),(.714,-.242,1.684,.14),(-.264,-1.471,.931,.662),(-.238,-1.198,.647,.607),(-.051,-.225,.113,.546),(-.061,-.351,.224,.674),(1.06,.233,1.964,.015),(1.14,.131,2.253,.033),(.452,-.41,1.349,.308),(.334,-.389,1.09,.371),(.049,.002,.096,.039),(.045,-.077,.168,.463),(-12.104,-22.453,-3.249,.012),(9.183,.871,18.238,.035),(.556,.042,1.124,.041),(.529,.029,1.082,.046)]:
    se=(h-l)/3.92; print(b,p,"wald p",round(erfc(abs(b/se)/sqrt(2)),3))
print("alpha CPF mean CI",[round(1.96*s/sqrt(n),3) for s,n in [(1.311,56),(.913,32),(.954,56),(.851,32),(.966,56),(.895,32),(.537,56),(.461,32),(.62,56),(.578,32)]])
E
```

```
age welch -5.874 3.954 p 0.6975
age pooled -5.796 3.876 p 0.6941
edu welch -2.277 -0.003 p 0.0494
edu pooled -2.194 -0.086 p 0.0344
len welch -2.256 8.876 p 0.2355
len pooled -1.061 7.681 p 0.1359
ch welch -0.432 2.652 p 0.1538
ch pooled -0.189 2.409 p 0.093
pct welch -0.659 4.159 p 0.1501
pct pooled -0.281 3.781 p 0.0904
chi 0.48133848133848134 0.48781666432611526
chi 0.22026648497236734 0.6388369451845697
-0.3155226096605371 0.16373689537482278
-0.832 0.421 wald p 0.426
-0.926 0.4374 wald p 0.443
-1.045 0.212 wald p 0.217
-1.026 0.362 wald p 0.367
0.407 0.094 wald p 0.098
0.592 0.02 wald p 0.021
0.042 0.594 wald p 0.606
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/happe" && for c in d1abf91 1370467 b5418e8 80a389a 7806603; do echo "== $c"; git grep -hniE "'?(HAPPE)?ver('|ion)? *[=,]|happe ?v?3\.[0-9]|version 3" $c -- '*HAPPE_v3.m' '*setParams.m' '*README.md' | cut -c1-200| head -8; done; C=80a389a; git show "$C:scripts/pipeline_steps/happe_wavThresh.m"; git show "$C:scripts/pipeline_steps/happe_segRej.m" | head -150
```

```
== d1abf91
2:% HAPPE Version 3.2
52:% under the GNU General Public License version 3.
57:% under the terms of the GNU General Public License (version 3) as
135:ver = '3_2_0' ;
170:    params.HAPPEver = ver ;
18:- Calibration data when present is applied to the data. However, if the file
51:Version 3.7
55:Version 3.6
== 1370467
2:% HAPPE Version 3.3
52:% under the GNU General Public License version 3.
57:% under the terms of the GNU General Public License (version 3) as
140:ver = '3_3_0' ;
178:    params.HAPPEver = ver ;
18:- Calibration data when present is applied to the data. However, if the file
51:Version 3.7
55:Version 3.6
== b5418e8
2:% HAPPE Version 3.3
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/happe" && C=80a389a; git log -1 --format='%H %ad' $C; git show "$C:scripts/pipeline_steps/happe_detectBadChans.m"; git show "$C:scripts/pipeline_steps/happe_reduceLN.m" | head -90; git show "$C:1. pre-process/HAPPE_v3.m" | grep -nE "filt|butter|reref|interp|segment|wavThresh|pop_|version" | cut -c1-220 | head -120; git show $C:scripts/ui/setParams.m | grep -nE "segRej|jointprob|minAmp|maxAmp|wavelet|legacy|softThresh|lowDensity" | cut -c1-200 | head -60
```

```
80a389a31a81a5446067df59542a7dddf3d17388 Mon Jul 24 10:00:07 2023 -0700
% happe_detectBadChans() - A helper script for HAPPE that detects and
%                          rejects bad channels from the data and assesses
%                          the data quality of this file.
%
% Usage: 
%   >> [EEG, dataQC] = happe_detectBadChans(inEEG, params, dataQC, chanIDs, currFile)
%
% Inputs:
%   inEEG    - The EEG, in EEGLAB (Delorme & Makeig, 2004) format, from 
%              which to remove bad channels.
%   params   - The struct of the HAPPE params struct containing all the
%              relevent information for detecting bad channels, including 
%              whether to perform the legacy or default method of 
%              rejection.
%   dataQC   - The matrix holding the data quality assessment metrics.
%   chanIDs  - The matrix holding the channels of interest for the current 
%              subject.
%   currFile - The index of the current file in the list of file names.
%              Used in updating the dataQC variable.
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && (cd happe; git show "80a389a:1. pre-process/HAPPE_v3.m" | sed -n 548,625p | grep -vE '^ *$'); git clone -q --depth 1 --branch 1.0.0 https://github.com/fooof-tools/fooof fooof100 && cd fooof100 && git log -1 --format=%H && grep -nE "_gauss_std_limits|_bw_std_edge|_cf_bound|_ap_percentile|peak_width_limits=|bwl|\* 2\]|gauss_overlap" fooof/objs/fit.py | head -50; grep -n "def _create_peak_params" -A45 fooof/objs/fit.py | tail -20; cat fooof/analysis/periodic.py | sed -n 1,60p; grep -n "freq_res\|warn" fooof/objs/fit.py | head -20
```

```
try [EEG, lnMeans] = happe_reduceLN(EEG, params.lineNoise, ...
                    lnMeans) ;
                EEG.setname = [EEG.setname '_ln'] ;
            catch ME
                fprintf(2, 'ERROR: Line noise reduction failed.\n') ;
                rethrow(ME) ;
            end
            pop_saveset(EEG, 'filename', strrep(FileNames{currFile}, ...
                inputExt, '_lnreduced.set')) ;
            %% RESAMPLE DATA
            % If the user enabled downsampling, resample the data to the
            % user-specified frequency using EEGLAB functionality.
            if params.downsample
                fprintf(['Resampling the data to ' num2str(params.downsample) ...
                    ' Hz...\n']) ;
                EEG = pop_resample(EEG, params.downsample) ;
            end
            %% FILTER AND SAVE INTERMEDIATE FILE
            % If not an ERP paradigm, filter the data using user-specified
            % high- and low-passes. Save the filtered dataset to the
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A22 "logistic" claims/*.yaml | grep -iE "criterion|tolerance|log odds" | head -12; ls -t claims | head -3; grep -c "" docs/protocol.md; grep -hn "tolerance: " claims/sennesh-2025.yaml | head -3
```

```
claims/adams-2017.yaml-277-  criterion: The paper gives neither the preliminary analysis nor a measure of reliability.
claims/adams-2017.yaml-296-    tolerance: 5
claims/adams-2017.yaml-299-    tolerance: 1.2
claims/allen-2026.yaml-575-    tolerance: 0
claims/allen-2026.yaml-578-    tolerance: 0
claims/allen-2026.yaml-581-    tolerance: 0
claims/allen-2026.yaml-584-    tolerance: 6.47
claims/allen-2026.yaml-588-    tolerance: 4.23
claims/anderson-2025.yaml-109-#   of the 52 Plaid experiments; the log odds of the average bout probability per frame are added, the
claims/anderson-2025.yaml-129-  criterion: Equation 1 of the Methods gives the Plaid laser power at sample as 750 mW times (0.5
claims/andrews-2024.yaml-717-  - {quantity: odds ratio cluster 5, value: 10.235, tolerance: 6.11}
claims/andrews-2024.yaml-718-  - {quantity: odds ratio cluster 6, value: 8.294, tolerance: 5.65}
zynudheen-2026.yaml
zhuang-2025.yaml
zhu-2022.yaml
819
117:    tolerance: 0
120:    tolerance: 0
123:    tolerance: 0
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && git clone -q https://github.com/fooof-tools/fooof fooof100; cd fooof100 && git tag; git checkout -q v1.0.0 2>/dev/null || git checkout -q $(git tag | grep '1.0.0$'); git describe --tags; git log -1 --format=%H; grep -nE "_gauss_std_limits|_bw_std_edge|_cf_bound|_ap_percentile|bwl|\* 2|min_peak_height|peak_threshold" fooof/objs/fit.py | head -50;  grep -n "peak_params = " -A25 fooof/objs/fit.py | tail -45; sed -n 1,140p fooof/analysis/periodic.py
```

```
v0.1.0
v0.1.1
v0.1.2
v0.1.3
v1.0.0
v1.1.0
v1.1.1
v2.0.0rc0
v2.0.0rc1
v2.0.0rc2
v2.0.0rc3
v2.0.0rc4
v2.0.0rc5
v2.0.0rc6
v2.0.0rc7
v1.0.0
e27e1424a26d7aef8010a61ae3d06e36c6d77e40
23:_ap_percentile_thresh : float
29:_cf_bound : float
31:_bw_std_edge : float
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/nwakamma-2024.yaml <<'E'
# Claims for Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman & Morris (2024), "Slowing of
# Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury",
# Neurotrauma Reports 5(1):448-461, doi:10.1089/neur.2024.0004, on OPENNEURO:ds003522.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1089-neur.2024.0004.txt, the version of record as served by PubMed Central
# (PMC11044859, JATS flattened), with main text, Methods, figure legends and Tables 1 to 3, and
# paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf, the supplement (3 pages, with Supplementary
# Table 1, Supplementary Figures 1 to 3, the text of S2, and a relative power table headed "Table 2",
# which the main text calls Supplementary Table S2). No PDF of the main article was supplied, so
# Figures 1 to 4 were read from their legends only; their numbers are in the text and tables. The
# supplement is not in the .txt file, so tools/claims_check.py run on the .txt alone cannot find
# values printed only there (Supplementary Tables 1 and 2, Supplementary Figure 3). They were read
# from the PDF. Findings that only the supplement states carry `inferred` and not `quote`.
# The Discussion sends the reader to the supplement for the loss of participants at month 4; the
# supplement supplied has no such table.
#
# Code read. The paper links no analysis code ("custom-written scripts within MATLAB 2020b" and a
# JupyterLab notebook are not shared). The two public packages it names were read for defaults.
# - HAPPE, github.com/PINE-Lab/HAPPE, commit 80a389a31a81a5446067df59542a7dddf3d17388 (2023-07-24),
#   the last commit before the update to 4.0; its HAPPE_v3.m says version 3.3. The repository has no
#   tags, and which 3.3 commit the authors ran is not stated.
# - FOOOF 1.0.0, github.com/fooof-tools/fooof, tag v1.0.0,
#   commit e27e1424a26d7aef8010a61ae3d06e36c6d77e40.
#
# Data the paper used (Methods). 88 participants, 56 with mTBI and 32 age- and sex-matched controls
# (29.60 +/- 10.92 years, 37 female), recruited in Albuquerque. mTBI participants had a Glasgow Coma
# Scale of 13 to 15 and loss of consciousness of 30 min or less. Three sessions, "week 2" (3 to 14
# days after injury, EEG and cognitive tests), and cognitive tests again about 2 and 4 months after
# the week 2 visit. Only week 2 EEG is used. EEG has 64 channels (Brain Vision, LiveAmp 64), 500 Hz,
# online reference CPz, ground APz, 0.5 to 100 Hz, with a bipolar vertical EOG. The recording is an
# auditory oddball task; eyes open and eyes closed rest were "extracted from the first and last 2
# min", and only eyes closed (EC) data are analysed. Other variables are age, sex, years of
# education, days from injury to first visit, and the NIH EXAMINER scores (cognitive control,
# fluency, working memory and executive composite) at each of the three sessions. No data from
# outside these recordings are used.
#
# Method shared by the claims. Criteria below refer to these parts by letter.
#
# A. Preprocessing (Methods, Electroencephalography data processing). HAPPE 3.3 on EC data. 1 to 100
#    Hz band-pass; 60 Hz line noise removed by CleanLine; bad channels found with HAPPE's default
#    method; wavelet thresholding with a hard Bayesian threshold; 2 s segments, rejected by joint
#    probability; bad channels interpolated (spherical); average reference over all channels.
#    Defaults from the HAPPE code (80a389a). Line noise at 60 and 120 Hz (happe_reduceLN.m). Bad
#    channels by flatline of 3 s, channel correlation 0.1 and line noise 20, then normed 1 to 100 Hz
#    spectrum outside -5 to 3.5 SD, then channel correlation 0.8 and line noise 6
#    (happe_detectBadChans.m, not low density). Wavelet bior4.4 at level 9 for 500 Hz data, Bayes,
#    Hard, LevelDependent (happe_wavThresh.m, non-ERP). Joint probability at 3 SD, local and global
#    (happe_segRej.m). The code runs line noise removal before the band-pass; the Methods list the
#    band-pass first. The Methods' order is the main one, the code's a variant.
#    Open in A.
#    A1. Which EC samples. The text does not say how EC and eyes open are placed in "the first and
#        last 2 min". Readings are (i) all EC samples from both ends of the recording, joined; (ii)
#        EC from the first period only; (iii) EC from the last period only. Supplementary Table 1
#        gives a file length of 120.12 +/- 5.19 s (mTBI) and 116.81 +/- 15.01 s (control), so the
#        reading that yields about 120 s per participant is the best supported.
#    A2. Whether CPz, the online reference, is restored before average referencing. HAPPE offers it as
#        a user option. Supplementary Table 1 (60.92 good channels are 95.20%) implies 64 channels
#        were submitted. Main reading, the 64 channels as recorded; variant, CPz restored.
#
# B. Power spectra (Methods, Electroencephalography analysis). Welch's method, 2 s Hamming window, 50%
#    overlap, per channel, untransformed power, bins from 1 to 50 Hz at a resolution of 1 Hz. A 2 s
#    window gives 0.5 Hz bins by default.
#    Open in B.
#    B1. How 1 Hz resolution was reached. Main reading, power evaluated at the whole frequencies 1, 2
#        ... 50 Hz (the reading that "1- to 50-Hz frequency bins" and the whole-number canonical
#        peak frequencies of the supplement support, see E). Variant, the 0.5 Hz grid.
#    B2. Whether Welch runs over the kept segments joined end to end, or within each 2 s segment (one
#        window) with the spectra averaged. Both are run.
#    B3. How a region's spectrum is formed. "Individual whole-brain and FP-ROI power spectra were then
#        extracted and decomposed" is read as one spectrum per participant and region, the mean of
#        its channels' linear power, fitted once (main). Variants, the mean of log10 power, and one
#        fit per channel with the parameters averaged over channels.
#    Whole brain is all EEG channels. FP-ROI is Fz, F3, F4, Pz, P3 and P4 (Methods).
#
# C. Parameterization (Methods). FOOOF 1.0.0 with peak_width_limits 2 to 12, max_n_peaks 8,
#    min_peak_height 0, peak_threshold 2, aperiodic_mode fixed, fitted over 1 to 50 Hz. Exponent and
#    offset are the aperiodic parameters. The alpha peak is the peak of highest aperiodic-adjusted
#    power with its centre in 5 to 15 Hz, the beta peak the same in 16 to 31 Hz (Methods; the Results
#    call the second peak beta1, 13 to 21 Hz, but the search range is 16 to 31 Hz). Its centre
#    frequency, power and bandwidth are the measures. Participants with R2 below 0.95 are excluded.
#    Open in C.
#    C1. Bandwidth. FOOOF's peak_params_ bandwidth is twice the Gaussian SD and cannot be below the
#        lower width limit of 2 (fit.py, _create_peak_params and _gauss_std_limits). Table 2 reports
#        mean alpha bandwidths of 1.40 to 1.56, so these are not that quantity under the stated
#        settings; the Gaussian SD (gaussian_params_, floor of 1) can give them. Both are run. The two
#        differ by a factor of exactly 2, so the p-value is the same.
#    C2. Power. Height above the aperiodic fit (peak_params_, main) or Gaussian height
#        (gaussian_params_, variant).
#    C3. A participant with no peak in a range is left out of that range's model. The Methods say
#        all participants had peaks above the aperiodic component, not that each range had one.
#
# D. Group test (Methods, Statistical analysis). Binomial logistic regression of group on one measure,
#    with years of education, age and sex as covariates; one model per measure; two-sided p of the
#    measure's coefficient; alpha 0.05. Participants with Cook's distance above 0.5 are influential
#    outliers; the paper says they were "checked", not what was done, so they are kept (main) and the
#    result without them is shown.
#    Coding. The Methods do not say which group is coded 1. The log odds are positive where the mTBI
#    mean is lower (Table 2, Table 3), so control is 1 and mTBI is 0.
#    Correction. "FDR-corrected p values are presented" follows the sentence on simple slopes. The
#    printed group p-values agree with their own printed 95% CIs without correction (log odds 0.592,
#    CI 0.131 to 1.136, gives about 0.02), so group tests are read as uncorrected.
#    The interval method is not stated; profile likelihood, R's default for glm, is a standard choice.
#    Log odds are per raw unit of the measure (Hz, or relative power from 0 to 1).
#
# E. Canonical measures (Supplement, section 2). Bands are delta 1 to 4, theta 5 to 8, alpha 9 to 12,
#    beta1 13 to 21, beta2 22 to 30, gamma 31 to 50 Hz, from the spectra of B without FOOOF.
#    Open in E.
#    E1. Relative power. Readings are (i) summed power in the band over summed power from 1 to 50 Hz;
#        (ii) the same with trapezoidal integrals. Under (i) on the 1 Hz grid the six bands add to 1;
#        the whole-brain means printed add to 0.962 (mTBI) and 0.941 (control), which favours a form
#        such as (ii). Each is computed from the region's mean spectrum, and as a variant per channel
#        and then averaged.
#    E2. Alpha peak frequency is not defined. It is read as the frequency of highest power in the
#        alpha band, over (i) 8 to 12 Hz (the main text's canonical alpha; Supplementary Figure 2 has
#        points near 8 Hz) or (ii) 9 to 12 Hz (the supplement's band). The whole-brain means printed
#        are whole-number sums over the groups (553/56 = 9.875, 329/32 = 10.281), so one whole
#        frequency per participant from one regional spectrum is the reading supported.
#
# F. Longitudinal model (Methods, Statistical analysis; Results, Week 2 resting-state
#    electroencephalography metrics). mTBI group only. Linear mixed-effects model of one EF score on
#    week 2 FP alpha centre frequency, time, and their interaction, with years of education, age and
#    sex, and a participant-specific random intercept and slope. All available sessions are used
#    (the Discussion says missing data are handled by the model).
#    Open in F.
#    F1. Coding of time. One coefficient is printed for the interaction, so time is numeric. Readings
#        are (i) session number, in steps of 1; (ii) months, 0, 2 and 4. The size of the coefficient
#        depends on it.
#    F2. The random slope's variable is not named; time is the only predictor that varies within a
#        participant, so it is time. If that fit is singular or fails, the fit with a random
#        intercept only is shown beside it.
#    F3. Degrees of freedom and estimation are not stated. Satterthwaite with REML is a standard
#        choice; the normal approximation is shown.
#    F4. Centring of alpha frequency is not stated. It does not change the interaction.
#
# Expected values and tolerances. For group means the tolerance is the half-width of the 95%
# confidence interval of the mean, 1.96 SD/sqrt(n), from the SD and n printed, because 10% of the
# value is larger than the group difference for frequencies and education. For log odds and mixed
# model coefficients it is half the width of the 95% CI printed. Other values use 10% unless the
# claim says otherwise.
#
# Not made into claims. The Methods describe multiple linear regressions between week 2 EEG measures
# and EF at each time point; no result of theirs is reported. The Methods name R "Version 12.0", which
# is not an R release number; nothing rests on it.
schema_version: 2
paper: doi:10.1089/neur.2024.0004
claims:
- id: table1-cohort-matched
  statement: The cohort is 56 mTBI and 32 control participants who do not differ in age (29.25
    against 30.21 years) or in the proportion of females (22 against 15); mTBI participants were
    first seen 10.42 days after injury on average.
  source: Results, Participant characteristics, paragraph 1; Table 1
  quote: given that participants were age and sex matched, no significant differences were observed
    in age or sex
  statistics:
  - about: age, mTBI against control
    test: t-test
    p: 0.695
    ci:
      level: 0.95
      low: -5.885
      high: 3.947
      unit: years
    n: 56 mTBI and 32 control participants
  - about: proportion of females, mTBI against control
    test: chi-squared test of proportions
    p: 0.638
    ci:
      level: 0.95
      low: -0.315
      high: 0.163
    n: 56 mTBI and 32 control participants
  expected:
  - quantity: mTBI participants
    value: 56
    tolerance: 5.6
  - quantity: control participants
    value: 32
    tolerance: 3.2
  - quantity: mean age, mTBI
    value: 29.25
    tolerance: 2.93
    unit: years
  - quantity: mean age, control
    value: 30.21
    tolerance: 3.02
    unit: years
  - quantity: female mTBI participants
    value: 22
    tolerance: 2.2
  - quantity: female control participants
    value: 15
    tolerance: 1.5
  - quantity: mean days from injury to first visit, mTBI
    value: 10.42
    tolerance: 1.04
    unit: days
  criterion: Tests named in Methods, Statistical analysis (t-test for age, chi-squared test of
    proportions for sex). The variants are not named, but the means, SDs and counts of Table 1
    give the printed p-values and intervals with Welch's t-test and with the continuity-corrected
    two-sample test of proportions, so those are used. An absence claim. The matching is
    reproduced when neither test has p < 0.05 and the counts and means are within tolerance;
    partially reproduced when neither test is significant but a count or mean is outside
    tolerance; not reproduced when either test has p < 0.05.
- id: table1-education-differs
  statement: The mTBI group has fewer years of education than the control group (13.48 against
    14.62 years).
  source: Results, Participant characteristics, paragraph 1; Table 1
  quote: There was a significant difference in years of education between groups
  statistics:
  - about: years of education, mTBI against control
    test: t-test
    p: 0.049
    ci:
      level: 0.95
      low: -2.283
      high: -0.002
      unit: years
    n: 56 mTBI and 32 control participants
  expected:
  - quantity: mean years of education, mTBI
    value: 13.48
    tolerance: 0.57
    unit: years
  - quantity: mean years of education, control
    value: 14.62
    tolerance: 0.96
    unit: years
  criterion: t-test (Methods, Statistical analysis). The variant is not named; the means and SDs of
    Table 1 give p of about 0.049 with Welch's test and about 0.034 with the pooled test, so
    Welch's is used and the pooled one shown. Reproduced when p < 0.05 with the mTBI mean lower.
    Partially reproduced when the mTBI mean is lower and both means are within tolerance but p
    is 0.05 or more. Tolerances are 95% CI half-widths of the means (header).
- id: supptable1-preprocessing-quality
  statement: The EEG quality measures from preprocessing do not differ between groups, for file
    length (120.12 against 116.81 s), number of good channels (60.92 against 59.81) and percentage
    of good channels (95.20 against 93.45).
  source: Supplement, Supplementary Table 1
  inferred: Read from the numbers of Supplementary Table 1; no sentence of the main text or of the
    supplement states the comparison.
  statistics:
  - about: file length in seconds, mTBI against control
    p: 0.235
    ci:
      low: -2.25
      high: 8.87
      unit: s
  - about: number of good channels, mTBI against control
    p: 0.152
    ci:
      low: -0.42
      high: 2.65
  - about: percentage of good channels, mTBI against control
    p: 0.152
    ci:
      low: -0.66
      high: 4.15
  criterion: Preprocessing as in part A of the header. File length is the duration of the EC data
    given to HAPPE; good channels are those left after HAPPE's bad channel detection (columns of its
    data quality output, happe_detectBadChans.m). The supplement names no test; the printed means
    and SDs with 56 and 32 participants give the printed p-values and intervals with Welch's
    t-test, so that is used. An absence claim. Reproduced when none of the three has p < 0.05,
    not reproduced when any has. The group means are reported beside the paper's under each
    reading of A1, as the file length bears on which EC samples were used.
- id: suppfig1-model-fit
  statement: The FOOOF models fit the spectra well, with mean R2 of 0.993 (mTBI) and 0.991
    (control) for the whole brain and 0.991 and 0.990 for the FP-ROI, and the fits shown all
    exceed the 0.95 exclusion threshold.
  source: Supplement, section 1 and Supplementary Figure 1; Methods, Electroencephalography
    analysis, paragraph 4
  inferred: The means are printed inside Supplementary Figure 1 and the lowest R2 is read from its
    histograms (about 0.965). Only the supplement's legend comments on them ("Mean
    goodness-of-fit metrics, in either whole brain or FPN FOOOF models, are above the 99th
    percentile"), taken to mean R2 of about 0.99 or more; the main text gives only the
    exclusion rule.
  expected:
  - quantity: mean R2, whole brain, mTBI
    value: 0.993
    tolerance: 0.005
  - quantity: mean R2, whole brain, control
    value: 0.991
    tolerance: 0.005
  - quantity: mean R2, FP-ROI, mTBI
    value: 0.991
    tolerance: 0.005
  - quantity: mean R2, FP-ROI, control
    value: 0.99
    tolerance: 0.005
  criterion: Parts A to C of the header; R2 is FOOOF's r_squared_, one per participant and region.
    Reproduced when the four means are within tolerance and no participant is below 0.95 in
    either region. Partially reproduced when no participant is below 0.95 but a mean is outside
    tolerance, or the means hold and participants are below 0.95. The tolerance is 0.005 because
    10% of an R2 near 1 would admit fits the paper excludes.
- id: aperiodic-whole-brain-no-difference
  statement: Week 2 whole-brain aperiodic offset and exponent do not differ between the mTBI and
    control groups.
  source: Results, Differences in aperiodic activity, paragraph 1
  quote: Logistic regression models revealed no significant between-group differences of aperiodic
    activity in the week 2 whole-brain aperiodic offset (log(odds) = −0.832, p = 0.421, CI = −2.928
    to 1.168) or exponent (log(odds) = −0.926, p = 0.4374, CI = −3.307 to 1.423)
  statistics:
  - about: whole-brain offset
    test: binomial logistic regression
    statistic: log(odds) = -0.832
    p: 0.421
    ci:
      level: 0.95
      low: -2.928
      high: 1.168
  - about: whole-brain exponent
    test: binomial logistic regression
    statistic: log(odds) = -0.926
    p: 0.4374
    ci:
      level: 0.95
      low: -3.307
      high: 1.423
  criterion: Parts A to D of the header, for the offset and the exponent of the whole-brain fit. An
    absence claim, judged on the paper's logistic regression at p < 0.05. Reproduced when neither
    measure is significant; not reproduced when either is. The log odds and CIs are reported
    beside the paper's.
- id: aperiodic-fp-no-difference
  statement: Week 2 aperiodic offset and exponent in the FP-ROI do not differ between the mTBI and
    control groups.
  source: Results, Differences in aperiodic activity, paragraph 1
  quote: no significant between-group differences in either week 2 aperiodic offset (log(odds) =
    −1.045, p = 0.212, CI = −2.763 to 0.553) or exponent (log(odds) = −1.026, p = 0.362, CI =
    −3.297 to 1.166) were observed within the FP-ROI
  statistics:
  - about: FP-ROI offset
    test: binomial logistic regression
    statistic: log(odds) = -1.045
    p: 0.212
    ci:
      level: 0.95
      low: -2.763
      high: 0.553
  - about: FP-ROI exponent
    test: binomial logistic regression
    statistic: log(odds) = -1.026
    p: 0.362
    ci:
      level: 0.95
      low: -3.297
      high: 1.166
  criterion: Parts A to D of the header, for the offset and the exponent of the FP-ROI fit. An
    absence claim, judged on the paper's logistic regression at p < 0.05. Reproduced when neither
    measure is significant; not reproduced when either is. The log odds and CIs are reported
    beside the paper's.
- id: peak-counts
  statement: Over 1 to 50 Hz the parameterization detects on average 3.94 (mTBI) and 3.03 (control)
    peaks in the whole-brain spectrum, and 4.26 and 4.37 peaks in the FP-ROI spectrum.
  source: Results, Differences in periodic activity, paragraph 1
  quote: Whole-brain spectral parameterization detected a mean number of 3.94 ± 1.57 peaks in the
    mTBI group ... In the control group, a mean number of 3.03 ± 1.23 peaks were detected. ... In
    the FP-ROI, a mean number of 4.26 ± 1.43 peaks were detected in the mTBI group and 4.37 ± 1.31
    peaks were detected in the control
  expected:
  - quantity: mean number of peaks, whole brain, mTBI
    value: 3.94
    tolerance: 0.41
  - quantity: mean number of peaks, whole brain, control
    value: 3.03
    tolerance: 0.43
  - quantity: mean number of peaks, FP-ROI, mTBI
    value: 4.26
    tolerance: 0.37
  - quantity: mean number of peaks, FP-ROI, control
    value: 4.37
    tolerance: 0.45
  criterion: Parts A to C of the header; the number of peaks FOOOF returns per participant and
    region over the full fit range (n_peaks_), averaged over the participants of each group. The
    paper reports no test of the difference. Reproduced when all four means are within tolerance
    (95% CI half-widths, header) under one reading of B; partially reproduced when two or three
    are. For the reading with one fit per channel, a participant's count is the mean over
    channels.
- id: group-peaks-alpha-beta1
  statement: At the group level the whole-brain spectrum has two prominent peaks, the first in the
    canonical alpha range (8 to 12 Hz) and the second in the canonical beta1 range (13 to 21 Hz).
  source: Results, Differences in periodic activity, paragraph 1
  quote: At the group level, two prominent peaks across the entire broadband frequency were
    observed. The group-averaged first peak is considered to fall within the canonical alpha range
    (8–12 Hz) and the second within the canonical beta1 range (13–21 Hz)
  criterion: Parts A to C of the header. How the group-level peaks were found is not stated. The
    readings are (a) the group mean of the participants' alpha (5 to 15 Hz) and beta (16 to 31 Hz)
    centre frequencies, as in Table 2; (b) a FOOOF fit, with the same settings, to the mean
    whole-brain spectrum of each group, taking its two peaks of highest aperiodic-adjusted power.
    Reproduced when, in both groups, one peak is within 8 to 12 Hz and the other within 13 to 21
    Hz under either reading. Partially reproduced when that holds in one group only.
- id: table2-whole-brain-periodic-no-difference
  statement: In the whole brain, the centre frequency, aperiodic-adjusted power and bandwidth of the
    alpha and beta peaks do not differ between the mTBI and control groups.
  source: Results, Differences in periodic activity, paragraph 1; Table 2, whole brain
  quote: No significant between-group differences of periodic activity in week 2 whole-brain center
    peak frequency, aperiodic-adjusted power, or bandwidth at detected peaks within the alpha or
    beta1 range were found
  statistics:
  - about: alpha centre peak frequency
    test: binomial logistic regression
    statistic: log(odds) = 0.407
    p: 0.094
    ci: {level: 0.95, low: -0.049, high: 0.916}
  - about: alpha power
    test: binomial logistic regression
    statistic: log(odds) = 0.555
    p: 0.374
    ci: {level: 0.95, low: -0.654, high: 1.822}
  - about: alpha bandwidth
    test: binomial logistic regression
    statistic: log(odds) = 0.714
    p: 0.14
    ci: {level: 0.95, low: -0.242, high: 1.684}
  - about: beta centre peak frequency
    test: binomial logistic regression
    statistic: log(odds) = 0.042
    p: 0.594
    ci: {level: 0.95, low: -0.118, high: 0.201}
  - about: beta power (log odds as printed, outside its own interval)
    test: binomial logistic regression
    statistic: log(odds) = -3.277
    p: 0.204
    ci: {level: 0.95, low: -1.048, high: 4.384}
  - about: beta bandwidth (log odds as printed, outside its own interval)
    test: binomial logistic regression
    statistic: log(odds) = -1.814
    p: 0.869
    ci: {level: 0.95, low: -0.06, high: 0.501}
  criterion: Parts A to D of the header, one model for each of the six whole-brain measures. An
    absence claim, judged on the paper's logistic regression at p < 0.05. Reproduced when none of
    the six is significant; not reproduced when any is, naming which. Group means and log odds are
    reported beside Table 2. The printed log odds of beta power (-3.277) and beta bandwidth
    (-1.814, with p = 0.869) lie outside their printed CIs and equal the beta2 and gamma rows of
    the supplement's relative power table, so they look like copying errors and are not targets.
- id: fig2-fp-alpha-frequency-slower
  statement: In the FP-ROI the aperiodic-adjusted alpha centre peak frequency is lower in the mTBI
    group than in controls (9.760 against 10.476 Hz).
  source: Results, Differences in periodic activity, paragraph 1; Figure 2; Table 2, frontoparietal
    alpha
  quote: Logistic regression models revealed a significant between-group difference in periodic
    activity in week 2 center peak frequency in the alpha band within the FP electrodes
  statistics:
  - about: FP-ROI alpha centre peak frequency
    test: binomial logistic regression
    statistic: log(odds) = 0.592
    p: 0.02
    ci: {level: 0.95, low: 0.131, high: 1.136}
    n: 56 mTBI and 32 control participants
  expected:
  - quantity: mean FP alpha centre peak frequency, mTBI
    value: 9.76
    tolerance: 0.34
    unit: Hz
  - quantity: mean FP alpha centre peak frequency, control
    value: 10.476
    tolerance: 0.32
    unit: Hz
  - quantity: log odds of control per Hz
    value: 0.592
    tolerance: 0.5
  criterion: Parts A to D of the header, for the centre frequency of the highest peak in 5 to 15 Hz
    of the FP-ROI fit. The direction is from the abstract and the means of Table 2. Reproduced when
    the log odds of control per Hz are positive with p < 0.05 and the mTBI mean is the lower.
    Partially reproduced when the direction holds and the log odds are within tolerance of 0.592
    but p is 0.05 or more. Not reproduced otherwise. The means are reported against the expected
    values. The main reading of A1, B1, B2 and B3 is run first and each open detail is then varied
    alone.
- id: table2-fp-other-periodic-no-difference
  statement: In the FP-ROI, the power and bandwidth of the alpha peak and the centre frequency, power
    and bandwidth of the beta peak do not differ between groups.
  source: Results, Differences in periodic activity, paragraph 1; Table 2, frontoparietal
  quote: No significant differences in aperiodic-adjusted power or bandwidth were observed in the
    alpha peak nor in any periodic metrics within the beta1 peak
  statistics:
  - about: alpha power
    test: binomial logistic regression
    statistic: log(odds) = -0.264
    p: 0.662
    ci: {level: 0.95, low: -1.471, high: 0.931}
  - about: alpha bandwidth
    test: binomial logistic regression
    statistic: log(odds) = -0.238
    p: 0.607
    ci: {level: 0.95, low: -1.198, high: 0.647}
  - about: beta centre peak frequency
    test: binomial logistic regression
    statistic: log(odds) = -0.051
    p: 0.546
    ci: {level: 0.95, low: -0.225, high: 0.113}
  - about: beta power (log odds as printed, outside its own interval)
    test: binomial logistic regression
    statistic: log(odds) = -2.876
    p: 0.204
    ci: {level: 0.95, low: -0.79, high: 3.824}
  - about: beta bandwidth
    test: binomial logistic regression
    statistic: log(odds) = -0.061
    p: 0.674
    ci: {level: 0.95, low: -0.351, high: 0.224}
  criterion: Parts A to D of the header, one model for each of the five FP-ROI measures. An absence
    claim, judged on the paper's logistic regression at p < 0.05. Reproduced when none of the five
    is significant; not reproduced when any is, naming which. Group means and log odds are
    reported beside Table 2. The printed log odds of beta power (-2.876) lie outside their CI and
    equal the beta2 row of the supplement's table, and the control mean of beta power (1.131)
    equals the control mean of alpha power, so both look like copying errors and are not targets.
- id: suppfig3-frontal-electrodes-drive
  statement: The FP group difference in alpha centre peak frequency is driven mainly by the frontal
    electrodes; it is significant in the frontal ROI and not in the parietal ROI.
  source: Discussion, paragraph 6; Supplementary Figure 3
  quote: We found that between-group differences in alpha center peak frequency within the FP
    network were driven primarily by differences in the frontal electrodes
  statistics:
  - about: frontal ROI alpha centre peak frequency, mTBI against control
    p: 0.028
  - about: parietal ROI alpha centre peak frequency, mTBI against control
    p: 0.198
  depends_on:
  - fig2-fp-alpha-frequency-slower
  criterion: Parts A to D of the header, on two regional spectra. The supplement does not list the
    electrodes or name the test. The ROIs are read as the frontal (Fz, F3, F4) and parietal (Pz, P3,
    P4) members of the FP-ROI, and the test as the logistic regression used for every other group
    comparison (Methods). Reproduced when the frontal model has p < 0.05 with the mTBI group
    slower and the parietal model has p of 0.05 or more. Partially reproduced when both are
    significant, or neither is, and the difference in means is larger in the frontal ROI.
- id: alpha-slowing-outside-canonical-band
  statement: Several mTBI participants have an alpha centre peak frequency slowed to below the
    traditional 8 to 12 Hz band.
  source: Discussion, paragraph 3; Supplementary Figure 3
  quote: several participants had a dramatic slowing in alpha center peak frequency observed outside
    of the traditional 8- to 12-Hz frequency band
  criterion: Parts A to C of the header. The number of mTBI participants whose alpha centre frequency
    (highest peak in 5 to 15 Hz) is below 8 Hz. The paper gives no count and does not name the
    region; the readings are the FP-ROI (where the slowing is reported), the whole brain, and the
    frontal ROI (where Supplementary Figure 3 shows mTBI points below 8 Hz). "Several" is read as
    three or more. Reproduced when three or more mTBI participants are below 8 Hz under one
    reading; partially reproduced for one or two. The count of controls is reported too.
- id: supp-theta-power-increased
  statement: Relative theta power is higher in the mTBI group than in controls, in the whole brain
    (0.168 against 0.135) and in the FP-ROI (0.170 against 0.135).
  source: Discussion, paragraph 2; Supplement, section 2, Supplementary Figure 2 and its Table 2
  quote: we found an increase in spectral power within theta coupled with a decrease in spectral
    power within beta1
  statistics:
  - about: whole-brain relative theta power
    test: binomial logistic regression
    statistic: log(odds) = -12.104
    p: 0.012
    ci: {level: 0.95, low: -22.453, high: -3.249}
  - about: FP-ROI relative theta power
    test: binomial logistic regression
    statistic: log(odds) = -10.635
    p: 0.016
    ci: {level: 0.95, low: -20.096, high: -2.533}
  expected:
  - quantity: mean whole-brain relative theta power, mTBI
    value: 0.168
    tolerance: 0.019
  - quantity: mean whole-brain relative theta power, control
    value: 0.135
    tolerance: 0.012
  - quantity: mean FP relative theta power, mTBI
    value: 0.17
    tolerance: 0.02
  - quantity: mean FP relative theta power, control
    value: 0.135
    tolerance: 0.012
  criterion: Parts A, B, D and E of the header, theta 5 to 8 Hz. Reproduced when the log odds of
    control are negative with p < 0.05 in both the whole brain and the FP-ROI. Partially reproduced
    when that holds in one region only. The means are reported against the expected values under
    each reading of E1.
- id: supp-fp-beta1-power-decreased
  statement: Relative beta1 power in the FP-ROI is lower in the mTBI group than in controls (0.124
    against 0.149).
  source: Discussion, paragraph 2; Supplement, section 2, Supplementary Figure 2 and its Table 2
  quote: we found an increase in spectral power within theta coupled with a decrease in spectral
    power within beta1
  statistics:
  - about: FP-ROI relative beta1 power
    test: binomial logistic regression
    statistic: log(odds) = 9.183
    p: 0.035
    ci: {level: 0.95, low: 0.871, high: 18.238}
  expected:
  - quantity: mean FP relative beta1 power, mTBI
    value: 0.124
    tolerance: 0.014
  - quantity: mean FP relative beta1 power, control
    value: 0.149
    tolerance: 0.022
  - quantity: log odds of control per unit of relative power
    value: 9.183
    tolerance: 8.68
  criterion: Parts A, B, D and E of the header, beta1 13 to 21 Hz, FP-ROI. The main text does not name
    the region; the supplement finds the decrease in the FP-ROI only. Reproduced when the log odds
    of control are positive with p < 0.05. Partially reproduced when they are positive and within
    tolerance but p is 0.05 or more. The means are reported against the expected values under each
    reading of E1.
- id: supp-other-relative-power-no-difference
  statement: Relative delta, alpha, beta2 and gamma power do not differ between groups in the whole
    brain or the FP-ROI, nor does whole-brain beta1 power.
  source: Supplement, section 2, Table 2
  inferred: Read from the unmarked rows of the supplement's Table 2; its text names only the
    significant differences.
  statistics:
  - about: whole-brain delta
    test: binomial logistic regression
    statistic: log(odds) = -1.388
    p: 0.612
    ci: {level: 0.95, low: -6.897, high: 3.958}
  - about: whole-brain alpha
    test: binomial logistic regression
    statistic: log(odds) = 0.653
    p: 0.675
    ci: {level: 0.95, low: -2.438, high: 3.746}
  - about: whole-brain beta1
    test: binomial logistic regression
    statistic: log(odds) = 6.817
    p: 0.157
    ci: {level: 0.95, low: -2.519, high: 16.604}
  - about: whole-brain beta2
    test: binomial logistic regression
    statistic: log(odds) = -3.277
    p: 0.71
    ci: {level: 0.95, low: -21.733, high: 13.598}
  - about: whole-brain gamma
    test: binomial logistic regression
    statistic: log(odds) = -1.814
    p: 0.869
    ci: {level: 0.95, low: -24.307, high: 19.535}
  - about: FP-ROI delta
    test: binomial logistic regression
    statistic: log(odds) = -1.92
    p: 0.487
    ci: {level: 0.95, low: -7.545, high: 3.415}
  - about: FP-ROI alpha
    test: binomial logistic regression
    statistic: log(odds) = 0.833
    p: 0.566
    ci: {level: 0.95, low: -2.01, high: 3.745}
  - about: FP-ROI beta2
    test: binomial logistic regression
    statistic: log(odds) = -2.876
    p: 0.674
    ci: {level: 0.95, low: -17.458, high: 10.043}
  - about: FP-ROI gamma
    test: binomial logistic regression
    statistic: log(odds) = -3.074
    p: 0.794
    ci: {level: 0.95, low: -28.156, high: 19.333}
  criterion: Parts A, B, D and E of the header, one model per band and region. An absence claim,
    judged on the paper's logistic regression at p < 0.05. Reproduced when none of the nine is
    significant; not reproduced when any is, naming which. Group means are reported beside the
    supplement's.
- id: supp-canonical-alpha-peak-slower
  statement: The canonical alpha peak frequency, taken without parameterization, is lower in the mTBI
    group than in controls, in the whole brain (9.875 against 10.281 Hz) and in the FP-ROI (9.892
    against 10.312 Hz).
  source: Discussion, paragraph 4; Supplement, section 2, Supplementary Figure 2 and its Table 2
  quote: Slowing of alpha peak frequency, resulting from mTBI, has been reported in several EEG-mTBI
    studies, which we replicate in this study
  statistics:
  - about: whole-brain canonical alpha peak frequency (0.041 in the table, 0.042 in Supplementary
      Figure 2)
    test: binomial logistic regression
    statistic: log(odds) = 0.556
    p: 0.041
    ci: {level: 0.95, low: 0.042, high: 1.124}
  - about: FP-ROI canonical alpha peak frequency
    test: binomial logistic regression
    statistic: log(odds) = 0.529
    p: 0.046
    ci: {level: 0.95, low: 0.029, high: 1.082}
  expected:
  - quantity: mean whole-brain canonical alpha peak frequency, mTBI
    value: 9.875
    tolerance: 0.25
    unit: Hz
  - quantity: mean whole-brain canonical alpha peak frequency, control
    value: 10.281
    tolerance: 0.29
    unit: Hz
  - quantity: mean FP canonical alpha peak frequency, mTBI
    value: 9.892
    tolerance: 0.25
    unit: Hz
  - quantity: mean FP canonical alpha peak frequency, control
    value: 10.312
    tolerance: 0.31
    unit: Hz
  criterion: Parts A, B, D and E of the header, with alpha peak frequency under both readings of E2.
    Reproduced when the log odds of control per Hz are positive with p < 0.05 in both regions.
    Partially reproduced when that holds in one region only. The means are reported against the
    expected values.
- id: whole-brain-alpha-difference-disappears
  statement: The group difference in whole-brain alpha peak frequency seen in the canonical band is no
    longer present once the aperiodic component is accounted for.
  source: Discussion, paragraph 4
  quote: the between-group differences in whole-brain alpha peak frequency disappear after
    accounting for the aperiodic component
  statistics:
  - about: whole-brain canonical alpha peak frequency
    test: binomial logistic regression
    statistic: log(odds) = 0.556
    p: 0.041
    ci: {level: 0.95, low: 0.042, high: 1.124}
  - about: whole-brain aperiodic-adjusted alpha centre peak frequency
    test: binomial logistic regression
    statistic: log(odds) = 0.407
    p: 0.094
    ci: {level: 0.95, low: -0.049, high: 0.916}
  depends_on:
  - supp-canonical-alpha-peak-slower
  - table2-whole-brain-periodic-no-difference
  criterion: The paper rests this on two logistic regressions (part D), one significant and one not,
    with no test of the difference between them. Reproduced when the whole-brain canonical alpha
    peak frequency has p < 0.05 with mTBI slower and the whole-brain parameterized centre
    frequency has p of 0.05 or more. Not reproduced otherwise. Both group differences in Hz are
    reported, since a change of significance is weak evidence of a change of effect.
- id: fp-alpha-slowing-more-pronounced
  statement: In the FP-ROI the slowing of the aperiodic-adjusted alpha centre peak frequency is larger
    than the slowing of the canonical alpha peak frequency.
  source: Discussion, paragraph 4; Table 2 and the supplement's Table 2, frontoparietal
  quote: Slowing of alpha center peak frequency, accounting for the aperiodic component, was more
    pronounced than the slowing of canonical alpha peak frequency. This difference was observed
    within the FP network ROI, but not the whole brain
  depends_on:
  - fig2-fp-alpha-frequency-slower
  - supp-canonical-alpha-peak-slower
  criterion: The paper reports no test and does not say how the two are compared. The readings are
    (a) the difference in group means, control minus mTBI, in Hz (0.716 for the parameterized and
    0.420 for the canonical frequency from the two tables); (b) the log odds of part D (0.592
    against 0.529). Reproduced when the FP-ROI value is larger for the parameterized frequency
    under either reading, with mTBI slower in both. The second quoted sentence can mean that the
    extra slowing, or the group difference itself, is absent in the whole brain; the whole-brain
    values are reported (from the tables 0.374 against 0.406 Hz, 0.407 against 0.556) and do not
    decide the outcome.
- id: fig3-composite-lower
  statement: At week 2 the mTBI group has a lower executive composite score than controls (0.614
    against 0.974).
  source: Results, Differences in cognition, paragraph 1; Figure 3 left; Table 3
  quote: Significant differences in week 2 verbal fluency subscore ... and the EF composite scores
    (log(odds) = 1.140, p = 0.033, CI = 0.131–2.253) were observed, where the mTBI group scored
    lower in both assessments in comparison to the control group
  statistics:
  - about: executive composite score
    test: binomial logistic regression
    statistic: log(odds) = 1.140
    p: 0.033
    ci: {level: 0.95, low: 0.131, high: 2.253}
  expected:
  - quantity: mean executive composite score, mTBI
    value: 0.614
    tolerance: 0.141
  - quantity: mean executive composite score, control
    value: 0.974
    tolerance: 0.16
  - quantity: log odds of control per point
    value: 1.14
    tolerance: 1.06
  criterion: Part D of the header, with the NIH EXAMINER executive composite score of the week 2
    session as the measure (Methods, Cognitive function testing). Participants with the score are
    used; the paper gives no n for the test. Reproduced when the log odds of control are positive
    with p < 0.05. Partially reproduced when they are positive and within tolerance but p is 0.05
    or more. The means are reported against the expected values.
- id: fig3-fluency-lower
  statement: At week 2 the mTBI group has a lower verbal fluency score than controls (0.440 against
    0.893).
  source: Results, Differences in cognition, paragraph 1; Figure 3 right; Table 3
  quote: Significant differences in week 2 verbal fluency subscore (log(odds) = 1.060, p = 0.015, CI
    = 0.233–1.964) ... were observed, where the mTBI group scored lower in both assessments in
    comparison to the control group
  statistics:
  - about: verbal fluency score
    test: binomial logistic regression
    statistic: log(odds) = 1.060
    p: 0.015
    ci: {level: 0.95, low: 0.233, high: 1.964}
  expected:
  - quantity: mean fluency score, mTBI
    value: 0.44
    tolerance: 0.162
  - quantity: mean fluency score, control
    value: 0.893
    tolerance: 0.2
  - quantity: log odds of control per point
    value: 1.06
    tolerance: 0.87
  criterion: Part D of the header, with the NIH EXAMINER fluency factor score of the week 2 session as
    the measure (Methods, Domain fluency; it combines phonemic and category fluency). Participants
    with the score are used; the paper gives no n for the test. Reproduced when the log odds of
    control are positive with p < 0.05. Partially reproduced when they are positive and within
    tolerance but p is 0.05 or more. The means are reported against the expected values.
- id: table3-control-memory-no-difference
  statement: Week 2 cognitive control and working memory scores do not differ between groups.
  source: Results, Differences in cognition, paragraph 1; Table 3
  quote: No significant differences were observed in week 2 cognitive control or working memory
    subscores
  statistics:
  - about: cognitive control score
    test: binomial logistic regression
    statistic: log(odds) = 0.452
    p: 0.308
    ci: {level: 0.95, low: -0.41, high: 1.349}
  - about: working memory score
    test: binomial logistic regression
    statistic: log(odds) = 0.334
    p: 0.371
    ci: {level: 0.95, low: -0.389, high: 1.09}
  criterion: Part D of the header, with the NIH EXAMINER cognitive control and working memory factor
    scores of week 2 as measures. An absence claim, judged on the paper's logistic regression at p
    < 0.05. Reproduced when neither is significant; not reproduced when either is. Group means and
    log odds are reported beside Table 3.
- id: fig4-alpha-by-time-composite
  statement: In the mTBI group, week 2 FP alpha centre peak frequency interacts with time in predicting
    the executive composite score, so that a higher frequency goes with a larger gain over 4 months.
  source: Results, Week 2 resting-state electroencephalography metrics, paragraph 1; Figure 4
  quote: A significant time*alpha center peak frequency (β = 0.049, p = 0.039, CI = 0.002–0.096,
    Conditional R 2 = 0.777) interaction was observed
  statistics:
  - about: time by alpha centre peak frequency interaction, executive composite score
    test: linear mixed-effects model
    statistic: beta = 0.049
    p: 0.039
    ci: {level: 0.95, low: 0.002, high: 0.096}
  expected:
  - quantity: interaction coefficient
    value: 0.049
    tolerance: 0.047
  - quantity: conditional R2
    value: 0.777
    tolerance: 0.078
  depends_on:
  - fig2-fp-alpha-frequency-slower
  criterion: Part F of the header, with the executive composite score as outcome. Reproduced when the
    interaction is positive with p < 0.05. Partially reproduced when it is positive and within
    tolerance under a reading of F1 but p is 0.05 or more. The coefficient is given under both
    codings of time. Conditional R2 (variance explained by fixed and random effects) is reported
    against the expected value; its formula is not stated, and Nakagawa's is a standard choice. The
    abstract and the Discussion also say that slowing, or reduced frequency, was associated with
    improvement; that is the opposite direction to the interaction and simple slopes in the
    Results, which are what is tested here.
- id: fig4-simple-slopes
  statement: In the mTBI group the executive composite score rises over time for participants with an
    alpha centre peak frequency at the mean (0.12) or 1 SD above it (0.20), and not significantly
    for those 1 SD below it (0.10).
  source: Results, Week 2 resting-state electroencephalography metrics, paragraph 1; Figure 4
  quote: alpha center peak frequency at its mean (β = 0.12, p = 0.02) and +1 SD from the mean (β =
    0.20, p = 0.01) were associated with increased executive composite scores over time, whereas −1
    SD below the mean (β = 0.10, p = 0.06) was not significantly associated with increased
    composite scores over time
  statistics:
  - about: slope of composite score on time at the mean alpha frequency
    test: simple slopes of the linear mixed-effects model
    statistic: beta = 0.12
    p: 0.02
    corrected: FDR
  - about: slope of composite score on time at 1 SD above the mean
    test: simple slopes of the linear mixed-effects model
    statistic: beta = 0.20
    p: 0.01
    corrected: FDR
  - about: slope of composite score on time at 1 SD below the mean
    test: simple slopes of the linear mixed-effects model
    statistic: beta = 0.10
    p: 0.06
    corrected: FDR
  expected:
  - quantity: slope at the mean
    value: 0.12
    tolerance: 0.012
  - quantity: slope at 1 SD above the mean
    value: 0.2
    tolerance: 0.02
  - quantity: slope at 1 SD below the mean
    value: 0.1
    tolerance: 0.01
  depends_on:
  - fig4-alpha-by-time-composite
  criterion: From the model of fig4-alpha-by-time-composite, the slope of the score on time with alpha
    frequency at its mean and 1 SD either side, p-values FDR-corrected over the three slopes
    (Methods, Statistical analysis; Benjamini-Hochberg is a standard choice, as the procedure is
    not named). The mean and SD are of the mTBI group; whether over participants or over the rows of
    the model is not stated, and both are shown. Judged on significance. Reproduced when the slopes
    at the mean and at +1 SD are positive with corrected p < 0.05 and the slope at -1 SD has
    corrected p of 0.05 or more. Partially reproduced when the +1 SD slope is significant and one
    of the other two differs from the paper. The sizes are reported against the expected values
    and do not decide the outcome, because the printed slopes cannot all come from one linear
    interaction (they must be equally spaced; 0.049 times the SD of 1.311 Hz gives steps of about
    0.064, so about 0.06 is expected at -1 SD where 0.10 is printed) and depend on the coding of
    time (F1).
- id: fluency-no-interaction
  statement: In the mTBI group, week 2 FP alpha centre peak frequency does not interact with time in
    predicting verbal fluency.
  source: Results, Week 2 resting-state electroencephalography metrics, paragraph 1
  quote: We did not find a significant time*alpha center peak frequency interaction with verbal
    fluency (β = 0.045, p = 0.463, CI = −0.077 to 0.168, Conditional R 2 = 0.654)
  statistics:
  - about: time by alpha centre peak frequency interaction, verbal fluency
    test: linear mixed-effects model
    statistic: beta = 0.045
    p: 0.463
    ci: {level: 0.95, low: -0.077, high: 0.168}
  depends_on:
  - fig2-fp-alpha-frequency-slower
  criterion: Part F of the header, with the fluency score as outcome. An absence claim, judged on the
    interaction term of the paper's mixed model at p < 0.05. Reproduced when it is not
    significant, not reproduced when it is. The coefficient, its CI and conditional R2 are
    reported beside the paper's under both codings of time.
E
python tools/claims_check.py claims/nwakamma-2024.yaml paper/10.1089-neur.2024.0004.txt
grep -nE "—|–|\brather\b" claims/nwakamma-2024.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/nwakamma-2024.yaml'))['claims']
print(len(d),{k:sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected','depends_on')})
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > "$TMPDIR/supp.txt" <<'E'
File Length (seconds) 120.12 ± 5.19 116.81 ± 15.01 0.235 -2.25 - 8.87
# of good channels selected 60.92 ± 2.13 59.81 ± 4.01 0.152 -0.42 - 2.65
% of good channels selected 95.20 ± 3.34 93.45 ± 6.26 0.152 -0.66 - 4.15
Delta 0.248 ± 0.078 0.243 ± 0.090 -1.388 0.612 -6.897 - 3.958
Theta 0.168 ± 0.072 0.135 ± 0.035 -12.104 0.012* -22.453 - -3.249
Alpha 0.341 ± 0.162 0.348 ± 0.144 0.653 0.675 -2.438 - 3.746
Beta1 0.118 ± 0.048 0.133 ± 0.054 6.817 0.157 -2.519 - 16.604
Beta2 0.047 ± 0.030 0.044 ± 0.026 -3.277 0.71 -21.733 - 13.598
Gamma 0.040 ± 0.024 0.038 ± 0.021 -1.814 0.869 -24.307 - 19.535
Alpha Peak Frequency 9.875 ± 0.954 10.281 ± 0.851 0.556 0.041 0.042 - 1.124
Delta 0.225 ± 0.082 0.217 ± 0.097 -1.92 0.487 -7.545 - 3.415
Theta 0.170 ± 0.078 0.135 ± 0.036 -10.635 0.016* -20.096 - -2.533
Alpha 0.390 ± 0.177 0.402 ± 0.154 0.833 0.566 -2.010 - 3.745
Beta1 0.124 ± 0.054 0.149 ± 0.064 9.183 0.035* 0.871 - 18.238
Beta2 0.052 ± 0.041 0.048 ± 0.030 -2.876 0.674 -17.458 - 10.043
Gamma 0.032 ± 0.024 0.030 ± 0.018 -3.074 0.794 -28.156 - 19.333
Alpha Peak Frequency 9.892 ± 0.966 10.312 ± 0.895 0.529 0.046* 0.029 - 1.082
p = 0.028 R2 = 0.122 p = 0.198 R2 = 0.085
E
python tools/claims_check.py claims/nwakamma-2024.yaml paper/10.1089-neur.2024.0004.txt "$TMPDIR/supp.txt"
rm -rf "$TMPDIR/happe" "$TMPDIR/fooof100" "$TMPDIR/supp.txt"; ls -ld scripts; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/nwakamma-2024.yaml` with 25 claims. It passes the schema check and all 22 quotes are word for word. I didn't commit or push.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC11044859), with Methods, legends and Tables 1 to 3.
- **Supplement:** the 3-page PDF.
- **Code:** the paper links none. I read the two public packages it names for defaults: HAPPE 3.3 (commit 80a389a) and FOOOF 1.0.0. The exact HAPPE 3.3 commit the authors ran is not stated.

**Counts**

| | Claims |
|---|---|
| Total | 25 |
| With a quote | 22 |
| With an `inferred` note (found only in the supplement) | 3 |
| With statistics | 20 |
| With a criterion | 25 |
| With expected values | 12 |

**Checker result:** run on the `.txt` alone, it reports 47 values not found and exits non-zero. All 47 are printed only in the supplement PDF. With a temporary transcription of the supplement's tables added, it reports 0 problems.

**Details the paper leaves open, with the readings named**
- **Eyes-closed samples:** both ends of the recording joined, the first period only, or the last only. The reported file length of about 120 s helps decide.
- **CPz reference channel:** left out (main) or restored before average referencing.
- **1 Hz spectra:** whole-number frequencies (main) or the 0.5 Hz grid.
- **Welch's method:** over joined segments or within each segment.
- **Regional spectrum:** mean of linear power (main), mean of log power, or one fit per channel.
- **FOOOF peak measures:** bandwidth as twice the Gaussian SD or as the SD itself. The reported means, near 1.4 Hz, are impossible for the first under the stated settings. Power is the height above the aperiodic fit (main) or the Gaussian height.
- **Relative power:** sums or trapezoidal integrals.
- **Canonical alpha peak:** searched over 8 to 12 Hz or 9 to 12 Hz.
- **Mixed model:** time as session number or months. The random slope variable, degrees of freedom and SD basis for the simple slopes are also open.
- **Single claims:** how group-level peaks were found, what "several" participants means, and how "more pronounced" slowing was compared.

**Inconsistencies in the paper, noted in the file**
- Three log odds in Table 2 lie outside their own intervals and match rows of the supplement's table. One control mean also repeats another row. None of these is used as a target.
- The three simple slopes (0.10, 0.12, 0.20) are not equally spaced, as one linear interaction requires. That claim is judged on significance.
- The abstract and Discussion say slowing went with improvement; the Results show the opposite direction. The claim follows the Results.

**Missing from the paper**
- There is no PDF of the main article, so I read Figures 1 to 4 from their legends only.
- The month-4 dropout details that the Discussion says are in the supplement are not there.
- The Methods describe multiple regressions whose results are never reported, so they have no claim.
- None of these gaps stopped a claim from being written.

## End of run

19 turns, 5 minutes, $1.78 at API prices, result: success.
