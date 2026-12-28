# racz-2025 · claims · run 52070351559

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
ls -la paper claims tools schemas; wc paper/*.txt; grep -n '^#' docs/protocol.md; awk '/^## Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
```

```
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
      "required": [
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; grep -n -i 'racz' -r docs papers targets registry 2>/dev/null | head; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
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

**Agent calls Bash**

```bash
head -c 27000 paper/10.1038-s41537-025-00568-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27001 paper/10.1038-s41537-025-00568-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && python3 - "$OLDPWD/paper/10.1038-s41537-025-00568-3.supp-41537_2025_568_MOESM1_ESM.docx" <<'E'
import sys,zipfile,re,html
z=zipfile.ZipFile(sys.argv[1]);print([ (i.filename,i.file_size) for i in z.infolist()])
x=z.read('word/document.xml').decode()
x=re.sub(r'<w:tab/>|</w:tc>','\t',x);x=re.sub(r'</w:p>','\n',x);print(html.unescape(re.sub(r'<[^>]+>','',x)))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/samuelracz/schizophrenia_EI_variability code 2>&1 | tail -5; cd code && git rev-parse HEAD && git ls-files | grep -v -i '\.mat$' | head -100; git ls-files | wc -l
```

Result: not kept, because it reads the paper's text.

```
c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e
LICENSE
README.md
data_ec_mara_avg_256Hz/sch_002_ec_30s.edf
data_ec_mara_avg_256Hz/sch_003_ec_30s.edf
data_ec_mara_avg_256Hz/sch_004_ec_30s.edf
data_ec_mara_avg_256Hz/sch_005_ec_30s.edf
data_ec_mara_avg_256Hz/sch_006_ec_30s.edf
data_ec_mara_avg_256Hz/sch_007_ec_30s.edf
data_ec_mara_avg_256Hz/sch_008_ec_30s.edf
data_ec_mara_avg_256Hz/sch_009_ec_30s.edf
data_ec_mara_avg_256Hz/sch_013_ec_30s.edf
data_ec_mara_avg_256Hz/sch_014_ec_30s.edf
data_ec_mara_avg_256Hz/sch_016_ec_30s.edf
data_ec_mara_avg_256Hz/sch_018_ec_30s.edf
data_ec_mara_avg_256Hz/sch_021_ec_30s.edf
data_ec_mara_avg_256Hz/sch_022_ec_30s.edf
data_ec_mara_avg_256Hz/sch_023_ec_30s.edf
data_ec_mara_avg_256Hz/sch_026_ec_30s.edf
data_ec_mara_avg_256Hz/sch_027_ec_30s.edf
[... 83 more lines not kept]
```

**Agent**

The repository also holds preprocessed EEG, which I will leave unopened. I'll read only the code and README.

**Agent calls Bash**

```bash
cd $TMPDIR/code && git log --format='%H %ad %s' | head; git ls-files | grep -v '\.edf$'; cat README.md; wc -l $(git ls-files | grep '\.m$')
```

```
c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e Wed Feb 19 07:42:14 2025 -0600 Update README.md
09a7376220419d55eba2cc237c0fe101884bf749 Wed Feb 19 07:41:21 2025 -0600 Update README.md
30eccbb846ccd4b70fb3ca3216fc549535365117 Wed Feb 19 07:40:30 2025 -0600 Update README.md
d8c22ac92dcc6acdb9f43e2aec1db5f1dbee7960 Wed Feb 12 16:39:28 2025 -0600 Update script_00_preproc_ec_mara.m
7baa561acd8bfcf7fea599fd3dc0afd6428f178a Tue Feb 11 14:01:27 2025 -0600 Update script_00_preproc_ec_mara.m
cc46f163a18ddc41fa21d2079777712350f540a3 Mon Feb 10 08:06:49 2025 -0600 Update README.md
03a3b47e946649f439524f8c68f0921526bd112d Mon Feb 10 08:05:42 2025 -0600 Update README.md
223bb533dd2fbf72529a75dff0e4c3dab0c22362 Mon Feb 10 08:02:03 2025 -0600 Update README.md
85d9b7fc4a4a0b6ad021c89ab792fce3633f6066 Mon Feb 10 08:01:33 2025 -0600 Update README.md
bfa6dca5b383821011509c75c2c625a7aa4b95f1 Mon Feb 10 07:47:02 2025 -0600 Add files via upload
LICENSE
README.md
data_ec_mara_avg_256Hz_mat/sch_002_ec_30s.mat
figures/fig_1_bimodal_spectra_illustration.png
figures/fig_3_slope_diff.png
figures/fig_4_slope_variance_RSN.png
figures/fig_5_corr_panss_rsn_pos.png
figures/fig_GA_matrices.png
figures/fig_GA_spectra.png
figures/fig_s1_slope_variance_RSN.png
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat script_00*.m script_01*.m functions/func_IRASA_plawfit_multi.m functions/func_map_to_RSN.m functions/func_aggregate_RSNs_batch.m
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% This is a template/example script %
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Make sure to add the recent version of EEGLAB (Delorme & Makeig, 2004) to
% path. Also make sure that the loadcurry plugin is installed.
%
% This script is only illustrating the data pre-processing pipeline, but is
% not intended to be used as is. The code is derived from the history
% script generated by EEGLAB.
%
% The beginning and end positions (in seconds) of the 30-second
% epochs analyzed in Racz et al. (2025) is stored in the Matlab workspace
% 'fnames_times_ec.mat'. In the article, we used a zero-phase Butterworth
% filter of order 4 instead of the standard FIR filter implemented in
% EEGLAB. 
%
% NOTE: in some versions, the processMARA() might crash with options set to
% [0,0,0,0,1] (no visualization, automatic rejection)
% 
% Author: F. Samuel Racz, 2024, The University of Texas at Austin
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat script_02*.m
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% This script first loads, structures and aggregates the outputs of the
% IRASA analysis, then performs the following statistical evaluations:
% - spectrum bimodality (independently for HC and SZ)
% - spectral slope mean over time
% - spectral slope variance over time
% - illustration of global EEG power spectra in HC and SZ
% - correlation analysis between findings and PANSS scores in SZ
% - demographics comparison between HC and SZ
%
% note that that is stored such that the first 30 subjects (sch_002 - 
% sch_050) are SZ patients, the remaining 31 subjects (sch_101 - sch_333)
% are healthy controls.
% 
% Author: F. Samuel Racz, The University of Texas at Austin
% email: [removed: an e-mail address]
% last modified: 02/06/2025
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

addpath(genpath('functions'))
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat functions/func_pairwise_*.m functions/func_corr_RSN_PANSS.m; head -90 functions/func_average_RSN_results_irasa.m; diff functions/func_corr_RSN_PANSS.m functions/func_corr_channel_PANSS.m
```

```
function [ output_table ] = func_pairwise_FDR(input_table, FDR_alpha)

% Function to adjust outcomes to multiple comparisons using the False
% Discovery Rate (FDR) method of Benjamini & Hochberg (1995)
%
% Note: This function expects the input in tabular format where adjusted p 
% and h values are preallocated with zeros. Outcome remains sorted in order
% of significance.
%
% Reference: Benjamini & Hochberg. "Controlling the false discovery rate:
% a practical and powerful approach to multiple testing." Journal of the
% Royal statistical society: series B (Methodological) (1995).
%
% Author: F. Samuel Racz, The University of Texas at Austin
% email: [removed: an e-mail address]
% last modified: 02/06/2025

% number of comaprisons
N = size(input_table,1);

[... 590 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat functions/IRASA/amri_sig_fractal.m functions/IRASA/amri_sig_plawfit.m results_IRASA_ec/readme_tmp.txt script_03*.m; cat functions/func_plot_slope_diff.m | head -70
```

```
%% Separate the spectra of fractal component and oscillatory component from mixed time series
%   amri_sig_fractal()
%
% Usage
%   spec = amri_sig_fractal(sig,srate,...)
% 
% Inputs
%   sig   - a time-series vector. If sig is a matrix, then separate spectra for each column  
%   srate - sampling rate
%
% Outputs
%   spec  - spectrum
%           .freq = a vector of frequency points
%           .srate= sample rate;
%           .mixd = spectrum of mixed time series
%           .frac = spectrum of fractal component
%           .osci = spectrum of oscillatory component
%
% Keywords
%   frange  - [fmin fmax](default [0 srate/4]), the output frequency range.
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'with_inputs\|with_labels' docs/protocol.md; sed -n 215,373p docs/protocol.md; cat papers/datasets/racz-2025.yaml 2>/dev/null; sed -n 1,168p $TMPDIR/code/functions/func_plot_slope_variances.m | grep -v '^ *cb\|FontSize'
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
288:   - The notes of a `with_inputs` claim say which side a difference comes
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
[... 296 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/anderson-2025.yaml",
 "limit": 110
}
```

```
1	# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
2	# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
3	# and 000486.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
8	# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
9	# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
10	# used. The flattened text drops the equations and the Data Availability statement, so both were read
11	# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
12	# the publisher; a value read from a figure by eye is marked as such.
13	#
14	# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
15	# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
16	#
17	# Datasets, from the Data Availability statement. Main Plaid experiments 000888, main Replay
18	# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. It cites version
19	# 0.241014.2127 of each of the four. The analysis
20	# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; cd $TMPDIR/code/figures; python3 -c "
from PIL import Image
for f in ['fig_1_bimodal_spectra_illustration','fig_3_slope_diff','fig_4_slope_variance_RSN','fig_s1_slope_variance_RSN']:
    im=Image.open(f+'.png').convert('RGB'); im.thumbnail((1500,1500)); im.save('../../'+f+'.jpg'); print(im.size)
" || ls -la
```

```
/tmp/claude-1001
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
total 9140
drwxr-xr-x 2 runner runner    4096 Dec 27 07:05 .
drwxr-xr-x 9 runner runner    4096 Dec 27 07:05 ..
-rw-r--r-- 1 runner runner 1339846 Dec 27 07:05 fig_1_bimodal_spectra_illustration.png
-rw-r--r-- 1 runner runner 2044057 Dec 27 07:05 fig_3_slope_diff.png
-rw-r--r-- 1 runner runner 1313076 Dec 27 07:05 fig_4_slope_variance_RSN.png
-rw-r--r-- 1 runner runner  314763 Dec 27 07:05 fig_5_corr_panss_rsn_pos.png
-rw-r--r-- 1 runner runner  410916 Dec 27 07:05 fig_GA_matrices.png
-rw-r--r-- 1 runner runner 2591757 Dec 27 07:05 fig_GA_spectra.png
-rw-r--r-- 1 runner runner 1322108 Dec 27 07:05 fig_s1_slope_variance_RSN.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figures/fig_1_bimodal_spectra_illustration.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figures/fig_3_slope_diff.png"
}
```

Result: no output.

## Prompt

[Image: original 5709x4854, displayed at 2000x1700. Multiply coordinates by 2.85 to map to original image.]

Result: no output.

**Message**

[Image: original 8450x4348, displayed at 2000x1029. Multiply coordinates by 4.22 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figures/fig_4_slope_variance_RSN.png"
}
```

Result: no output.

**Message**

[Image: original 7870x4185, displayed at 2000x1064. Multiply coordinates by 3.94 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figures/fig_s1_slope_variance_RSN.png"
}
```

Result: no output.

**Message**

[Image: original 7870x4185, displayed at 2000x1064. Multiply coordinates by 3.94 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/code && sed -n 1,140p functions/func_plot_spectral_bimodality.m; sed -n 90,229p functions/func_average_RSN_results_irasa.m; python3 -I -c "
import zlib,re
b=open('miscellaneous/ws_55ch_montage.mat','rb').read();i=128
import struct
while i<len(b):
    t,n=struct.unpack('<II',b[i:i+8]); d=zlib.decompress(b[i+8:i+8+n]) if t==15 else b[i+8:i+8+n]; i+=8+n
    out=[]
    for m in re.finditer(rb'\x10\x00([\x01-\x04])\x00(....)|\x10\x00\x00\x00(.)\x00\x00\x00(.{1,24})',d,re.S):
        out.append((m.group(2)[:m.group(1)[0]] if m.group(2) else m.group(4)[:m.group(3)[0]]))
    print(len(out),out)
"
```

```
function [fig1, output_hc, output_sz] = func_plot_spectral_bimodality(struct_hc, struct_sz, chlab1, chlab2, flag_fig)

% Function to illustrate spectral bimodality over two selected channels in
% HC and SZ groups. Channel selection is via channel labels.
%
% Author: F. Samuel Racz, The University of Texas at Austin
% email: [removed: an e-mail address]
% last modified: 02/07/2025

%% variables and constants

spec_hc = struct_hc.spec; %............HC spectra
spec_sz = struct_sz.spec; %............SZ spectra

chlab = struct_hc.chlab; %.............channel labels
ch1 = find(strcmp(chlab,chlab1)); %....channel 1 index
ch2 = find(strcmp(chlab,chlab2)); %....channel 2 index

freq = spec_hc(1).plaw.freq; %.........frequency vector
N = length(freq); %....................# of frequencies
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/racz-2025.yaml <<'EOF'
# Claims for Racz et al. (2025), "Reduced temporal variability of cortical excitation/inhibition ratio
# in schizophrenia", Schizophrenia 11, 20, doi:10.1038/s41537-025-00568-3, tested on Zenodo 14808296.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published open access article as served by Europe PMC (PMC11836122, JATS XML
# flattened), with main text, Table 1, legends and Methods, and its supplement
# (41537_2025_568_MOESM1_ESM.docx, the IRASA theory and Figure S1). There is no PDF under paper/.
# Figures 1, 3, 4 and S1 were viewed as the image files of those figures in the paper's own code
# repository (figures/). A value or count read from an image is marked as such.
#
# Seen of the dataset: its title and its description on the archive. No file list, file or data.
#
# Dataset. The Data availability statement cites https://zenodo.org/records/14808296
# (10.5281/zenodo.14808295), raw EEG with demographic and clinical information.
#
# Data the paper used. 38 patients with schizophrenia (SZ) and 39 healthy controls (HC) enrolled; 8 of
# each excluded for low data quality, leaving 30 SZ and 31 HC. One resting-state recording each, eyes
# closed, two minutes, 64-channel Neuroscan at 1000 Hz, 10-10 locations, linked mastoid reference.
# Also age, sex, years in education, and for SZ illness duration, chlorpromazine (CPZ) equivalent dose
# and PANSS total, general, negative and positive scores. One 30 s clean epoch per participant and 55
# channels are analyzed.
#
# Code read. github.com/samuelracz/schizophrenia_EI_variability at commit
# c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e (cited below as "code"). script_00_preproc_ec_mara.m is a
# preprocessing template that says it is "not intended to be used as is"; script_01 runs IRASA;
# script_02 the statistics; script_03 the figures; functions/ holds the helpers and the IRASA toolbox.
# The channel labels in miscellaneous/ws_55ch_montage.mat were read, to turn the code's channel numbers
# into names. The repository also holds the preprocessed 30 s EEG of the 61 participants (.edf and
# .mat), a demographics table, saved correlations and miscellaneous/fnames_times_ec.mat. None of these
# was opened.
#
# SHARED METHODS, cited in the criteria by letter.
#
# (S) Sample and epoch. The 61 participants of the final sample and the start and stop, in seconds, of
#   each one's 30 s epoch. The Methods say the epoch was picked at random from the segments two
#   investigators marked clean, so the text alone does not fix it; the README and script_00 say that the
#   participants and epochs are listed in miscellaneous/fnames_times_ec.mat, and that list is followed.
#   According to script_02, sch_002 to sch_050 are SZ and sch_101 to sch_333 are HC.
#
# (P) Preprocessing. Methods, EEG recording, quality control and pre-processing. Keep 55 channels (AF7,
#   AF8, AFz, F1, F2, TP7, TP8, M1 and M2 removed; the list is in script_00). Downsample to 256 Hz,
#   band-pass 0.5 to 100 Hz with a 4th order zero-phase Butterworth filter, notch at 50, 100 and 150 Hz,
#   ICA, rejection of components by MARA with default settings, then common average reference.
#   Details the Methods leave open.
#   - Filter order. "4th order zero-phase" can mean (a) a 4th order design run forward and backward, or
#     (b) a design whose forward and backward passes together give order 4. Neither the text nor the
#     code settles it (script_00 uses EEGLAB's FIR filter and says the article did not). Both are run.
#   - Notch filters. The code's stop bands are followed, 49.5 to 50.5 and 99.5 to 100.5 Hz. The 150 Hz
#     notch lies above the 128 Hz Nyquist limit after downsampling and cannot act.
#   - ICA algorithm. The code's is followed, extended Infomax (pop_runica, 'extended', 1). The random
#     start is not given; use a fixed seed, and show whether other seeds change an outcome.
#   - Order of steps. The template high-pass filters before downsampling; the Methods are followed.
#   - EEGLAB is version 2020.0 in Code availability and 2021.0 in the template.
#   The preprocessed EEG in the repository is the authors' own output of this step. The paper relies on
#   it (Code availability), so it can be used, pinned to the commit, to tell a difference in
#   preprocessing from a difference in the finding. Results from it are shown apart from those from the
#   dataset's raw EEG.
#
# (I) Spectral slopes. Methods, Data analysis, with script_01 and functions/IRASA. The 30 s epoch is cut
#   into 12 windows of 8 s in steps of 2 s. IRASA is run on each window and channel with h from 1.1 to
#   2.6 in steps of 0.1 and frequency resolution 0.0625 Hz. From amri_sig_fractal.m, linear detrending,
#   15 overlapping sub-segments of 1024 samples (the largest power of 2 within 90% of the window), a
#   Hann taper, a 4096-point FFT, a low-pass filter before downsampling, the geometric mean of the
#   spectra at h and 1/h, and the median over h. The slope beta is minus the slope of an ordinary least
#   squares line of log fractal power on log frequency, over 1 to 4 Hz (beta_lo), 20 to 45 Hz (beta_hi)
#   and 1 to 45 Hz (beta_bb). The code first interpolates log power onto points evenly spaced in log
#   frequency (amri_sig_plawfit.m); the Methods do not mention it, so the code is followed, and the fit
#   without interpolation is a variant. A larger beta is a steeper spectrum.
#
# (N) Networks. Methods, Data analysis, and Figure 2; channels from func_map_to_RSN.m.
#   VN (12) P7 P8 PO7 PO5 PO3 POZ PO4 PO6 PO8 O1 OZ O2. SM (10) C5 C3 C1 CZ C2 C4 C6 CP1 CPZ CP2.
#   DA (9) CP3 CP4 P5 P3 P1 PZ P2 P4 P6. VAL (12) F7 F8 FT7 FC5 FC1 FC2 FC6 FT8 T7 T8 CP5 CP6.
#   FP (6) F5 F3 F4 F6 FC3 FC4. DMN (6) FP1 FPZ FP2 AF3 AF4 FZ.
#   Beta is averaged over a network's channels in each window; then mu is the mean and sigma the
#   standard deviation over the 12 windows (n - 1 in the denominator, the default of std in script_02).
#
# (G) Group tests. Methods, Statistical analysis, with func_pairwise_RSN_stat.m. If the Lilliefors test
#   (alpha 0.05, the default in the code) rejects normality in either group, a two-sided Mann-Whitney U
#   test, reported with medians; otherwise a two-sided two-sample t-test with pooled variance (59
#   degrees of freedom), reported with means. HC comes first, so a positive statistic is HC above SZ.
#
# (F) FDR. Methods, Benjamini and Hochberg at 0.05. The family is the 6 networks, or the 55 channels, of
#   one measure in one frequency range (script_02). The code (func_pairwise_FDR.m) stops at the first
#   ordered p with p*N/rank of 0.05 or more, which can reject fewer tests than the Benjamini-Hochberg
#   step-up procedure. The Methods' procedure is the main result and the code's is the variant.
schema_version: 2
paper: doi:10.1038/s41537-025-00568-3
claims:
- id: table1-groups-matched
  statement: The 30 SZ patients and 31 HC participants of the final sample do not differ in age, in
    the proportion of women and men, or in years of education.
  source: Materials and methods, Participants and clinical measures, paragraph 1; Table 1
  quote: There were no statistical differences between the two groups in terms of age, proportion of
    female/male individuals or years spent in education.
  statistics:
  - about: sex, SZ against HC
    test: chi-square test
    statistic: chi2 = 0.1773
    p: 0.6737
    n: 30 SZ (11 F, 19 M) and 31 HC (13 F, 18 M)
  - about: age, SZ against HC
    test: two-sample t-test (named in the code; Table 1 gives t)
    statistic: t = -0.0008
    p: 0.9993
    n: 30 SZ and 31 HC
  - about: years in education, SZ against HC
    test: Mann-Whitney U test (named in the code; Table 1 gives z)
    statistic: z = 1.0439
    p: 0.2965
    n: 30 SZ and 31 HC
  expected:
  - quantity: women in the SZ group
    value: 11
    tolerance: 0
  - quantity: women in the HC group
    value: 13
    tolerance: 0
  - quantity: mean age, SZ
    value: 33.07
    tolerance: 3.31
    unit: years
  - quantity: mean age, HC
    value: 33.06
    tolerance: 3.31
    unit: years
  - quantity: median years in education, SZ
    value: 16
    tolerance: 1.6
    unit: years
  - quantity: median years in education, HC
    value: 16
    tolerance: 1.6
    unit: years
  criterion: A claim of absence, on the participants of (S). Sex by a chi-square test on the 2 by 2 table
    without continuity correction (script_02), age and years in education by (G), each at p < 0.05
    without correction, as Table 1 reports unadjusted p-values. Reproduced when none of the three is
    significant and the expected values are met. Not reproduced when any is significant. The sex counts
    are exact, so their tolerance is zero.
- id: table1-clinical-characteristics
  statement: The SZ group had a mean illness duration of 8.17 years, a mean CPZ equivalent dose of
    394.16, and mean PANSS scores of 60.63 (total), 30.10 (general), 15.90 (negative) and 14.63
    (positive).
  source: Table 1
  inferred: Numbers from Table 1; no sentence states them.
  expected:
  - quantity: mean illness duration
    value: 8.17
    tolerance: 0.82
    unit: years
  - quantity: mean CPZ equivalent dose
    value: 394.16
    tolerance: 39.4
  - quantity: mean PANSS total score
    value: 60.63
    tolerance: 6.06
  - quantity: mean PANSS general subscore
    value: 30.1
    tolerance: 3.01
  - quantity: mean PANSS negative subscore
    value: 15.9
    tolerance: 1.59
  - quantity: mean PANSS positive subscore
    value: 14.63
    tolerance: 1.46
  criterion: Means over the 30 SZ patients of (S). The tolerance is 10% and not the standard deviation
    Table 1 gives, which describes the spread between patients and not the uncertainty of the mean. The
    standard deviations (8.57, 346.01, 17.74, 9.05, 5.70 and 5.12) are shown beside those found.
- id: methods-rejected-components
  statement: MARA removed on average 26.55 of the independent components per participant (about 48%),
    24.94 in HC and 28.37 in SZ, with no difference between the groups.
  source: Materials and methods, EEG recording, quality control and pre-processing, paragraph 2
  quote: In the total study cohort, the average number of removed components was 26.55 ± 10.16 (~48.27%),
    while 24.94 ± 10.78 for the HC and 28.37 ± 9.25 for the SZ groups individually. ... There was no
    statistical difference between the number of rejected components between the HC and SZ groups
  statistics:
  - test: two-sample t-test
    p: 0.1804
    n: 31 HC and 30 SZ
  expected:
  - quantity: mean number of removed components, all participants
    value: 26.55
    tolerance: 2.66
  - quantity: mean number of removed components, HC
    value: 24.94
    tolerance: 2.49
  - quantity: mean number of removed components, SZ
    value: 28.37
    tolerance: 2.84
  criterion: Components rejected by MARA in (P), out of 55 per participant, on the epochs of (S).
    Reproduced when a two-sided two-sample t-test between the groups gives p of 0.05 or more and the
    three means are within tolerance; partially reproduced when the test agrees and a mean does not; not
    reproduced when the test is significant. The tolerance is 10%, as the stated spread is that between
    participants. The rejections need MARA itself; another classifier does not test this claim.
- id: fig1-representative-slopes
  statement: In the group-averaged fractal spectra of both groups, the low- and high-range slopes are
    roughly equal at F5, while at P3 the spectrum is steeper in the high range than in the low range.
  source: Figure 1 and its legend
  quote: In both groups low- and high-range slopes are roughly equal over F5 region, while the spectrum
    appears steeper in high- compared to low-range over P3.
  expected:
  - quantity: beta_lo at F5, HC (printed in the Figure 1 image)
    value: 1.26
    tolerance: 0.126
  - quantity: beta_hi at F5, HC (printed in the Figure 1 image)
    value: 1.32
    tolerance: 0.132
  - quantity: beta_lo at P3, HC (printed in the Figure 1 image)
    value: 0.91
    tolerance: 0.091
  - quantity: beta_hi at P3, HC (printed in the Figure 1 image)
    value: 1.85
    tolerance: 0.185
  - quantity: beta_lo at F5, SZ (printed in the Figure 1 image)
    value: 1.12
    tolerance: 0.112
  - quantity: beta_hi at F5, SZ (printed in the Figure 1 image)
    value: 1.11
    tolerance: 0.111
  - quantity: beta_lo at P3, SZ (printed in the Figure 1 image)
    value: 0.91
    tolerance: 0.091
  - quantity: beta_hi at P3, SZ (printed in the Figure 1 image)
    value: 1.57
    tolerance: 0.157
  criterion: As func_plot_spectral_bimodality.m does. The fractal power spectra of (I) are averaged over
    the 12 windows of each participant and then over the participants of a group, without log transform,
    and one line is fitted to the log of that average in each range, without the interpolation of (I).
    "Roughly equal" has no threshold in the paper; the test it applies to the same contrast per
    channel is that of Figure 3, so it is used here. The pattern holds when, in both groups, that test
    (criterion of fig3-bimodality-hc) is significant with beta_hi above beta_lo at P3 and not
    significant at F5, as the asterisks of Figure 3 show. Reproduced when the pattern holds and the
    eight slopes are within tolerance; partially reproduced when only the pattern holds.
- id: fig3-bimodality-hc
  statement: In HC, the time-averaged spectral slope is steeper in the high range (20 to 45 Hz) than in
    the low range (1 to 4 Hz) at 36 of the 55 channels.
  source: Results, Bimodality of power spectra; Figure 3, upper row
  quote: Precisely, μ ( β hi ) was higher than μ ( β lo ) over 36 and 35 out of 55 cortical locations in
    the HC and SZ groups, respectively.
  expected:
    quantity: channels with mu(beta_hi) significantly above mu(beta_lo), HC
    value: 36
    tolerance: 3.6
    unit: channels of 55
  criterion: Per channel, mu of beta_lo and beta_hi over the 12 windows of (I), compared over the 31 HC
    with a two-sided paired t-test, or a Wilcoxon signed rank test when the Lilliefors test rejects
    normality of either variable (Methods, Statistical analysis; func_pairwise_bimodal_stat.m tests the
    two variables and not their difference). FDR as in (F) over the 55 channels. The sentence does not
    say whether its count needs significance. The legend's asterisks mark significant channels, and
    36 of them were counted in the upper right map of the Figure 3 image, so the count is of
    channels significant after FDR with mu(beta_hi) above mu(beta_lo). The count of channels where
    mu(beta_hi) is higher, whether significant or not, is shown as a variant.
- id: fig3-bimodality-sz
  statement: In SZ, the time-averaged spectral slope is steeper in the high range than in the low range
    at 35 of the 55 channels.
  source: Results, Bimodality of power spectra; Figure 3, lower row
  quote: Precisely, μ ( β hi ) was higher than μ ( β lo ) over 36 and 35 out of 55 cortical locations in
    the HC and SZ groups, respectively.
  expected:
    quantity: channels with mu(beta_hi) significantly above mu(beta_lo), SZ
    value: 35
    tolerance: 3.5
    unit: channels of 55
  criterion: As for fig3-bimodality-hc, over the 30 SZ patients. 35 asterisks were counted in the lower
    right map of the Figure 3 image.
- id: fig3-bimodality-topography
  statement: The difference between the high- and low-range slopes is most prominent over
    parieto-occipital and central regions, while spectra over temporal and frontal regions are closer to
    unimodal.
  source: Results, Bimodality of power spectra; Figure 3, right column
  quote: This bimodality could be observed most prominently over parieto-occipital and central regions,
    while EEG spectra over temporal-frontal brain regions were found ... unimodal
  depends_on:
  - fig3-bimodality-hc
  - fig3-bimodality-sz
  criterion: The paper reads this from the maps of Figure 3 and gives no test and no list of channels per
    region. The measures are the figure's own, the channels significant in fig3-bimodality-hc and
    fig3-bimodality-sz and the difference mu(beta_hi) - mu(beta_lo) of the group's mean (or
    median, where the Wilcoxon test is used). Regions are read from the 10-10 labels, parieto-occipital
    as the P, PO and O channels, central as the C and CP channels, and temporal-frontal as (a) the FP,
    AF, F, FT and T channels or (b) the same with the FC channels. Reproduced when, in both groups and
    under both readings, the fraction of significant channels and the average difference are
    each higher in the parieto-occipital and in the central region than in the temporal-frontal region.
    Partially reproduced when this holds for the parieto-occipital region only, or in one group only.
- id: mean-slopes-no-group-difference
  statement: The time-averaged spectral slopes do not differ between HC and SZ in the low or the high
    frequency range after FDR adjustment.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1
  quote: We did not find any differences between HC and SZ in the mean spectral slopes in either frequency
    regimes following FDR-adjustment
  criterion: A claim of absence. mu(beta_lo) and mu(beta_hi) of the 6 networks (I, N), tested by (G) with
    FDR (F). Reproduced when no network differs in either range at an adjusted p below 0.05; not
    reproduced when any does. The network level is the paper's, as the Methods define the participants'
    indices "RSN-wise". script_02 runs the same test on the 55 channels and calls it exploratory; it
    is shown as a variant. Group values, statistics and unadjusted p-values are given for all.
- id: broadband-no-group-difference
  statement: The slope fitted over the whole 1 to 45 Hz range does not differ between HC and SZ.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1
  quote: Note that also no significant between-group differences were found for β bb at all.
  criterion: A claim of absence. mu(beta_bb) and sigma(beta_bb) of the 6 networks (I, N), tested by (G)
    with FDR (F). Reproduced when no network differs in either measure at an adjusted p below 0.05; not
    reproduced when any does. "At all" could mean before adjustment too, but the Methods adjust all
    variables, so the adjusted test decides and the unadjusted p-values are shown. The 55-channel test
    is a variant, as for mean-slopes-no-group-difference.
- id: fig4-da-variability-reduced
  statement: The temporal variability of the high-range slope, sigma(beta_hi), is lower in SZ than in HC in
    the dorsal attention network, the one network where the difference is significant after FDR
    adjustment.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1;
    Figure 4, lower panel
  quote: RSN-wise statistical analysis confirmed significantly lower σ ( β hi ) in SZ in the DA network
    (mean 0.1264 vs. 0.0955, t 59 = 2.7353, p = 0.0082)
  statistics:
  - test: two-sample t-test
    statistic: t(59) = 2.7353
    p: 0.0082
    n: 31 HC and 30 SZ
  expected:
  - quantity: mean sigma(beta_hi) in DA, HC
    value: 0.1264
    tolerance: 0.0126
  - quantity: mean sigma(beta_hi) in DA, SZ
    value: 0.0955
    tolerance: 0.0096
  criterion: sigma(beta_hi) of the DA network (I, N), HC against SZ by (G), with FDR (F) over the 6
    networks. The printed p is unadjusted; significance is judged on the adjusted one, as in the
    Figure 4 legend. Reproduced when SZ is lower with an adjusted p below 0.05 and both means are
    within tolerance. Partially reproduced when SZ is significantly lower after adjustment but a mean is
    out of tolerance, or when SZ is lower with only the unadjusted p below 0.05. Otherwise not
    reproduced. Whether DA is the only significant network is judged in the claims on the others.
- id: fig4-vn-tendency
  statement: In the visual network sigma(beta_hi) tends to be lower in SZ than in HC, a difference that
    does not survive FDR adjustment.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1;
    Figure 4, lower panel
  quote: this difference was exhibited as a tendency for VN (mean 0.1299 vs. 0.1004, t 59 = 2.3317, p =
    0.0232, non-significant after FDR-adjustment)
  statistics:
  - test: two-sample t-test
    statistic: t(59) = 2.3317
    p: 0.0232
    n: 31 HC and 30 SZ
  expected:
  - quantity: mean sigma(beta_hi) in VN, HC
    value: 0.1299
    tolerance: 0.013
  - quantity: mean sigma(beta_hi) in VN, SZ
    value: 0.1004
    tolerance: 0.01
  criterion: As for fig4-da-variability-reduced, in VN. The tendency is a difference with an unadjusted p
    below 0.05 and an adjusted p of 0.05 or more (Figure 4 legend, dotted lines). Reproduced when SZ is
    lower with such a p and both means are within tolerance; partially reproduced when SZ is lower with
    an unadjusted p below 0.05 but a mean is out of tolerance or the difference also survives
    adjustment; otherwise not reproduced.
- id: fig4-sm-tendency
  statement: In the somatomotor network sigma(beta_hi) tends to be lower in SZ than in HC, a difference
    that does not survive FDR adjustment.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1;
    Figure 4, lower panel
  quote: and SM(median 0.0947 vs. 0.0728, Z = 2.0557, p = 0.0398, non-significant after FDR-adjustment)
  statistics:
  - test: Mann-Whitney U test
    statistic: Z = 2.0557
    p: 0.0398
    n: 31 HC and 30 SZ
  expected:
  - quantity: median sigma(beta_hi) in SM, HC
    value: 0.0947
    tolerance: 0.0095
  - quantity: median sigma(beta_hi) in SM, SZ
    value: 0.0728
    tolerance: 0.0073
  criterion: As for fig4-vn-tendency, in SM, with medians. If the Lilliefors test selects the t-test here,
    the Mann-Whitney test the paper reports is shown too.
- id: fig4-val-fp-dmn-not-significant
  statement: In the combined ventral attention and limbic, the frontoparietal and the default mode
    networks sigma(beta_hi) is also lower in SZ than in HC, but not significantly.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1;
    Figure 4, lower panel
  quote: The same pattern was also exhibited by the rest of the RSNs, namely, VAL (median 0.1047 vs. 0.0864,
    Z = 1.5797, p = 0.1142, non-significant), FP (mean 0.1297 vs. 0.1064, t 59 = 1.6672, p = 0.1008,
    non-significant) and DMN (mean 0.1398 vs. 0.1134, t 59 = 1.9373, p = 0.0575, non-significant),
    although not reaching statistical significance.
  statistics:
  - about: VAL, HC against SZ
    test: Mann-Whitney U test
    statistic: Z = 1.5797
    p: 0.1142
    n: 31 HC and 30 SZ
  - about: FP, HC against SZ
    test: two-sample t-test
    statistic: t(59) = 1.6672
    p: 0.1008
    n: 31 HC and 30 SZ
  - about: DMN, HC against SZ
    test: two-sample t-test
    statistic: t(59) = 1.9373
    p: 0.0575
    n: 31 HC and 30 SZ
  expected:
  - quantity: median sigma(beta_hi) in VAL, HC
    value: 0.1047
    tolerance: 0.0105
  - quantity: median sigma(beta_hi) in VAL, SZ
    value: 0.0864
    tolerance: 0.0086
  - quantity: mean sigma(beta_hi) in FP, HC
    value: 0.1297
    tolerance: 0.013
  - quantity: mean sigma(beta_hi) in FP, SZ
    value: 0.1064
    tolerance: 0.0106
  - quantity: mean sigma(beta_hi) in DMN, HC
    value: 0.1398
    tolerance: 0.014
  - quantity: mean sigma(beta_hi) in DMN, SZ
    value: 0.1134
    tolerance: 0.0113
  criterion: As for fig4-da-variability-reduced, in VAL, FP and DMN. Reproduced when, in all three, SZ is
    lower, the test selected by (G) gives an unadjusted p of 0.05 or more, and the values are within
    tolerance. Partially reproduced when SZ is lower and not significant in all three but a value is out
    of tolerance. Not reproduced when SZ is not lower in one of them, or one differs significantly.
- id: fig4-topography
  statement: Across the scalp sigma(beta_hi) is generally lower in SZ than in HC, most clearly over the
    parieto-occipital cortex and with another cluster over the left frontal lobe.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1;
    Figure 4, upper panels
  quote: However, in terms of temporal variability, σ ( β hi ) was found generally reduced in the SZ
    population (Fig. 4 ). This difference was most apparent over the parieto-occipital cortex, with
    another cluster over the left frontal lobe.
  criterion: The paper reads this from the two maps and gives no test and no list of channels. The measure
    is the maps' own (func_plot_slope_variances.m), sigma(beta_hi) per channel (I), as the group mean, or
    the group median where (G) selects the Mann-Whitney test, and here its difference HC - SZ.
    Regions are read from the 10-10 labels, parieto-occipital as the P, PO and O channels, and left
    frontal as (a) FP1, AF3, F7, F5 and F3 or (b) the same with FC5, FC3 and FC1. Reproduced when the
    difference is positive at more than half of the 55 channels, and its average over the
    parieto-occipital channels, and over the left frontal channels under both readings, is higher than
    over the channels in neither region. Partially reproduced when the first part holds and only one of
    the two regions stands out. The channel-wise tests with FDR (script_02, which calls them exploratory;
    not marked in Figure 4) are shown.
- id: figs1-low-range-variability-no-difference
  statement: The temporal variability of the low-range slope, sigma(beta_lo), does not differ between HC and
    SZ.
  source: Results, Reduced temporal variance of high-range spectral slope in Schizophrenia, paragraph 1;
    Supplementary Figure S1
  quote: In comparison, no significant between-group differences were identified for β lo either in terms of
    mean or temporal variability (see Supplementary Fig. S1 for the latter).
  criterion: A claim of absence. sigma(beta_lo) of the 6 networks (I, N), tested by (G) with FDR (F).
    Reproduced when no network differs at an adjusted p below 0.05; not reproduced when any does. Group
    values, statistics and unadjusted p-values are given, and the 55-channel test is a variant. The mean
    of beta_lo, which the sentence also names, is judged in mean-slopes-no-group-difference.
- id: fig5-da-variability-panss-positive
  statement: In SZ, sigma(beta_hi) in the dorsal attention network is negatively correlated with the
    positive PANSS score after adjusting both for age, sex, education, illness duration and CPZ dose.
  source: Results, Correlations with clinical symptom scores; Figure 5
  quote: An anticorrelated relationship between σ ( β hi ) of DA and positive PANSS scores could be
    identified; however, assumptions of OLS regression were not satisfied (normality of the residuals in
    particular) and thus we characterized this relationship via Spearman correlation coefficient ( r =
    –0.3989, p = 0.0298) after adjusting for confounding variables (Fig. 5 ).
  statistics:
  - test: Spearman correlation
    statistic: r = -0.3989
    p: 0.0298
    corrected: none (stated as exploratory)
    n: 30 SZ
  depends_on:
  - fig4-da-variability-reduced
  expected:
    quantity: Spearman correlation of adjusted sigma(beta_hi) in DA with adjusted positive PANSS score
    value: -0.3989
    tolerance: 0.0399
  criterion: Over the 30 SZ patients. sigma(beta_hi) in DA (I, N) and the positive PANSS score are each
    regressed on age, sex, years in education, illness duration and CPZ dose, with an intercept, in one
    multiple linear regression each, and the raw residuals are correlated (Methods, Statistical analysis;
    func_corr_RSN_PANSS.m), two-sided, without correction. The Spearman coefficient the paper reports
    decides. The code selects Spearman when the Lilliefors test rejects normality of either set of
    residuals and Pearson otherwise; the result of that rule and the Pearson coefficient are shown.
    Reproduced when the coefficient is within tolerance with p < 0.05; partially reproduced when it is
    negative with p < 0.05 but out of tolerance; otherwise not reproduced. The test is run whether or not
    the DA group difference is found, as the paper names the network.
EOF
python tools/claims_check.py claims/racz-2025.yaml paper/10.1038-s41537-025-00568-3.txt
grep -n -i '—\|\brather\b' claims/racz-2025.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/racz-2025.yaml'))['claims']
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/racz-2025.yaml` with 16 claims, and the quote checker reports 0 problems. Nothing was committed.

**Text read**
- I read the published open access article as served by Europe PMC (PMC11836122), including the Methods, legends and Table 1. No PDF was supplied.
- I read the supplement, which holds the theory of the spectral method (IRASA) and Figure S1.
- I read the paper's code at commit `c8acc84`, and viewed Figures 1, 3, 4 and S1 as images in that repository.
- The same repository holds preprocessed EEG, a demographics table, saved correlations and the epoch list. I opened none of these. From the dataset I saw only its title and description.

**Claims**

| | Count |
|---|---|
| Claims | 16 |
| With a quote | 15 (the Table 1 clinical means are marked `inferred`) |
| With statistics | 7 (11 p-values) |
| With expected values | 11 |
| With a criterion | 16 |

**Details left open, and the readings named**
- **Filter order:** "4th order zero-phase" can mean a 4th order design run both ways, or order 4 in total. Both are to be run.
- **ICA random start:** it is not given, so the file asks for a fixed seed and a check with other seeds.
- **Region boundaries (Figures 3 and 4):** the paper lists no channels per region. The FC channels are counted as frontal in one reading and not in the other. The rules for "most prominent" are mine, built on the figures' own measures.
- **"Roughly equal" slopes (Figure 1):** no threshold is given, so the paper's own per-channel test from Figure 3 is used.

**Settled from the code or figures**
- **Epochs:** the text says each 30 s epoch was chosen at random. The code's README says the participants and epoch times are in `miscellaneous/fnames_times_ec.mat`, so the raw-data claims need that file or the same times in the dataset.
- **Code only:** the notch widths, ICA algorithm, channel-to-network map and slope-fit interpolation come from the code.
- **36 and 35 channels:** the sentence does not say whether these counts need significance. The asterisks I counted in Figure 3 match both numbers, so significant channels are counted.
- **FDR:** the code's version can reject fewer tests than the Benjamini-Hochberg procedure in the Methods. The Methods version decides, and the code's is a variant.

**Missing from the paper**
- There are no values or p-values for the "no difference" results on mean, broadband and low-range slopes. Those claims are judged on the paper's test alone.
- There is no test for either scalp-map claim.

## End of run

29 turns, 3 minutes, $1.66 at API prices, result: success.
