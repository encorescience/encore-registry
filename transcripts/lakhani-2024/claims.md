# lakhani-2024 · claims · run 51712323887

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1} /^#+ .*Author/{f=0} f' docs/protocol.md | head -c 45000
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.23.614487.txt",
 "limit": 1000
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.23.614487.txt",
 "offset": 1001
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls claims | head -50; grep -rl "lakhani-2024\|001171" --include=*.yaml --include=*.csv --include=*.json --include=*.md . | head; cat papers/datasets/lakhani-2024.yaml
```

**Agent calls Bash**

```bash
which pdftotext pdftoppm; python -c "import fitz" ; python -c "import pypdf"; pdfinfo paper/*supp.pdf
```

```
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
arbabi-2023.yaml
armstrong-2026.yaml
arsenault-2019.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
azcorra-2023.yaml
azimi-2020.yaml
bakalar-2023.yaml
baker-2024.yaml
[... 48 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/lakhanialishah/WhiskerAnalysis wa; cd wa && git log --format='%H %ad %s' | head; find . -path ./.git -prune -o -type f -print | xargs wc -c | head -100
```

```
c501fff08e8627cf5d6bcf09f6d238ece26852e4 Fri Aug 9 17:02:08 2024 -0400 Update README.md
a1995d037ebfd46404258e4c6b59f239fddb0d08 Fri Aug 9 16:54:44 2024 -0400 Add files via upload
dcdd7fc558e50d0e38a140952eb513b64ca8ca24 Fri Aug 9 16:54:01 2024 -0400 Rename assignFSvRS to assignFSvRS.m
c8a492ae85d72722ce751630c33266b6207de715 Fri Aug 9 16:53:40 2024 -0400 Create assignFSvRS
3dfc41132e5003cddf3f739703e8b509802569f5 Fri Aug 9 16:48:49 2024 -0400 Add files via upload
75d416d615544a9c0860db3e0cacfaef6ee69997 Mon Jul 29 10:18:30 2024 -0400 Update README.md
5c16be020a645114fb8b61d43f41434430cdfd63 Mon Jul 29 10:17:06 2024 -0400 Initial commit
wc: ./Single: No such file or directory
wc: Unit: No such file or directory
wc: Analysis/refractory_violation_rate.m: No such file or directory
wc: ./Single: No such file or directory
wc: Unit: No such file or directory
wc: Analysis/KSfile_data_extraction.m: No such file or directory
wc: ./Single: No such file or directory
wc: Unit: No such file or directory
wc: Analysis/CW_VRC_plot.m: No such file or directory
wc: ./Single: No such file or directory
wc: Unit: No such file or directory
wc: Analysis/calculate_group_characteristics.m: No such file or directory
wc: ./Single: No such file or directory
[... 53 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.23.614487.pdf",
 "pages": "20-26"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.23.614487.supp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.09.23.614487.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/wa"; cat README.md; cd Single*; wc -l *.m; for f in final_script CW_VRC_calculation CW_VRC_plot VRC_for_each_unit BW_VRC_for_unit vel_threshold_for_unit; do echo "=== $f"; cat $f.m; done
```

```
<persisted-output>
Output too large (40.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f05e5904-e554-43b2-a651-3abc0000c163/tool-results/bpmy58sbf.txt

Preview (first 2KB):
# WhiskerAnalysis

WhiskerAnalysis provides all the code for the analysis in the following paper: 

Scripts provide examples of code for raw data (TDT software) to Matlab conversion, extracting waveforms from Kilosort/Phy output, and current source density (CSD) analysis. Functions in the folder titled 'Single Unit Analysis' provides the code used in the script 'final_script.m'. The 'stim_matrices_for_each data' variable contains all information for the mouse recorded from that day, including stimulation matrices, best whisker (BW), columnar whisker (CW), probe location, and experimental condition. 
   41 BW_CW_plots.m
  100 BW_VRC_for_unit.m
   24 CW_VRC_calculation.m
  187 CW_VRC_plot.m
  535 KSfile_data_extraction.m
   27 VRC_for_each_unit.m
  104 assignFSvRS.m
  138 calculate_group_characteristics.m
   52 evoked_fr_plots_BW_of_unit.m
  530 final_script.m
   10 mean_firing_rate_calculation.m
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/wa"/Single*; for f in spont_firing_rate spont_fr_plots BW_CW_plots separating_units_into_conditions assignFSvRS calculate_group_characteristics; do echo "=== $f"; cat $f.m; done
```

```
=== spont_firing_rate
function spont_fr = spont_firing_rate(allstim_matrix, spike_times)
% calculates spontaneous firing rate based on 1 second before all stims for the recording day

prewindow = [-1 0];
verticalconcat = [];
for stimNum = 1:size(allstim_matrix,1)
    spikes = spike_times(spike_times > allstim_matrix(stimNum,3)+prewindow(1) & spike_times < allstim_matrix(stimNum,3)+prewindow(2));
    verticalconcat = vertcat(verticalconcat, length(spikes));
end
spont_fr = sum(verticalconcat)/size(allstim_matrix,1); %in Hz because looking at a one second window

end



=== spont_fr_plots
function spont_fr_plots(groups, IDlist, fields_in_groups)

figure
[... 471 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/wa"/Single*; for f in evoked_fr_plots_BW_of_unit mean_firing_rate_calculation missed_spikes_based_on_amplitude refractory_violation_rate KSfile_data_extraction waveform_plots; do echo "=== $f"; cat $f.m; done; cat ../post_phy_example_script.m ../MUA*.m
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f05e5904-e554-43b2-a651-3abc0000c163/tool-results/b9omgb0rz.txt

Preview (first 2KB):
=== evoked_fr_plots_BW_of_unit
function evoked_fr_plots_BW_of_unit(groups, IDlist, fields_in_groups)
% plotting evoked firing rate in different ways

% individual units displayed on each subplot
f = figure;
hold on
units_in_groups = [];
mice_in_groups = [];
for g = 1:length(fields_in_groups)
    subplot(3,ceil(length(fields_in_groups)/3),g) %change the dimensions based on how many groups I have
    hold on
    subtract_unit = 0;
    mice_days = [];
    for unit = 1:length(groups.(fields_in_groups{g}).IDlist_indices)
        if isnan(IDlist{groups.(fields_in_groups{g}).IDlist_indices(unit,1),2}.clu_info.BW_unit_dac) == 0
[... 31 more lines not kept]
```

**Agent**

The paper, its figures and the supplement are all readable. I'm reading the rest of the linked analysis code now, since the Methods don't give the response window.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f05e5904-e554-43b2-a651-3abc0000c163/tool-results/bpmy58sbf.txt"
}
```

```
1	# WhiskerAnalysis
2	
3	WhiskerAnalysis provides all the code for the analysis in the following paper: 
4	
5	Scripts provide examples of code for raw data (TDT software) to Matlab conversion, extracting waveforms from Kilosort/Phy output, and current source density (CSD) analysis. Functions in the folder titled 'Single Unit Analysis' provides the code used in the script 'final_script.m'. The 'stim_matrices_for_each data' variable contains all information for the mouse recorded from that day, including stimulation matrices, best whisker (BW), columnar whisker (CW), probe location, and experimental condition. 
6	   41 BW_CW_plots.m
7	  100 BW_VRC_for_unit.m
8	   24 CW_VRC_calculation.m
9	  187 CW_VRC_plot.m
10	  535 KSfile_data_extraction.m
11	   27 VRC_for_each_unit.m
12	  104 assignFSvRS.m
13	  138 calculate_group_characteristics.m
14	   52 evoked_fr_plots_BW_of_unit.m
15	  530 final_script.m
16	   10 mean_firing_rate_calculation.m
17	   12 missed_spikes_based_on_amplitude.m
18	   10 refractory_violation_rate.m
19	  142 separating_units_into_conditions.m
20	   15 spont_firing_rate.m
[... 920 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/wa"/Single*; for f in mean_firing_rate_calculation missed_spikes_based_on_amplitude refractory_violation_rate; do echo "=== $f"; cat $f.m; done; cat ../post_phy_example_script.m; sed -n 1,190p KSfile_data_extraction.m
```

```
=== mean_firing_rate_calculation
function [binning_firing_rate, mean_firing_rate] = mean_firing_rate_calculation(clu_spike_times)
% calculates mean firing rate in bins for the cluster

time_bins = 100; % in seconds

file_length = clu_spike_times(end) - clu_spike_times(1);
mean_firing_rate = length(clu_spike_times)/ file_length; 
[n, edges] = histcounts(clu_spike_times, 0:time_bins:file_length);
binning_firing_rate = n/time_bins; 

end=== missed_spikes_based_on_amplitude
function missed_spikes = missed_spikes_based_on_amplitude(clu_amplitudes)
% calculates the percent of missed spikes based on gaussian fit to amplitudes data
% first input is vector of amplitudes for one cluster

f = figure('visible', 'off');
hold on
h = histogram(clu_amplitudes);
fit = histfit(clu_amplitudes);
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/wa"; grep -rniE "anova|tukey|ztest|z-score|ranksum|multcompare|graphpad|prism|layer" --include=*.m . | cut -c1-220 | grep -v separating_units | head -60; sed -n 60,140p csd_example_script.m
```

```
./Single Unit Analysis/CW_VRC_plot.m:84:                p = ranksum(matrix(:,1), matrix(:,2), 'tail', 'left');
./Single Unit Analysis/CW_VRC_plot.m:158:    groups.(fields_in_groups{g}).CW_proportion_resp = units_in_groups_resp_only(g,1)/units_in_groups_all(g,1); %so I can put it in an excel sheet/prism
./Single Unit Analysis/final_script.m:53:%% determine what layer a unit is in
./Single Unit Analysis/final_script.m:56:csdfilename = 'C:\Users\lakha\Documents\LayerChansFromCSD';
./Single Unit Analysis/final_script.m:63:        IDlist{i,2}.clu_info.layer = 'L4';
./Single Unit Analysis/final_script.m:65:        IDlist{i,2}.clu_info.layer = 'L2/3';
./Single Unit Analysis/final_script.m:67:        IDlist{i,2}.clu_info.layer = 'L5/6';
./Single Unit Analysis/final_script.m:69:        IDlist{i,2}.clu_info.layer = 'not assigned';
./Single Unit Analysis/final_script.m:353:%% power analysis to determine how many units I need to include superficial layers
./Single Unit Analysis/final_script.m:461:    writematrix(tab, 'C:\Users\lakha\Documents\ExcelSheetsForPrism\BW_unit.xlsx', 'Sheet', fields_in_groups{g})
./Single Unit Analysis/final_script.m:467:    writematrix(groups.(fields_in_groups{g}).CW_VRC_of_unit_table', 'C:\Users\lakha\Documents\ExcelSheetsForPrism\CW_unit.xlsx', 'Sheet', fields_in_groups{g})
./Single Unit Analysis/final_script.m:472:    writematrix(groups.(fields_in_groups{g}).CW_proportion_resp, 'C:\Users\lakha\Documents\ExcelSheetsForPrism\CW_proportion_responsive.xlsx', 'Sheet', fields_in_groups{g})
./Single Unit Analysis/final_script.m:477:    writematrix(groups.(fields_in_groups{g}).CW_VRC_responders_table', 'C:\Users\lakha\Documents\ExcelSheetsForPrism\CW_unit_responders.xlsx', 'Sheet', fields_in_groups{g})
./Single Unit Analysis/final_script.m:488:    writematrix(tab, 'C:\Users\lakha\Documents\ExcelSheetsForPrism\Spont_fr.xlsx', 'Sheet', fields_in_groups{g})
./Single Unit Analysis/final_script.m:500:    writematrix(tab, 'C:\Users\lakha\Documents\ExcelSheetsFo
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt,erfc
for n,a,b,c,d in [("2D",23,49,40,119),("3D",23,49,69,87),("3H",40,119,22,45),("3D/H WD",69,87,22,45),("4D",24,81,27,71),("5D",24,81,27,47),("5H",27,71,42,91),("6B~",17,28,14,37),("6D~",17,28,38,46),("6F~",14,37,14,29),("S1A~",52,71,68,142),("S1E~",42,88,132,171)]:
    p=(a+c)/(b+d);z=(c/d-a/b)/sqrt(p*(1-p)*(1/b+1/d));P=erfc(abs(z)/sqrt(2))
    print(n,round(a/b,3),round(c/d,3),"z",round(z,2),"two",round(P,5),"one",round(P/2,5))
E
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
s=d if isinstance(d,list) else d.get('dandisets',d.get('targets',d))
it=s if isinstance(s,list) else [dict(v,id=k) if isinstance(v,dict) else v for k,v in s.items()]
for x in it:
    if '001171' in json.dumps(x)[:3000]: print(json.dumps(x,indent=1)[:2500]);break
E
grep -n "description\|title" papers/match/001171.yaml | head
git log --format=%h -3 -- claims; grep -L "^dataset:" claims/*.yaml | wc -l; head -60 claims/andrews-2024.yaml; grep -c . claims/andrews-2024.yaml; grep -rn -B4 'p_relation: ">"' claims/*.yaml | head -30
```

```
2D 0.469 0.336 z -1.62 two 0.10489 one 0.05245
3D 0.469 0.793 z 3.87 two 0.00011 one 5e-05
3H 0.336 0.489 z 1.8 two 0.07184 one 0.03592
3D/H WD 0.793 0.489 z -3.58 two 0.00034 one 0.00017
4D 0.296 0.38 z 1.09 two 0.27392 one 0.13696
5D 0.296 0.574 z 3.1 two 0.00194 one 0.00097
5H 0.38 0.462 z 1.04 two 0.29938 one 0.14969
6B~ 0.607 0.378 z -1.83 two 0.06747 one 0.03373
6D~ 0.607 0.826 z 2.09 two 0.03653 one 0.01827
6F~ 0.378 0.483 z 0.85 two 0.39445 one 0.19723
S1A~ 0.732 0.479 z -3.52 two 0.00044 one 0.00022
S1E~ 0.477 0.772 z 4.78 two 0.0 one 0.0
{
 "dandiset": "001171",
 "name": "Data for: Whisker deprivation triggers a distinct form of cortical homeostatic plasticity that is impaired in the Fmr1 KO",
 "published_version": "0.240917.1434",
 "asset_count": 63,
 "size_gb": 911.49,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt
try:
    from scipy.stats import ttest_ind_from_stats as t
except Exception as e: t=None; print(e)
T={"P16 WT v WTWD *":((332.2,236.8),(232.4,163.9),(23,69),(52,92)),"P21 WT v KO ***":((302.6,226.3),(452.2,188.8),(24,27),(42,61)),"P21 KO v KOWD **":((452.2,188.8),(351.5,194.5),(27,42),(61,79)),"P16 WT v KO":((332.2,236.8),(373.5,251.8),(23,40),(52,68)),"P16 KO v KOWD":((373.5,251.8),(315.8,240.8),(40,22),(68,31))}
for k,(a,b,c,w) in T.items():
    for nm,n in(("CW n",c),("BW n",w)):
        if t: print(k,nm,n,[round(t(*a,n[0],*b,n[1],equal_var=e).pvalue,5) for e in(True,False)])
        else:
            s=sqrt(((n[0]-1)*a[1]**2+(n[1]-1)*b[1]**2)/(sum(n)-2)); print(k,nm,n,"t",round((a[0]-b[0])/(s*sqrt(1/n[0]+1/n[1])),2))
E
```

```
No module named 'scipy'
P16 WT v WTWD * CW n (23, 69) t 2.25
P16 WT v WTWD * BW n (52, 92) t 2.98
P21 WT v KO *** CW n (24, 27) t -2.57
P21 WT v KO *** BW n (42, 61) t -3.64
P21 KO v KOWD ** CW n (27, 42) t 2.12
P21 KO v KOWD ** BW n (61, 79) t 3.08
P16 WT v KO CW n (23, 40) t -0.64
P16 WT v KO BW n (52, 68) t -0.91
P16 KO v KOWD CW n (40, 22) t 0.88
P16 KO v KOWD BW n (68, 31) t 1.07
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml, sys
H = '''# Claims for Lakhani, Huang, Rodgers & Wenner (2024), "Whisker deprivation triggers a distinct
# form of cortical homeostatic plasticity that is impaired in the Fmr1 KO", bioRxiv,
# doi:10.1101/2024.09.23.614487, tested on DANDI:001171.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md (Reader). No data of the dandiset were
# seen; only its title on the archive ("Data for: Whisker deprivation triggers a distinct form
# of cortical homeostatic plasticity that is impaired in the Fmr1 KO").
#
# Text read: the bioRxiv preprint posted 24 September 2024, full text with Methods, legends,
# Figures 1 to 6 and Table 1, and its supplement (Supplemental Figures 1 and 2). The figures
# were read on the PDF pages, for the significance marks and the unit counts. No journal
# version was read.
#
# Code read: https://github.com/lakhanialishah/WhiskerAnalysis at commit
# c501fff08e8627cf5d6bcf09f6d238ece26852e4 (2024-08-09). MATLAB: conversion and post-Phy
# scripts, CSD example scripts, and the folder "Single Unit Analysis" with final_script.m (the
# whole analysis) and its functions. It computes every per-unit measure, then writes them to
# spreadsheets for GraphPad Prism; the statistical tests themselves (ANOVA, Tukey, z-score,
# Mann-Whitney) are not in it. It also holds stim_matrices_for_each_day.mat, which its README
# says gives, for each recording day, the stimulation matrices, best whisker, columnar whisker,
# probe location and experimental condition. That file is recorded data and was not opened. The
# layer limits per recording (spreadsheet LayerChansFromCSD) are read by the code but are not
# in the repository.
#
# Data the paper used. Male Fmr1 KO mice and male wild-type (WT) littermates, lightly
# anesthetized, recorded at P16 or at P21 to P22 with a 64-site silicon probe (Cambridge
# NeuroTech H3) in the left barrel cortex. Eight conditions, WT or KO, with or without
# unilateral whisker deprivation (WD): 2 days of WD (trimmed at P14) for P16, 7 days (trimmed
# every 48 h from P14) for P21. The code names them cwd0_16, cwd2, cwd0_21, cwd7 (WT) and
# kwd0_16, kwd2, kwd0_21, kwd7 (KO). Nine whiskers were deflected one at a time (4 ms ramp,
# 100 ms hold, 4 ms return) at 0, 65, 195, 326, 456, 587 and 797 degrees/s, 25 repetitions of
# each whisker and velocity, 2 s apart, interleaved (1575 trials, "step3" in the code). Units
# were sorted with Kilosort 2.5 and curated in Phy. The paper does not give the number of mice
# per condition, nor the number of units behind the spontaneous rates.
# Units printed in the figures (all units recorded in a barrel / CW-responsive units), L5/6 RS:
#   P16 WT 49/23, KO 119/40, WT WD 87/69, KO WD 45/22; P21 WT 81/24, KO 71/27, WT WD 47/27,
#   KO WD 91/42. L5/6 FS, all units: P16 WT 28, KO 37, WT WD 46, KO WD 29. L5/6 RS units with a
#   best whisker (Supplemental Figure 2): P16 WT 52, KO 68, WT WD 92, KO WD 31; P21 WT 42,
#   KO 61, WT WD 132, KO WD 79.
#
# Methods shared by the claims, fixed here from the paper and its code; the criteria call them
# by the names in capitals.
#
# UNITS. Single units passing the four criteria of the Methods (Single unit criteria):
#   refractory violations below 1.5% in the 1 ms bin; less than 10% of the recording below 20%
#   of the unit's mean rate (100 s bins, mean_firing_rate_calculation.m); less than 20% of
#   spikes missed by a Gaussian fit to the amplitudes; less than 3% of spike amplitudes below
#   11 uV. RS (putative excitatory) units have a trough to peak time above 0.72 ms, FS units
#   below it (assignFSvRS.m; the Methods call it half-width, the code and Figure 1C trough to
#   peak time). The code's missed-spike measure is the position of 10.6 uV on the x axis of the
#   fit and not a share of spikes; the Methods' wording leads and the code's is a variant.
#   L5/6 runs 700 um down from the L4 to L5a boundary found by current source density
#   (Methods, Current source density).
# CW and BW. The columnar whisker (CW) is that of the barrel the probe entered, by histology;
#   septal penetrations are left out of every CW analysis (Methods, Analyses conducted).
#   The best whisker (BW) is defined in the criterion of figs2a-bw-vrc-same-p16.
# VRC. For each unit and velocity, the evoked rate minus the spontaneous rate, averaged over
#   the 25 repetitions. Evoked window 0 to 50 ms after deflection onset (the Methods give none;
#   CW_VRC_calculation.m, BW_VRC_for_unit.m). Spontaneous window the 1 s before deflection
#   (Methods, Whisker stimulation), subtracted trial by trial as in BW_VRC_for_unit.m. For the
#   CW curves the code subtracts the 50 ms before deflection (CW_VRC_calculation.m); the
#   Methods lead, and the code's window is a named variant, shown beside the main result.
# RESPONDER. One-sided Wilcoxon rank sum test that the evoked rates (0 to 50 ms, 25 trials) at
#   797 degrees/s exceed the 1 s pre-stimulus rates of all 1575 trials; responsive when
#   p < 0.0056, that is 0.05/9. The Methods give the test and velocity, and this threshold for
#   the BW; CW_VRC_plot.m applies the same threshold to the CW and gives the windows.
# VRC TEST. Two-way ANOVA (mixed model) of condition by velocity, then Tukey's HSD between the
#   two conditions at each velocity (Methods, Statistical analysis), alpha 0.05 (legends).
#   Velocity (all seven, 0 included, as the code exports them) is repeated within unit and the
#   unit is the random factor. Two details are open. (1) Which ANOVA term shows that the curves
#   differ: (a) the main effect of condition, or (b) the condition by velocity interaction.
#   (2) The Tukey family: (a) the two conditions within each velocity, or (b) all fourteen
#   condition by velocity cells. No F or p value of an ANOVA is printed; the figures print only
#   the marks of the comparisons at each velocity.
# PROPORTION TEST. Two-proportion z-score test (Methods, Statistical analysis), pooled variance,
#   two-sided, alpha 0.05. The paper does not name pooling or sidedness, but the unit counts it
#   prints settle the sidedness: they give the printed marks of Figures 2D, 3D, 3H, 4D, 5D
#   and 5H when two-sided, and a one-sided test would mark 3H, which the paper calls not
#   significant.
# SPONTANEOUS TEST. Each unit's mean rate in the 1 s before every deflection of its recording
#   (Methods, Whisker stimulation; spont_firing_rate.m, which uses all stimulation blocks),
#   compared by the Mann-Whitney U test (Methods, Statistical analysis), two-sided (not stated;
#   the standard choice, and the paper says one-sided where it means it), alpha 0.05. The units
#   are open: final_script.m exports (a) all L5/6 RS units, (b) those with a BW, and (c) those
#   recorded in a barrel, and the paper does not say which is plotted. (a) is what the legends
#   ("WT and Fmr1 KO neurons") and spont_fr_plots.m support best.
#
# Readings. Where a method is open, each reading named is run, and the outcome is the one they
# all give; when they differ, the reading named as best supported is adopted, as an assumption.
# Where a printed number can be read in two ways, a match under any reading counts.
# Tolerances are 10% of the reported value unless a criterion says otherwise.
#
# Results the paper marks or calls not significant come with no printed p-value, so those claims
# have no `statistics`. The marks in the statistics are read from the figures and their legends.
'''
C=[]
def s(p,test,about=None,n=None):
    d={}
    if about: d['about']=about
    d['test']=test; d['p']=p; d['p_relation']='<'
    if n: d['n']=n
    return d
def e(q,v,t,u): return dict(quantity=q,value=v,tolerance=t,unit=u)
def add(id,st,src,quote=None,inf=None,stats=None,exp=None,crit=None,dep=None):
    d=dict(id=id,statement=st,source=src)
    if quote: d['quote']=quote
    if inf: d['inferred']=inf
    if stats: d['statistics']=stats
    if exp: d['expected']=exp
    if crit: d['criterion']=crit
    if dep: d['depends_on']=dep
    C.append(d)
TK="two-way ANOVA (mixed model), Tukey's HSD at each velocity"
MW='Mann-Whitney U test'; ZT='z-score test of proportions'
P={'*':.05,'**':.01,'***':.001,'****':.0001}
def marks(ms,n): return [s(P[m],TK,f'at {v} degrees/s',n) for v,m in ms]

def up(units,curve,a,b,ms,direction='higher'):
    return (f"{units}. {curve} VRC of each unit and the VRC TEST, {a} against {b} (both defined in the opening comment, "
     f"from the Methods and the code). Reproduced when the ANOVA finds the conditions different at p < 0.05 and Tukey's "
     f"comparison is significant, with {b} {direction}, at one or more velocities above 0 and at none in the other direction. "
     f"Partially reproduced when only one of the two holds. Not reproduced otherwise. The figure marks {ms}; the velocities found are shown "
     f"against these. Open, with the readings run, are the ANOVA term (main effect of condition, or interaction) and the "
     f"Tukey family (within each velocity, which the Methods' wording supports best, or all cells).")
def same(units,curve,a,b,extra=''):
    return (f"A claim of absence, judged on the paper's test. {units}. {curve} VRC of each unit and the VRC TEST, {a} against {b} "
     f"(opening comment). Reproduced when the main effect of condition has p >= 0.05 and Tukey's comparison is significant at no "
     f"velocity, as the figure marks none. Not reproduced when the main effect has p < 0.05. Partially reproduced when only a "
     f"comparison at some velocity is significant. The interaction, both Tukey families and the mean difference at each velocity are shown either way.{extra}")
ALL='All L5/6 RS units recorded in a barrel, responsive to the CW or not (Results, paragraph 2)'
RSP='L5/6 RS units that are CW-responsive (RESPONDER in the opening comment)'
BWU='L5/6 RS units with a best whisker, septal recordings included (Methods, Analyses conducted; BW as in figs2a-bw-vrc-same-p16)'
FSU='All L5/6 FS units recorded in a barrel, responsive or not'
def prop(units,a,b,extra=''):
    return (f"{units}. The share that is CW-responsive (RESPONDER) in {a} and in {b}, compared by the PROPORTION TEST (opening comment). "
            f"Reproduced when p < 0.05 with {b} higher{extra}")
R1='Results, P16 WT RS neurons respond to whisker stimulation more than KO RS neurons'
R2='Results, P16 2-day whisker-deprived WT and KO neurons'
R3='Results, P21 KO RS neurons exhibit an increased threshold'
R4='Results, P21 7-day whisker-deprived WT and KO neurons'
R5='Results, WT and KO FS neurons respond similarly to RS neurons at P16'

add('fig1c-rs-fs-boundary','The trough to peak times of the units are bimodal; a two-component Gaussian mixture separates putative inhibitory from putative excitatory units at 0.72 ms, with an overlap of about 10%.',
 'Methods, Single unit criteria; Figure 1C and its legend',
 quote='We then fit a Gaussian Mixture Model to this distribution, which predicted an approximately 10% overlap between the two distributions (Figure 1C). For this study, we identified putative excitatory neurons as neurons with a half-width of more than 0.72 ms',
 exp=[e('trough to peak time at which the two fitted curves intersect',.72,.072,'ms'),e('overlap area of the two fitted curves',10,2.5,'percent')],
 crit="All units passing the four single unit criteria, every layer and condition (assignFSvRS.m runs on that list). A two-component Gaussian mixture is fitted to their trough to peak times (Figure 1C legend). The boundary is where the two curves intersect (legend); the overlap is the area under the lower of the two curves, each a normal density of area 1 (assignFSvRS.m). Curves weighted by their mixing proportions, as Figure 1C seems to draw them, are the second reading of both numbers. Reproduced when both values are within tolerance under one reading; partially reproduced when one is. The overlap is printed as approximate, so its tolerance is 2.5 points, the rounding of a number given to the nearest 5, in place of 1 point.")
add('overlap-units-robust','Leaving out the units in the overlap of the two waveform classes (0.63 to 0.80 ms) does not change the results.',
 'Methods, Single unit criteria',
 quote='we re-ran all analyses after removing all units that have a half-width between 0.63 ms and .80 ms (the overlapping area), and found that the results remained similar',
 crit="The four comparisons of the proportion of CW-responsive L5/6 RS units with and without deprivation (Figures 3D, 3H, 5D, 5H), which carry the paper's main conclusion, are repeated with RS units above 0.80 ms only (assignFSvRS.m has .802 ms in a comment). The paper shows no numbers and does not say what similar means. The readings are (a) each comparison keeps its outcome at p < 0.05, and (b) each keeps its direction. The other comparisons are shown.",
 dep=['fig3d-wt-recruitment-p16','fig3h-ko-recruitment-p16','fig5d-wt-recruitment-p21','fig5h-ko-recruitment-p21'])

def spont(a,b,ab):
    base=f"SPONTANEOUS TEST (opening comment), {a} against {b}, L5/6 RS units. "
    tail=" The units plotted are open; the readings are (a) all L5/6 RS units, (b) those with a BW and (c) those recorded in a barrel, with (a) best supported."
    if ab: return "A claim of absence, judged on the paper's test. "+base+"Reproduced when p >= 0.05, not reproduced when p < 0.05; both medians are shown."+tail
    return base+f"Reproduced when p < 0.05 with the lower rates in {b}. Not reproduced otherwise."+tail
add('fig2a-spontaneous-same-p16','At P16, without deprivation, the spontaneous firing rate of L5/6 RS neurons does not differ between WT and Fmr1 KO.',R1+', paragraph 2; Figure 2A',
 quote='observed that the spontaneous firing rate of individual neurons was no different (Figure 2A)',crit=spont('P16 WT','P16 KO',True))
add('fig2b-overall-vrc-lower-ko-p16','At P16 the overall velocity response curve to the columnar whisker (all L5/6 RS neurons, responsive or not) is lower in KO than in WT.',R1+', paragraph 2; Figure 2B',
 quote='The average CW VRC of KO L5/6 neurons was reduced compared to the WT, demonstrating that these neurons were less responsive to whisker stimulation (Figure 2B)',
 stats=marks([(65,'**'),(195,'**'),(326,'**'),(456,'*'),(587,'**'),(797,'**')],'49 WT and 119 KO units'),
 crit=up(ALL,'CW','P16 WT','P16 KO','every velocity above 0','lower'))
add('fig2c-responsive-vrc-same-p16','At P16 the velocity response curves of CW-responsive L5/6 RS neurons do not differ between WT and KO.',R1+', paragraph 2; Figure 2C',
 quote='there was no difference between WT and KO VRCs if we only included neurons that significantly respond to CW stimulation',
 crit=same(RSP,'CW','P16 WT','P16 KO',' The paper has 23 WT and 40 KO units.'),dep=['fig2d-proportion-lower-ko-p16'])
add('fig2d-proportion-lower-ko-p16','At P16 a smaller proportion of L5/6 RS neurons is CW-responsive in KO than in WT, but the difference is not significant.',R1+', paragraph 2; Figure 2D',
 quote='we found a reduced proportion of neurons that were CW-responsive in the KO, albeit this did not reach significance (Figure 2D)',
 crit=ALL+". The share that is CW-responsive (RESPONDER) in P16 WT and P16 KO, compared by the PROPORTION TEST (opening comment). Reproduced when the KO share is lower and p >= 0.05. Partially reproduced when it is lower with p < 0.05. Not reproduced when it is not lower. The counts printed in Figures 2B and 2C give 23 of 49 WT (0.47) and 40 of 119 KO (0.34).")
add('figs1a-any-whisker-lower-ko-p16','At P16 the proportion of L5/6 RS neurons responsive to any of the nine whiskers is significantly lower in KO than in WT.',R1+', paragraph 2; Supplemental Figure 1A',
 quote='proportion of neurons responsive to any of the 9 whiskers stimulated compared to total number of neurons ... there was a significant decrease in the KO (Supplemental Figure 1A)',
 stats=[s(.001,ZT)],
 crit="All L5/6 RS units, septal recordings included (Methods, Analyses conducted, for the BW analysis). A unit is whisker-responsive when the RESPONDER test (opening comment; p < 0.0056 at 797 degrees/s) is passed for at least one of the nine whiskers (BW_VRC_for_unit.m). Shares in P16 WT and P16 KO are compared by the PROPORTION TEST. Reproduced when p < 0.05 with KO lower. The denominators are not printed; the bars read about 0.73 (WT) and 0.48 (KO).")
add('figs2a-bw-vrc-same-p16','At P16 the best-whisker velocity response curves of L5/6 RS neurons are nearly identical in WT and KO.',R1+', paragraph 3; Supplemental Figure 2A',
 quote='the average BW VRC was nearly identical in WT and Fmr1 KO L5/6 RS neurons (Supplemental Figure 2A)',
 crit=same('L5/6 RS units with a best whisker, septal recordings included (Methods, Analyses conducted)','BW','P16 WT','P16 KO'," The BW is found with the RESPONDER test on each of the nine whiskers at 797 degrees/s, p < 0.0056; units with no significant whisker are left out. Among a unit's whiskers the BW is the one with the most significant response (Methods, Analyses conducted). BW_VRC_for_unit.m takes the highest mean evoked rate instead, ties going to the recording's best whisker; that is the named variant. The paper has 52 WT and 68 KO units."))

add('fig3a-wt-spontaneous-decrease-p16','In WT, 2 days of whisker deprivation lower the spontaneous firing rate of L5/6 RS neurons at P16.',R2+', paragraph 2; Figure 3A',
 quote='the spontaneous firing rate following WD in both the WT and KO conditions decreased compared to their respective baseline values (Figures 3A and 3E)',
 stats=[s(.05,MW)],crit=spont('P16 WT','P16 WT WD',False))
add('fig3b-wt-overall-vrc-increase-p16','In WT, 2 days of whisker deprivation raise the overall CW velocity response curve of L5/6 RS neurons, at every velocity.',R2+', paragraph 1; Figure 3B',
 quote='following WD, there was an increase in overall VRCs from CW stimulation across all velocities (Figure 3B)',
 stats=marks([(65,'*'),(195,'*'),(326,'**'),(456,'****'),(587,'***'),(797,'***')],'49 WT and 87 WT WD units'),
 crit=ALL+". CW VRC of each unit and the VRC TEST, P16 WT against P16 WT WD (opening comment). Reproduced when the ANOVA finds the conditions different at p < 0.05 and Tukey's comparison is significant, with WT WD higher, at all six velocities above 0, as the text says and the figure marks. Partially reproduced when the ANOVA holds and one to five velocities are significant in that direction. Open, with the readings run, are the ANOVA term (main effect of condition, or interaction) and the Tukey family (within each velocity, best supported, or all cells).")
add('fig3c-wt-responsive-vrc-increase-p16','In WT, 2 days of whisker deprivation slightly raise the velocity response curve of CW-responsive L5/6 RS neurons.',R2+', paragraph 1; Figure 3C',
 quote='of those that responded, there was a slight increase in the evoked output',
 stats=marks([(456,'****')],'23 WT and 69 WT WD units'),crit=up(RSP,'CW','P16 WT','P16 WT WD','456 degrees/s only'),dep=['fig3d-wt-recruitment-p16'])
add('fig3d-wt-recruitment-p16','In WT, 2 days of whisker deprivation raise the proportion of CW-responsive L5/6 RS neurons from about 45% to 80%.',R2+', paragraph 1; Figure 3D',
 quote='the main increase in the VRC was due to an increased proportion of neurons within a barrel that significantly responded to the CW deflection (Figure 3D, ~45% to 80% after WD)',
 stats=[s(.001,ZT,n='49 WT and 87 WT WD units')],
 exp=[e('CW-responsive proportion, P16 WT',45,4.5,'percent'),e('CW-responsive proportion, P16 WT WD',80,8,'percent')],
 crit=prop(ALL,'P16 WT','P16 WT WD',' and both proportions are within tolerance. Partially reproduced when the test holds and a proportion is outside. The counts printed in Figures 3B and 3C give 23 of 49 (47%) and 69 of 87 (79%).'))
add('fig3e-ko-spontaneous-decrease-p16','In KO, 2 days of whisker deprivation lower the spontaneous firing rate of L5/6 RS neurons at P16.',R2+', paragraph 2; Figure 3E',
 quote='the spontaneous firing rate following WD in both the WT and KO conditions decreased compared to their respective baseline values (Figures 3A and 3E)',
 stats=[s(.01,MW)],crit=spont('P16 KO','P16 KO WD',False))
add('fig3f-ko-overall-vrc-increase-p16','In KO, 2 days of whisker deprivation raise the overall CW velocity response curve of L5/6 RS neurons.',R2+', paragraph 2; Figure 3F',
 quote='CW stimulation shifted the overall VRC significantly upward following ... sensory deprivation in the KO, for all neurons and for CW-responsive neurons alone',
 stats=marks([(195,'**'),(326,'*'),(456,'**'),(587,'**'),(797,'*')],'119 KO and 45 KO WD units'),
 crit=up(ALL,'CW','P16 KO','P16 KO WD','195, 326, 456, 587 and 797 degrees/s'))
add('fig3g-ko-responsive-vrc-increase-p16','In KO, 2 days of whisker deprivation raise the velocity response curve of CW-responsive L5/6 RS neurons.',R2+', paragraph 2; Figure 3G',
 quote='CW stimulation shifted the overall VRC significantly upward following ... sensory deprivation in the KO, for all neurons and for CW-responsive neurons alone',
 stats=marks([(195,'*'),(456,'*'),(587,'*')],'40 KO and 22 KO WD units'),
 crit=up(RSP,'CW','P16 KO','P16 KO WD','195, 456 and 587 degrees/s'),dep=['fig3h-ko-recruitment-p16'])
def noprop(a,b,cnt): return "A claim of absence, judged on the paper's test. "+ALL+f". The share that is CW-responsive (RESPONDER) in {a} and {b}, compared by the PROPORTION TEST (opening comment). {cnt}"
add('fig3h-ko-recruitment-p16','In KO, 2 days of whisker deprivation do not significantly raise the proportion of CW-responsive L5/6 RS neurons (34% to 49%).',R2+', paragraph 2; Figure 3H',
 quote='the proportion of neurons that responded to CW stimulation in the KO did not increase significantly with WD (34% to 49% after WD, Figure 3H)',
 exp=[e('CW-responsive proportion, P16 KO',34,3.4,'percent'),e('CW-responsive proportion, P16 KO WD',49,4.9,'percent')],
 crit=noprop('P16 KO','P16 KO WD','Reproduced when p >= 0.05 and both proportions are within tolerance. Partially reproduced when p >= 0.05 and a proportion is outside. Not reproduced when p < 0.05. The counts printed in Figures 3F and 3G give 40 of 119 and 22 of 45, for which the two-sided p is 0.07.'))
add('fig3dh-ko-wd-recruits-less-p16','After 2 days of whisker deprivation the proportion of CW-responsive L5/6 RS neurons is considerably lower in KO than in WT (49% against 80%).',R2+', paragraph 2; Figures 3D and 3H',
 quote='there is an impairment in the compensatory increase of the population recruited by CW stimulation, which is considerably reduced compared to the WT WD neurons (49% vs 80%)',
 exp=[e('CW-responsive proportion, P16 KO WD',49,4.9,'percent'),e('CW-responsive proportion, P16 WT WD',80,8,'percent')],
 crit="The two proportions of fig3d-wt-recruitment-p16 and fig3h-ko-recruitment-p16. The paper reports no test of this comparison. Reproduced when both are within tolerance. Partially reproduced when a value is outside tolerance and the KO WD proportion is still lower than the WT WD proportion by the PROPORTION TEST (opening comment) at p < 0.05, the paper's test for proportions. That test is shown in any case.",
 dep=['fig3d-wt-recruitment-p16','fig3h-ko-recruitment-p16'])
def smaller(age,w,wd,k,kd,ref):
    return (f"{ALL}, CW VRC (opening comment). The paper reports no test of this comparison and does not say how the extent of an increase is measured. The readings are (a) the level reached, {kd} against {wd} by the VRC TEST, reproduced when the ANOVA finds the conditions different at p < 0.05 with the {kd} mean lower ({ref}); and (b) the size of the increase, the deprived minus the baseline mean VRC averaged over the six velocities above 0, reproduced when it is smaller in KO than in WT. The equal weighting of velocities in (b) is a standard choice, not the paper's; the difference at each velocity is shown. When the two readings disagree, ")
add('fig3bf-ko-increase-smaller-p16','At P16 the overall velocity response curve increases with deprivation in KO, but to a lesser extent than in WT.','Discussion, Plasticity in KO neurons, paragraph 1; Figures 3B and 3F',
 quote='Following 2-day WD, the overall VRC for L5/6 excitatory neurons did increase, but not to the same extent as WT neurons (Figure 3B vs 3F)',
 crit=smaller('P16','P16 WT','P16 WT WD','P16 KO','P16 KO WD','the Discussion goes on to "The inability of the KO WD VRC to achieve levels similar to the WT WD VRC"')+'(a) is the better supported.',dep=['fig3b-wt-overall-vrc-increase-p16','fig3f-ko-overall-vrc-increase-p16'])

add('fig4a-spontaneous-same-p21','At P21, without deprivation, the spontaneous firing rate of L5/6 RS neurons does not differ between WT and KO.',R3+', paragraph 1; Figure 4A',
 quote='like P16, the spontaneous firing rate of single neurons was the same in both genotypes (Figure 4A)',crit=spont('P21 WT','P21 KO',True))
def lowonly(units,ms): return (f"{units}. CW VRC of each unit and the VRC TEST, P21 WT against P21 KO (opening comment). Reproduced when the ANOVA finds the curves different at p < 0.05 and Tukey's comparison is significant, with KO lower, at one or more of 65, 195 and 326 degrees/s and at none of 456, 587 and 797 degrees/s. Partially reproduced when the KO is significantly lower at a low velocity and also at one of the three fastest. The low and fast halves are the paper's (Discussion, Baseline differences, paragraph 3). The figure marks {ms}. Open, with the readings run, are the ANOVA term (main effect of condition, or interaction, which a change of shape supports best) and the Tukey family (within each velocity, best supported, or all cells).")
add('fig4b-overall-vrc-shape-p21','At P21 the overall CW velocity response curve of KO L5/6 RS neurons has a different shape from that of WT, lower at the slow velocities.',R3+', paragraph 1; Figure 4B',
 quote='discovered that the KO VRC exhibited a shift in the shape of the curve compared to the WT VRC (Figure 4B)',
 stats=marks([(65,'**'),(195,'*'),(326,'*')],'81 WT and 71 KO units'),crit=lowonly(ALL,'65, 195 and 326 degrees/s'))
add('fig4c-responsive-vrc-low-velocities-p21','At P21 CW-responsive L5/6 RS neurons respond less in KO than in WT, only in the lower half of the velocities; at the three fastest velocities they respond alike.','Discussion, Baseline differences in WT and KO neurons, paragraph 3; Figure 4C',
 quote='while the CW-responsive L5/6 RS neurons demonstrated weaker whisker-evoked activity in the KO, this only existed in the lower half of the whisker stimulation velocities (Figure 4C)',
 stats=marks([(65,'**'),(195,'***'),(326,'***')],'24 WT and 27 KO units'),crit=lowonly(RSP,'65, 195 and 326 degrees/s'),dep=['fig4d-proportion-same-p21'])
def thr(a,b,direction,mark):
    j={'none':"A claim of absence. Reproduced when the test gives p >= 0.05, not reproduced when p < 0.05. Partially reproduced when p >= 0.05 and a mean is outside tolerance."}.get(direction,
      f"Reproduced when p < 0.05 with the {b} threshold {direction} and both means are within tolerance. Partially reproduced when the test holds and a mean is outside.")
    return (f"L5/6 RS units, {a} against {b}. A unit's threshold is the lowest of the seven velocities at which its evoked rates (0 to 50 ms, 25 trials) exceed the 1 s pre-stimulus rates of all trials by a one-sided Wilcoxon rank sum test (Methods, Analyses conducted), at p < 0.05/7 (vel_threshold_for_unit.m, which also tests 0 degrees/s). {j} "
     "Two details are open. Which units, with the readings (a) CW-responsive units and CW stimulation, as the Methods and the Table 1 legend say, and (b) units with a BW and BW stimulation, which is what the active lines of final_script.m compute, the CW lines being commented out; (a) is best supported by the text, and the means count as matched under either. "
     f"Which test, as the paper names none for Table 1, with the readings (i) the Mann-Whitney U test, its test for the other measure with one value per unit, best supported, and (ii) an unpaired t-test, as the table gives means and standard deviations. {mark} "
     "Tolerances are 10% of each mean; the printed standard deviations (164 to 252) describe the spread over units, not the uncertainty of the mean, and would pass almost any value.")
T1='Table 1'
add('table1-threshold-higher-ko-p21','At P21 the minimum velocity that evokes a significant response is higher in KO than in WT L5/6 RS neurons (452.2 against 302.6 degrees/s).',R3+', paragraph 1; Table 1',
 quote='when we calculated the minimum whisker stimulation velocity that neurons required to elicit a significant ... response, we found that this velocity was greater in the KO condition (Table 1)',
 stats=[s(.001,'not named in the paper (mark in Table 1)')],
 exp=[e('mean velocity threshold, P21 WT',302.6,30.26,'degrees/s'),e('mean velocity threshold, P21 KO',452.2,45.22,'degrees/s')],
 crit=thr('P21 WT','P21 KO','higher','Table 1 marks this pair ***.'),dep=['fig4d-proportion-same-p21'])
add('table1-threshold-same-p16','At P16 the velocity threshold does not differ between WT and KO, so the decreased sensitivity of KO neurons is specific to P21.',R3+', paragraph 1 (last sentence); Table 1',
 quote='this decreased sensitivity is unique to P21 neurons',
 exp=[e('mean velocity threshold, P16 WT',332.2,33.22,'degrees/s'),e('mean velocity threshold, P16 KO',373.5,37.35,'degrees/s')],
 crit=thr('P16 WT','P16 KO','none','Table 1 has no mark for this pair.'),dep=['fig2d-proportion-lower-ko-p16'])
add('table1-threshold-lower-wt-wd-p16','At P16 the velocity threshold of WT L5/6 RS neurons is lower after 2 days of whisker deprivation (232.4 against 332.2 degrees/s).',T1,
 inf='Read from the values and the significance bracket of Table 1; no sentence of the paper states it.',
 stats=[s(.05,'not named in the paper (mark in Table 1)')],
 exp=[e('mean velocity threshold, P16 WT',332.2,33.22,'degrees/s'),e('mean velocity threshold, P16 WT WD',232.4,23.24,'degrees/s')],
 crit=thr('P16 WT','P16 WT WD','lower','Table 1 marks this pair *.'),dep=['fig3d-wt-recruitment-p16'])
add('table1-threshold-lower-ko-wd-p21','At P21 the velocity threshold of KO L5/6 RS neurons is lower after 7 days of whisker deprivation (351.5 against 452.2 degrees/s).',T1,
 inf='Read from the values and the significance bracket of Table 1; no sentence of the paper states it.',
 stats=[s(.01,'not named in the paper (mark in Table 1)')],
 exp=[e('mean velocity threshold, P21 KO',452.2,45.22,'degrees/s'),e('mean velocity threshold, P21 KO WD',351.5,35.15,'degrees/s')],
 crit=thr('P21 KO','P21 KO WD','lower','Table 1 marks this pair **.'),dep=['fig5h-ko-recruitment-p21'])
add('fig4d-proportion-same-p21','At P21 the proportion of CW-responsive L5/6 RS neurons does not differ between WT and KO.',R3+', paragraph 1; Figure 4D',
 quote='there was no significant difference in the proportion of neurons that responded to CW stimulation at the fastest velocity (Figure 4D)',
 crit=noprop('P21 WT','P21 KO','Reproduced when p >= 0.05, not reproduced when p < 0.05. The counts printed in Figures 4B and 4C give 24 of 81 WT (0.30) and 27 of 71 KO (0.38).'))

add('fig5a-wt-spontaneous-decrease-p21','In WT, 7 days of whisker deprivation lower the spontaneous firing rate of L5/6 RS neurons at P21.',R4+', paragraph 2; Figure 5A',
 quote='following 7-day whisker deprivation, the spontaneous firing rate of WD neurons in the WT significantly decreased, but remained unchanged in the KO at P21 (Figure 5A and 5E)',
 stats=[s(.01,MW)],crit=spont('P21 WT','P21 WT WD',False))
add('fig5b-wt-overall-vrc-increase-p21','In WT, 7 days of whisker deprivation slightly raise the overall CW velocity response curve of L5/6 RS neurons.',R4+', paragraph 1; Figure 5B',
 quote='following whisker deprivation, there was a slight increase in the overall VRC in response to CW stimulation (Figure 5B)',
 stats=marks([(326,'*'),(797,'*')],'81 WT and 47 WT WD units'),crit=up(ALL,'CW','P21 WT','P21 WT WD','326 and 797 degrees/s'))
add('fig5c-wt-responsive-vrc-same-p21','In WT, 7 days of whisker deprivation do not change the velocity response curve of CW-responsive L5/6 RS neurons.',R4+', paragraph 1; Figure 5C',
 quote='a 7-day whisker deprivation in WT mice did not alter the responsiveness of L5/6 RS neurons that responded',
 crit=same(RSP,'CW','P21 WT','P21 WT WD',' The paper has 24 WT and 27 WT WD units.'),dep=['fig5d-wt-recruitment-p21'])
add('fig5d-wt-recruitment-p21','In WT, 7 days of whisker deprivation raise the proportion of CW-responsive L5/6 RS neurons from 30% to 57%, about twofold.',R4+', paragraph 1; Figure 5D',
 quote='the increase in the overall CW VRC was a direct result of a strong increase in the proportion of responsive neurons (30% to 57% after WD, Figure 5D)',
 stats=[s(.01,ZT,n='81 WT and 47 WT WD units')],
 exp=[e('CW-responsive proportion, P21 WT',30,3,'percent'),e('CW-responsive proportion, P21 WT WD',57,5.7,'percent')],
 crit=prop(ALL,'P21 WT','P21 WT WD',' and both proportions are within tolerance. Partially reproduced when the test holds and a proportion is outside. The counts printed in Figures 5B and 5C give 24 of 81 and 27 of 47.'))
add('fig5e-ko-spontaneous-same-p21','In KO, 7 days of whisker deprivation do not change the spontaneous firing rate of L5/6 RS neurons at P21.',R4+', paragraph 2; Figure 5E',
 quote='the spontaneous firing rate of WD neurons in the WT significantly decreased, but remained unchanged in the KO at P21 (Figure 5A and 5E)',crit=spont('P21 KO','P21 KO WD',True))
add('fig5f-ko-overall-vrc-increase-p21','In KO, 7 days of whisker deprivation raise the overall CW velocity response curve of L5/6 RS neurons.',R4+', paragraph 2; Figure 5F',
 quote='The overall CW VRC of KO neurons following sensory deprivation was higher than without WD',
 stats=marks([(326,'**'),(456,'*')],'71 KO and 91 KO WD units'),crit=up(ALL,'CW','P21 KO','P21 KO WD','326 and 456 degrees/s'))
add('fig5g-ko-responsive-vrc-increase-p21','In KO, 7 days of whisker deprivation raise the velocity response curve of CW-responsive L5/6 RS neurons.',R4+', paragraph 2; Figure 5G',
 quote='We discovered the same result when examining only the VRCs of CW-responsive neurons',
 stats=marks([(326,'*'),(456,'*')],'27 KO and 42 KO WD units'),crit=up(RSP,'CW','P21 KO','P21 KO WD','326 and 456 degrees/s'),dep=['fig5h-ko-recruitment-p21'])
add('fig5h-ko-recruitment-p21','In KO, 7 days of whisker deprivation do not significantly change the proportion of CW-responsive L5/6 RS neurons.',R4+', paragraph 2; Figure 5H',
 quote='the proportion of CW-responsive neurons was not significantly different following deprivation in the KO at P21 (Figure 5H)',
 crit=noprop('P21 KO','P21 KO WD','Reproduced when p >= 0.05, not reproduced when p < 0.05. The counts printed in Figures 5F and 5G give 27 of 71 (0.38) and 42 of 91 (0.46).'))
add('fig5-ko-wd-weaker-low-velocities-p21','After 7 days of whisker deprivation KO L5/6 RS neurons still respond less than WT neurons at the low velocities, but not at the high ones.','Discussion, Plasticity in KO neurons, paragraph 2; '+R4+', paragraph 2; Figure 5',
 quote='As observed at baseline (without WD), the KO VRC after WD was clearly weaker at lower, but not higher velocities (Figure 5)',
 crit="CW VRC of L5/6 RS units and the VRC TEST (opening comment). The paper reports no test of this comparison. Reproduced when Tukey's comparison is significant, with P21 KO WD lower, at one or more of 65, 195 and 326 degrees/s and at none of 456, 587 and 797 degrees/s. Partially reproduced when the KO WD mean is lower at all three low velocities without a significant comparison. Two details are open. The WT it is compared with, with the readings (a) P21 WT WD, as the Discussion compares \"7-day whisker-deprived WT and KO\" neurons, best supported, and (b) P21 WT without deprivation, which the Results sentence (\"still less responsive than the WT at the lowest frequencies\") allows. The curve, with the readings (i) all units, as in that Results sentence, best supported, and (ii) CW-responsive units.",
 dep=['fig5d-wt-recruitment-p21','fig5h-ko-recruitment-p21'])
add('fig5bf-ko-increase-smaller-p21','At P21 the overall velocity response curve increases with deprivation in KO, but less effectively than in WT.','Discussion, Plasticity in KO neurons, paragraph 2; Figures 5B and 5F',
 quote='Following 7-day WD (P21) in the KO, the overall VRC for L5/6 excitatory neurons did increase, but again, was not as effective as in the WT (Figure 5B vs 5F)',
 crit=smaller('P21','P21 WT','P21 WT WD','P21 KO','P21 KO WD','as for P16, where the Discussion compares the levels reached')+'(b) is the better supported here, as the sentence is about the increase.',dep=['fig5b-wt-overall-vrc-increase-p21','fig5f-ko-overall-vrc-increase-p21'])

add('fig6a-fs-overall-vrc-ko-p16','At P16 the overall CW velocity response curve of L5/6 FS neurons is weaker in KO than in WT, but not significantly.','Discussion, Baseline differences in WT and KO neurons, paragraph 2; '+R5+'; Figure 6A',
 quote='L5/6 FS neurons had a reduced overall VRC to CW stimulation, albeit not significant (Figure 6A)',
 crit=FSU+". CW VRC of each unit and the VRC TEST, P16 WT against P16 KO (opening comment). Reproduced when the KO mean is lower at all six velocities above 0, the main effect of condition has p >= 0.05 and Tukey's comparison is significant at no velocity, as the figure marks none. Partially reproduced when the KO mean is lower at all six and a test is significant. Not reproduced otherwise. The Results call this a weakening without saying that it is not significant; the Discussion says so. The paper has 28 WT and 37 KO units.")
add('fig6b-fs-proportion-ko-p16','At P16 a slightly smaller proportion of L5/6 FS neurons is CW-responsive in KO than in WT.',R5+'; Figure 6B',
 quote='due to a slight decrease in the proportion of FS neurons that were recruited following CW stimulation (Figure 6B)',
 crit=FSU+". The share that is CW-responsive (RESPONDER) in P16 WT and P16 KO, with the PROPORTION TEST (opening comment). Reproduced when the KO share is lower and p >= 0.05, as the figure has no mark. Partially reproduced when it is lower with p < 0.05. Not reproduced when it is not lower. The bars read about 0.61 (of 28 WT units) and 0.38 (of 37 KO units).")
add('fig6c-fs-wt-overall-vrc-increase-p16','In WT, 2 days of whisker deprivation raise the overall CW velocity response curve of L5/6 FS neurons.',R5+'; Figure 6C',
 quote='Following a 2-day whisker deprivation in WT mice, we observed an increase in the overall VRC',
 stats=marks([(456,'*')],'28 WT and 46 WT WD units'),crit=up(FSU,'CW','P16 WT','P16 WT WD','456 degrees/s only'))
add('fig6d-fs-wt-recruitment-p16','In WT, 2 days of whisker deprivation raise the proportion of CW-responsive L5/6 FS neurons.',R5+'; Figure 6D',
 quote='this was due to an increase in the proportion of neurons recruited in WT mice (Figure 6C and 6D)',
 stats=[s(.05,ZT,n='28 WT and 46 WT WD units')],crit=prop(FSU,'P16 WT','P16 WT WD','. Not reproduced otherwise. The bars read about 0.61 and 0.83. The Discussion cites this result as Figure 6F, which shows the KO; the Results and the legend give 6D.'))
add('fig6e-fs-ko-overall-vrc-increase-p16','In KO, 2 days of whisker deprivation raise the overall CW velocity response curve of L5/6 FS neurons.',R5+'; Figure 6E',
 quote='In the KO mice, we observed an increase in the overall CW VRC after WD',
 stats=marks([(195,'*')],'37 KO and 29 KO WD units'),crit=up(FSU,'CW','P16 KO','P16 KO WD','195 degrees/s only'))
add('fig6f-fs-ko-recruitment-p16','In KO, 2 days of whisker deprivation do not change the proportion of CW-responsive L5/6 FS neurons.',R5+'; Figure 6F',
 quote='In the KO mice, we observed an increase in the overall CW VRC after WD, but observed no change in the proportion of',
 crit="A claim of absence, judged on the paper's test. "+FSU+". The share that is CW-responsive (RESPONDER) in P16 KO and P16 KO WD, compared by the PROPORTION TEST (opening comment). Reproduced when p >= 0.05, not reproduced when p < 0.05. The bars read about 0.38 (of 37) and 0.48 (of 29).")

S1I='Read from the bars and marks of Supplemental Figure 1; the text discusses panel A only.'
def anyw(pairs,ab): 
    b=f"The proportion of L5/6 RS units responsive to any of the nine whiskers, defined as in figs1a-any-whisker-lower-ko-p16, in {pairs}, compared by the PROPORTION TEST (opening comment). "
    return ("A claim of absence, judged on the paper's test. " if ab else "")+b
add('figs1b-wt-any-whisker-same-p16','At P16 the proportion of L5/6 RS neurons responsive to any whisker is not significantly changed by deprivation in WT.','Supplemental Figure 1B',inf=S1I,
 crit=anyw('P16 WT and P16 WT WD',True)+'Reproduced when p >= 0.05, not reproduced when p < 0.05. The bars read about 0.73 and 0.79, with no mark.')
add('figs1cf-ko-any-whisker-same','In KO the proportion of L5/6 RS neurons responsive to any whisker is not significantly changed by deprivation, at P16 or at P21.','Supplemental Figures 1C and 1F',inf=S1I,
 crit=anyw('P16 KO and P16 KO WD, and in P21 KO and P21 KO WD',True)+'Reproduced when p >= 0.05 at both ages, partially reproduced when at one. The bars read about 0.48 and 0.60 at P16, 0.56 and 0.61 at P21, with no mark.')
add('figs1d-any-whisker-same-p21','At P21 the proportion of L5/6 RS neurons responsive to any whisker does not differ significantly between WT and KO.','Supplemental Figure 1D',inf=S1I,
 crit=anyw('P21 WT and P21 KO',True)+'Reproduced when p >= 0.05, not reproduced when p < 0.05. The bars read about 0.48 and 0.56, with no mark.')
add('figs1e-wt-any-whisker-increase-p21','At P21 deprivation raises the proportion of L5/6 RS neurons responsive to any whisker in WT.','Supplemental Figure 1E',inf=S1I,stats=[s(.0001,ZT)],
 crit=anyw('P21 WT and P21 WT WD',False)+'Reproduced when p < 0.05 with WT WD higher. The bars read about 0.48 and 0.77.')
S2I='Read from the curves and marks of Supplemental Figure 2; the text describes panel A only and refers to the figure for the others.'
D2=['figs2a-bw-vrc-same-p16']
add('figs2b-wt-bw-vrc-increase-p16','At P16 deprivation raises the best-whisker velocity response curve of L5/6 RS neurons in WT.','Supplemental Figure 2B',inf=S2I,
 stats=marks([(65,'****'),(195,'*'),(456,'***'),(587,'*')],'52 WT and 92 WT WD units'),crit=up(BWU,'BW','P16 WT','P16 WT WD','65, 195, 456 and 587 degrees/s'))
add('figs2c-ko-bw-vrc-same-p16','At P16 deprivation does not significantly change the best-whisker velocity response curve of L5/6 RS neurons in KO.','Supplemental Figure 2C',inf=S2I,
 crit=same(BWU,'BW','P16 KO','P16 KO WD',' The paper has 68 KO and 31 KO WD units; the plotted KO WD means are higher.'))
add('figs2d-bw-vrc-low-velocities-p21','At P21 the best-whisker velocity response curve of L5/6 RS neurons is lower in KO than in WT at the slow velocities only.','Supplemental Figure 2D',inf=S2I,
 stats=marks([(65,'*'),(195,'**'),(326,'*')],'42 WT and 61 KO units'),crit=lowonly(BWU,'65, 195 and 326 degrees/s').replace('. CW VRC','. BW VRC'))
add('figs2e-wt-bw-vrc-same-p21','At P21 deprivation does not change the best-whisker velocity response curve of L5/6 RS neurons in WT.','Supplemental Figure 2E',inf=S2I,
 crit=same(BWU,'BW','P21 WT','P21 WT WD',' The paper has 42 WT and 132 WT WD units.'))
add('figs2f-ko-bw-vrc-increase-p21','At P21 deprivation raises the best-whisker velocity response curve of L5/6 RS neurons in KO.','Supplemental Figure 2F',inf=S2I,
 stats=marks([(65,'*'),(195,'***'),(326,'*')],'61 KO and 79 KO WD units'),crit=up(BWU,'BW','P21 KO','P21 KO WD','65, 195 and 326 degrees/s'))

doc=dict(schema_version=2,paper='doi:10.1101/2024.09.23.614487',claims=C)
class D(yaml.SafeDumper): 
    def ignore_aliases(self,d): return True
body=yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=98)
open('claims/lakhani-2024.yaml','w').write(H+body)
ids={c['id'] for c in C}
assert len(ids)==len(C)
for c in C:
    for d in c.get('depends_on',[]): assert d in ids,d
print(len(C),*[f"{k}={sum(k in c for c in C)}" for k in('quote','inferred','statistics','expected','criterion')])
import re
t=H+body
print(re.findall(r'.*(?:—|–|\brather\b).*',t,re.I), max(map(len,t.split('\n'))))
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/lakhani-2024.yaml paper/10.1101-2024.09.23.614487.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/lakhani-2024.yaml` with 51 claims. It passes the schema and `claims_check.py` with 0 problems, and I didn't commit it.

**Text read**
- **Paper:** the bioRxiv preprint posted 24 September 2024, with Methods, Figures 1 to 6, Table 1 and Supplemental Figures 1 and 2. I read the figures on the PDF pages for their significance marks and unit counts.
- **Code:** `lakhanialishah/WhiskerAnalysis` at commit `c501fff`. I did not open its `stim_matrices_for_each_day.mat`, because it holds recorded data. Its README says it gives the columnar whisker and condition for each recording day.

**Claims**

| | Count |
|---|---|
| Total | 51 |
| With a quote | 40 |
| Inferred (Table 1 and supplemental panels no sentence describes) | 11 |
| With statistics | 26 |
| With expected values | 9 |
| With a criterion | 51 |

**Settled by the code or the printed counts**
- **Response test:** the code gives a 0 to 50 ms window, p < 0.0056 for the columnar whisker, and p < 0.05/7 for velocity thresholds.
- **Proportion test:** it must be two-sided. The printed counts match the figure marks that way, and a one-sided test would star Figure 3H.

**Left open, with the readings named**
- **ANOVA:** the difference between curves could be the main effect of condition or the interaction.
- **Tukey family:** within each velocity, or over all cells.
- **Spontaneous rate units:** all L5/6 regular-spiking units, those with a best whisker, or those recorded in a barrel. The Mann-Whitney test's sidedness is not stated, so I took it as two-sided.
- **Table 1 test:** none is named, so Mann-Whitney or an unpaired t-test.
- **Table 1 units:** columnar-whisker responders (the legend) or best-whisker units (the active code). From the printed means and SDs, a t-test reaches the P21 marks only with the best-whisker counts.
- **"Smaller increase" in the KO:** the level reached, or the size of the increase.
- **KO after deprivation at low velocities:** compared with deprived or undeprived WT, and using all units or responders only.
- **Waveform overlap:** component curves unweighted or weighted. For "results remained similar", either the same significance or the same direction.

**Where the Methods and code disagree:** the Methods lead and the code is a named variant. This covers the columnar-whisker baseline (1 s against 50 ms), the best-whisker rule and the missed-spike measure.

**My own choices, not the paper's**
- **Partial outcomes:** the rules for "partially reproduced".
- **Table 1 tolerance:** 10% of each mean, because the printed SDs would pass almost any value.
- **Overlap tolerance:** 2.5 points.

**Missing from the paper**
- The number of mice per condition, and the unit counts behind the spontaneous rates.
- Any ANOVA F or p values, or exact p-values. Non-significant results have no p at all, so those claims carry no statistics.
- Denominators for Supplemental Figure 1.
- The layer limits for each recording, and the code for the statistical tests; neither is in the repository.

The text also contradicts itself in two places, both noted in the claims. Figure 6A is "not significant" only in the Discussion, and the Discussion cites the WT fast-spiking result as 6F when it is 6D.

## End of run

22 turns, 5 minutes, $2.69 at API prices, result: success.
