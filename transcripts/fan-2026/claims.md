# fan-2026 · claims · run 48190981689

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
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
cat claims/fouke-2025.yaml | head -150; wc -l claims/fouke-2025.yaml paper/*.txt; head -30 paper/*.txt; ls papers/datasets/ | grep fan; cat papers/datasets/fan-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.117990.txt",
 "offset": 30,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -n 120 claims/fouke-2025.yaml; cat tools/claims_check.py | head -80
```

```
Figure S1D
  quote: These visually evoked bouts in ZF consist of sharp velocity increases ... followed by
    interbout glides, resulting in characteristic periodic patterns. While DC also match the optic
    flow direction, they swim continuously, maintaining a relatively constant velocity
  criterion: The paper shows this with representative traces and a bout analysis whose bout
    files are not in the dandiset, so a measure is fixed here. Per trial, positions resampled
    to 30 Hz between 3 and 35 s, instantaneous speed, and the ratio of its median to its mean
    (near 1 for steady swimming, low for bursts); per fish, the median over all trials of all
    stimulus codes. Reproduced when the ZF fish have lower ratios than the DC fish by a
    two-sided Mann-Whitney test at p < 0.05.
- id: fig1cef-representative-values
  statement: In representative trials ZF bouts reach a peak velocity of 44.7 mm/s with a median
    of 1.8 mm/s, DC swim at a median of 13.7 mm/s to forward motion; to oblique motion ZF show
    a median angular velocity of 12.0 degrees/s and median peak angular acceleration of 174
    degrees/s2, and DC an average peak of 103 degrees/s2 to rightward motion.
  source: Results, Larval DC exhibit higher average swimming speeds, paragraph 1, and Results, Optic
    flow induces angular matching and turns in DC, paragraph 1; Figure 1C, 1E and 1F
  quote: sharp velocity increases (peak velocity = 44.7 mm/s, median velocity = 1.8 mm/s) ...
    (median velocity = 13.7 mm/s ... increased angular velocity (median = 12.0 °/s) and rapid,
    instantaneous angular acceleration (median peak = 174 °/s2 ... (average peak, rightward motion =
[... 180 more lines not kept]
```

**Agent**

Read the protocol and the example format. Now reading the paper text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.117990.txt",
 "offset": 30,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.117990.txt",
 "offset": 119,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.117990.txt",
 "offset": 248,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.117990.txt",
 "offset": 367,
 "limit": 370
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and supplement are present; the Figure 4 legend is cut off in the text ("versus log 2."), and there is no main-text PDF. Next: the dataset's description and the Zenodo code.

**Agent calls Bash**

```bash
curl -s -m 30 https://api.dandiarchive.org/api/dandisets/002009/ | python -c "import sys,json;d=json.load(sys.stdin);print(json.dumps(d,indent=1)[:3000])"; curl -s -m 30 "https://api.dandiarchive.org/api/dandisets/002009/versions/draft/info/" | python -c "import sys,json;d=json.load(sys.stdin)['metadata'];print(d.get('name'));print(d.get('description'));print(d.get('version'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL -m 30 https://zenodo.org/api/records/21826182 | python -c "import sys,json;d=json.load(sys.stdin);print(d.get('metadata',{}).get('title'));print(d.get('metadata',{}).get('description','')[:1500]);[print(f['key'],f['size'],f['links']['self']) for f in d.get('files',[])]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 60 -o code.zip "https://zenodo.org/api/records/21826183/files/natale-sciolino/Fan-W-To-P-Sciolino-NR_LC-GC-Modulation-cell-reports-2026.zip/content" && unzip -o -q code.zip -d code && find code -type f | head -100; curl -sL -m 30 https://zenodo.org/api/records/21826183 | python -c "import sys,json;d=json.load(sys.stdin);m=d['metadata'];print(m.get('version'),m.get('publication_date'),m.get('related_identifiers'))"
```

Result: the fetched text is not kept.

**Agent**

The code archive (GitHub commit 050df40, tag cell-reports-2026) holds MATLAB live scripts; I will read the code only and leave its `Data/` folder untouched.

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/ && cat README.md; mkdir -p ../txt; for f in Code/*.mlx Functions/*.mlx; do n=$(basename $f .mlx); unzip -p "$f" matlab/document.xml 2>/dev/null | python -c "
import sys,re,html
x=sys.stdin.read()
paras=re.findall(r'<w:p\b.*?</w:p>',x,flags=re.S)
out=[]
for p in paras:
  t=''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>',p,flags=re.S))
  out.append(html.unescape(t))
print('\n'.join(out))" > ../txt/$n.m; done; wc -l ../txt/*.m Functions/*.m
```

````
# LC–GC Modulation Dataset & analysis

## Overview

This repository contains neural population data and analysis code for studying how locus coeruleus (LC) activation modulates gustatory cortex (GC) taste representations.

Each dataset corresponds to a **separate experiment**, defined by:
- a specific **sensory attribute** (e.g., palatability, mixture ratio, intensity)
- a specific **LC stimulation pattern** (e.g., phasic, tonic)


## Data Structure

Each dataset corresponds to a single experiment and is stored as a MATLAB struct.
Here's the phasic stim palatability experiment as an example:
```matlab
phasic_palatability.data_by_subject   % {1 × N subjects} cell array
phasic_palatability.subject_ids       % {1 × N subjects}
phasic_palatability.trial_type_names  % {1 × 4} tastant labels (e.g., {'S','N','C','Q'})
phasic_palatabilityt.time_vector       % [1 × T] time axis
[... 53 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code/txt && cat LC_GC_miniscope_analysis.m
```

```
<![CDATA[clear; 
clc;

% Create pseudo population by combining aligned data from all subjects.
% Separate dataset by tastant.
% S, C, N, and Q refer to sucrose, NaCl, citric acid, and quinine, but are
% also used to label tastants in mixture and sucrose exp.
load("phasic_palatability.mat") % Change this to analyze a different dataset
[S_aligned, N_aligned, C_aligned, Q_aligned] = unpack_dataset(phasic_palatability.data_by_subject);

% Trial number per trial type
 trial_num = 12;
 nostim_trials = 1:12;
 stim_trials = 13:24;
 trials_used = [nostim_trials, stim_trials];
 
% Tranform aligned traces as change from baseline. Baseline is from -3 to 0 (frame 21 to 50)
% This excludes the stimulation period
%BL = 21:50; %21:50 previously
BL = 11:40;
[... 636 more lines not kept]
```

**Agent**

Main script read. Now the helper functions it calls.

**Agent calls Bash**

```bash
cd $TMPDIR/code/txt && for f in bin_data unpack_dataset test_responsive test_discriminative test_modulated PA_project SQ_project dynamic_range_ratio permute_labels permute_datasets decode_pop_sizes decode_pop_boot_fast decode_pop_boot decode_pop palatability_corr Clean_tonic_dataset Clean_individual_dataset; do echo "=== $f"; cat $f.m; done
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/891568e2-8ea9-44ad-9304-e91914be881f/tool-results/b1lsvfg75.txt

Preview (first 2KB):
=== bin_data
Convert aligned data to time X time bins
The number of frames must be divisible by bin number. The resulting matrix will be cell x trials x X_bins
<![CDATA[function binned_data = bin_data(data_matrix, X_bins)
reshaped_data = reshape(data_matrix, size(data_matrix, 1), size(data_matrix, 2), [], X_bins);
binned_data = squeeze(mean(reshaped_data, 3));
end]]>
=== unpack_dataset
Combine aligned data by subject and divide into 4 matrices. One for each tastant
<![CDATA[function [S_mat, N_mat, C_mat, Q_mat] = unpack_dataset(data_by_subject)

    % Number of subjects
    numSubjects = numel(data_by_subject);
    
    % Preallocate cell arrays
    matrices1 = cell(1, numSubjects);
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/891568e2-8ea9-44ad-9304-e91914be881f/tool-results/b1lsvfg75.txt",
 "offset": 40
}
```

```
40	<![CDATA[function responsive = test_responsive(data_matrix, alpha, threshold)
41	cell_count = size(data_matrix, 1);
42	bin_count = size(data_matrix, 3);
43	p_vals = zeros(cell_count, bin_count); % This matrix stores p-values of each bin of each cell
44	for i = 1:cell_count   % Test significance using multiple t-test
45	    for j = 1:bin_count
46	        [~, p_vals(i, j)] = ttest(data_matrix(i, :, j), 0);
47	    end
48	end
49	significant = p_vals < alpha;
50	
51	mean_response = squeeze(mean(data_matrix, 2));
52	above_threshold = abs(mean_response) > threshold;
53	
54	significant_and_above_thresh = significant & above_threshold;
55	responsive = any(significant_and_above_thresh, 2);
56	end]]>
57	=== test_discriminative
58	Identify cells that are taste-discriminative using rm two-way ANOVA.
59	Bins from the same trial are repeated measures.
[... 664 more lines not kept]
```

**Agent**

The code settles most method details (windows in frames, permutation scheme, model selection, cell sets). Checking the claims schema before writing.

**Agent calls Bash**

```bash
ls schemas/; python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:12000])"; ls claims/ | head -0; grep -l "zenodo" claims/*.yaml | head -3
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 136 more lines not kept]
```

**Agent**

Let me look at the supplement figures that the text describes only qualitatively (S3, S5, S9), to see whether p-values are printed in the panels.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.117990.supp-NIHMS2212249-supplement-1.pdf",
 "pages": "4-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.117990.supp-NIHMS2212249-supplement-1.pdf",
 "pages": "8-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import fitz
d=fitz.open('paper/10.1016-j.celrep.2026.117990.supp-NIHMS2212249-supplement-1.pdf')
import os
for i in [3,5,7,9]:
  p=d[i]; pix=p.get_pixmap(dpi=110); pix.save(os.environ['TMPDIR']+f'/s{i+1}.png')
  print(i+1, [ (round(s,1)) for s in []], len(p.get_text('words')))
"; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "import pypdf" 2>&1; python -c "import pdfplumber" 2>&1; which mutool gs convert pdftotext 2>&1 | head
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/*/ && cat Functions/align_event_miniscope.m; grep -n -i -E "pairwise|distance|common|nostim axis|bonferroni|disper|procrustes|anova" ../txt/Miniscope_IOC_phasic_stim_PCA.m ../txt/Miniscope_IOC_phasic_stim.m | head -40
```

```
/bin/bash: line 1: cd: too many arguments
grep: ../txt/Miniscope_IOC_phasic_stim_PCA.m: No such file or directory
grep: ../txt/Miniscope_IOC_phasic_stim.m: No such file or directory
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/natale*/ && cat Functions/align_event_miniscope.m; grep -n -i -E "pairwise|distance|common|bonferroni|disper|procrustes|window|BL =" $TMPDIR/code/txt/Miniscope_IOC_phasic_stim_PCA.m | head -40
```

```
function perievent_matrix = align_event_miniscope(traces, timestamps, events, pre_time, post_time)

