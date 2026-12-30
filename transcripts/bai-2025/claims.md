# bai-2025 · claims · run 52530787061

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*.txt; ls claims | grep -iE 'bai|xiang|sleep|zhang'; grep -l ds004902 claims/*.yaml; ls targets* 2>/dev/null | head; grep -rl ds004902 --include=*.y*ml --include=*.md --include=*.json . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15040423.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/bai-2025.yaml papers/match/openneuro-ds004902.yaml tools/claims_check.py; pdftotext -layout paper/*.pdf - | head -400; pdfinfo paper/*.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15040423.supp-brainsci-3557146-supplementary.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; python3 -c "import pypdf" ; python3 -c "import fitz"; which mutool gs qpdf
```

```
Exit code 1
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p .github/workflows/papers.yml | grep -n -i -B2 -A6 'claims_check\|supp' | head -80; grep -il 'supplement' claims/*.yaml | wc -l; grep -n -i 'supplement.*\(transcri\|checker\|pdf\)' claims/*.yaml | head -12
cd "$TMPDIR" && mkdir -p mslab && (timeout 120 git clone --depth 1 https://github.com/ThomasKoenigBern/microstates mslab/r 2>&1 | tail -3; curl -sIL -m 20 https://sccn.ucsd.edu/eeglab/plugin_uploader/plugin_list_all.php | head -5)
```

**Agent calls Bash**

```bash
cat claims/baier-2025.yaml | head -90; grep -l microstate claims/*.yaml
```

Result: the fetched text is not kept.

```
# Claims for Baier et al. (2025), "The neural basis of species-specific defensive behaviour in
# Peromyscus mice", Nature, doi:10.1038/s41586-025-09241-2. Tested on Dryad doi:10.5061/dryad.q2bvq83xc.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (PMC12422964, JATS XML flattened):
# Results, Discussion, Methods, the legends of Figs. 1 to 5 and of Extended Data Figs. 1 to 10. The
# supplement under paper/ is the Nature Reporting Summary (three pages, read as rendered pages); it
# adds no result. Supplementary Videos 1 to 17 were not seen, only their captions. The figure images
# were not available, so a value printed only inside a panel is not recorded. This concerns the
# P-values of Fig. 5j, 5k and 5n and of Extended Data Fig. 7d, which the legends do not give.
#
# Code: not read. The Code availability statement puts the code in the same Dryad deposit as the data,
# and the reader does not open the dataset's files. No other repository is linked. Every method below
# is from the Methods and the legends. The deposited code may settle details named open here; the
# author should read it and say where it does.
# What the reader saw of the dataset: its title, and two lines of the registry's listing
# (targets/dryad.json) with its size and the name of one file, Code.zip. No file was opened. The
# Reporting Summary says the deposit holds "the source data necessary to replicate key panels of
[... 70 more lines not kept]
```

**Agent**

The toolbox source cloned fine. I'll read its defaults for clustering, sorting and backfitting, along with its version history.

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab/r"; git log -1 --format='%H %cd'; ls; grep -rn -i 'version' eegplugin*.m | head; wc -l pop_FindMSMaps.m pop_FitMSMaps.m pop_CombMSMaps.m pop_SortMSMaps.m AssignMStates.m; grep -n -iE "ClustPar|Restarts|MaxMaps|GFPPeaks|IgnorePolarity|Normalize|UseEMD|UseAAHC|AddOptional|addParameter" pop_FindMSMaps.m | head -60
```

```
3e142e326078fb189848d97def048d91704e5419 Tue Nov 4 13:47:04 2025 +0100
MICROSTATELAB The EEGLAB toolbox for resting-state microstate analysis.pdf
MicrostateAnalysisDemo.m
Templates
analysis_functions
eegplugin_microstatelab.m
pop_CheckData.m
pop_CombMSMaps.m
pop_CompareMSMaps.m
pop_DetectOutliers.m
pop_FindMSMaps.m
pop_FitMSMaps.m
pop_GetMSDynamics.m
pop_RaguMSMaps.m
pop_SaveMSParameters.m
pop_ShowIndMSDyn.m
pop_ShowIndMSMaps.m
pop_ShowMSParameters.m
pop_SortMSMaps.m
34:% Version 1.0
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab/r"; sed -n 1,110p pop_FitMSMaps.m; grep -n -iE "FitPar|PeakFit|BControl|Rectify|Normal|\bb\b *=|lambda" pop_FitMSMaps.m | sed -n 1,80p; ls */ | grep -iE 'quant|fit|assign|Template|\.set' ; grep -rln "Occurrence" --include=*.m . | head
```

```
% pop_FitMSMaps() Backfits template maps to EEG and extracts temporal
% parameters. Temporal dynamics parameters for each subject are saved to 
% the "MSStats" field of "msinfo" in the corresponding EEG set.
%
% Usage:
%   >> [EEG, CURRENTSET] = pop_FitMSMaps(ALLEEG, SelectedSets, 'FitPar',
%       FitPar, 'TemplateSet', TemplateSet)
%
% To use each dataset's own microstate maps for backfitting, specify
% "TemplateSet" as "own."
% Ex:
%   >> [EEG, CURRENTSET] = pop_FitMSMaps(ALLEEG, 1:5, 'TemplateSet', 
%       'own')
%
% To use a mean set or published set for backfitting, specify either the
% index of the mean set in ALLEEG, the name of the mean set, or the name of
% the published set.
% Ex:
%   >> [EEG, CURRENTSET] = pop_FitMSMaps(ALLEEG, 1:5, 'TemplateSet', 
%       'Koenig2002')
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A14 -iE 'supp' .github/workflows/papers.yml | head -60; grep -ln 'supplement.*PDF' claims/*.yaml | wc -l; grep -hn -i 'not in the text file\|text of the supplement\|supplement.*quote\|quote.*supplement' claims/*.yaml | head -15
```

```
181
300:  quote: However, Epac2-MyrPalm responses were significantly smaller (Supplementary Figures 3A–C ) ...
1004:  - Checked, unchanged. Every quote, p-value, test statistic, CI, group size and expected value against the text and Supplementary Tables 1 to 5; the fold changes and percentages from the printed means; the counts 29 of 46, 8 of 36 and 8 of 22 against the 64.7% and 42.3% reductions and the null deviance 142.28; the treatment sums of squares of Supplementary Table 3 against the printed means (raw scale for the left and front zones, acute-OA n = 8).
352:  quote: Further examples of high temperature ‘crashes’ are shown in Figure 6—figure supplement
242:  quote: Changes in spike amplitude were less consistent ( Extended Data Fig. 4 , Supplemental
255:  quote: no differences in accuracy (Friedman’s test, all phases p > 0.2, see Supplementary Table
378:  quote: No significant differences in accuracy (Supplementary Table 3a , Friedman’s test, n =
484:  quote: removing O 2 supplementation increased the pO 2 initial dip, but only by 0.14 SD ( Fig. 4 G )
473:  quote: FR remained within ~2 Hz of baseline level ( Table 2 ), 1.20 ± 2.11 Hz ( Supplementary
727:  quote: The 5 Hz response regression across amplitudes ( Fig. 8B ; Supplementary Table S1.3 )
9:# S1 to S6). The supplement holds figure legends only; its numbers are quoted from those legends.
135:  quote: However, the peak frequency in the FFT was consistent with the CWT (Supplementary
203:  quote: we observed a down-modulation of neuronal activity by 42% (Supplementary Figure 2; n = 107 cells,
170:  quote: In the NOISE condition we observed increased fundamental frequency (Supplementary Fig. 1 ;
182:  quote: increased vowel duration (Supplementary Fig. 1 ; one-sided paired t-test p = 2.1e-6)
194:  quote: expanded vowel space as measured by the formant centralization ratio 17 (Supplementary Fig. 1
```

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab/r"; grep -rn -A45 'function.*checkClustPar' pop_FindMSMaps.m | tail -45; f=$(find . -name SetFittingParameters.m); sed -n 1,200p $f | grep -v '^%' | head -150; cat $(find . -name QuantifyMSDynamics.m) | grep -v '^%'
```

```
593-    
594-    if ~isempty(varargin)
595-        if isempty(varargin{:})
596-            varargin = {};
597-        end
598-    end
599-
600-    % Parse and validate inputs
601-    p = inputParser;
602-    funcName = 'pop_FindMSMaps';
603-    p.FunctionName = funcName;
604-    p.KeepUnmatched = true;
605-
606-    numClass = {'numeric'};
607-    numAttributes  = {'integer', 'positive', 'scalar'};
608-    numAttributesR = {'nonnegative', '<=',1.0', 'scalar'};
609-    numAttributesA = {'integer', 'nonnegative', 'scalar'};
610-
611-
612-    logClass = {'logical', 'numeric'};
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab/r"; cat $(find . -name AssignMStates.m) | grep -v '^%'; sed -n 395,520p pop_FindMSMaps.m; sed -n 495,535p pop_FitMSMaps.m; sed -n 1,60p MicrostateAnalysisDemo.m; grep -n "pop_\|Par\." MicrostateAnalysisDemo.m | head -80
```

```
function [MSClass, gfp, IndGEVs] = AssignMStates(eegdata, Maps, params, IgnorePolarity, InterpolationMatrix)

    if ischar(eegdata.data)
        eegdata = pop_loadset('eeg',eegdata);
    end    
    
    % if no interpolation matrix is passed in, do not modify the EEG data
    if nargin < 5
        TheEEGData = eegdata.data;
    % if an interpolation matrix is provided, convert the input data to the
    % channel count and locations of the provided microstate maps
    else
        TheEEGData = zeros(size(Maps,2),size(eegdata.data,2),size(eegdata.data,3));
        for s = 1:size(eegdata.data,3)
            TheEEGData(:,:,s) = InterpolationMatrix * eegdata.data(:,:,s);
        end
    end
    
    if(size(TheEEGData,3) > 1 && isfield(params,'SegmentSize'))
        warning('Data already segmented, parameter SegmentSize has been ignored');
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab"; (cd r && timeout 200 git fetch --unshallow 2>&1 | tail -1; git log --format='%h %cd %s' --date=short --until=2023-10-31 | head -8); curl -sL -m 60 'https://api.openalex.org/works/doi:10.3390/brainsci15040423' | python3 -Ic "
import json,sys
d=json.load(sys.stdin)
print(d.get('has_fulltext'),d.get('is_retracted'),d['title'])"
```

Result: the fetched text is not kept.

**Agent**

The toolbox has clear defaults, but the paper used the September 2023 version. I'll confirm the defaults hold there and not just in the current one.

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab/r"; git tag; git branch -r; C=$(git log --until=2023-09-11T23:59 --first-parent --format=%H origin/HEAD | head -1); git log -1 --format='%H %cd %s' $C; git ls-tree -r --name-only $C | grep -iE 'Template|pop_|SetFit|eegplugin'; git show $C:pop_FindMSMaps.m | grep -n "addParameter(p"; for f in $(git ls-tree -r --name-only $C | grep SetFittingParameters); do git show $C:$f | grep -n "addParameter\|PeakFit.*default\|Parameter(p" ; done; git show $C:eegplugin_microstatelab.m | grep -n "VersionNumber ="; git show $C:MicrostateAnalysisDemo.m | grep -nE "Par\.|TemplateNames|SortClasses" | head -30; git show $C:pop_FitMSMaps.m | grep -n "PeakFit" ; f=$(git ls-tree -r --name-only $C | grep QuantifyMSD); git show $C:$f | grep -n 'res.Mean\|res.Cov'
```

```
v1.2
  origin/HEAD -> origin/main
  origin/main
b6a5fa20f034ba1c794def70532e027088d30e72 Tue Feb 1 11:59:53 2022 -0800 Merge pull request #3 from delara-aryan/transition-probabilities
SetFittingParameters.m
Templates/Normative microstate template maps Neuroimage 2002.fdt
Templates/Normative microstate template maps Neuroimage 2002.set
eegplugin_Microstates.m
pop_BootstrapMSNumber.m
pop_CombMSTemplates.m
pop_FindMSTemplates.asv
pop_FindMSTemplates.m
pop_GetMSDynamics.m
pop_MS_Silhouette.m
pop_QuantMSTemplates.m
pop_RaguMSTemplates.m
pop_ShowIndMSDyn.m
pop_ShowIndMSMaps.m
pop_SortMSTemplates.m
fatal: path 'pop_FindMSMaps.m' exists on disk, but not in 'b6a5fa20f034ba1c794def70532e027088d30e72'
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab/r"; sed -n 85,118p MicrostateAnalysisDemo.m; sed -n 1,75p pop_CombMSMaps.m | tail -60; grep -n -A6 'x_opt\|default' analysis_functions/fitting_functions/SetFittingParameters.m | tail -30
cd - >/dev/null; python3 - <<'E'
# n implied by printed statistics (no data used)
try:
    from scipy import stats as s
except ImportError:
    raise SystemExit('no scipy')
import math
for r,p in [(.19,.29),(-.13,.48),(-.05,.68)]:
    print(r,p,[n for n in range(5,120) if any(round(2*s.t.sf(abs(x)*math.sqrt((n-2)/(1-x*x)),n-2),2)==p for x in [r+d/1000 for d in range(-5,6)])])
for r in (-.40,-.37,.38,.32):
    print(r,[(n,round(2*s.t.sf(abs(r)*math.sqrt((n-2)/(1-r*r)),n-2),4)) for n in (28,30,33,35,38,62,65)])
for t in (2.82,3.32,3.12,2.77,3.42,2.65,3.79,4.24): print(t,2*s.t.sf(t,64))
for t,n in((.25,38),(.20,68),(26.23,61),(26.23,65)): print(t,n,2*s.t.sf(t,n-1))
E
```

```
Exit code 1
%   set file containing the maps to the "microstates/Templates" folder. 
%   The maps should be contained in the "msinfo" field of the EEG struct,
%   and should contain unique labels and colors for each map. After the
%   grand grand mean maps are sorted, the grand mean maps for each group,
%   mean maps for each group and condition, and individual maps for
%   each subject will be sorted by the grand grand mean.
%
%   Section 9 will save the individual, mean, grand mean, and grand 
%   grand mean set files containing the microstate maps data, along with 
%   figures containing the plotted microstate maps.
%
%   Section 10 will perform backfitting and quantification of temporal
%   dynamics according to different template maps. It will save 3 different
%   files for each solution used for backfitting, one containing temporal 
%   parameters from using individual maps for backfitting, one from using 
%   the grand grand mean templates for backfitting, and one from using a 
%   published template for backfitting. It will also save figures
%   containing the plotted distribution of temporal parameters across all
%   datasets, as well as return the extracted temporal parameters in the
[... 83 more lines not kept]
```

**Agent**

First-parent history led me to an old version. I'll use the tip as of 11 September 2023, and compute the sample sizes the printed r and p values imply without scipy.

**Agent calls Bash**

```bash
cd "$TMPDIR/mslab/r"; for C in $(git log --until=2023-09-11T23:59 --format=%h -1) v1.2; do echo "== $C"; git log -1 --format='%H %cd %s' $C; git show $C:pop_FindMSMaps.m | grep "addParameter(p, '[A-Z]"; for f in $(git ls-tree -r --name-only $C | grep SetFittingParameters); do echo $f; git show $C:$f | grep "addParameter\|addOptional"; done; git ls-tree -r --name-only $C | grep Templates/; git show $C:MicrostateAnalysisDemo.m | grep -E "TemplateNames *=|SortClasses *=|Templates *=|PeakFit *="; git show $C:eegplugin_microstatelab.m | grep "VersionNumber ="; git show $C:$(git ls-tree -r --name-only $C | grep QuantifyMSDynamics.m) | grep 'res.Mean\|res.Cov\|Class(end)'; done
sed -n 118,175p MicrostateAnalysisDemo.m
cd - >/dev/null; python3 - <<'E'
import math
def p2(t,n):
    # two-sided t p-value by numeric integration
    t=abs(t); c=math.exp(math.lgamma((n+1)/2)-math.lgamma(n/2))/math.sqrt(n*math.pi)
    N=4000; h=t/N; f=lambda x:c*(1+x*x/n)**(-(n+1)/2)
    s=f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N))
    return 1-2*s*h/3
R=lambda r,n:p2(r*math.sqrt((n-2)/(1-r*r)),n-2)
for r,p in [(.19,.29),(-.13,.48),(-.05,.68)]:
    print(r,p,[n for n in range(5,110) if any(round(R(r+d/1000,n),2)==p for d in range(-5,6))])
for r in (-.40,-.37,.38,.32): print(r,[(n,round(R(r,n),4)) for n in (28,30,33,35,38,62,65)])
for t in (2.82,3.32,3.12,2.77,3.42,2.65,3.79,4.24): print(t,round(p2(t,64),5))
for t,n in((.25,38),(.20,68)): print(t,n,p2(t,n-1))
E
```

```
== af25c6e
af25c6e6dd9bf49ca661127187aa4c20f3527135 Mon Sep 11 14:56:26 2023 -0700 Update template map labels and polarities
    addParameter(p, 'ClustPar', []);
    addParameter(p, 'TTFrD', false, @(x) validateattributes(x, logClass, logAttributes));
    addParameter(p, 'MinClasses', 4, @(x) validateattributes(x, numClass, numAttributes, funcName, 'ClustPar.MinClasses'));
    addParameter(p, 'MaxClasses', 7, @(x) validateattributes(x, numClass, numAttributes, funcName, 'ClustPar.MaxClasses'));
    addParameter(p, 'MaxMaps', inf, @(x) validateattributes(x, numClass, {'positive', 'scalar', 'nonnan'}, funcName, 'ClustPar.MaxMaps'));
    addParameter(p, 'Restarts', 20, @(x) validateattributes(x, numClass, numAttributes, funcName, 'ClustPar.Restarts'));
    addParameter(p, 'GFPPeaks', true, @(x) validateattributes(x, logClass, logAttributes, funcName, 'ClustPar.GFPPeaks'));
    addParameter(p, 'IgnorePolarity', true, @(x) validateattributes(x, logClass, logAttributes, funcName, 'ClustPar.IgnorePolarity'));
    addParameter(p, 'UseAAHC', false, @(x) validateattributes(x, logClass, logAttributes, funcName, 'ClustPar.UseAAHC'));
    addParameter(p, 'Normalize', true, @(x) validateattributes(x, logClass, logAttributes, funcName, 'ClustPar.Normalize'));
analysis_functions/fitting_functions/SetFittingParameters.m
    addParameter(p, 'b', 30, @(x) validateattributes(x, numClass, numAttributes, funcName, 'FitPar.b'));
    addParameter(p, 'lambda', 5, @(x) validateattributes(x, numClass, numAttributes, funcName, 'FitPar.lambda'));
    addParameter(p, 'Classes', min(PossibleNs), ...
    addParameter(p, 'PeakFit', 1, @(x) validateattributes(x, logClass, logAttributes, funcName, 'FitPar.PeakFit'));
        addParameter(p, 'Rectify', false, @(x) validateattributes(x, logClass, logAttributes, funcName, 'FitPar.Rectify'));
        addParameter(p, 'Normalize', false, @(x) validateattributes(x, logClass, logAttributes, funcName, 'FitPar.Normalize'));
Templates/Custo2017.set
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/bai-2025.yaml <<'EOF'
# Claims for Bai et al. (2025), "Altering Temporal Dynamics of Sleepiness and Mood During Sleep
# Deprivation: Evidence from Resting-State EEG Microstates", Brain Sciences,
# doi:10.3390/brainsci15040423. Tested on OpenNeuro ds004902.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the published version, full text from PubMed Central (PMC12025901, JATS XML flattened),
# with the Methods, Table 1 and the legends of Figs. 1 to 4, and the supplement (File S1, a PDF of two
# pages with Figs. S1 and S2). No PDF of the main paper was supplied, so the images of Figs. 1 to 4
# were not seen; the bar heights of Fig. 2 (means of the microstate parameters) are not in the text and
# are not recorded here. The reference list is missing from the extracted text. The paper says a SET
# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
# The two quotes from the supplement are not in the main text file. They were checked with
# tools/claims_check.py against a transcription of the PDF's text.
#
# Code: the paper links no analysis code of its own. It links its toolbox, MICROSTATELAB, through the
# EEGLAB plugin list (accessed 11 September 2023). The toolbox was read at
# github.com/ThomasKoenigBern/microstates, commit af25c6e (11 September 2023, the date of access;
# plugin version 2.0) for its defaults and definitions, and at commit 3e142e3 (4 November 2025).
# The clustering and backfitting defaults cited below were read at af25c6e.
#
# What the reader saw of the dataset: its identifier only. No file or listing was opened.
#
# The data the paper used (Methods 2.1 to 2.4; Table 1). 71 participants, each with two sessions about
# a week apart in random order: sleep control (SC, after a night's sleep) and sleep deprivation (SD,
# after one night awake). In the morning, in this order: a 5 min psychomotor vigilance task (PVT), the
# Karolinska Sleepiness Scale (KSS, 1 to 9) and the PANAS (positive affect PA, negative affect NA), then
# EEG between 9:00 and 10:00, 5 min with eyes open. EEG: 61 electrodes, 10-20 system, reference FCz,
# 500 Hz, two EOG channels. Six participants were excluded for EEG artifacts, leaving 65. Also the PSQI
# and a sleep diary rating of the last night (1 to 10). Valid data (Table 1): PSQI 66, diary 53 (SC) and
# 51 (SD), KSS 33, PANAS 71 (SC) and 68 (SD), PVT 38. The paper says part of the data was lost in export.
#
# Points shared by several criteria.
# P0. Judging. The t statistics are recorded under statistics and are shown beside the attempt's own;
#   they are not targets. Means and correlation coefficients are under expected, with 10% of the
#   reported value as tolerance, as the paper gives no interval. A claim of change is reproduced when
#   the paper's test is significant at 0.05 in the stated direction and any expected values hold, and
#   partially reproduced when the test holds and an expected value does not. A claim of absence is
#   judged on the paper's test alone and is reproduced when p is 0.05 or more. The split into full and
#   partial is the registry's.
# P1. Tests (Methods 2.6). Paired-sample t-test, SPSS 25, taken as two-sided. Printed signs are SC minus
#   SD (KSS rises and its t is negative). The legends of Figs. 1 and 2 say "** p < 0.05, FDR-corrected";
#   the Methods do not mention the correction, and the method and the family of tests are open. Readings
#   for the microstate parameters: (a) no correction; (b) Benjamini-Hochberg over the four classes within
#   a parameter; (c) Benjamini-Hochberg over all 12 tests (four classes by duration, occurrence and
#   coverage). For Fig. 1: (a) no correction; (b) over the four tests of Fig. 1 (KSS, RT, PA, NA);
#   (c) over the six tests of Table 1.
# P2. Participants. A paired test uses those with both values. The paper does not name the six excluded
#   from the EEG analysis. Readings: (a) every participant with usable eyes-open EEG in both sessions;
#   (b) 65 participants, leaving out the six with the most artifact by the attempt's own cleaning. A
#   list of exclusions given with the dataset would settle it.
# P3. EEG preprocessing (Methods 2.4). MATLAB R2021b and EEGLAB 2021: noisy data rejected by hand, bad
#   electrodes interpolated from their neighbours, band-pass 2 to 20 Hz, independent component analysis
#   to remove muscle and ocular components, then average reference. Open: the segments and electrodes
#   rejected, how they were chosen, the filter design, the ICA algorithm, the rule for removing
#   components, and whether the filter came before the ICA. The manual steps cannot be repeated from the
#   text. Readings: (a) cleaned data from the authors, if the dataset holds them; (b) the steps rerun
#   from the raw recordings with a stated automatic rule in place of each manual step. An outcome under
#   (b) rests on an assumption. For the order, both filter before ICA and ICA before filter are allowed.
#   The filter design is a standard choice (EEGLAB's default FIR filter).
# P4. Microstate maps (Methods 2.5). MICROSTATELAB, four classes. The paper states no clustering
#   settings, so the toolbox's defaults are followed, as an assumption (pop_FindMSMaps, checkClustPar):
#   k-means, 4 to 7 classes, 20 restarts, all peaks of global field power (GFP) and only those, polarity
#   ignored, each map normalized to a GFP of 1. Individual maps are averaged by pop_CombMSMaps to a mean
#   per condition and these to a grand mean. The random seed is a standard choice (fixed and stated).
#   The classes are labelled A to D by comparison with published templates (Methods 2.5); which is not
#   stated. The toolbox's demo script sorts 4 to 6 classes by its Koenig2002 template, which is used.
# P5. Maps used for backfitting. The paper does not say which. Readings: (a) the grand mean over both
#   conditions, for all recordings; (b) the mean map of each condition, for its own recordings, as
#   Fig. 2a shows maps for SC and SD apart; (c) each recording's own maps; (d) the published template.
#   The paper best supports (a): Methods 2.5 speaks of combining group mean maps into grand mean maps,
#   and the Results say the grand mean was uploaded.
# P6. Parameters. The paper gives no formulas; the toolbox's are used (AssignMStates and
#   QuantifyMSDynamics). Backfitting is at GFP peaks only with interpolation of labels between peaks (the
#   default), without smoothing. Microstates cut by a boundary or by the ends of the recording are left
#   out. Mean duration is the summed duration of a class over its number of appearances; occurrence is
#   appearances per second of labelled time; coverage is the percentage of labelled samples.
# P7. Correlations (Methods 2.6; Results 3.2, paragraph 2). Pearson, threshold p < 0.05; no correction is
#   stated for them. A change is the SD value minus the SC value, for the scores and for the microstate
#   parameters. Participants are those with every value needed. The paper does not print n. The printed
#   r and p imply 31 to 35 pairs for Fig. 3b and 30 to 34 for Fig. 3d (the reader's calculation), which
#   fits the 33 KSS and 38 PVT values of Table 1 less participants without usable EEG.
schema_version: 2
paper: doi:10.3390/brainsci15040423
claims:
- id: table1-participants
  statement: The sample is 71 participants with a mean age of 20.00 years, 47.89% female, with a mean
    PSQI score of 5.05 (66 participants) and a mean diary rating of the last night's sleep of 7.51 in
    the sleep control condition (53 participants).
  source: Table 1, rows Age, Sex, PSQI and Diary
  inferred: The numbers are in Table 1; no sentence of the paper states them.
  expected:
  - quantity: number of participants
    value: 71
    tolerance: 0
  - quantity: mean age
    value: 20.0
    tolerance: 2.0
    unit: years
  - quantity: female participants
    value: 47.89
    tolerance: 4.789
    unit: percent
  - quantity: mean PSQI score
    value: 5.05
    tolerance: 0.505
  - quantity: mean diary rating, SC
    value: 7.51
    tolerance: 0.751
  criterion: Means over all participants with a value (Table 1 note). The count of participants is
    exact, so its tolerance is 0. The numbers of valid values (PSQI 66, diary 53 for SC and 51 for SD)
    are shown beside those found. Reproduced when all five values hold, partially reproduced when the
    count of participants and at least two others hold.
- id: fig1a-kss-increase
  statement: Subjective sleepiness (KSS score) is higher after sleep deprivation than after normal sleep
    (6.70 against 4.67).
  source: Results 3.1, paragraph 2; Figure 1a; Table 1, row KSS
  quote: A paired-sample t -test revealed a significant increase in KSS score and PVT RT after SD, as
    shown in Figure 1 a ( t = −5.72, p < 0.001)
  statistics:
  - test: paired-sample t-test
    statistic: t = -5.72
    p: 0.001
    p_relation: "<"
    corrected: FDR (legend of Figure 1)
    n: 33 participants
  expected:
  - quantity: mean KSS, SC
    value: 4.67
    tolerance: 0.467
  - quantity: mean KSS, SD
    value: 6.7
    tolerance: 0.67
  criterion: Paired-sample t-test of KSS, SC against SD, over participants with both scores (Methods 2.6;
    P0 and P1 above).
- id: fig1b-rt-increase
  statement: Median reaction time on the PVT is longer after sleep deprivation than after normal sleep
    (355.26 against 315.54 ms).
  source: Results 3.1, paragraph 2; Figure 1b; Table 1, row Median RT
  quote: A paired-sample t -test revealed a significant increase in KSS score and PVT RT after SD, as
    shown in Figure 1 a ( t = −5.72, p < 0.001) and Figure 1 b ( t = −7.42, p < 0.001)
  statistics:
  - test: paired-sample t-test
    statistic: t = -7.42
    p: 0.001
    p_relation: "<"
    corrected: FDR (legend of Figure 1)
    n: 38 participants
  expected:
  - quantity: mean over participants of median RT, SC
    value: 315.54
    tolerance: 31.554
    unit: ms
  - quantity: mean over participants of median RT, SD
    value: 355.26
    tolerance: 35.526
    unit: ms
  criterion: Each participant's median RT in the 5 min PVT (Methods 2.3), compared by a paired-sample
    t-test, SC against SD (Methods 2.6; P0 and P1 above). The paper does not say whether false starts
    were left out of the median; if only trial data are available, medians with and without them are
    the two readings.
- id: table1-rt-variability-increase
  statement: The standard deviation of PVT reaction time is larger after sleep deprivation than after
    normal sleep (78.55 against 58.27).
  source: Table 1, row Standard deviation of RT
  inferred: The numbers and the test are in Table 1; no sentence of the paper states them.
  statistics:
  - test: paired-sample t-test
    statistic: t = -4.27
    p: 0.001
    p_relation: "<"
    n: 38 participants
  expected:
  - quantity: mean over participants of the standard deviation of RT, SC
    value: 58.27
    tolerance: 5.827
    unit: ms
  - quantity: mean over participants of the standard deviation of RT, SD
    value: 78.55
    tolerance: 7.855
    unit: ms
  criterion: Each participant's standard deviation of RT in the PVT, compared by a paired-sample t-test,
    SC against SD (Methods 2.6; P0 and P1 above). The table prints no unit; ms is taken from the row of
    median RT.
- id: table1-lapses-unchanged
  statement: The number of PVT lapses does not differ between sleep deprivation and normal sleep (2.24
    against 2.00, p = 0.808), with lapses defined by a longer threshold after deprivation.
  source: Table 1, row Number of lapses; Methods 2.3, Objective sleepiness
  inferred: The numbers and the test are in Table 1; no sentence of the Results states them.
  statistics:
  - test: paired-sample t-test
    statistic: t = -0.25
    p: 0.808
    n: 38 participants
  expected:
  - quantity: mean number of lapses, SC
    value: 2.0
    tolerance: 0.2
  - quantity: mean number of lapses, SD
    value: 2.24
    tolerance: 0.224
  criterion: A claim of absence. Lapses are responses slower than 500 ms in SC and slower than 700 ms in
    SD (Methods 2.3), counted per participant and compared by a paired-sample t-test. Reproduced when p
    is 0.05 or more and not reproduced otherwise; the means decide nothing alone and are shown beside
    the expected values. The count with 500 ms in both conditions is shown as a variant when trial data
    allow it.
- id: fig1c-positive-affect-decrease
  statement: Positive affect (PANAS-PA) is lower after sleep deprivation than after normal sleep (21.72
    against 27.96).
  source: Results 3.1, paragraph 2; Figure 1c; Table 1, row PANAS-PA
  quote: Figure 1 c demonstrates a significant downward trend in PANAS-PA scores ( t PANAS-PA = 5.22, p <
    0.001
  statistics:
  - test: paired-sample t-test
    statistic: t = 5.22
    p: 0.001
    p_relation: "<"
    corrected: FDR (legend of Figure 1)
    n: 71 participants with SC values and 68 with SD values
  expected:
  - quantity: mean PANAS-PA, SC
    value: 27.96
    tolerance: 2.796
  - quantity: mean PANAS-PA, SD
    value: 21.72
    tolerance: 2.172
  criterion: Paired-sample t-test, SC against SD, over participants with both scores (Methods 2.6; P0 and
    P1 above). Table 1 gives different numbers of valid values for the two conditions, so the means can
    be read as (a) over all valid values of each condition or (b) over the pairs.
- id: fig1c-negative-affect-unchanged
  statement: Negative affect (PANAS-NA) does not change after sleep deprivation (16.63 against 16.73).
  source: Results 3.1, paragraph 2; Figure 1c; Table 1, row PANAS-NA
  quote: Regarding mood, no significant change was observed in the PANAS-NA scores ... t PANAS-NA = 0.20, p
    = 0.840
  statistics:
  - test: paired-sample t-test
    statistic: t = 0.20
    p: 0.84
    n: 71 participants with SC values and 68 with SD values
  expected:
  - quantity: mean PANAS-NA, SC
    value: 16.73
    tolerance: 1.673
  - quantity: mean PANAS-NA, SD
    value: 16.63
    tolerance: 1.663
  criterion: A claim of absence. Paired-sample t-test, SC against SD, over participants with both scores
    (Methods 2.6). Reproduced when p is 0.05 or more and not reproduced otherwise; the means are shown
    beside the expected values.
- id: methods-data-quality-equal
  statement: After cleaning, the length of valid EEG (225.13 s in SC, 231.00 s in SD) and the number of
    interpolated electrodes (2.38 in SC, 2.44 in SD) do not differ between the conditions.
  source: Methods 2.4, paragraph 2
  quote: In the SC and SD conditions, no significant differences were observed in the length of the valid
    data or the number of bad channels (paired t -test, p > 0.05)
  statistics:
  - about: length of valid data, SC against SD
    test: paired t-test
    p: 0.05
    p_relation: ">"
    n: 65 participants
  - about: number of bad channels, SC against SD
    test: paired t-test
    p: 0.05
    p_relation: ">"
    n: 65 participants
  expected:
  - quantity: mean length of retained data, SC
    value: 225.13
    tolerance: 22.513
    unit: s
  - quantity: mean length of retained data, SD
    value: 231.0
    tolerance: 23.1
    unit: s
  - quantity: mean number of interpolated electrodes, SC
    value: 2.38
    tolerance: 0.238
  - quantity: mean number of interpolated electrodes, SD
    value: 2.44
    tolerance: 0.244
  criterion: A claim of absence about the authors' manual cleaning. It can be tested only on their cleaned
    data or their record of rejected segments and electrodes; an attempt's own cleaning would test its
    own rule (P3 above). With those records, reproduced when both paired t-tests have p of 0.05 or
    more, and not reproduced when either is below; the means are shown beside the expected values.
- id: methods-explained-variance
  statement: Using five to seven template maps in place of four adds little global explained variance
    (from 54.6% with four to 58.9% with seven in SC, and from 60.4% to 64.6% in SD).
  source: Methods 2.5, paragraph 2
  quote: "when applying 5–7 templates, no significant increase was observed in the global explained
    variance of all microstate classes or explained variance (EV) of any individual microstate class (EV
    of 4: SC, 54.6%; SD, 60.4% compared with EV of 5–7: SC, 56.6%; SD, 62.3%; SC, 57.6%; SD, 63.1%; SC,
    58.9%; SD, 64.6%)"
  expected:
  - quantity: explained variance, 4 classes, SC
    value: 54.6
    tolerance: 5.46
    unit: percent
  - quantity: explained variance, 4 classes, SD
    value: 60.4
    tolerance: 6.04
    unit: percent
  - quantity: explained variance, 5 classes, SC
    value: 56.6
    tolerance: 5.66
    unit: percent
  - quantity: explained variance, 5 classes, SD
    value: 62.3
    tolerance: 6.23
    unit: percent
  - quantity: explained variance, 6 classes, SC
    value: 57.6
    tolerance: 5.76
    unit: percent
  - quantity: explained variance, 6 classes, SD
    value: 63.1
    tolerance: 6.31
    unit: percent
  - quantity: explained variance, 7 classes, SC
    value: 58.9
    tolerance: 5.89
    unit: percent
  - quantity: explained variance, 7 classes, SD
    value: 64.6
    tolerance: 6.46
    unit: percent
  criterion: Maps for 4 to 7 classes as in P3 and P4 above. The paper does not say how the explained
    variance was computed. Readings, all given by the toolbox and averaged over the recordings of a
    condition, are (a) the variance explained by the maps in the individual clustering (ExpVar of
    pop_FindMSMaps, summed over classes) and (b) the total explained variance when maps are backfitted
    (TotalExpVar of QuantifyMSDynamics), under each reading of P5. The paper names no test behind "no
    significant increase". The claim is therefore judged on the size of the increase. Reproduced when,
    under one reading, all eight values are within tolerance and the increase from four to seven
    classes is at most the printed one plus 10% of it (4.73 points in SC, from 4.3, and 4.62 in SD, from
    4.2). Partially reproduced when only one of these two parts holds. The bound on the increase is the
    registry's. Paired t-tests of 4 against 5, 6 and 7 classes, and the values of single classes, are
    shown and decide nothing.
- id: fig2a-canonical-topographies
  statement: The four group maps in sleep control and in sleep deprivation resemble the canonical
    microstate classes A, B, C and D of earlier work.
  source: Results 3.2, paragraph 1; Figure 2a
  quote: Figure 2 a shows the topographic distributions of the SC and SD global maps. These spatial
    patterns are highly similar to those of the traditional templates found in earlier research
  criterion: Mean maps per condition with four classes (P3 and P4 above), compared with the toolbox's
    Koenig2002 template by the absolute spatial correlation, as polarity is ignored. The paper gives no
    measure or threshold for "highly similar", and does not name the template. Reproduced when, in both
    conditions, the four maps have their highest correlation each with a different template class, so
    that the labels A to D follow without a conflict; partially reproduced when this holds in one
    condition. This rule is the registry's. All correlations are shown.
- id: fig2b-duration-b-decrease
  statement: The mean duration of microstate B is shorter after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1; Figure 2b
  quote: the mean duration of microstate B decreases ( t B = 2.82, p < 0.01) following total SD
  statistics:
  - test: paired-sample t-test
    statistic: t = 2.82
    p: 0.01
    p_relation: "<"
    corrected: FDR (legend of Figure 2)
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Mean duration of class B per recording (P2 to P6 above), SC against SD by a paired-sample
    t-test (Methods 2.6), under the readings of P1. Reproduced when SD is lower with p < 0.05.
- id: fig2b-duration-c-increase
  statement: The mean duration of microstate C is longer after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1; Figure 2b
  quote: Microstate C presents an increasing trend ( t C = −3.32, p < 0.01) following SD
  statistics:
  - test: paired-sample t-test
    statistic: t = -3.32
    p: 0.01
    p_relation: "<"
    corrected: FDR (legend of Figure 2)
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Mean duration of class C per recording (P2 to P6 above), SC against SD by a paired-sample
    t-test (Methods 2.6), under the readings of P1. Reproduced when SD is higher with p < 0.05.
- id: fig2c-occurrence-c-increase
  statement: Microstate C occurs more often after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1; Figure 2c
  quote: After deprivation, the occurrence of microstate C significantly increased ( t C = −3.12, p < 0.01)
  statistics:
  - test: paired-sample t-test
    statistic: t = -3.12
    p: 0.01
    p_relation: "<"
    corrected: FDR (legend of Figure 2)
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Occurrence per second of class C per recording (P2 to P6 above), SC against SD by a
    paired-sample t-test (Methods 2.6), under the readings of P1. Reproduced when SD is higher with
    p < 0.05.
- id: fig2c-occurrence-a-decrease
  statement: Microstate A occurs less often after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1; Figure 2c
  quote: the occurrence of microstates A and B decreased ( t A = 2.77, p < 0.01
  statistics:
  - test: paired-sample t-test
    statistic: t = 2.77
    p: 0.01
    p_relation: "<"
    corrected: FDR (legend of Figure 2)
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Occurrence per second of class A per recording (P2 to P6 above), SC against SD by a
    paired-sample t-test (Methods 2.6), under the readings of P1. Reproduced when SD is lower with
    p < 0.05.
- id: fig2c-occurrence-b-decrease
  statement: Microstate B occurs less often after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1; Figure 2c
  quote: the occurrence of microstates A and B decreased ( t A = 2.77, p < 0.01; t B = 3.42, p < 0.01)
  statistics:
  - test: paired-sample t-test
    statistic: t = 3.42
    p: 0.01
    p_relation: "<"
    corrected: FDR (legend of Figure 2)
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Occurrence per second of class B per recording (P2 to P6 above), SC against SD by a
    paired-sample t-test (Methods 2.6), under the readings of P1. Reproduced when SD is lower with
    p < 0.05.
- id: occurrence-d-no-increase
  statement: The occurrence of microstate D does not increase after sleep deprivation.
  source: Discussion 4.1, paragraph 4; Figure 2c
  quote: After deprivation, a decrease in the occurrence of microstate A was observed; however, no
    increase was observed in the occurrence of microstate D
  depends_on:
  - fig2a-canonical-topographies
  criterion: A claim of absence. Occurrence per second of class D per recording (P2 to P6 above), SC
    against SD by the paired-sample t-test of Methods 2.6 at p < 0.05. The paper prints no t or p for
    it. Not reproduced when SD is significantly higher, reproduced otherwise. It is judged without
    correction, the reading of P1 most likely to find an increase; the corrected results are shown. The
    other parameters for which the paper reports no change (duration of A and D, coverage of D) are
    shown beside it.
- id: results-coverage-a-decrease
  statement: The time coverage of microstate A is lower after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1
  quote: the time coverage of microstates A and B decreased significantly ( t A = 2.65, p < 0.05
  statistics:
  - test: paired-sample t-test
    statistic: t = 2.65
    p: 0.05
    p_relation: "<"
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Coverage of class A per recording (P2 to P6 above), SC against SD by a paired-sample t-test
    (Methods 2.6), under the readings of P1. Reproduced when SD is lower with p < 0.05.
- id: results-coverage-b-decrease
  statement: The time coverage of microstate B is lower after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1
  quote: the time coverage of microstates A and B decreased significantly ( t A = 2.65, p < 0.05; t B =
    3.79, p < 0.001)
  statistics:
  - test: paired-sample t-test
    statistic: t = 3.79
    p: 0.001
    p_relation: "<"
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Coverage of class B per recording (P2 to P6 above), SC against SD by a paired-sample t-test
    (Methods 2.6), under the readings of P1. Reproduced when SD is lower with p < 0.05.
- id: results-coverage-c-increase
  statement: The time coverage of microstate C is higher after sleep deprivation than after normal sleep.
  source: Results 3.2, paragraph 1
  quote: whereas that of state C increased significantly ( t C = −4.24, p < 0.001)
  statistics:
  - test: paired-sample t-test
    statistic: t = -4.24
    p: 0.001
    p_relation: "<"
    n: 65 participants
  depends_on:
  - fig2a-canonical-topographies
  criterion: Coverage of class C per recording (P2 to P6 above), SC against SD by a paired-sample t-test
    (Methods 2.6), under the readings of P1. Reproduced when SD is higher with p < 0.05.
- id: fig3a-kss-occurrence-b
  statement: Across participants, a larger rise in KSS score after sleep deprivation goes with a larger
    fall in the occurrence of microstate B (r = -0.40).
  source: Results 3.2, paragraph 2; Figure 3a
  quote: a significant negative correlation was observed between the change in subjective sleepiness and
    the occurrence of microstate B ( r = −0.40, p < 0.05)
  statistics:
  - test: Pearson correlation
    statistic: r = -0.40
    p: 0.05
    p_relation: "<"
  expected:
    quantity: Pearson r, change in KSS against change in occurrence of B
    value: -0.4
    tolerance: 0.04
  depends_on:
  - fig2a-canonical-topographies
  criterion: Pearson correlation of the SD minus SC change in KSS with the SD minus SC change in
    occurrence of class B (P2 to P7 above). Reproduced when r is negative with p < 0.05 and within
    tolerance; partially reproduced when r is negative with p < 0.05 and outside it.
- id: fig3b-kss-occurrence-c-none
  statement: The change in KSS score after sleep deprivation is not correlated with the change in the
    occurrence of microstate C (r = 0.19, p = 0.29).
  source: Results 3.2, paragraph 2; Figure 3b
  quote: but not with the occurrence of C ( r = 0.19, p = 0.29)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.19
    p: 0.29
  depends_on:
  - fig2a-canonical-topographies
  criterion: A claim of absence. Pearson correlation of the SD minus SC change in KSS with the SD minus SC
    change in occurrence of class C (P2 to P7 above). Reproduced when p is 0.05 or more, not reproduced
    otherwise; r is shown beside the printed 0.19.
- id: fig3c-rt-duration-b
  statement: Across participants, a larger rise in PVT reaction time after sleep deprivation goes with a
    larger fall in the mean duration of microstate B (r = -0.37).
  source: Results 3.2, paragraph 2; Figure 3c
  quote: the difference in objective sleepiness was negatively correlated with the duration of microstate
    B ( r = −0.37, p < 0.05)
  statistics:
  - test: Pearson correlation
    statistic: r = -0.37
    p: 0.05
    p_relation: "<"
  expected:
    quantity: Pearson r, change in median RT against change in mean duration of B
    value: -0.37
    tolerance: 0.037
  depends_on:
  - fig2a-canonical-topographies
  criterion: Pearson correlation of the SD minus SC change in median RT with the SD minus SC change in
    mean duration of class B (P2 to P7 above). Objective sleepiness is RT here, as the abstract
    ("increased response time") and the Discussion, paragraph 1 ("microstate B duration and RT") say.
    Median RT is the RT measure of Methods 2.3. Reproduced when r is negative with p < 0.05 and within
    tolerance; partially reproduced when r is negative with p < 0.05 and outside it.
- id: fig3d-rt-duration-c-none
  statement: The change in PVT reaction time after sleep deprivation is not correlated with the change in
    the mean duration of microstate C (r = -0.13, p = 0.48).
  source: Results 3.2, paragraph 2; Figure 3d
  quote: but not with microstate C duration ( r = −0.13, p = 0.48)
  statistics:
  - test: Pearson correlation
    statistic: r = -0.13
    p: 0.48
  depends_on:
  - fig2a-canonical-topographies
  criterion: A claim of absence. Pearson correlation of the SD minus SC change in median RT with the SD
    minus SC change in mean duration of class C (P2 to P7 above; RT as in fig3c-rt-duration-b).
    Reproduced when p is 0.05 or more, not reproduced otherwise; r is shown beside the printed -0.13.
- id: kss-only-occurrence-b
  statement: Among the microstate classes, only the occurrence of microstate B is correlated with the rise
    in KSS score after sleep deprivation.
  source: Discussion 4.1, paragraph 4
  quote: In this study, a higher KSS score was only found to be correlated with a decrease in the
    occurrence of microstate B
  depends_on:
  - fig2a-canonical-topographies
  - fig3a-kss-occurrence-b
  criterion: The positive part is fig3a-kss-occurrence-b; this claim is judged on the absence for the
    other classes. Pearson correlations of the SD minus SC change in KSS with the SD minus SC change in
    occurrence of classes A, C and D (P2 to P7 above). The passage compares occurrences with those of an
    earlier study, so occurrence decides. Reproduced when none of the three has p < 0.05, not
    reproduced when any has. The correlations with changes in duration and coverage of all classes are
    shown as a variant, for the wider sense of "only".
- id: mood-change-no-correlation
  statement: Changes in PANAS scores after sleep deprivation are not correlated with changes in microstate
    parameters.
  source: Results 3.2, paragraph 3
  quote: Mood changes, as measured by the PANAS, were not correlated with differences in microstate
    parameters between the SC and SD conditions
  depends_on:
  - fig2a-canonical-topographies
  criterion: A claim of absence; the paper prints no r or p. Pearson correlations of the SD minus SC change
    in PANAS-PA and in PANAS-NA with the SD minus SC changes in duration, occurrence and coverage of the
    four classes (24 tests, P2 to P7 above), at p < 0.05 without correction, as the Methods state for all
    correlations. Reproduced when none is significant. Partially reproduced when none of the three
    parameters of class B is significant with PANAS-PA, the case the Discussion (4.2, paragraph 1)
    names, but another test is. Not reproduced when a parameter of class B is significant with PANAS-PA.
    The partial outcome is the registry's, as about one of 24 tests is expected below 0.05 by chance.
- id: fig4a-pa-duration-b-sd
  statement: After sleep deprivation, participants with a longer mean duration of microstate B have higher
    positive affect (r = 0.38).
  source: Results 3.2, paragraph 3; Figure 4a
  quote: a positive correlation between the mean duration of microstate B and PANAS-PA score after one
    night of SD ( r = 0.38, p < 0.01)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.38
    p: 0.01
    p_relation: "<"
  expected:
    quantity: Pearson r, PANAS-PA in SD against mean duration of B in SD
    value: 0.38
    tolerance: 0.038
  depends_on:
  - fig2a-canonical-topographies
  criterion: Pearson correlation over participants of the PANAS-PA score with the mean duration of class B,
    both from the SD session (legend of Figure 4; P2 to P7 above). Reproduced when r is positive with
    p < 0.05 and within tolerance; partially reproduced when r is positive with p < 0.05 and outside it.
- id: fig4b-pa-duration-b-sc-none
  statement: After normal sleep, the mean duration of microstate B is not correlated with positive affect (r
    = -0.05, p = 0.68).
  source: Results 3.2, paragraph 3; Figure 4b
  quote: No correlation was observed between the duration of B under sleep conditions and the PANAS-PA
    dimension score after normal sleep ( r = −0.05, p = 0.68)
  statistics:
  - test: Pearson correlation
    statistic: r = -0.05
    p: 0.68
  depends_on:
  - fig2a-canonical-topographies
  criterion: A claim of absence. Pearson correlation over participants of the PANAS-PA score with the mean
    duration of class B, both from the SC session (legend of Figure 4; P2 to P7 above). Reproduced when p
    is 0.05 or more, not reproduced otherwise; r is shown beside the printed -0.05.
- id: results-pa-coverage-b-sd
  statement: After sleep deprivation, participants with a higher time coverage of microstate B have higher
    positive affect (r = 0.32).
  source: Results 3.2, paragraph 3
  quote: a positive correlation was observed between the coverage of microstate B and PANAS-PA score after
    deprivation ( r = 0.32, p < 0.01)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.32
    p: 0.01
    p_relation: "<"
  expected:
    quantity: Pearson r, PANAS-PA in SD against coverage of B in SD
    value: 0.32
    tolerance: 0.032
  depends_on:
  - fig2a-canonical-topographies
  criterion: Pearson correlation over participants of the PANAS-PA score with the coverage of class B, both
    from the SD session (P2 to P7 above). Reproduced when r is positive with p < 0.05 and within
    tolerance; partially reproduced when r is positive with p < 0.05 and outside it.
- id: figs1-theta-cz-increase
  statement: At electrode Cz, theta power (4 to 8 Hz) is higher after sleep deprivation than after normal
    sleep.
  source: Supplementary Materials, File S1, paragraph 1; Figure S1
  quote: Based on Figure S1, it can be observed that following sleep deprivation, there was an increase in
    theta (4-8 Hz) energy across all frequency bands
  criterion: Preprocessing as in P2 and P3 above but filtered from 0.2 to 45 Hz; Welch spectrum; power as 10
    log of square microvolts, taken as base 10; electrode Cz; mean over participants per condition (File
    S1). Welch's window and overlap are not given; a standard choice is used. No test is reported for
    this figure, so it is judged as the figure shows it. The words "across all frequency bands" are
    unclear beside "theta". Readings are (a) the mean spectrum of SD lies above that of SC at every
    frequency from 4 to 8 Hz; (b) it does so at every frequency plotted, up to 40 Hz. The statement
    follows (a), which decides; (b) is shown. A paired t-test of theta power at Cz is shown as well.
- id: figs2-theta-increase
  statement: Theta power (4 to 8 Hz) over the scalp is higher after sleep deprivation than after normal
    sleep (t = -26.23).
  source: Supplementary Materials, File S1, paragraph 2; Figure S2
  quote: After sleep deprivation, there is an increase in the energy of theta (t = -26.23, p < 0.000)
  statistics:
  - test: paired-sample t-test
    statistic: t = -26.23
    p: 0
    p_relation: "<"
  criterion: Spectra as in figs1-theta-cz-increase, for every electrode, averaged from 4 to 8 Hz; paired
    t-test, SC against SD (Methods 2.6). The p-value is recorded as printed, "p < 0.000". What the pairs are
    is not stated. Readings are (a) participants, each with theta power averaged over the electrodes;
    (b) the 61 electrodes, each with theta power averaged over participants, as Figure S2 shows a map
    of electrodes per condition. Reproduced when SD is higher with p < 0.05. The t under each reading is
    shown beside the printed one, to tell which was used.
EOF
cat > "$TMPDIR/supp.txt" <<'EOF'
Based on Figure S1, it can be observed that following sleep deprivation, there was an increase in theta (4-8 Hz) energy across all frequency bands. Our findings are in agreement with previous results.
After sleep deprivation, there is an increase in the energy of theta (t = -26.23, p < 0.000).
EOF
python tools/claims_check.py claims/bai-2025.yaml paper/10.3390-brainsci15040423.txt
echo ---; python tools/claims_check.py claims/bai-2025.yaml paper/10.3390-brainsci15040423.txt "$TMPDIR/supp.txt"
grep -nE '—|[Rr]ather' claims/bai-2025.yaml
python -c "
import yaml;c=yaml.safe_load(open('claims/bai-2025.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])"
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/bai-2025.yaml';s=open(p).read()
a="""# tools/claims_check.py against a transcription of the PDF's text.
"""
b="""# tools/claims_check.py against the reader's own copy of those two sentences from the PDF, so a second
# reader should compare them with the PDF.
"""
assert a in s
s=s.replace(a,b)
a="""# The clustering and backfitting defaults cited below were read at af25c6e.
"""
b="""# The clustering and backfitting defaults cited below were read at af25c6e, and the backfitting code
# (AssignMStates) at 3e142e3.
"""
assert a in s
s=s.replace(a,b);open(p,'w').write(s)
E
python tools/claims_check.py claims/bai-2025.yaml paper/10.3390-brainsci15040423.txt "$TMPDIR/supp.txt"; head -32 claims/bai-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/bai-2025.yaml` with 30 claims, but two of its quotes fail the checker when it is given only the main text. Both come from the supplement PDF, which has no text file under `paper/`. They pass against my own copy of those two sentences, so a second reader should compare them with the PDF (`figs1-theta-cz-increase` and `figs2-theta-increase`).

**Text read**
- **Paper:** the published version from PubMed Central (PMC12025901), including Methods, Table 1 and figure legends.
- **Supplement:** File S1, two pages with Figures S1 and S2.
- **Code:** the paper links none of its own, only the MICROSTATELAB toolbox. I read its source as of 11 September 2023, the paper's access date, and parts of the current version.

**Counts**

| Claims | Quotes | Inferred (Table 1 only) | Statistics | Criteria | Expected values |
|---|---|---|---|---|---|
| 30 | 27 | 3 | 23 | 30 | 13 |

**Details the paper leaves open, with the readings named**
- **Maps used for backfitting:** the grand mean (best supported), each condition's mean, each recording's own maps, or a published template.
- **EEG cleaning:** the manual rejection can't be repeated from the text. The readings are the authors' cleaned data if deposited, or a rerun with a stated automatic rule, with the filter before or after ICA.
- **The six excluded participants:** they are not named. The readings are everyone with usable EEG, or 65 after dropping the six with the most artifacts.
- **Clustering and backfitting settings:** none are stated, so the toolbox defaults are used as an assumption.
- **FDR correction:** it appears only in the figure legends, with no family of tests. The readings are none, within each parameter, or over all 12 microstate tests, with a similar set for Figure 1.
- **Explained variance:** the readings are from clustering or from backfitting. No test is named for "no significant increase", so the limit on the increase is the registry's.
- **"Highly similar" maps:** no measure or threshold is given, so the matching rule is the registry's.
- **Theta t-test (t = -26.23):** the pairs could be participants or electrodes. The wording for Figure S1 is also ambiguous.
- **Smaller points:** whether PANAS means use all values or only pairs, and whether false starts count in the median reaction time.

**Missing from the paper**
- Means of the microstate parameters appear only in the Figure 2 image, which was not supplied. Those claims are judged on direction and significance.
- No sample sizes are given for the correlations. The printed values imply 31 to 35 pairs for the KSS result and 30 to 34 for the PVT result.
- No statistics are given for microstate D or for the mood-change correlations.
- The grand mean SET file and the reference list were not in the supplied text.

## End of run

23 turns, 4 minutes, $1.64 at API prices, result: success.