% Make an empty 3D matrix: Cell x trial x time
cell_count = size(traces, 2);
trial_count_lick = length(events);
FR = 10;
frame_count_lick = (post_time + pre_time)* FR +1;
perievent_matrix = zeros(cell_count, trial_count_lick, frame_count_lick);

% fill the matrix using the align function
for i = 1:cell_count
    perievent_matrix(i,:,:) = align_events(traces(:,i), timestamps, events, pre_time, post_time);
end

end

%Aligning functions



[... 39 more lines not kept]
```

**Agent**

I have what I need: full text, Methods, supplement legends and the code (commit 050df40). Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/fan-2026.yaml",
 "content": "# Claims for Fan, To & Sciolino (2026), \"Locus coeruleus activation transforms cortical taste\n# representations\", Cell Reports, doi:10.1016/j.celrep.2026.117990, tested on DANDI:002009.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# under protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the version of record as served by Europe PMC (PMC13663908, open access JATS,\n# flattened to text, stored 2026-12-08): main text, figure legends and STAR Methods; and the\n# supplement NIHMS2212249-supplement-1.pdf (legends of Figures S1 to S9, as extracted text). There\n# was no PDF of the main text, and the supplement PDF could not be rendered here, so values printed\n# only inside figure panels were not read: the permutation p-values, observed ratios and angles of\n# Figures 2G, 3E, 3J, 4G, 4J, 4M, 5E, 5G, 5I, S3, S5 and S9, the pairwise values of Figure S4, and\n# the correlations of Figures 4F, 4I and 4L. The Figure 4 legend is cut off in the text after\n# \"(F, I, and L) Linear regressions of absolute modulation weight versus log 2.\"\n#\n# Code read: the paper's analysis code, Zenodo doi:10.5281/zenodo.21826182 (record 21826183), a\n# snapshot of github.com/natale-sciolino/Fan-W-To-P-Sciolino-NR_LC-GC-Modulation, tag\n# cell-reports-2026, commit 050df40. It holds MATLAB live scripts. The main script,\n# Code/LC_GC_miniscope_analysis.mlx, does cell selection, decoding, Kendall correlations, PCA,\n# attribute axes, the permutation tests of dynamic range, angle and dispersion, Procrustes\n# alignment, and the modulation-type models; helpers are in Functions/ (test_responsive,\n# test_discriminative, test_modulated, decode_pop_sizes, decode_pop_boot_fast, decode_pop,\n# palatability_corr, PA_project, SQ_project, dynamic_range_ratio, permute_labels,\n# permute_datasets, align_event_miniscope, Clean_individual_dataset, Clean_tonic_dataset). The\n# older scripts Miniscope_IOC_phasic_stim*.mlx are earlier versions and are not followed. Not in\n# the code: the pairwise-distance test, the common-axis projection, the Prism ANOVAs, the binomial\n# tests and the logistic regression (R), and the photometry and lick analyses. The code's Data/\n# folder was not opened; its file names list six experiment files (phasic and tonic, palatability,\n# mixture, sucrose) and two tdTomato control files (phasic and tonic palatability).\n#\n# Data the paper used. Adult male and female Dbh-Flpo mice. Miniscope imaging of GC (GCaMP8m,\n# CaMKIIa) with ChrimsonR in LC (13 mice) or tdTomato control (3 mice); the number of mice in each\n# experiment is not given. Six experiments in this order: basic tastes with phasic stimulation,\n# sucrose concentrations phasic, mixtures phasic, basic tastes tonic, sucrose concentrations\n# tonic, mixtures tonic. Each session has 96 trials, four tastants with 24 trials each, 12 with and\n# 12 without stimulation (legends, \"12 trials/condition\"; code README, trials 1 to 12 no-stim and\n# 13 to 24 stim). Tastants: basic tastes 200 mM sucrose (S), 50 mM NaCl (N), 20 mM citric acid\n# (C), 1 mM quinine (Q), palatability rank S > N > C > Q; mixtures of 100 mM sucrose and 100 mM\n# NaCl at 90:10, 65:35, 35:65 and 10:90; sucrose at 50, 100, 250 and 500 mM. Phasic stimulation is\n# a 0.5-s train (20 Hz, 5-ms pulses) ending 0.5 s before delivery on half of the trials; tonic\n# stimulation is 5 Hz during four of eight 12-trial blocks (on, off, off, on, on, off, off, on).\n# Traces are CNMFe dF/noise, down-sampled to 10 Hz, aligned from 5 s before to 10 s after\n# delivery (151 frames, delivery at frame 51; align_event_miniscope), and pooled across mice\n# into pseudo-populations. Separate cohorts: 3 mice with GRAB-NE2h fiber photometry in GC\n# (48 trials per condition, no tastant), and 8 mice in a brief-access lick test.\n# The dandiset's title and description: processed, trial-aligned single-cell calcium activity\n# (CNMFe deltaF/noise) from GC of ChrimsonR and tdTomato mice, phasic and tonic experiments, with\n# the palatability, mixture and sucrose-concentration stimulus sets. Photometry and lick data are\n# not named there. The paper says all neural and behavioral data are on Zenodo\n# (doi:10.5281/zenodo.21826182), whose Data/ folder names only the miniscope files.\n#\n# Common methods, cited by the criteria as M1 to M8.\n# M1 Preprocessing (Methods, Identification of taste-discriminative and LC-modulated neurons;\n#   code). Each trial minus its mean over 1 to 4 s before delivery (code frames 11 to 40). The\n#   response period is 0 to 5 s in ten 500-ms bins (code frames 52 to 101 averaged in fives).\n# M2 Cell selection (same Methods section; code test_responsive, test_discriminative,\n#   test_modulated, main script). Discriminative, RM two-way ANOVA tastant x time bin on the ten\n#   bins, tastant main effect or interaction p < 0.05, in no-stim or in stim trials. Responsive,\n#   for at least one tastant in no-stim or stim trials, a bin with a one-sample t-test against 0\n#   at p < 0.001 and an absolute trial-mean above 1 in that same bin (the code's reading of the\n#   Methods' \">= 1 dF\"). Stimulus-discriminative (the paper's \"taste-discriminative\",\n#   \"mixture-ratio-discriminative\" and so on) = discriminative and responsive; the code takes\n#   each across both conditions separately. The Methods' \"applied separately to stim and no-stim\n#   trials, and neurons identified in either condition were combined\" also allows requiring both\n#   in the same condition; that is a variant. The code uses the uncorrected ranova p-values.\n#   LC-modulated = stimulus-discriminative and, for at least one tastant, RM two-way ANOVA\n#   stimulation x time bin on its 24 trials with stimulation main effect or interaction at\n#   p < 0.01.\n# M3 Decoding (Methods, Population decoding; code decode_pop_sizes, decode_pop_boot_fast,\n#   decode_pop, permute_datasets). Linear discriminant (fitcdiscr, linear) on all ten bins of\n#   every neuron, 6-fold cross-validation over the 48 trials of one condition, populations of 5\n#   to 50 neurons in steps of 5 drawn with replacement, 100 draws, mean accuracy. Null, 1,000\n#   permutations, each swapping each trial with the same-index trial of the other condition with\n#   probability 0.5 within tastant (50 draws per permutation in the code); two-tailed p = share of\n#   absolute null differences >= the absolute observed difference (stim minus no-stim). A\n#   condition difference is significant only when at least three population sizes have p < 0.05.\n# M4 Response-stimulus correlation (Methods; code palatability_corr). For each neuron and bin,\n#   the absolute Kendall tau between its four trial-mean responses and ranks 1 to 4 in stimulus\n#   order (S, N, C, Q; mixture ratios in order; concentrations in order), separately for stim and\n#   no-stim trials. Compared by RM two-way ANOVA stimulation x time with Bonferroni post hoc tests\n#   per bin (Prism; the fractional degrees of freedom in the legends show a Geisser-Greenhouse\n#   correction).\n# M5 PCA and attribute axes (Methods, PCA and LC-induced transformations; code Steps 1 to 3,\n#   PA_project, SQ_project, dynamic_range_ratio). Each neuron divided by its largest absolute\n#   trial-mean binned response over the eight trial types (code; the Methods' \"response to its\n#   preferred tastant\"). PCA on the normalized trial-type mean traces (8 trial types x time\n#   points). Which time points is open; the Methods say \"all baseline and 10-s post-delivery time\n#   points\" (readings, all 151 aligned frames, or the 1 to 4 s baseline plus 0 to 10 s), the code\n#   uses frames 41 to 100 (-1.0 to 4.9 s), a variant. Single trials averaged over 1.5 to 4.5 s\n#   (Methods; the code's frames 65 to 95 are a variant), normalized, projected onto the first six\n#   PCs. Axes, per condition, a unit vector from the aversive centroid (C and Q trials) to the\n#   palatable centroid (S and N); for mixture and concentration from one end-range stimulus to\n#   the other (SQ_project, trial types 1 and 4). Scores are projections relative to the axis\n#   midpoint, divided by half the no-stim pole distance in both conditions (code), so no-stim\n#   poles sit at +1 and -1. Dynamic range (DR) = mean score of the first end stimulus minus the\n#   last (sucrose minus quinine for palatability); DR ratio = stim over no-stim. Angle = arccos of\n#   the dot product of the two unit axes, in degrees. Dispersion = mean perpendicular distance of\n#   trials from their own axis line, scaled the same way; ratio stim over no-stim.\n# M6 Permutation tests of M5 quantities (Methods; code permute_labels, main script). 1,000\n#   permutations, each swapping each trial's label with the same-index trial of the other\n#   condition with probability 0.5 within tastant, axes and scores recomputed in the fixed PCA\n#   space. DR ratio and dispersion ratio two-tailed (share of permuted |ratio - 1| >= observed);\n#   angle one-tailed (share of permuted angles >= observed); significance at p < 0.05 (Methods,\n#   Quantification). Pairwise distance changes Bonferroni corrected for six pairs.\n# M7 Modulation types (Methods, Modulation type analysis; code Step 1), on all\n#   stimulus-discriminative neurons (code comment, \"The paper used all stimulus-discriminative\n#   neurons\"). Each trial's mean over 1.5 to 4.5 s (Methods; the code's bins 3 to 9, 1.0 to\n#   4.5 s, are a variant). Null model, response ~ tastant (fitlm); flexible, response ~\n#   tastant x stimulation (fitlm); scale-shift, response = b(tastant) x (1 + beta x stim) +\n#   a x stim (fitnlm), m = 1 + beta. Scale-shift is disqualified when m or a is out of bounds\n#   (Methods m 0 to 10, a -10 to 10; the code's m 0.1 to 10 is a variant). Selection by AIC as in\n#   the code; null when its AIC is within 2 of the best; otherwise scale-shift when within 2 of\n#   the best; otherwise flexible.\n# M8 Axis weights (Methods, last paragraph of Modulation type analysis; code Step 2). The no-stim\n#   attribute axis in six-PC space times the PCA coefficients gives one weight per neuron; its\n#   absolute value against log2(m) of scale-shift neurons, Pearson correlation. The PCA is that\n#   of M5 on the same neurons as M7.\nschema_version: 2\npaper: doi:10.1016/j.celrep.2026.117990\nclaims:\n- id: fig1ij-phasic-ne-release\n  statement: Phasic LC stimulation robustly increases NE release in GC, and NE fluorescence on\n    stimulation trials is distinguishable from no-stimulation trials (3 mice, 48 trials per\n    condition).\n  source: Results, Probing the effects of phasic LC activation on taste-evoked GC activity,\n    paragraph 3; Figure 1H to 1J\n  quote: Phasic LC stimulation robustly increased GC NE release across mice ... NE fluorescence\n    signals during stimulation (stim) trials were clearly distinguishable from the no-stimulation\n    (no-stim) trials\n  statistics:\n  - about: stimulation effect on NE fluorescence\n    test: two-way ANOVA, Sidak post hoc\n    statistic: F(2, 282) = 648.6\n    p: 0.0001\n    p_relation: \"<\"\n    n: 3 mice, 48 trials per condition\n  criterion: Fiber photometry data, %dF/F of the unmixed GRAB-NE2h over tdTomato ratio,\n    normalized to its baseline mean (Methods, Fiber photometry data analysis), averaged over\n    1-s epochs (Figure 1J legend). Which epochs, and why the stimulation factor has 2 degrees of\n    freedom, the paper does not say; readings (a) three epochs (before, during and after the\n    train) and (b) three conditions. Reproduced when a two-way ANOVA (stimulation x subject) gives\n    a stimulation effect at p < 0.0001 and Sidak post hoc tests show stim above no-stim at\n    p < 0.001 after stimulation, under either reading. These photometry data are not named in the\n    dandiset's description nor in the Zenodo code deposit; if absent, the claim cannot be tested.\n- id: figs1a-phasic-modulated-fraction\n  statement: Under phasic stimulation about a fifth of stimulus-discriminative neurons are\n    LC-modulated (palatability 20.83%, mixture ratio 20.64%, sucrose concentration 19.26%), far\n    more than the 2.88% in tdTomato controls (exact binomial tests, p < 0.0001 each).\n  source: Figure S1A legend; Results, Phasic LC activation bidirectionally modulates taste-evoked\n    GC responses, paragraph 1\n  quote: Across all attributes, ChrimsonR mice have more neurons modulated than tdT control (exact\n    binomial tests) ... Palatability, 20.83% vs. 2.88% (***P<0.0001, 95% CI ... Mixture ratio,\n    20.64% vs. 2.88% (***P<0.0001, 95% CI ... Sucrose concentration, 19.26% vs. 2.88%\n  statistics:\n  - about: palatability, ChrimsonR against tdTomato\n    test: exact binomial test\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 18.55\n      high: 23.25\n      unit: percent\n  - about: mixture ratio, ChrimsonR against tdTomato\n    test: exact binomial test\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 17.46\n      high: 24.11\n      unit: percent\n  - about: sucrose concentration, ChrimsonR against tdTomato\n    test: exact binomial test\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 15.94\n      high: 22.94\n      unit: percent\n  expected:\n  - quantity: LC-modulated share of taste-discriminative neurons, phasic palatability\n    value: 20.83\n    tolerance: 2.42\n    unit: percent\n  - quantity: LC-modulated share of mixture-ratio-discriminative neurons, phasic\n    value: 20.64\n    tolerance: 3.47\n    unit: percent\n  - quantity: LC-modulated share of sucrose-concentration-discriminative neurons, phasic\n    value: 19.26\n    tolerance: 3.68\n    unit: percent\n  - quantity: LC-modulated share of taste-discriminative neurons, tdTomato control, phasic\n    value: 2.88\n    tolerance: 0.29\n    unit: percent\n  - quantity: LC-modulated taste-discriminative neurons, phasic palatability (Figure 2D legend)\n    value: 247\n    tolerance: 25\n    unit: neurons\n  - quantity: LC-modulated mixture-ratio-discriminative neurons, phasic (Figure 3B legend)\n    value: 123\n    tolerance: 12\n    unit: neurons\n  - quantity: LC-modulated sucrose-concentration-discriminative neurons, phasic (Figure 3G legend)\n    value: 99\n    tolerance: 10\n    unit: neurons\n  criterion: Cells selected by M2, pooled over ChrimsonR mice for each phasic experiment and over\n    tdTomato mice for the control. Tolerances on the ChrimsonR shares are the larger distance from\n    the value to a bound of the paper's 95% CI; the others are 10%. The test, as the legend and\n    the CI imply, is an exact binomial test (R binom.test) of the ChrimsonR count against the\n    tdTomato share; the code deposit has one tdTomato file per pattern (palatability), and the\n    legend uses one tdTomato share for all three attributes. Reproduced when the shares and\n    counts are within tolerance and each test gives p < 0.0001. The same-condition variant of M2\n    is reported.\n- id: fig2b-bidirectional-consistent\n  statement: Phasic LC activation both enhances and suppresses GC taste responses; a neuron\n    modulated for several tastants is modulated in one consistent direction, and LC-enhanced and\n    LC-suppressed neurons are roughly balanced.\n  source: Results, Phasic LC activation bidirectionally modulates taste-evoked GC responses,\n    paragraph 2; Figure 2B\n  quote: Across all significant cell-tastant pairs, individual neurons could be modulated by\n    multiple tastants, but the direction of modulation within each neuron was consistently\n    enhancing or suppressive ... The proportions of LC-enhanced and LC-suppressed neurons were\n    roughly balanced\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: On the phasic palatability LC-modulated neurons (M2). A cell-tastant pair is\n    significant by the M2 stimulation test for that tastant; its direction follows the code\n    (main script, modulation direction), enhanced when the summed stim minus no-stim difference\n    of the ten binned trial means exceeds 1 and suppressed otherwise. A neuron is enhanced when\n    all its significant pairs are enhanced, suppressed when all are suppressed, mixed otherwise.\n    The paper gives no threshold for \"consistently\" or \"roughly balanced\"; readings for\n    consistency (a) no mixed neuron, (b) at least 90%, (c) at least 80% of neurons with two or more\n    significant pairs are not mixed; for balance, the enhanced share of enhanced plus suppressed\n    neurons is between (a) 40% and 60%, (b) 35% and 65%. Reproduced when both parts hold under one\n    reading each; all shares are reported. A variant uses a zero threshold for the direction.\n- id: fig2c-palatability-decoding-unchanged\n  statement: Among LC-modulated taste-discriminative neurons, phasic LC activation does not change\n    tastant decoding accuracy.\n  source: Results, Phasic LC activation enhances GC palatability correlation without altering\n    tastant separability, paragraph 1; Figure 2C\n  quote: Decoding accuracy increased monotonically with population size; however, accuracy did not\n    differ significantly between stim and no-stim trials\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: A claim of absence, judged on the paper's test, M3 on the phasic palatability\n    LC-modulated neurons. Reproduced when fewer than three population sizes give p < 0.05; not\n    reproduced when three or more do. The accuracy difference at each size is reported, and that\n    accuracy rises with population size is checked.\n- id: fig2d-palatability-correlation-increase\n  statement: Among LC-modulated neurons, the absolute correlation between response and palatability\n    rank rises after delivery, peaks around 3 s, and is higher on stim than on no-stim trials\n    (RM two-way ANOVA, stimulation p = 0.0001, 247 cells).\n  source: Results, Phasic LC activation enhances GC palatability correlation without altering\n    tastant separability, paragraph 2; Figure 2D\n  quote: Palatability correlation increased gradually following tastant delivery and peaked around\n    3 s ... Among LC-modulated neurons, mean palatability correlation was significantly higher in\n    stim than no-stim trials\n  statistics:\n  - about: stimulation main effect\n    test: two-way RM ANOVA, Bonferroni post hoc\n    statistic: F(1.000, 246.0) = 13.41\n    p: 0.0001\n    n: 247 cells\n  - about: time x stimulation\n    test: two-way RM ANOVA\n    statistic: F(5.766, 1418) = 6.259\n    p: 0.0001\n    p_relation: \"<\"\n    n: 247 cells\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M4 on the phasic palatability LC-modulated neurons. Reproduced when the stimulation\n    main effect has p < 0.05 with the stim mean above the no-stim mean, and the no-stim or the\n    pooled mean |tau| peaks in a bin between 2 and 4 s. Partially reproduced when only the\n    stimulation effect holds.\n- id: fig2e-orthogonal-shift\n  statement: The most prominent effect of phasic LC activation on the palatability-experiment\n    population is a coherent shift of the response manifold, largely orthogonal to the palatability\n    axes.\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 1; Figure 2E\n  quote: The most prominent effect of phasic LC activation was a coherent shift in the response\n    manifold that was largely orthogonal to the palatability axes\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 on the phasic palatability LC-modulated neurons. The paper gives no measure; the\n    one fixed here is the shift vector, the mean of the four stim centroids minus the mean of the\n    four no-stim centroids in six-PC space. Reproduced when its angle to both the stim and the\n    no-stim palatability axes is between 60 and 120 degrees and its length exceeds the mean\n    length of the four per-tastant centroid shifts projected on the no-stim axis. The angles and\n    lengths are reported; the PCA time-point readings of M5 are each run.\n- id: fig2fg-palatability-dynamic-range\n  statement: Phasic LC activation increases the sucrose-quinine separation along the palatability\n    axis (the dynamic range) 1.55-fold, beyond what trial-to-trial variability gives in a\n    permutation test.\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 2; Figures 2F and 2G\n  quote: Phasic LC activation increased the separation between sucrose and quinine, i.e., the\n    dynamic range of the palatability axis, by 1.55-fold. A permutation test confirmed that this\n    increase significantly exceeded that expected from trial-to-trial variability\n  statistics:\n  - test: permutation test, two-tailed\n    p: 0.05\n    p_relation: \"<\"\n    n: 247 LC-modulated neurons, 12 trials per condition\n  expected:\n    quantity: DR ratio, stim over no-stim, phasic palatability, LC-modulated neurons\n    value: 1.55\n    tolerance: 0.155\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on the phasic palatability LC-modulated neurons, palatability axis,\n    sucrose minus quinine. Reproduced when the ratio is within tolerance and the two-tailed\n    permutation p < 0.05 under one PCA time-point reading of M5; the code's variants are reported.\n- id: fig2g-palatability-axis-stable\n  statement: Phasic LC activation does not rotate the palatability axis.\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 2; Figure 2G\n  quote: We next tested whether the palatability axis itself shifted in orientation and found no\n    change between stim and no-stim conditions\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: A claim of absence, judged on the paper's test, the one-tailed permutation test of\n    the angle between the stim and no-stim palatability axes (M5, M6) on the phasic palatability\n    LC-modulated neurons. Reproduced when p >= 0.05, not reproduced when p < 0.05; the angle and\n    the null median are reported.\n- id: figs3ab-palatability-all-discriminative\n  statement: The palatability dynamic-range expansion and the stability of the palatability axis\n    persist in all taste-discriminative neurons.\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 2; Figures S3A and S3B\n  quote: Both the dynamic range expansion and axis stability persisted when the analysis was\n    extended to the broader population of taste-discriminative neurons\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on all phasic palatability stimulus-discriminative neurons (M2).\n    Reproduced when the DR ratio exceeds 1 with two-tailed p < 0.05 and the angle test gives\n    p >= 0.05 (the absence part judged on the paper's one-tailed test). Partially reproduced when\n    one part holds.\n- id: figs4a-sucrose-separation\n  statement: The palatability expansion is non-uniform and comes mainly from larger separations\n    between sucrose and the other tastants.\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 3; Figure S4A\n  quote: Pairwise tastant distances revealed that this expansion was non-uniform and was driven\n    primarily by increased separation between sucrose and the remaining tastants\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: Phasic palatability LC-modulated neurons, M5. For each of the six tastant pairs, the\n    stim minus no-stim change in centroid separation divided by the no-stim DR (Methods), tested\n    by M6 permutations with Bonferroni correction for six pairs (p < 0.05 after correction). The\n    distance is open; Figure S4's title says \"along attribute-relevant axes\", so readings (a)\n    distance between centroid scores on each condition's own axis, (b) Euclidean distance between\n    centroids in six-PC space divided by the no-stim pole distance. The tail is open; readings\n    two-tailed (as for DR) and one-tailed. Reproduced under one reading when the three pairs\n    with sucrose have the three largest increases and at least one of them is significant, while\n    no pair without sucrose shows a significant increase.\n- id: fig2h-aversive-shift\n  statement: On the common no-stim palatability axis, phasic LC activation shifts NaCl, citric acid\n    and quinine responses toward the aversive end and leaves sucrose unchanged.\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 3; Figure 2H\n  quote: we projected responses onto a common (no stim derived) axis and found that phasic LC\n    modulation shifted NaCl, citric acid, and quinine responses toward an aversive direction,\n    while leaving sucrose unchanged\n  statistics:\n  - about: stimulation main effect\n    test: two-way ANOVA, Bonferroni post hoc\n    statistic: F(1, 88) = 40.22\n    p: 0.0001\n    p_relation: \"<\"\n    n: 12 trials per condition\n  - about: tastant main effect\n    test: two-way ANOVA\n    statistic: F(3, 88) = 482.7\n    p: 0.0001\n    p_relation: \"<\"\n  - about: tastant x stimulation\n    test: two-way ANOVA\n    statistic: F(3, 88) = 2.824\n    p: 0.0433\n  - about: N, C and Q, stim against no-stim\n    test: Bonferroni post hoc\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: Phasic palatability LC-modulated neurons, M5. All 96 trials projected onto the no-stim\n    palatability axis, centred and scaled by the no-stim midpoint and half pole distance (the\n    Methods name the axis; the centring follows PA_project). The test is open between the legend's\n    two-way ANOVA (its 88 error degrees of freedom fit an ordinary two-way ANOVA on 96 trials) and\n    the Methods' RM two-way ANOVA (tastant x stimulation); both are run. Reproduced when, under one\n    reading, the stimulation effect has p < 0.05, N, C and Q each score lower on stim trials with\n    Bonferroni-corrected p < 0.05, and sucrose does not differ (p >= 0.05).\n- id: figs5a-palatability-dispersion\n  statement: Phasic LC activation does not significantly change dispersion around the palatability\n    axis, though it tends toward expansion (p = 0.074).\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 4; Figure S5A\n  quote: Phasic LC activation did not significantly alter dispersion, though trended toward\n    expansion ( p = 0.074; Figure S5A )\n  statistics:\n  - test: permutation test, two-tailed\n    p: 0.074\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: A claim of absence, judged on the paper's test, the two-tailed permutation test of the\n    dispersion ratio (M5, M6) on the phasic palatability LC-modulated neurons. Reproduced when\n    p >= 0.05 and the ratio exceeds 1; not reproduced when p < 0.05. The ratio and p are reported.\n- id: figs5bc-procrustes-palatability-order\n  statement: Procrustes analysis shows that LC modulation reorganizes the tastant centroids into a\n    configuration more closely aligned with palatability order.\n  source: Results, Phasic LC activation reshapes GC population coding along a palatability axis,\n    paragraph 4; Figures S5B and S5C\n  quote: Procrustes analysis further showed that LC modulation reorganized tastant centroids into\n    a configuration more closely aligned with palatability order\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: Phasic palatability LC-modulated neurons, M5. Centroids of the four tastants in the\n    first three PCs, stim centroids aligned to no-stim centroids by Procrustes (MATLAB procrustes,\n    as in the code, which uses it for display). The paper gives no measure of alignment; readings\n    (a) Kendall tau between the order of the centroids along their first principal direction and\n    S, N, C, Q is higher for stim than for no-stim, or equal to 1 when the no-stim value is lower;\n    (b) the mean distance of the N and C centroids from the S to Q line, relative to the S to Q\n    distance, is smaller for stim. Reproduced when either reading shows stim more aligned; both\n    are reported.\n- id: figs6-bidirectional-mixture-sucrose\n  statement: In the mixture and sucrose-concentration experiments, LC-modulated neurons also\n    include both LC-enhanced and LC-suppressed subtypes.\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 1, and Phasic LC activation modestly expands and rotates GC representations of\n    sucrose concentration, paragraph 1; Figures S6A and S6B\n  quote: 20.6% of mixture-ratio-discriminative neurons were LC-modulated ( Figure S1A ), including\n    both LC-enhanced and LC-suppressed subtypes\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: As in fig2b-bidirectional-consistent, on the phasic mixture and sucrose LC-modulated\n    neurons. Reproduced when each experiment has at least one neuron classed enhanced and one\n    classed suppressed; the shares are reported.\n- id: fig3a-mixture-decoding-unchanged\n  statement: Among LC-modulated mixture-ratio-discriminative neurons, phasic LC activation does not\n    change mixture decoding accuracy.\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 1; Figure 3A\n  quote: Among LC-modulated neurons, mixture-ratio decoding accuracy did not significantly differ\n    between stim and no-stim trials\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: A claim of absence, judged on the paper's test, M3 on the phasic mixture LC-modulated\n    neurons. Reproduced when fewer than three population sizes give p < 0.05.\n- id: fig3b-mixture-correlation-increase\n  statement: Phasic LC activation increases the correlation between neuronal responses and\n    mixture-ratio rank (stimulation main effect p = 0.0144, 123 cells).\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 1; Figure 3B\n  quote: In contrast, LC activation significantly increased the correlation between neuronal\n    responses and mixture-ratio ranking\n  statistics:\n  - about: stimulation main effect\n    test: two-way RM ANOVA\n    statistic: F(1.000, 122.0) = 6.169\n    p: 0.0144\n    n: 123 cells\n  - about: time x stimulation\n    test: two-way RM ANOVA\n    statistic: F(5.128, 625.7) = 1.597\n    p: 0.157\n    n: 123 cells\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M4 on the phasic mixture LC-modulated neurons, ranks in mixture order. Reproduced when\n    the stimulation main effect has p < 0.05 with the stim mean above the no-stim mean.\n- id: fig3cde-mixture-dynamic-range\n  statement: Phasic LC activation increases the dynamic range along the mixture-ratio axis.\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 2; Figures 3C to 3E\n  quote: Phasic LC activation increased the dynamic range along the mixture axis\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on the phasic mixture LC-modulated neurons, axis between the 90:10 and 10:90\n    centroids. Reproduced when the DR ratio exceeds 1 with two-tailed permutation p < 0.05 under\n    one PCA time-point reading.\n- id: fig3e-mixture-axis-rotation\n  statement: Phasic LC activation rotates the mixture-ratio axis.\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 2; Figure 3E\n  quote: LC activation rotated the mixture axis\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on the phasic mixture LC-modulated neurons. Reproduced when the one-tailed\n    permutation p of the axis angle is below 0.05 under one PCA time-point reading.\n- id: figs4b-mixture-pairwise\n  statement: The mixture expansion is non-uniform, driven mainly by larger separations between\n    mixtures with greater compositional differences.\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 2; Figure S4B\n  quote: Pairwise distance analysis showed that this expansion was non-uniform and driven primarily\n    by larger separations between mixtures with greater compositional differences\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: The pairwise method and readings of figs4a-sucrose-separation, on the phasic mixture\n    LC-modulated neurons. Reproduced under one reading when the separation changes increase with\n    the compositional step of the pair (Spearman rho > 0 between step, 1 to 3, and change) and at\n    least one pair two or three steps apart has a significant increase after Bonferroni\n    correction.\n- id: figs3cd-mixture-all-discriminative\n  statement: Mixture-axis stretching and rotation persist in all mixture-ratio-discriminative\n    neurons.\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 2; Figures S3C and S3D\n  quote: Both stretching and axis rotation persisted when analyses were extended to all\n    mixture-ratio-discriminative neurons\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on all phasic mixture stimulus-discriminative neurons. Reproduced when the\n    DR ratio exceeds 1 with two-tailed p < 0.05 and the angle has one-tailed p < 0.05; partially\n    reproduced when one holds.\n- id: figs5d-mixture-dispersion\n  statement: Dispersion around the mixture axis shows a trend toward reduction under phasic LC\n    activation.\n  source: Results, Phasic LC activation stretches and rotates GC representations of mixture ratios,\n    paragraph 2; Figure S5D\n  quote: Dispersion showed a trend toward reduced separation from the mixture axis\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on the phasic mixture LC-modulated neurons. The paper gives no p-value; a\n    trend is read as a dispersion ratio below 1 without p < 0.05. Reproduced when the ratio is\n    below 1 and p >= 0.05; the ratio and p are reported (p < 0.05 with ratio below 1 is reported\n    as stronger than the paper states).\n- id: fig3fg-sucrose-coding-unchanged\n  statement: Among LC-modulated sucrose-concentration-discriminative neurons, phasic LC activation\n    changes neither decoding accuracy nor the response-concentration correlation.\n  source: Results, Phasic LC activation modestly expands and rotates GC representations of sucrose\n    concentration, paragraph 2; Figures 3F and 3G\n  quote: Among LC-modulated neurons, phasic LC activation did not significantly alter decoding\n    accuracy or the correlation between neuronal responses and concentration\n  statistics:\n  - about: correlation, stimulation main effect\n    test: two-way RM ANOVA\n    statistic: F(1.000, 98.0) = 0.7657\n    p: 0.3837\n    n: 99 cells\n  - about: correlation, time x stimulation\n    test: two-way RM ANOVA\n    statistic: F(5.594, 548.3) = 1.111\n    p: 0.3543\n    n: 99 cells\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: A claim of absence, judged on the paper's tests on the phasic sucrose LC-modulated\n    neurons; M3 (reproduced part when fewer than three population sizes give p < 0.05) and M4\n    (reproduced part when neither the stimulation effect nor the interaction has p < 0.05).\n    Reproduced when both parts hold; partially reproduced when one does.\n- id: fig3hij-sucrose-dynamic-range\n  statement: Phasic LC activation increases the dynamic range along the sucrose-concentration axis.\n  source: Results, Phasic LC activation modestly expands and rotates GC representations of sucrose\n    concentration, paragraph 2; Figures 3H to 3J\n  quote: PCA revealed a stimulation dependent increase in dynamic range along the\n    sucrose-concentration axis\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on the phasic sucrose LC-modulated neurons, axis between the 50 and 500 mM\n    centroids. Reproduced when the DR ratio exceeds 1 with two-tailed permutation p < 0.05 under\n    one PCA time-point reading.\n- id: fig3j-sucrose-axis-rotation\n  statement: Phasic LC activation significantly rotates the sucrose-concentration axis.\n  source: Results, Phasic LC activation modestly expands and rotates GC representations of sucrose\n    concentration, paragraph 2; Figure 3J\n  quote: LC modulation also induced a significant rotation of the concentration axis\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on the phasic sucrose LC-modulated neurons. Reproduced when the one-tailed\n    permutation p of the angle is below 0.05 under one PCA time-point reading.\n- id: figs4c-sucrose-pairwise\n  statement: Pairwise distances change only modestly in the sucrose-concentration experiment; only\n    the 250 against 50 mM comparison survives correction.\n  source: Results, Phasic LC activation modestly expands and rotates GC representations of sucrose\n    concentration, paragraph 2; Figure S4C\n  quote: Pairwise distance analysis showed only modest changes, with only the 250 versus 50 mM\n    comparison surviving correction\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: The pairwise method and readings of figs4a-sucrose-separation, on the phasic sucrose\n    LC-modulated neurons. Reproduced under one reading when the 250 against 50 mM pair is the only\n    one of six significant after Bonferroni correction.\n- id: figs3ef-sucrose-all-discriminative\n  statement: In all sucrose-concentration-discriminative neurons the axis rotation persists, but\n    the dynamic-range stretching is no longer significant.\n  source: Results, Phasic LC activation modestly expands and rotates GC representations of sucrose\n    concentration, paragraph 2; Figures S3E and S3F\n  quote: When analyses were extended to all sucrose-concentration-discriminative neurons, axis\n    rotation persisted, whereas dynamic-range stretching was no longer significant\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on all phasic sucrose stimulus-discriminative neurons. Reproduced when the\n    angle has one-tailed p < 0.05 and the DR ratio test gives p >= 0.05 (the absence part judged\n    on the paper's two-tailed test); partially reproduced when one holds.\n- id: figs5gi-sucrose-dispersion\n  statement: Phasic LC activation significantly expands dispersion orthogonal to the concentration\n    axis.\n  source: Results, Phasic LC activation modestly expands and rotates GC representations of sucrose\n    concentration, paragraph 2; Figures S5G to S5I\n  quote: Dispersion showed a significant LC-induced expansion orthogonal to the concentration axis\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M5 and M6 on the phasic sucrose LC-modulated neurons. Reproduced when the dispersion\n    ratio exceeds 1 with two-tailed permutation p < 0.05.\n- id: fig4ehk-modulation-types\n  statement: Basic-taste-discriminative neurons show more scale-shift and less flexible modulation\n    than mixture-ratio- and sucrose-concentration-discriminative neurons (palatability against\n    mixture odds ratio 2.8, against sucrose 2.5, mixture against sucrose 0.89).\n  source: Results, Parsing tuning modulations underlying population-level effects of phasic LC\n    activation, paragraph 1; Figures 4E, 4H, 4K and S7A\n  quote: Across experiments, basic-taste-discriminative neurons showed more scale-shift modulation\n    and less flexible modulation than mixture-ratio- and sucrose-concentration-discriminative\n    neurons\n  statistics:\n  - about: effect of stimulus set on scale-shift against flexible\n    test: logistic regression, likelihood-ratio test\n    statistic: chi2(2) = 37.80\n    p: 6.21e-9\n  - about: palatability against mixture\n    test: Tukey-adjusted Wald test\n    statistic: odds ratio = 2.8\n    p: 0.0001\n    p_relation: \"<\"\n    corrected: Tukey\n  - about: palatability against sucrose\n    test: Tukey-adjusted Wald test\n    statistic: odds ratio = 2.5\n    p: 0.0001\n    p_relation: \"<\"\n    corrected: Tukey\n  - about: mixture against sucrose\n    test: Tukey-adjusted Wald test\n    statistic: odds ratio = 0.89\n    p: 0.86\n    corrected: Tukey\n  expected:\n  - quantity: odds ratio of scale-shift, palatability against mixture\n    value: 2.8\n    tolerance: 0.28\n  - quantity: odds ratio of scale-shift, palatability against sucrose\n    value: 2.5\n    tolerance: 0.25\n  - quantity: odds ratio of scale-shift, mixture against sucrose\n    value: 0.89\n    tolerance: 0.089\n  - quantity: scale-shift neurons, palatability (Figure S7D legend)\n    value: 327\n    tolerance: 33\n    unit: neurons\n  - quantity: flexible neurons, palatability (Figure S7E legend)\n    value: 88\n    tolerance: 9\n    unit: neurons\n  - quantity: scale-shift neurons, mixture (Figure S7F legend)\n    value: 97\n    tolerance: 10\n    unit: neurons\n  - quantity: flexible neurons, mixture (Figure S7G legend)\n    value: 73\n    tolerance: 7\n    unit: neurons\n  - quantity: scale-shift neurons, sucrose (Figure S7H legend)\n    value: 113\n    tolerance: 11\n    unit: neurons\n  - quantity: flexible neurons, sucrose (Figure S7I legend)\n    value: 76\n    tolerance: 8\n    unit: neurons\n  depends_on:\n  - figs1a-phasic-modulated-fraction\n  criterion: M7 on all stimulus-discriminative neurons of each phasic experiment. Logistic\n    regression of type (scale-shift against flexible, modulated neurons only; the legend's odds\n    ratios follow from the S7 counts this way) on stimulus set, likelihood-ratio test, pairwise\n    Wald tests with Tukey correction (Methods). Reproduced when the odds ratios are within\n    tolerance, the likelihood-ratio p < 0.05 and both palatability comparisons have p < 0.05\n    while mixture against sucrose has p >= 0.05; partially reproduced when the direction and\n    significance pattern holds but the values miss tolerance. The Methods and code variants of M7\n    (window, bounds) are reported.\n- id: figs7c-multiplicative-bias\n  statement: Median log multiplicative factors of scale-shift neurons are positive in all three\n    experiments (a bias toward expansion), and lower in the sucrose-concentration than in the\n    mixture experiment (Kruskal-Wallis p = 0.0348).\n  source: Results, LC-mediated gain modulation is structured and attribute specific, paragraph 1;\n    Figure S7C\n  quote: Median log-multiplicative factors were positive across all experiments, indicating an\n    overall bias toward expansion ( Figure S7C ). Multiplicative effects were less expansive in\n    the sucrose-concentration experiment than in the mixture experiment\n  statistics:\n  - about: log multiplicative factor across experiments\n    test: Kruskal-Wallis, Dunn's post hoc\n    statistic: H = 6.716\n    p: 0.0348\n  - about: mixture against sucrose\n    test: Dunn's post hoc\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - fig4ehk-modulation-types\n  criterion: log2(m) of the scale-shift neurons of M7 in each phasic experiment. Reproduced when all\n    three medians exceed 0, a Kruskal-Wallis test across the three experiments gives p < 0.05, and\n    Dunn's test finds mixture above sucrose at p < 0.05.\n- id: figs7b-factors-both-signs\n  statement: Additive and log multiplicative factors of scale-shift neurons take both positive and\n    negative values.\n  source: Results, LC-mediated gain modulation is structured and attribute specific, paragraph 1;\n    Figure S7B\n  quote: Both additive and log-transformed multiplicative factors spanned positive and negative\n    values\n  depends_on:\n  - fig4ehk-modulation-types\n  criterion: Scale-shift neurons of M7 in the phasic palatability experiment (the panel shown).\n    Reproduced when both the additive factors and log2(m) include positive and negative values.\n- id: fig4fil-weight-gain-correlation\n  statement: Log multiplicative factors are not correlated with neurons' absolute axis weights in\n    the palatability experiment, but are negatively correlated in the mixture-ratio and\n    sucrose-concentration experiments, so weaker contributors are expanded and stronger ones\n    compressed.\n  source: Results, LC-mediated gain modulation is structured and attribute specific, paragraph 2;\n    Figures 4F, 4I and 4L\n  quote: No correlation was observed in the palatability experiment ( Figure 4F ), whereas\n    significant negative correlations emerged in the mixture-ratio and sucrose-concentration\n    experiments\n  depends_on:\n  - fig4ehk-modulation-types\n  criterion: M8 in each phasic experiment, Pearson correlation of |axis weight| with log2(m) over\n    scale-shift neurons (code, corr). The legend's r and p values are not in the text read.\n    Reproduced when mixture and sucrose each give r < 0 with p < 0.05, and palatability gives\n    p >= 0.05 (absence, judged on the same test). Partially reproduced when two of the three hold.\n- id: fig4gjm-scale-shift-contribution\n  statement: In scale-shift-modulated neurons, phasic LC activation increases dynamic range in the\n    palatability and mixture-ratio experiments but not in the sucrose-concentration experiment,\n    and rotates no axis.\n  source: Results, Distinct contributions of scale-shift and flexible modulation to LC-induced\n    transformations, paragraph 1; Figures 4G, 4J and 4M\n  quote: Scale-shift modulation increased dynamic range in the palatability and mixture-ratio\n    experiments ( Figures 4G and 4J ), but not in the sucrose-concentration experiment ( Figure 4M\n    ) ... scale-shift modulation did not induce axis rotation in any experiment\n  depends_on:\n  - fig4ehk-modulation-types\n  criterion: M5 and M6 run separately on the scale-shift neurons of M7 in each phasic experiment\n    (the PCA refit on that subset, as \"applied PCA separately\" says). Reproduced when the DR ratio\n    exceeds 1 with two-tailed p < 0.05 for palatability and mixture, the sucrose DR test gives\n    p >= 0.05, and no angle test gives p < 0.05 (the absences judged on the paper's tests).\n    Partially reproduced when at least four of these six results hold.\n- id: fig4gjm-flexible-contribution\n  statement: In flexibly modulated neurons, phasic LC activation rotates the attribute axis in all\n    three experiments and increases dynamic range only in the sucrose-concentration experiment.\n  source: Results, Distinct contributions of scale-shift and flexible modulation to LC-induced\n    transformations, paragraph 2; Figures 4G, 4J and 4M\n  quote: In contrast, flexible modulation induced significant axis rotation across all experiments\n    ... Flexible modulation also increased dynamic range in the sucrose-concentration experiment,\n    but not in the palatability or mixture-ratio experiments\n  depends_on:\n  - fig4ehk-modulation-types\n  criterion: M5 and M6 run separately on the flexible neurons of M7 in each phasic experiment.\n    Reproduced when all three angle tests give one-tailed p < 0.05, the sucrose DR ratio exceeds 1\n    with p < 0.05, and the palatability and mixture DR tests give p >= 0.05. Partially reproduced\n    when at least four of these six results hold.\n- id: figs7di-correlation-by-type\n  statement: Scale-shift modulation increases response-stimulus correlations in the palatability\n    and mixture experiments, while flexible modulation increases them for all three attributes.\n  source: Results, Distinct contributions of scale-shift and flexible modulation to LC-induced\n    transformations, paragraph 2; Figures S7D to S7I\n  quote: Analysis of rank correlations revealed that scale-shift modulation increased\n    response-stimulus correlation in the palatability and mixture experiments ... whereas flexible\n    modulation increased these correlations across all attributes\n  statistics:\n  - about: scale-shift, palatability, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 326.0) = 4.037\n    p: 0.0453\n    n: 327 scale-shift cells\n  - about: scale-shift, palatability, time x stimulation\n    test: two-way RM ANOVA\n    statistic: F(6.240, 2034) = 3.225\n    p: 0.0032\n  - about: flexible, palatability, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 87.0) = 7.444\n    p: 0.0077\n    n: 88 flexible cells\n  - about: flexible, palatability, time x stimulation\n    test: two-way RM ANOVA\n    statistic: F(4.795, 417.2) = 5.090\n    p: 0.0002\n  - about: scale-shift, mixture, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 96.0) = 6.588\n    p: 0.0118\n    n: 97 scale-shift cells\n  - about: flexible, mixture, time x stimulation\n    test: two-way RM ANOVA\n    statistic: F(5.050, 363.6) = 2.422\n    p: 0.0348\n    n: 73 flexible cells\n  - about: flexible, mixture, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 72.0) = 2.091\n    p: 0.1525\n  - about: scale-shift, sucrose, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 112.0) = 0.01902\n    p: 0.8906\n    n: 113 scale-shift cells\n  - about: flexible, sucrose, time x stimulation\n    test: two-way RM ANOVA, Bonferroni post hoc\n    statistic: F(5.128, 384.6) = 2.719\n    p: 0.0188\n    n: 76 flexible cells\n  - about: flexible, sucrose, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 75.0) = 1.203\n    p: 0.2762\n  depends_on:\n  - fig4ehk-modulation-types\n  criterion: M4 on the scale-shift and on the flexible neurons of M7 in each phasic experiment. An\n    increase is read as the legends support it, a stimulation main effect with p < 0.05 and stim\n    above no-stim, or a time x stimulation interaction with p < 0.05 and at least one bin where\n    Bonferroni post hoc tests find stim above no-stim. Reproduced when scale-shift neurons show an\n    increase for palatability and mixture, and flexible neurons for all three attributes; the\n    scale-shift sucrose result is reported. Partially reproduced when four of the five increases\n    hold.\n- id: fig5bc-tonic-ne-release\n  statement: Tonic LC stimulation elicits robust NE release in GC that persists through each\n    stimulation block.\n  source: Results, Tonic LC activation has limited impact on GC taste encoding, paragraph 1;\n    Figures 5B and 5C\n  quote: Validation experiments confirmed that this protocol elicited robust NE release that\n    persisted throughout each stimulation block\n  statistics:\n  - about: stimulation effect on NE fluorescence\n    test: two-way ANOVA, Sidak post hoc\n    statistic: F(2, 282) = 5392\n    p: 0.0001\n    p_relation: \"<\"\n    n: 3 mice, 48 trials per condition\n  criterion: As in fig1ij-phasic-ne-release, on the tonic photometry session, with the same open\n    epoch readings. Reproduced when the stimulation effect has p < 0.0001 and Sidak post hoc tests\n    show stim above no-stim at p < 0.001. If the photometry data are not public, the claim cannot\n    be tested.\n- id: figs1b-tonic-modulated-fraction\n  statement: Tonic LC activation modulates only about 10% of stimulus-discriminative neurons\n    (palatability 9.66%, mixture 9.85%, sucrose 10.14%), about half the phasic share, though more\n    than the 5.02% of tdTomato controls.\n  source: Figure S1B legend; Results, Tonic LC activation has limited impact on GC taste encoding,\n    paragraph 2\n  quote: ChrimsonR mice have more neurons modulated than tdT control (exact binomial tests) ...\n    Palatability, 9.66% vs. 5.02% (***P<0.0001, 95% CI ... Mixture ratio, 9.85% vs. 5.02% (**P<0.01,\n    95% CI ... Sucrose concentration, 10.14% vs. 5.02% (***P<0.0001\n  statistics:\n  - about: palatability, ChrimsonR against tdTomato\n    test: exact binomial test\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 7.87\n      high: 11.7\n      unit: percent\n  - about: mixture ratio, ChrimsonR against tdTomato\n    test: exact binomial test\n    p: 0.01\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 6.59\n      high: 14.01\n      unit: percent\n  - about: sucrose concentration, ChrimsonR against tdTomato\n    test: exact binomial test\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 7.66\n      high: 13.08\n      unit: percent\n  expected:\n  - quantity: LC-modulated share, tonic palatability\n    value: 9.66\n    tolerance: 2.04\n    unit: percent\n  - quantity: LC-modulated share, tonic mixture\n    value: 9.85\n    tolerance: 4.16\n    unit: percent\n  - quantity: LC-modulated share, tonic sucrose\n    value: 10.14\n    tolerance: 2.94\n    unit: percent\n  - quantity: LC-modulated share, tdTomato control, tonic\n    value: 5.02\n    tolerance: 0.5\n    unit: percent\n  - quantity: tonic LC-modulated neurons, palatability (Figure S8 legend)\n    value: 93\n    tolerance: 9\n    unit: neurons\n  - quantity: tonic LC-modulated neurons, mixture (Figure S8 legend)\n    value: 27\n    tolerance: 3\n    unit: neurons\n  - quantity: tonic LC-modulated neurons, sucrose (Figure S8 legend)\n    value: 49\n    tolerance: 5\n    unit: neurons\n  criterion: As in figs1a-phasic-modulated-fraction, on the tonic experiments and the tonic\n    tdTomato control, with stim and no-stim trials as the dataset labels them. Reproduced when the\n    shares and counts are within tolerance (CI-based for the ChrimsonR shares, 10% otherwise) and\n    the binomial tests reach the reported levels.\n- id: figs8-tonic-decoding\n  statement: Tonic LC activation does not change palatability or mixture-ratio decoding but\n    reduces decoding of sucrose concentration.\n  source: Results, Tonic LC activation has limited impact on GC taste encoding, paragraph 2;\n    Figure S8A to S8C\n  quote: Tonic activation did not affect palatability or mixture-ratio decoding but reduced\n    decodability for sucrose concentration\n  statistics:\n  - about: sucrose concentration, stim against no-stim\n    test: permutation test\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - figs1b-tonic-modulated-fraction\n  criterion: M3 on the tonic LC-modulated neurons of each experiment. Reproduced when palatability\n    and mixture have fewer than three population sizes with p < 0.05 (absence on the paper's\n    test) and sucrose has at least three with p < 0.05 and lower stim accuracy. Partially\n    reproduced when two of the three hold.\n- id: figs8-tonic-correlation-unchanged\n  statement: Tonic LC activation does not alter response-stimulus correlations for any taste\n    attribute.\n  source: Results, Tonic LC activation has limited impact on GC taste encoding, paragraph 2;\n    Figure S8A to S8C\n  quote: Tonic activation also did not alter response-stimulus correlations for any taste attribute\n  statistics:\n  - about: palatability, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 92.00) = 0.04783\n    p: 0.8274\n    n: 93 cells\n  - about: mixture, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 26.00) = 1.322\n    p: 0.2607\n    n: 27 cells\n  - about: sucrose, stimulation\n    test: two-way RM ANOVA\n    statistic: F(1.000, 48.00) = 2.533\n    p: 0.118\n    n: 49 cells\n  - about: sucrose, time x stimulation\n    test: two-way RM ANOVA\n    statistic: F(5.910, 283.7) = 2.135\n    p: 0.0505\n  depends_on:\n  - figs1b-tonic-modulated-fraction\n  criterion: A claim of absence, judged on the paper's test, M4 on the tonic LC-modulated neurons\n    of each experiment. The legend reports non-significant stimulation effects, so the test is the\n    stimulation main effect. Reproduced when it has p >= 0.05 in all three experiments; not\n    reproduced when any has p < 0.05. The interaction p-values are reported.\n- id: fig5di-tonic-rotation-no-stretch\n  statement: Under tonic LC activation, PCA of LC-modulated neurons shows axis rotation for all\n    three attributes without a change in dynamic range.\n  source: Results, Tonic LC activation has limited impact on GC taste encoding, paragraph 2;\n    Figures 5D to 5I\n  quote: PCA showed that tonic LC activation produced axis rotation across all attributes without\n    changing dynamic range\n  depends_on:\n  - figs1b-tonic-modulated-fraction\n  criterion: M5 and M6 on the tonic LC-modulated neurons of each experiment. Reproduced when each\n    angle test gives one-tailed p < 0.05 and each DR ratio test gives p >= 0.05 (absence on the\n    paper's two-tailed test). Partially reproduced when at least four of the six results hold.\n- id: figs9-tonic-all-discriminative\n  statement: In all stimulus-discriminative neurons under tonic activation, axis rotation persists\n    for mixture ratio and sucrose concentration but not for palatability, and dynamic range does\n    not stretch.\n  source: Results, Tonic LC activation has limited impact on GC taste encoding, paragraph 2;\n    Figure S9\n  quote: When all stimulus discriminative neurons were included, rotation persisted for mixture\n    ratio and sucrose concentration, but not palatability\n  depends_on:\n  - figs1b-tonic-modulated-fraction\n  criterion: M5 and M6 on all tonic stimulus-discriminative neurons of each experiment. The Figure\n    S9 title says instead that palatability and mixture-ratio axes rotated; the claim follows the\n    Results, and the title's pattern is reported as a variant. Reproduced when mixture and sucrose\n    angles have one-tailed p < 0.05, palatability has p >= 0.05, and no DR ratio test gives\n    p < 0.05. Partially reproduced when at least four of the six results hold.\n- id: figs2-brief-access-palatability\n  statement: In a brief-access test, mice lick the four basic tastants in the order sucrose > NaCl >\n    citric acid > quinine (RM one-way ANOVA, p < 0.0001; 8 mice).\n  source: Results, Phasic LC activation enhances GC palatability correlation without altering\n    tastant separability, paragraph 2; Figure S2\n  quote: A one-way RM ANOVA showed a significant tastant effect, F1.538,10.76= 126.7, P<0.0001.\n    Šídák's post-hoc tests confirmed the palatability order S > N > C > Q\n  statistics:\n  - about: tastant effect on licks\n    test: RM one-way ANOVA, Sidak post hoc\n    statistic: F(1.538, 10.76) = 126.7\n    p: 0.0001\n    p_relation: \"<\"\n    n: 8 mice\n  criterion: Mean lick count per 10-s trial for each mouse and tastant (Methods, Brief-access taste\n    test analysis), RM one-way ANOVA with Sidak post hoc comparisons of adjacent tastants.\n    Reproduced when the tastant effect has p < 0.05 and each adjacent pair (S over N, N over C,\n    C over Q) differs at p < 0.05 in that direction. These lick data are not named in the\n    dandiset's description nor in the Zenodo code deposit; if absent, the claim cannot be tested.\n"
}
```

```
File created successfully at: claims/fan-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/fan-2026.yaml paper/10.1016-j.celrep.2026.117990.txt; grep -n -E "—|rather" claims/fan-2026.yaml; python - <<'E'
import yaml,re
d=yaml.safe_load(open('claims/fan-2026.yaml'))
src=open('claims/fan-2026.yaml').read()
for i,l in enumerate(src.splitlines(),1):
    s=l.split('#')[0] if not l.lstrip().startswith('#') else ''
    if ': ' in s:
        k,_,v=s.partition(': ')
        if ': ' in v and not v.strip().startswith(('"',"'")): print(i,l)
c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes. One more check for ": " on continuation lines of plain scalars.

**Agent calls Bash**

```bash
grep -n -v "^\s*#" claims/fan-2026.yaml | grep -E "^[0-9]+:\s{4,}[^-].*: " | grep -v -E "^[0-9]+:\s+(quantity|value|tolerance|unit|about|test|statistic|p|p_relation|n|corrected|low|high|level|ci): "
```

```
(Bash completed with no output)
```

**Agent**

I wrote `claims/fan-2026.yaml` and did not commit it. The quote checker passes it with 0 problems: every quote and every p-value was found in the text.

**Text read.** The version of record as served by Europe PMC (PMC13663908, open-access JATS): main text, figure legends and STAR Methods. The supplement is NIHMS2212249-supplement-1.pdf, and I read the legends of Figures S1 to S9 from its extracted text. I also read the paper's code: Zenodo doi:10.5281/zenodo.21826182, a snapshot of the GitHub repo at tag cell-reports-2026, commit 050df40. I did not open its `Data/` folder.

**Claims.** There are 41 claims and all 41 have quotes. 16 claims carry statistics, with 54 recorded values in total. 4 claims have expected values (modulated-neuron shares and counts, the 1.55-fold dynamic range, the odds ratios and modulation-type counts). Every claim has a criterion. The shared methods are written once in the opening comment as M1 to M8, each tied to the Methods section or code file it comes from, and the criteria cite them.

**Details the paper leaves open, and the readings named:**
- **PCA time points.** The Methods say "all baseline and 10-s post-delivery time points". Readings are all 151 aligned frames, or the 1 to 4 s baseline plus 0 to 10 s. The code's −1.0 to 4.9 s is a variant.
- **Methods and code disagree on three details.** The Methods are followed and the code's choice is named as a variant:
  - single-trial window: 1.5 to 4.5 s in the Methods, 1.4 to 4.4 s in the code;
  - modulation-type window: 1.5 to 4.5 s in the Methods, 1.0 to 4.5 s in the code;
  - lower bound on the multiplicative factor: 0 in the Methods, 0.1 in the code.
- **Cell selection.** The code combines the discriminative and responsive tests across conditions; a variant requires both in the same condition.
- **Pairwise distances (Figure S4).** The distance is read either along each condition's axis or as Euclidean distance in 6-PC space, and the test as one- or two-tailed. This is not in the code.
- **Common-axis test (Figure 2H).** The legend says two-way ANOVA, and its 88 error degrees of freedom fit that; the Methods say RM two-way ANOVA. Both are named.
- **Photometry epochs.** The paper does not say which 1-s epochs were used, nor why the stimulation factor has 2 degrees of freedom. Two readings are named.
- **Measures fixed here because the paper gives none:**
  - "consistently enhancing or suppressive" and "roughly balanced" (Figure 2B): threshold readings of 100%, 90% or 80% for consistency, and 40–60% or 35–65% for balance;
  - "largely orthogonal" shift (Figure 2E): the angle between the shift and the axes must fall between 60 and 120 degrees;
  - "more closely aligned with palatability order" after Procrustes: two readings;
  - "trend" in mixture dispersion: a ratio below 1 without p < 0.05.
- **A contradiction in the paper.** The Figure S9 title says the palatability and mixture axes rotated; the Results say the mixture and sucrose axes did. The claim follows the Results and reports the title's pattern as a variant.

**Missing from what I could read:**
- There is no main-text PDF, and the supplement PDF could not be rendered here (no PDF tools are installed). So I could not read values printed only inside panels: the permutation p-values, observed ratios and angles (Figures 2G, 3E, 3J, 4G/J/M, 5E/G/I, S3, S5, S9), the pairwise values of Figure S4, and the r and p of Figures 4F/I/L.
- The text of the Figure 4 legend is cut off at "versus log 2."
- The photometry data (Figures 1J, 5C) and the brief-access lick data (Figure S2) are not mentioned in the dataset's description, and the Zenodo code deposit lists only the miniscope files. Those three claims may be untestable.

## End of run

29 turns, 7 minutes, $2.57 at API prices, result: success.
