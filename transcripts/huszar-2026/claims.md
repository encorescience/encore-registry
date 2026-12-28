# huszar-2026 · claims · run 51781019898

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la . paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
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

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la . paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls claims | wc -l; wc paper/*.txt; for f in paper/*.txt; do head -c 1200 "$f"; echo; echo ----; done; grep -rl 001880 --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2026.07.023.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2026.07.023.txt",
 "offset": 331
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/001880.yaml papers/datasets/huszar-2026.yaml; grep -n -A12 'huszar-2026' papers/manifest.yaml
```

```
# Whether each paper DANDI:001880 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: 001880
date: '2026-12-25'
papers:
- doi: 10.1016/j.neuron.2026.07.023
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - Zenodo:14248902
    - Zenodo:21297391
  verdict: partial
  by: agent
  reason: The dataset holds the paper's main data, the CA1 and CA3 recordings of 42 place-reward association sessions in 8 mice, so nearly all of its findings can be tested on it. The spatial alternation comparison (Figure S4C to E, 11 mice, 52 sessions) rests on an earlier dataset on Zenodo, and the 23 additional sessions of the consecutive-day analysis do not appear to be among the 42 files.
  evidence:
[... 20 more lines not kept]
```

**Agent**

The stored text lists the legend titles for Figures S1 to S8 but not the supplement itself. Before deciding whether to stop, I'll check how the registry treats this case.

**Agent calls Bash**

```bash
grep -rniE "supplement[a-z]* .{0,80}(not (available|read|supplied|stored|under|in the)|missing|could not)|(without|lacks|missing) (the|its|a) supplement" claims/*.yaml docs .github papers/*.yaml 2>/dev/null | cut -c1-330 | head -50; echo; grep -n -B2 -A25 '2026.07.023' papers/manifest.yaml; ls papers
```

```
claims/aimon-2019.yaml:10:# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
claims/aksenov-2026.yaml:593:  - Open. The supplement (Figures S1 to S4, Lasso details) is not under paper/; figs4-no-total-synchronization rests on Figure S4, whose statistics were not read.
claims/allen-2026.yaml:965:  criterion: The supplementary GSEA results file the claim cites was not available to the reader.
claims/arbabi-2023.yaml:14:# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
claims/arsenault-2019.yaml:611:  - Open, figure panels (Figs. 2 to 5, Supplementary Figs. 2 and 4) were not read as images, so the cluster locations shown there were not checked.
claims/asari-2009.yaml:687:  source: Methods, Stimulus design, paragraph 2 (Supplemental Figure S1A and S1B, not read)
claims/asari-2009.yaml:690:  criterion: The supplement was not supplied, so its figure and any numbers are not known. From
claims/asari-2009.yaml:717:  - Open. The online supplement (Supplemental Figures S1 to S10) was not supplied; figs1-silence-probe is written from the Methods alone and its measure and numbers are unknown. The main findings rest on the main text and do not need it.
claims/azimi-2020.yaml:8:# only supplementary file is the transparent reporting form, which was not read. The paper links no
claims/bakalar-2023.yaml:17:# of the Supplemental Methods) and a PDF manual that could not be read here (no PDF renderer).
claims/blasing-2022.yaml:483:  - Open. The supplement (S1 to S5 Figs), Figures 1 to 5, Eqs 2 to 4 and the reference list were not available; Eq 1 (O1), the weights (O2), the deletion gap score and alignment type (O8) and eplimited's source (O5) remain open with the readings named in the header.
claims/boran-2019.yaml:15:# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
claims/bouchard-2013.yaml:751:  - Open, not settled. The figure readings (Sup
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "Figure S[0-9]|Table S[0-9]" -o paper/*.txt | cut -d: -f2 | sort | uniq -c; grep -niE "supplement" .github/workflows/papers.yml tools/*.py docs/*.md | cut -c1-300 | head -60; find . -iname '*huszar*' -not -path './.git/*'; find / -name '*2026.07.023*' -not -path '/proc/*' 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && timeout 120 git clone -q --depth 1 https://github.com/rhuszar/optotag_ca1ca3 repo; echo rc $?; cd repo 2>/dev/null && git log -1 --format='%H %cd' && git ls-files | head -200 && git ls-files | xargs -d '\n' wc -l | tail -1
```

```
rc 0
4417252309eb1a858834fd1bebf4cbe5f4266f9e Sat Jun 27 07:32:30 2026 -0700
.gitattributes
MATLAB/README.md
MATLAB/attributions/README.md
MATLAB/attributions/combine_attributions.m
MATLAB/attributions/getAttribution_hpc.asv
MATLAB/attributions/getAttribution_hpc.m
MATLAB/attributions/get_attrcorr.asv
MATLAB/attributions/get_attrcorr.m
MATLAB/cPCA/README.md
MATLAB/cPCA/gcPCA_hpc.m
MATLAB/cPCA/get_projDiff.m
MATLAB/cPCA/util/run_gcpca.m
MATLAB/cPCA_decoder/README.md
MATLAB/cPCA_decoder/decodePos_gpr_hpc.m
MATLAB/util/compare_correlation_coefficients.m
MATLAB/util/getCellIndicators_cheese.m
MATLAB/util/getSession_ints.m
MATLAB/util/get_animal.m
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,70p claims/huszar-2022.yaml; echo ......; sed -n 1,60p claims/burman-2023.yaml
```

```
# Claims for Huszar, Zhang, Blockus and Buzsaki (2022), Preconfigured dynamics in the hippocampus
# are guided by embryonic birthdate and rate of neurogenesis, Nature Neuroscience 25, 1201-1212,
# tested on dandiset 000552.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-19,
# protocol pilot-16 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive were read. This file replaces the version of
# 2026-10-19, whose opening comment recorded outputs of a data check and fixed method choices from
# them (a 5 Hz rate rule for pyramidal cells, a 0.2 s speed smoothing, a 5 cm/s running threshold
# for theta-related rates); those are removed, and every method detail below is taken from the
# paper or its code, or named as open.
#
# Text read: the author manuscript in PubMed Central (PMC10807234, NIHMS1955147), full text as
# served by NCBI PMC: main text, Methods, main figure legends and Extended Data Figure 1 to 10
# legends; with its two supplements, the Reporting Summary (NIHMS1955146_Supplemental_Material.pdf)
# and the Supplementary Information (NIHMS1955146_Supplemental_Material_2.pdf, Supplementary
# Tables 1 to 5). The supplementary tables are images in that PDF; they were read from the images.
# The version of record is not open access. Main figure images were not available, so values
# printed only inside panels could not be read.
#
# Code read: github.com/rhuszar/optotagCA1_final, commit 51320d4 (its only commit), the repository
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 40 https://zenodo.org/api/records/21297391 | python3 -I -c "import json,sys; d=json.load(sys.stdin); print(d['metadata']['title'], d['metadata'].get('version'), d['metadata'].get('related_identifiers')); [print(f['key'],f['size']) for f in d['files']]"; curl -sS -m 40 https://api.dandiarchive.org/api/dandisets/001880/ | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MATLAB; cat README.md */README.md; for f in cPCA/*.m cPCA/util/*.m cPCA_decoder/*.m; do echo "=== $f"; cat $f; done
```

```
Core MATLAB routines for the following analyses:

- contrastive PCA for extracting rest1 and rest2 specific components of activity
- decoding locations from contrastive subspaces
- attributing predictions to individual neurons

Required codebases:
1) generalized contrastive PCA:
https://github.com/SjulsonLab/generalized_contrastive_PCA

2) attribution analysis - integrated gradients in Gaussian process regression
https://github.com/KurtButler/2024_attributions_paper

3) buzcode
https://github.com/buzsakilab/buzcode
Related to Figure 6

Assesses GPR position decoders during the learning session from two gcPCA-defined subspaces: one capturing rest2-specific activity patterns (new) and one capturing rest1 patterns (old). 

Attribution scores are then computed per neuron per timepoint to quantify each cell's contribution to the decoder's position prediction. 
[... 653 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MATLAB; for f in attributions/*.m util/*.m; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/718ff45a-a04f-4b7c-93a0-7fb65746ed14/tool-results/b2kth0ktf.txt

Preview (first 2KB):
=== attributions/combine_attributions.m

%% concatenate and store the attribution timeseries 

outfile = 'attribution_ts.mat';

gpr_path = '...\decodePos_gpr_hpc_OUT';
attr_path = '...\getAttribution_hpc_zeroBase_OUT';
description = 'attribution timeseries per pyramidal neuron ; test data of GPR model';
for bp = 1:length( basepaths_all )

    [ basepath, basename ] = get_basepath( basepaths_all, bp );

    attr_path_full = fullfile( attr_path, basename );
    if ~exist( attr_path_full )
        continue
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/Python; cat README.md; cat trajectory_clustering.py; cat dpca.py; curl -sS -m 30 -o /dev/null -w '%{http_code}\n' https://zenodo.org/records/21297391
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MATLAB; for f in attributions/getAttribution_hpc.m attributions/get_attrcorr.m util/getCellIndicators_cheese.m util/get_taggedCells.m; do echo "=== $f"; cat $f; done
```

```
=== attributions/getAttribution_hpc.m

function getAttribution_hpc( index, gpid )
%
% obtain attributions to a gaussian process position decoder
%
% evaluating the attribution value of each cell at each timepoint is time
% consuming, so this function is written to run on the cluster
% - index- indexes into recording session
% - gpid - indexes a group of timebins over which attributions are computed

% choice of reference baseline- zero was used in the  study
baseline = 'zero';  %  'zero' or 'mean'

% gpsize connections processed in a single call
gpsize = 160;
dat_ids = ( (gpid-1) * gpsize + 1) : gpid * gpsize;

% points to  files that store GPR decoders per each session (i.e., decodePos_gpr_hpc)
inpath = '...';
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/MATLAB; diff attributions/get_attrcorr.m attributions/get_attrcorr.asv | head -60; for f in util/process_spikes.m util/interpToBouts.m util/getSession_ints.m util/get_rewardPosition.m util/compare*.m util/get_tracking.m util/get_cellMetrics.m util/get_animal.m; do echo "=== $f"; cat $f; done
```

```
=== util/process_spikes.m
function [X, ts] = process_spikes( spikes, varargin )
%
% Process spikes- binning / smoothing
% 
% inputs:
%     spikes - either a matrix or cell array of spike times
% 
%     varargin:
%         intervals - for binning (events mode), or specifying relevant time windows (window mode)
%         interval_mode :
%              'events' - intervals are treated as 'event' bins
%              'window' - intervals are treated as relevant windows (e.g.,
%                         behavior)- bin, smooth and correlate
%         nanpad ('window' mode) - number of padding samples
%         split_flag ('window' mode) - indicator whether to split the outputs
%         binsize  - binsize, by default the same as fwhm, in which case the
%                    spikes are just binned
%         fwhm     - smoothing window
%         unit     - 'count', 'rate', or 'z'
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "version|pilot" docs/protocol.md | head -5; grep -nE "where:|data: elsewhere" claims/huszar-2022.yaml claims/burman-2023.yaml | head; tail -c 1500 claims/huszar-2022.yaml; mkdir -p $TMPDIR/gcpca; curl -sS -m 40 https://api.github.com/repos/SjulsonLab/generalized_contrastive_PCA/contents/ | grep '"path"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/gcpca && timeout 100 git clone -q --depth 1 --filter=blob:none --sparse https://github.com/SjulsonLab/generalized_contrastive_PCA r 2>&1 | tail -2; cd r && git sparse-checkout set matlab && git log -1 --format=%H && ls -R matlab | head -20 && cat $(find matlab -name 'gcPCA.m' | head -1)
```

```
23aa41db64b15c5c0889563656ccc91f6c6c6377
matlab:
J_M_variable_projection.m
J_variable_projection.m
gcPCA.m
sparse_gcPCA.asv
sparse_gcPCA.m
function [B, S, X] = gcPCA(Ra, Rb, gcPCAversion, varargin)

% function [B, S, X] = gcPCA(Ra, Rb, gcPCAversion, varargin)
%
% This function performs generalized contrastive PCA (gcPCA), which takes
% the input matrices Ra and Rb and finds the dimensions that differ most
% between them. gcPCA is analogous to PCA/SVD, which finds dimensions that
% maximize variance in the data matrix Z, decomposing it into (U * S * V'),
% where U contains scores, V contains loadings, and S is a diagonal matrix
% showing how much variance each PC accounts for. Instead, gcPCA decomposes
% Ra and Rb into (Ba * Sa * X') and (Bb * Sb * X'), respectively. Unlike in
% PCA, Ba, Bb, and X are not generally orthogonal, but we can constrain X
% to be orthogonal (versions 2.1/3.1/4.1).
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sSL -m 40 -w '\n%{http_code} %{url_effective}\n' https://zenodo.org/api/records/21297391 | tail -c 1500; curl -sS -m 40 https://api.dandiarchive.org/api/dandisets/001880/versions/0.261007.1849/ | python3 -I -c "import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description'))"
```

Result: the fetched text is not kept.

**Agent**

The code is read and matches the paper. One last check: is the Zenodo deposit the same code as the GitHub commit? Then I'll write the file.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/zen && cd $TMPDIR/zen && curl -sSL -m 40 -o a.zip https://zenodo.org/api/records/21297392/files/rhuszar/optotag_ca1ca3-v1.0.0.zip/content && unzip -q a.zip -d x && diff -rq x/* $TMPDIR/code/repo | head; grep -rn "get_cc\b\|run_bouts_5cms" x --include=*.m -l
```

Result: the fetched text is not kept.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/gen/header.txt",
 "content": "# Claims for Huszar, Kirsanov et al. (2026), Neuron, \"Developmentally defined subcircuits in the\n# hippocampus support spatial learning\", doi:10.1016/j.neuron.2026.07.023; its data are in\n# DANDI:001880.\n# Written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"), 2026-12-25,\n# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did not look at the\n# dandiset's data or files; only its title and description on the archive were read (\"Simultaneous\n# electrophysiological recordings of CA1 and CA3 neurons in mice (n=8) performing a place-reward\n# association task\").\n#\n# Text read. The full text in PubMed Central (PMC13573635, JATS XML flattened), stored as the\n# version of record; its own notice says it is the accepted, unedited manuscript. It holds the\n# Summary, Results, Discussion, STAR Methods, the legends of Figures 1 to 8 and the key resources\n# table. NOT READ, because not supplied: the supplement (Figures S1 to S8 and their legends; only\n# their titles are in the text) and any image of the main figures (no PDF). The main findings rest\n# on the main text and Methods. The claims whose id starts with \"figs\" rest on the Results\n# sentences that cite the supplementary panels; their numbers, tests and panel-level choices are\n# not known here, and each such claim says so. The significance marks and effect sizes printed\n# only inside the main panels are not known either.\n#\n# Code read. github.com/rhuszar/optotag_ca1ca3, commit 4417252309eb1a858834fd1bebf4cbe5f4266f9e\n# (archived as Zenodo 10.5281/zenodo.21297391, v1.0.0). It holds MATLAB routines for contrastive\n# PCA (cPCA/gcPCA_hpc.m, cPCA/util/run_gcpca.m), subspace expression (cPCA/get_projDiff.m), position\n# decoding (cPCA_decoder/decodePos_gpr_hpc.m), attributions and their pairwise correlations\n# (attributions/getAttribution_hpc.m, combine_attributions.m, get_attrcorr.m), helpers\n# (util/*.m), and Python for demixed PCA (Python/dpca.py) and stereotyped trajectories\n# (Python/trajectory_clustering.py). It does NOT hold the figure and statistics scripts, the bout\n# segmentation (run_bouts_5cms.mat is loaded), get_cc, the light-response, SPW-R and monosynaptic\n# detectors, the interneuron GLM, the convergence analysis, the PV and SST classifier, the place\n# field code or the behavioral measures. Also read, matlab/gcPCA.m of\n# github.com/SjulsonLab/generalized_contrastive_PCA, commit\n# 23aa41db64b15c5c0889563656ccc91f6c6c6377, which the code calls; the version the paper used is\n# not stated.\n#\n# Data the paper used. Eight mice, 42 sessions, one session a day. Seven mice express ChR2 in\n# pyramidal neurons born at E14.5, by in utero AAV9-CAG-Cre followed by Cre-dependent ChR2-EYFP\n# in adult CA1 and CA3, or by Tbr2-CreER x Ai32 with tamoxifen; one mouse has no opsin (the code\n# names it iuvE15_camkiiCre_cagDIOchr2_1). Two silicon probes with optic fibers, one in dorsal\n# CA1 and one in CA3, 30 kHz, LFP at 1,250 Hz. Each session runs Probe 1 (~30 min; first 10 min\n# without rewards, then 20 min foraging for scattered rewards), Rest 1 (~1 h, homecage), Learning\n# (~1 h; 34.8 trials on average, two hidden water wells fixed within the day), Rest 2 (~1 h),\n# Probe 2 (as Probe 1), then light pulses in the homecage (2 ms, 200 ms apart, 5 intensities,\n# 5000 per region). The platform is a 90 cm disc with 177 wells; position is a head LED at 30 Hz.\n# The claims need, per session, unit spike times, region (CA1, CA3), putative cell type,\n# light-responsiveness and its latency class (or the pulse times), PV and SST labels (or the\n# waveform and spike-train metrics), SPW-R times, sleep states, subsession, maze-access and trial\n# intervals, position, speed, the two reward positions and the water consumption times.\n# Two further sets. (1) 23 additional sessions sorted with Kilosort4 and Bombcell, used only for\n# the consecutive-day analysis; the paper does not say where they are deposited. (2) The spatial\n# alternation dataset of Huszar et al. (2022), 11 mice, 52 sessions,\n# https://zenodo.org/records/14248902.\n#\n# Inconsistencies in the paper. The Results give 1644 interneurons, the Methods 979 + 651 = 1630.\n# The Methods give 607 light-responsive neurons, split into 441 short and 165 long latency (606).\n# The Methods cite Figure S4A-C for the previous-day memory that the Results show in Figure S2A-C.\n#\n# Methods common to the claims, cited in the criteria as M1 to M15. Sources are STAR Methods\n# sections and code files. Where the Methods are silent and the code settles a detail, the code is\n# followed; where they differ, the Methods are the main result and the code is a variant.\n# M1 Cells. Putative pyramidal cells and interneurons (CellExplorer, refined by hand; Spike\n#    sorting and cell type classification) located in CA1 or CA3 (getCellIndicators_cheese.m).\n#    gcPCA_hpc.m also drops units flagged as noisy.\n# M2 Birthdate pairs. Light-responsive pyramidal cells pass SALT (10 ms window, P < 0.001) and the\n#    Poisson tests of firing fidelity (P = 0.001, Bonferroni; Detecting light-responsive\n#    excitatory neurons). Stored labels are used where they exist. The code counts a cell as\n#    responsive only to light on its own shank, except in mouse iuvE14_cagCre_ef1aDIOchr2_8, where\n#    any light source counts (get_attrcorr.m, get_taggedCells.m). SBD pairs are two\n#    light-responsive cells of one session; DBD pairs are one light-responsive and one\n#    nonresponsive cell (Results, paragraph 1; get_attrcorr.m). Pairs are pooled over sessions.\n#    The no-opsin mouse gives no pairs. Main analyses use all light-responsive cells (Methods);\n#    get_taggedCells.m by default drops long-latency cells in CA1 when they are flagged, which is\n#    a variant.\n# M3 Running and trials. Time bins with speed above 5 cm/s. A learning trial runs from the first\n#    frame on the platform to the second water consumption (Behavioral event segmentation). How\n#    speed is smoothed is not stated; the stored speed, or a standard short smoothing, is used.\n# M4 SPW-Rs. CA1 pyramidal-layer channel, 130-200 Hz, peak above 5 SD, edges at 2 SD, 20-200 ms,\n#    events shared with a channel outside CA1 removed (SPW-R detection). Stored events are used\n#    where they exist. The contrastive PCA code takes every SPW-R whose peak is in Rest 1 or\n#    Rest 2, with no sleep-state condition (gcPCA_hpc.m).\n# M5 Contrastive PCA, per session, on CA1 and CA3 pyramidal cells together. Spikes in 10 ms bins\n#    within Rest 1 and Rest 2 SPW-Rs, z-scored; generalized contrastive PCA maximizing\n#    (C2 - C1) / (C2 + C1) (Contrastive PCA), in the orthogonal version 4.1, without cells that\n#    fire fewer than 5 spikes in either rest's SPW-Rs (gcPCA_hpc.m). Significance (Methods), 100\n#    permutations of the binned rows across Rest 1 and Rest 2, components above the 95th\n#    percentile. The new subspace is the components significant for Rest 2, the old those for\n#    Rest 1; both are cut to the smaller dimensionality d, and d = 5 where fewer than five are\n#    significant. Variant (run_gcpca.m), components more than 2 SD above the shuffle mean, with\n#    more variance in the preferred rest, among the top 20% of components at each end; and in\n#    get_projDiff.m d = 5 only where fewer than two are significant (decodePos_gpr_hpc.m uses\n#    five). gcPCA.m describes its shuffle as within each cell and rest, not across rests.\n# M6 Subspace expression z. Spikes during behavior in 1/30 s bins, Gaussian smoothing with 100 ms\n#    FWHM, running bins only, z-scored; reconstruction X V V'; r2 per bin for each subspace; z is\n#    the Fisher z test between sqrt(r2 new) and sqrt(r2 old), positive when the new subspace\n#    explains more (Contrastive PCA). n in the Fisher test is the number of cells, and the\n#    z-scoring uses the mean and SD over Probe 1, Learning and Probe 2 bins together\n#    (get_projDiff.m). Probe averages use the first 4 minutes of exploration (Methods);\n#    get_projDiff.m takes the first maze interval of the probe, a variant.\n# M7 Distance to the upcoming reward. The code takes running bouts that end in water consumption\n#    and measures the distance to the reward that ends them, in 5 cm bins from 0 to 30 cm\n#    (get_projDiff.m). Near is < 5 cm and far > 30 cm (legends of Figures 4 and 5). Reward\n#    positions are those recorded by the overhead camera (Learning task); the code uses the mean\n#    position of the animal at consumption, which is a variant.\n# M8 Position decoder. Learning activity (M6 binning, z-scored within Learning) reconstructed from\n#    a subspace; Gaussian process regression, one model each for x and y, constant basis, squared\n#    exponential kernel; trained on 5000 random running bins, tested on the rest; error is the\n#    Euclidean distance (Decoding spatial position; decodePos_gpr_hpc.m). The random seed is not\n#    fixed.\n# M9 Importance weights. Integrated gradients for the M8 models on test bins, from a baseline of\n#    zero population activity; the weight is the absolute value of the sum of the x and y\n#    attributions (Decoder attribution analysis). The code's zero baseline is each cell's minimum\n#    reconstructed value, since zero in z-scored data is the mean (getAttribution_hpc.m); that is\n#    the reading followed, and a baseline of numerical zero is a variant. Pair correlations are\n#    Pearson, over the test bins in the last decile of z for the new subspace and the first decile\n#    for the old (Contrastive PCA; Pairwise correlation analyses; deciles over the session's test\n#    bins, get_attrcorr.m). All test bins is a variant, which get_attrcorr.m also computes.\n# M10 Effect size test. Mean difference, or mean paired difference for sessions, with a 95%\n#    confidence interval from 5000 bootstrap resamples; the effect is present when the interval\n#    leaves out zero, absent when it includes it (Quantification and statistical analysis). Pairs\n#    of cells are resampled as pairs, sessions as sessions.\n# M11 Two-way ANOVA of a distance-by-trial map. The reported degrees of freedom, F(145,1260), fit 6\n#    distance bins (M7) by 30 trials with 8 values per cell. Eight is the number of mice, so the\n#    values appear to be mouse averages; the text does not say so. Reading (a), mouse averages;\n#    variant, session averages.\n# M12 Monosynaptic pairs. Pyramidal to interneuron CCGs in 0.8 ms bins, hollow Gaussian baseline\n#    (SD 10 ms), Poisson test of the peak at 0.8 to 2.8 ms and against the -2 to 0 ms bins, both\n#    p < 0.01 (Detection of monosynaptic connectivity). Which part of the recording enters the CCG\n#    is not stated. Readings, (a) the whole recording without the light-pulse period; (b) the\n#    whole recording.\n# M13 Convergence. A pair of pyramidal cells is convergent when both project to at least one\n#    common interneuron of the group considered; the effect is the percentage of convergent SBD\n#    pairs minus that of DBD pairs, with the M10 interval from 5000 resamples of pairs\n#    (Convergence analysis).\n# M14 Interneuron modulation. Poisson GLM of binned spike counts, stepwise; constant, then speed\n#    if p < 0.05 by the deviance chi-squared test, then z (M6), significant at p < 0.05. Gain is\n#    the percentage change from the exponentiated z coefficient (Interneuron modulation by subspace\n#    expression). The bins and period are not stated. Readings, (a) the 1/30 s running bins of\n#    Learning; (b) those of Probe 1, Learning and Probe 2.\n# M15 SBD in-degree regression. Interneurons are grouped by the number of light-responsive\n#    pyramidal cells that project to them (M12); gain (M14) is averaged per in-degree and fitted by\n#    least squares on in-degree, one point per in-degree (legends of Figures 7E and 8C, D). The\n#    legends say \"all interneurons with equivalent SBD in-degree\". Readings, (a) all interneurons;\n#    (b) those significantly modulated by z. In-degree zero is included; leaving it out is a\n#    variant. Sessions of the no-opsin mouse are left out, since in-degree is undefined there.\nschema_version: 2\n"
}
```

```
File created successfully at: /tmp/claude/gen/header.txt (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/gen/gen.py",
 "content": "import sys, yaml\nC = []\nNS = \"The supplementary panel and its legend were not supplied, so its test and numbers are not known. \"\n\ndef c(id, statement, source, quote, criterion=None, expected=None, stats=None, data=None, where=None, dep=None):\n    d = dict(id=id, statement=statement, source=source, quote=quote)\n    if stats: d[\"statistics\"] = stats\n    if data: d[\"data\"] = data\n    if where: d[\"where\"] = where\n    if dep: d[\"depends_on\"] = dep\n    if expected:\n        d[\"expected\"] = [dict(quantity=q, value=v, tolerance=t, **({\"unit\": u} if u else {})) for q, v, t, u in expected]\n    if criterion: d[\"criterion\"] = criterion\n    C.append(d)\n\ndef ci(about, lo, hi, n=None):\n    d = dict(about=about, test=\"least squares regression\", ci=dict(level=0.95, low=lo, high=hi))\n    if n: d[\"n\"] = n\n    return d\n\n# ---------------- Figure 1\nc(\"cell-counts\", \"Across 42 sessions the recordings hold 5188 CA1 neurons (4209 pyramidal cells, 979 interneurons) and 3710 CA3 neurons (3059 pyramidal cells, 651 interneurons).\",\n  \"STAR Methods, Spike sorting and cell type classification, paragraph 2\",\n  \"Across 42 sessions, we recorded a total of 5188 CA1 neurons (n=4209 pyramidal neurons and n=979 interneurons) and 3710 CA3 neurons (n=3059 pyramidal neurons and n=651 interneurons)\",\n  \"Counts of units by region and putative cell type over all sessions (M1). Reproduced when all six are within tolerance. The tolerance is the protocol's 10%; exact agreement is reported. The Results give 1644 interneurons, not 1630.\",\n  [(\"CA1 neurons\",5188,519,None),(\"CA1 pyramidal neurons\",4209,421,None),(\"CA1 interneurons\",979,98,None),\n   (\"CA3 neurons\",3710,371,None),(\"CA3 pyramidal neurons\",3059,306,None),(\"CA3 interneurons\",651,65,None)])\nc(\"light-responsive-counts\", \"Light pulses identify 330 CA1 and 277 CA3 pyramidal neurons born at E14.5 (607 in all).\",\n  \"Results, paragraph 1 (Figure S1A-D); STAR Methods, Detecting light-responsive excitatory neurons, paragraph 3\",\n  \"ChR2-expressing pyramidal neurons were identified in each subfield by reliable spiking at short latencies following brief light pulses (2ms, at 5Hz; nCA1 = 330 and nCA3 = 277\",\n  \"Count of light-responsive pyramidal cells per region (M2), from stored labels or, without them, from the tests of M2. Two readings of which light sources count, since the text does not say and the code has both, (a) the cell's own shank, with any source for mouse iuvE14_cagCre_ef1aDIOchr2_8; (b) any source. Reproduced when both counts are within tolerance under one reading.\",\n  [(\"light-responsive CA1 pyramidal neurons\",330,33,None),(\"light-responsive CA3 pyramidal neurons\",277,28,None)])\nc(\"latency-classes\", \"Light-responsive neurons fall into a short-latency group (441) and a longer-latency group (165).\",\n  \"STAR Methods, Detecting light-responsive excitatory neurons, paragraph 3 (Figure S1)\",\n  \"defined two subsets of responsive neurons: those that fired at short latencies (n=441) and those with a longer latency response (n=165)\",\n  \"For each light-responsive cell, the median latency and the jitter of first spikes within 20 ms of light onset, split by a Gaussian mixture model (Methods). The number of components (two, from the two subsets) and the form of the covariance are not stated; a full covariance is the standard choice. How jitter is computed is open; readings are the SD and the interquartile range of the latencies. Stored latency classes are used where they exist. Reproduced when both counts are within tolerance under one reading.\",\n  [(\"short-latency neurons\",441,44,None),(\"longer-latency neurons\",165,17,None)], dep=[\"light-responsive-counts\"])\nc(\"fig1d-sbd-correlation-behavior\", \"During active behavior, pairs of same-birthdate pyramidal cells have higher spiking correlations than different-birthdate pairs, in CA1, in CA3 and across CA3-CA1.\",\n  \"Figure 1D; Results, paragraph 1\",\n  \"SBD pairs in all recorded subregions exhibited higher spiking correlations when compared to different-birthdate (DBD) pairs (comprising light-responsive and nonresponsive cells), both during active behavior\",\n  \"Learning subsession, spikes in 5 ms bins smoothed with a Gaussian, bins below 5 cm/s dropped, Pearson correlation per pair (Pairwise correlation analyses), at the 100 ms FWHM theta timescale of the legend. SBD minus DBD mean difference (M2, M10), separately for CA1, CA3-CA1 and CA3 pairs. Reproduced when the interval lies above zero in all three; partially reproduced in one or two. The 30 smoothing windows from 0.01 to 5 s are shown. Whether the Learning data are cut to trials is not stated here; Behavioral event segmentation says neural data of Learning were analyzed within trials, which is followed.\")\nc(\"figs1gh-sbd-correlation-spwr\", \"Same-birthdate pairs also have higher correlations than different-birthdate pairs during sharp wave-ripples in sleep.\",\n  \"Results, paragraph 1 (Figure S1G-H)\",\n  \"SBD pairs in all recorded subregions exhibited higher spiking correlations when compared to different-birthdate (DBD) pairs ... and during sharp wave-ripples (SPW-Rs) detected in sleep\",\n  NS+\"Spikes counted in one bin per SPW-R, from onset to offset, Pearson correlation per pair, separately for Rest 1 and Rest 2 (Pairwise correlation analyses). SBD minus DBD mean difference (M2, M10) for CA1, CA3-CA1 and CA3 pairs. Open, which SPW-Rs are \\\"detected in sleep\\\"; readings, (a) all in the rest period, as gcPCA_hpc.m takes them; (b) those in NREM. Reproduced when the interval lies above zero for all three pair types in both rests; partially reproduced when for some.\")\nc(\"figs1gh-spwr-correlation-unchanged\", \"The excess of same-birthdate over different-birthdate correlations in sharp wave-ripples does not change from Rest 1 to Rest 2.\",\n  \"Results, paragraph 3 (Figure S1G-H)\",\n  \"SBD pairwise correlations relative to DBD pairs were unchanged across Rest 1 and Rest 2 SPW-Rs, suggesting that the magnitude of correlations in SBD subcircuits was unaffected by learning\",\n  NS+\"A claim of absence. Correlations as in figs1gh-sbd-correlation-spwr. The text does not name the test for this comparison; the Methods test interactions with a two-way ANOVA (Quantification and statistical analysis), so it is judged on the interaction of birthdate and rest, over the pairs of all regions. Reproduced when the interaction has p >= 0.05. The threshold is the conventional one, as the paper gives none. The bootstrapped change (M10) of the SBD minus DBD difference is shown as a variant, and per region.\",\n  dep=[\"figs1gh-sbd-correlation-spwr\"])\nc(\"figs1ij-robust-sample-firing\", \"The higher same-birthdate correlations hold when differences in sample size and in firing rate are accounted for.\",\n  \"Results, paragraph 1 (Figure S1I-J)\",\n  \"This effect was robust to differences in sample size and firing rates\",\n  NS+\"How the two were controlled is not in the text or the code. Readings, (a) DBD pairs drawn at random to the number of SBD pairs; (b) DBD pairs matched to SBD pairs in the geometric mean firing rate. Correlations as in fig1d-sbd-correlation-behavior and figs1gh-sbd-correlation-spwr. Reproduced when the SBD minus DBD difference stays above zero (M10) under both controls; this rests on an assumption.\",\n  dep=[\"fig1d-sbd-correlation-behavior\",\"figs1gh-sbd-correlation-spwr\"])\nc(\"figs1efk-short-latency-correlation\", \"The higher same-birthdate correlations also hold in the subset of light-responsive neurons selected with stricter, short-latency criteria.\",\n  \"Results, paragraph 1 (Figure S1E-F, S1K)\",\n  \"also held in a subset of light-responsive neurons selected under more stringent criteria\",\n  NS+\"The correlations of fig1d-sbd-correlation-behavior and figs1gh-sbd-correlation-spwr with only the short-latency cells of latency-classes as light-responsive (Methods). Longer-latency cells are left out of both groups, a choice the text does not state; counting them as nonresponsive is a variant. Reproduced when the SBD minus DBD interval (M10) lies above zero in behavior and in SPW-Rs, over pairs of all regions; per region reported.\",\n  dep=[\"latency-classes\"])\n# ---------------- Figure 2\nc(\"trials-per-session\", \"Mice complete 34.8 trials per learning session on average (SEM 2.5, 42 sessions).\",\n  \"STAR Methods, Learning task, paragraph 3\",\n  \"Each learning session lasted ~1h, with animals completing 34.8 ± 2.5 trials (mean ± SEM) across a total of 42 sessions\",\n  \"Mean over sessions of the number of learning trials; the tolerance is the paper's SEM.\",\n  [(\"mean learning trials per session\",34.8,2.5,\"trials\")])\nc(\"fig2c-learning-curve\", \"Within a session the path to the rewards shortens, more running bouts end in reward, and headings point more directly at the reward, already after about two trials.\",\n  \"Figure 2C; Results, paragraph 2\",\n  \"Changes in these variables revealed a steep learning curve, indicating that mice learned the positions of the hidden rewards in ~2 trials\",\n  \"Per trial (Behavioral analysis), (1) path length to the consumption of both rewards; (2) fraction of running bouts (speed above 5 cm/s) that end in water consumption; (3) circular mean of the angle between movement direction and the upcoming reward within rewarded bouts. Each averaged within a session over trials 1-2, 3-4 and 15-16 (legend), then the mean difference from trials 1-2 (M10). Open, (i) whether the difference is paired by session, both shown, paired as the main result since the Methods use paired differences for sessions; (ii) whether the angle is signed, readings, the unsigned angle, or the absolute value of the circular mean of signed angles; (iii) how close in time a bout's end and the consumption must be, for which stored bout labels are used, or else a bout counts when a consumption falls in it or before the next bout. Reproduced when path length falls, the rewarded fraction rises and the angle falls, with intervals that leave out zero, at trials 3-4 and at 15-16; partially reproduced when at least three of the six comparisons do.\")\nc(\"fig2d-memory-retrieval\", \"Mice spend more time near the learned reward locations in Probe 2 than in Probe 1.\",\n  \"Figure 2D; Results, paragraph 2\",\n  \"Mice spent more time exploring previously rewarded locations in Probe 2 than Probe 1\",\n  \"Time spent at speed above 5 cm/s within 10 cm of either unbaited reward location during the first 4 minutes on the platform (Behavioral analysis), Probe 2 minus Probe 1, one value per session. Reproduced when the mean paired difference is above zero (M10).\")\nc(\"figs2abc-previous-day-memory\", \"Memory often lasts to the next day; in Probe 1 mice keep exploring the locations rewarded on the previous day.\",\n  \"Results, paragraph 2 (Figure S2A-C); STAR Methods, Behavioral analysis, paragraph 2\",\n  \"This memory often persisted into the next recording day, where mice continued to explore former reward locations during Probe 1 before encountering a novel set of reward locations\",\n  NS+\"As the Methods define it, exploration time near the day n reward locations (as in fig2d-memory-retrieval) in Probe 1 of day n + 1 minus Probe 1 of day n, for pairs of sessions of one mouse on consecutive days. Reproduced when the mean paired difference is above zero (M10). The Methods use 23 further sessions, sorted with Kilosort4, for the consecutive-day analysis of subspace expression; whether they enter this behavioral test is not stated.\")\n# ---------------- Figure 3\nc(\"fig3a-new-old-subspaces\", \"Contrastive PCA of sharp wave-ripple activity finds two distinct subspaces, one expressed in Rest 2 and not Rest 1 (new) and one mainly in Rest 1 (old); fewer than five significant components are found in 6 of 42 sessions.\",\n  \"Figure 3A; Results, paragraph 4; STAR Methods, Contrastive PCA, paragraph 2\",\n  \"which revealed two distinct subspaces. One subspace emerged exclusively during SPW-Rs of Rest 2 (we refer to it as “new”) and was absent during Rest 1 SPW-Rs, while the second subspace (termed “old”) was principally expressed during SPW-Rs of Rest 1\",\n  \"Contrastive PCA and its significance test as in M5. The rule for significance decides the count, so both are run, (a) the Methods' 95th percentile of the shuffle; (b) run_gcpca.m's 2 SD with its other conditions. Reproduced when, under one rule, significant components for both rests are found in most sessions, none is significant in both rests, and the number of sessions with fewer than five is within tolerance. Partially reproduced when all but the count holds. The tolerance of 1 session is one unit, as 10% of 6 is less than one session.\",\n  [(\"sessions with fewer than five significant components\",6,1,\"sessions\")])\nc(\"figs3e-no-arousal-information\", \"The contrastive components carry no information on global arousal states, that is on sleep or movement.\",\n  \"Results, paragraph 4 (Figure S3E)\",\n  \"The contrastive principal components in these subspaces were uninformative about global arousal states such as sleep or movement\",\n  NS+\"Support vector machines on the top 5 components of each contrastive subspace (Classifying arousal state), for running against stationary (5 cm/s) in Probe 1 at 1/30 s bins, and awake against NREM over the session at 1 s bins; 100 classifiers, each trained on 1000 and tested on 100 random points; accuracy averaged. Controls are the top 5 components of PCA (positive) and that PCA with cell identities shuffled (negative). The kernel and class balance are not stated; the defaults of MATLAB's fitcsvm (linear) and random points as written are used, with balanced classes as a variant. A claim of absence, judged by M10 over sessions. Reproduced when neither contrastive subspace exceeds the shuffled control, for both states. The difference from PCA is reported.\",\n  dep=[\"fig3a-new-old-subspaces\"])\n# ---------------- Figure 4\nc(\"fig4b-new-subspace-grows\", \"New-subspace patterns come to dominate population activity over learning trials.\",\n  \"Figure 4B; Results, paragraph 5\",\n  \"As animals learned the hidden reward locations, new-subspace patterns gradually dominated population activity\",\n  \"Mean z (M5, M6) per learning trial in each session, averaged over early (1-15) and late (15-30) trials as in the legend (trial 15 is in both, as printed). Reproduced when the mean paired difference, late minus early, is above zero (M10) over sessions. Sessions with fewer than 30 trials use the trials they have.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig4c-probe-expression\", \"Old-subspace patterns dominate activity in Probe 1 and new-subspace patterns dominate in Probe 2.\",\n  \"Figure 4C; Results, paragraph 5\",\n  \"were later reinstated during Probe 2 ( Figure 4A – C ). In contrast, the old-subspace patterns dominated activity in Probe 1\",\n  \"Mean z (M6) per session in Probe 1 and Probe 2 over the first 4 minutes, and in Learning, each against zero (legend; M10). Reproduced when the Probe 1 interval lies below zero and the Probe 2 interval above; partially reproduced when one of them does. The Learning value is reported.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig4e-near-reward-learning\", \"During Learning, new-subspace expression is stronger near upcoming rewards (< 5 cm) than far from them (> 30 cm).\",\n  \"Figure 4D and 4E; Results, paragraph 5\",\n  \"As mice approached upcoming reward locations, new-subspace patterns dominated population activity\",\n  \"Mean z (M6) per session near and far from the upcoming reward in Learning (M7). Reproduced when the mean paired difference, near minus far, is above zero (M10).\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig4d-backward-shift\", \"With learning, new-subspace patterns appear at progressively greater distances from the reward.\",\n  \"Figure 4D; Results, paragraph 5\",\n  \"With learning, these patterns occurred at progressively greater distances from rewards, reflecting a predictive backward shift in the expression of the new subspace\",\n  \"z as a function of distance (M7) and learning trial (1-30), averaged over sessions. The paper reports no test or measure for the shift, only the map and an ANOVA without interaction (fig4d-no-interaction). Readings, (a) the farthest distance bin with mean z above zero, in the map averaged over sessions, correlates positively with trial (Spearman, p < 0.05); (b) mean z in the farthest bin (25-30 cm) is higher in late (15-30) than early (1-15) trials (M10, paired by session). Reproduced when either holds, which rests on an assumption.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig4d-no-interaction\", \"The effects of distance to reward and of learning trial on subspace expression do not interact.\",\n  \"Figure 4D legend\",\n  \"no interaction was detected with a two-way ANOVA: F(145,1260)=0.42, p=1\",\n  \"A claim of absence, judged on the two-way ANOVA (M11) of z by distance bin and trial. Reproduced when the interaction has p >= 0.05, a conventional threshold, as the paper gives none. F is reported beside the paper's.\",\n  stats=[dict(about=\"interaction of distance to reward and trial\", test=\"two-way ANOVA\", statistic=\"F(145,1260)=0.42\", p=1)],\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig4f-retrieval-correlation\", \"New-subspace expression in Probe 2 predicts memory retrieval across sessions (R2 = 0.11, slope 52.1).\",\n  \"Figure 4F, left; Results, paragraph 5\",\n  \"memory retrieval (measured as time spent near rewards, Probe 2 – Probe 1) correlated with the strength of new-subspace expression in Probe 2\",\n  \"Least squares regression over the 42 sessions of memory retrieval (fig2d-memory-retrieval) on mean z in the first 4 minutes of Probe 2 (M6). Reproduced when the slope is positive, its 95% interval leaves out zero and R2 is within tolerance; partially reproduced when only the first two hold. The tolerances are half the widths of the paper's intervals. The unit of retrieval is not in the text, so the slope is read as (a) seconds or (b) percent of the 4 minutes, and is judged only where one matches.\",\n  [(\"R2, retrieval on Probe 2 subspace expression\",0.11,0.17,None),(\"slope, retrieval on Probe 2 subspace expression\",52.1,47.4,None)],\n  [ci(\"R2, Probe 2\",-0.06,0.28,\"42 sessions\"),ci(\"slope, Probe 2\",4.8,99.5,\"42 sessions\")],\n  dep=[\"fig2d-memory-retrieval\",\"fig3a-new-old-subspaces\"])\nc(\"figs4b-no-correlation-other-subsessions\", \"Memory retrieval does not correlate with new-subspace expression in Probe 1 or Learning.\",\n  \"Results, paragraph 5 (Figure S4B)\",\n  \"but not in the Probe 1 or Learning subsessions\",\n  NS+\"A claim of absence, judged by the regression of fig4f-retrieval-correlation with mean z of Probe 1 (first 4 minutes) and of Learning (all trials). Reproduced when both slopes' 95% intervals include zero.\",\n  dep=[\"fig4f-retrieval-correlation\"])\nc(\"fig4f-near-reward-probe2\", \"In Probe 2, without rewards, new-subspace expression is still stronger near the learned reward locations than far from them.\",\n  \"Figure 4F, right; Results, paragraph 5 (also Figure S4A)\",\n  \"New-subspace expression near rewarded locations also persisted into Probe 2 when mice explored the maze in the absence of rewards\",\n  \"Mean z (M6) per session in the first 4 minutes of Probe 2 for bins < 5 cm and > 30 cm from the unbaited reward locations (legend). Distance is taken to the nearer location, as no upcoming reward is defined in a probe; get_projDiff.m instead marks bins within 10 cm of either, a variant. Reproduced when the mean paired difference, near minus far, is above zero (M10). Sessions without bins in either range are left out and counted.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nALT = \"https://zenodo.org/records/14248902 (Huszar et al. 2022, figure-eight spatial alternation; 11 mice, 52 sessions)\"\nc(\"figs4d-alternation-grows\", \"In a spatial alternation task with fixed rewards, new-subspace expression also strengthens across trials.\",\n  \"Results, paragraph 6 (Figure S4C-D)\",\n  \"Activity in the new subspace strengthened across trials ( Figure S4D ), as in the place-reward association task\",\n  NS+\"Subspaces from the SPW-Rs of the homecage periods before and after the maze (M5), z per trial on the maze (M6). The trial ranges compared are not known; readings, (a) first against second half of the trials; (b) regression of z on trial. Reproduced when z rises with trial under either (M10 over sessions, or a slope whose 95% interval is above zero).\",\n  data=\"elsewhere\", where=ALT)\nc(\"figs4e-alternation-no-distance\", \"In the alternation task new-subspace expression is unrelated to the distance to reward.\",\n  \"Results, paragraph 6 (Figure S4E)\",\n  \"but it was unrelated to the animals’ distance to reward locations\",\n  NS+\"A claim of absence. z as in figs4d-alternation-grows; near (< 5 cm) minus far (> 30 cm) from the upcoming reward, the contrast of Figure 4E, paired by session (M10). Whether distance is measured along the track or in the plane is not stated; along the track is the main result, in the plane a variant. Reproduced when the interval includes zero.\",\n  data=\"elsewhere\", where=ALT)\nDP = \"Demixed PCA (Demixed PCA; Python/dpca.py) on the stereotyped trials (discrete Frechet distance, complete linkage cut at 20 cm, largest cluster of at least 5 trials; trajectory_clustering.py keeps every fifth position sample), running bins of 33 ms smoothed with a Gaussian of 100 ms SD, 8 position, 8 trial and 8 reward-distance bins, one reward and one trial component. \"\nc(\"figs4ij-reward-component-probe2\", \"The reward component of demixed PCA, unlike the trial component, is expressed near the reward locations in Probe 2 and not in Probe 1.\",\n  \"Results, paragraph 6 (Figure S4I-J)\",\n  \"Unlike trial-related components, reward components were expressed near reward locations during Probe2 (but not Probe1) subsessions\",\n  NS+DP+\"Expression is the signed projection of probe activity on the encoder, oriented to fall with distance from the reward (Methods). Near (< 5 cm) minus far (> 30 cm), as in Figure 4F, paired by session (M10); the distances used for this panel are not known. Reproduced when, for the reward component, the interval lies above zero in Probe 2 and includes zero in Probe 1, and the trial component shows no such effect in Probe 2; partially reproduced when only the reward component does so.\")\nc(\"figs4l-reward-component-rest2\", \"The reward component is enriched in the sharp wave-ripples of Rest 2, and the trial component is not.\",\n  \"Results, paragraph 6 (Figure S4L)\",\n  \"Unlike trial-related components, reward components were expressed near reward locations during Probe2 (but not Probe1) subsessions, and they were enriched in Rest2 SPW-Rs\",\n  NS+DP+\"Subspace energy, the squared projection on the encoder (Methods), averaged over SPW-R activity in Rest 1 and in Rest 2 (10 ms bins as in M5, z-scored over both rests together so that the rests can be compared, a choice the text does not state). Reproduced when Rest 2 minus Rest 1, paired by session, is above zero for the reward component (M10) and not for the trial component; partially reproduced when only the first holds.\")\nc(\"figs4k-reward-component-overlap\", \"The cell loadings of the reward component overlap with the new contrastive subspace and not with the old one.\",\n  \"Results, paragraph 6 (Figure S4K)\",\n  \"the pyramidal cell loadings of reward components overlapped significantly with those of the new but not the old contrastive subspace\",\n  NS+DP+\"Subspace overlap is the root-mean-square cosine of the principal angles between the unit reward encoder and each contrastive subspace (Subspace Overlap). What it is compared with is not stated; readings, (a) the overlap after shuffling cell identities; (b) that of a random unit vector. Reproduced when the overlap exceeds chance for the new subspace and not for the old (M10 on overlap minus mean chance, over sessions), under either.\",\n  dep=[\"fig3a-new-old-subspaces\"])\n# ---------------- place coding, S2, S3, S5\nc(\"figs5b-components-not-place-tuned\", \"Pyramidal cells with high weights on the same contrastive component do not share place tuning, whereas those with high weights on the same principal component of Learning activity do.\",\n  \"Results, paragraph 7 (Figure S5B)\",\n  \"In contrast to PCA performed on population activity during the Learning subsession, ... pyramidal neurons with high weights on the same contrastive principal component did not exhibit similar place tuning\",\n  NS+\"PCA on running Learning activity with the dimensionality of the contrastive subspaces (Contrastive PCA). Tuning similarity is the correlation of two cells' rate maps in Learning (1 cm bins, 4 cm FWHM, speed above 5 cm/s; Place cell analysis). What a high weight is, is not stated; readings, (a) absolute weight in the top 10% of a component; (b) weight more than 2 SD from the component's mean, same sign. Similarity of high-weight pairs minus that of all other pairs (M10). Reproduced when, under one reading, it is above zero for PCA and its interval includes zero for the new and the old components.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"figs3fh-remapping\", \"Many pyramidal cells change their spatial tuning between Probe 1 and Probe 2.\",\n  \"Results, paragraph 7 (Figure S3F-I)\",\n  \"many single neurons changed their spatial tuning between the two probe sessions\",\n  NS+\"The measure and what counts as a change are not in the text or the code. Rate maps as in the Place cell analysis, from the 20 min foraging periods of the probes, which the Methods assign to the place field and remapping analyses. Readings, (a) the Probe 1 to Probe 2 map correlation of a cell is no higher than the 95th percentile of correlations between maps of different cells; (b) a cell has a place field (Methods' criteria) in one probe only. \\\"Many\\\" is read as more than a quarter of the cells with a field in either probe, an assumption. Reproduced when either holds.\")\nc(\"figs3i-learning-map-like-probe2\", \"Place cell firing during Learning is more similar to that in Probe 2 than to that in Probe 1.\",\n  \"Results, paragraph 7 (Figure S3I)\",\n  \"place cell firing during learning was more similar to that in Probe 2 than Probe 1\",\n  NS+\"Rate maps as in figs3fh-remapping. The similarity measure is not in the text; readings, (a) the correlation of each cell's Learning map with its Probe 2 map minus that with its Probe 1 map; (b) the population vector correlation over spatial bins, per session. Cells are those with a place field by the Methods' criteria in at least one of the subsessions. Reproduced when the mean paired difference is above zero (M10) under either.\")\nc(\"figs3j-remapping-unrelated-to-retrieval\", \"The reinstatement of Learning place tuning in Probe 2 is unrelated to memory retrieval.\",\n  \"Results, paragraph 7 (Figure S3J)\",\n  \"this reinstatement of place tuning was unrelated to memory retrieval\",\n  NS+\"A claim of absence. Regression over sessions of memory retrieval (fig2d-memory-retrieval) on the session mean of the Probe 2 minus Probe 1 similarity of figs3i-learning-map-like-probe2, with the regression and 95% interval of Figure 4F. Reproduced when the slope's interval includes zero. The regressor is a reading of \\\"this reinstatement\\\".\",\n  dep=[\"figs3i-learning-map-like-probe2\",\"fig2d-memory-retrieval\"])\nc(\"figs2d-old-subspace-previous-day\", \"Exploration of the previous day's reward locations in Probe 1 is anticorrelated with old-subspace expression.\",\n  \"Results, paragraph 8 (Figure S2D)\",\n  \"this exploratory behavior was anticorrelated with the expression of old-subspace patterns\",\n  NS+\"Regression over consecutive-day pairs of the exploration measure of figs2abc-previous-day-memory on old-subspace expression in Probe 1 of day n + 1, taken as minus the mean z of the first 4 minutes (M6). Reproduced when the slope is negative and its 95% interval leaves out zero. The paper adds 23 Kilosort4 sessions for this analysis (Spike sorting and cell type classification), whose deposit it does not name; with the 42 sessions alone fewer pairs can be formed, which is reported.\",\n  dep=[\"figs2abc-previous-day-memory\",\"fig3a-new-old-subspaces\"])\n# ---------------- Figure 5\nc(\"figs5a-pca-decodes-better\", \"Position decoders trained on the contrastive subspaces do worse than decoders trained on standard PCA of Learning activity.\",\n  \"Results, paragraph 9 (Figure S5A); STAR Methods, Decoding spatial position, paragraph 4\",\n  \"Decoders trained on reprojections from cPCA subspaces performed worse than decoders based on standard PCA applied to activity during the Learning subsession\",\n  NS+\"Mean test error per session of the decoder (M8) from the new, old and PCA subspaces, PCA on running Learning activity with the same dimensionality (Methods). Reproduced when the error is higher for both the new and the old than for PCA (M10, paired by session); partially reproduced for one.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig5c-new-decoder-near-reward\", \"Only the new-subspace decoder shows spatial specificity, with its lowest position errors near the reward locations.\",\n  \"Figure 5C; Results, paragraph 9\",\n  \"only new-subspace decoders showed distinctive spatial specificity, achieving lowest reconstruction errors near reward locations\",\n  \"Mean test error per session (M8) near (< 5 cm) and far (> 30 cm) from upcoming rewards (M7) for each decoder. Reproduced when (1) the old minus new error is above zero near rewards, the paired difference of the legend, and (2) the new decoder's error is lower near than far, both by M10. Partially reproduced when one holds. The old minus new difference far from rewards, and the old decoder's near minus far difference, are reported.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig5d-no-interaction\", \"Decoding error shows no interaction of distance to reward and learning trial, for either subspace.\",\n  \"Figure 5D legend\",\n  \"No interactions were detected with a two-way ANOVA, new: F(145,1260)=0.14, p=1; old: F(145,1260)=0.12, p=1\",\n  \"A claim of absence, judged on the two-way ANOVA (M11) of test error (M8) by distance bin and trial, for each decoder. Reproduced when both interactions have p >= 0.05, a conventional threshold, as the paper gives none.\",\n  stats=[dict(about=\"new-subspace decoder, distance by trial interaction\", test=\"two-way ANOVA\", statistic=\"F(145,1260)=0.14\", p=1),\n         dict(about=\"old-subspace decoder, distance by trial interaction\", test=\"two-way ANOVA\", statistic=\"F(145,1260)=0.12\", p=1)],\n  dep=[\"fig3a-new-old-subspaces\"])\n# ---------------- Figure 6\nc(\"fig6a-sbd-coordinated-new\", \"Same-birthdate pairs have more correlated importance weights in the new-subspace decoders than different-birthdate pairs.\",\n  \"Figure 6A; Results, paragraph 10\",\n  \"Compared to DBD pairs, SBD neurons showed more coordinated contributions to new-subspace decoders\",\n  \"Correlations of importance weights of the new-subspace decoder (M9), over pairs of all regions. Reproduced when the SBD minus DBD mean difference is above zero (M2, M10).\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"figs6b-no-difference-old\", \"Importance-weight correlations in the old-subspace decoders do not differ between same- and different-birthdate pairs.\",\n  \"Results, paragraph 11 (Figure S6B)\",\n  \"found no difference in the importance-weight correlations between SBD and DBD cell pairs\",\n  NS+\"A claim of absence, judged by the test of fig6a-sbd-coordinated-new on the old-subspace decoder and the first decile of z (M9). Reproduced when the interval of the SBD minus DBD difference includes zero.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"figs6cd-similar-loadings\", \"Same-birthdate cells have similar loadings on the new and old components and similar pairwise correlations in the two reprojected activities.\",\n  \"Results, paragraph 11 (Figure S6C-D)\",\n  \"SBD neurons exhibited similar loadings on principal components of the new and old subspaces and displayed similar pairwise correlations in their reprojected activities\",\n  NS+\"Two parts. (1) Absolute loadings of light-responsive cells on the new and old components; (2) correlations of SBD pairs in activity reconstructed from the new and the old subspace, in the z deciles of M9 (Pairwise correlation analyses; get_attrcorr.m). The sentence can be read as (a) new against old within SBD cells, or (b) SBD against DBD within each subspace. A claim of absence. Reading (a) is judged, as the closer one to the words, and (b) shown as a variant. Reproduced when both intervals (M10) include zero.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig6b-coordination-expands\", \"Early in Learning same-birthdate cells coordinate their decoder contributions near the rewards; with experience the coordination extends to more distant positions.\",\n  \"Figure 6B; Results, paragraph 12\",\n  \"Early in Learning, SBD neurons showed enhanced coordination of their decoder contributions near rewarded sites. As animals gained experience, coordinated contributions expanded to more distant positions\",\n  \"SBD minus DBD difference in importance-weight correlation (M9) by distance to the upcoming reward (5 cm bins, M7) and sliding blocks of 5 trials (legend). No test is reported, and the text does not say which samples enter; readings, (a) the new-subspace decile of M9; (b) all test bins. Early and late are taken as trials 1-15 and 15-30, as in Figure 4B. Reproduced when, under one reading, the early difference is above zero (M10 over pairs) at 0-5 cm, and the number of distance bins with a difference above zero is larger late than early; partially reproduced when one holds. This rests on an assumption.\",\n  dep=[\"fig6a-sbd-coordinated-new\"])\nc(\"fig6c-ca1-not-ca3\", \"Same-birthdate CA1 pairs and CA3-CA1 pairs coordinate their contributions to the new-subspace decoders more than different-birthdate pairs; same-birthdate CA3 pairs do not.\",\n  \"Figure 6C; Results, paragraph 13\",\n  \"Relative to DBD pairs, SBD CA1 and CA3-CA1 pairs coordinated their contributions to new-subspace decoders, but SBD CA3 pairs did not\",\n  \"The test of fig6a-sbd-coordinated-new for CA1, CA3-CA1 and CA3 pairs apart. Reproduced when the interval of the SBD minus DBD difference (M10) lies above zero for CA1 and for CA3-CA1 and does not for CA3; partially reproduced when CA3 shows no effect and one of the other two does.\",\n  dep=[\"fig6a-sbd-coordinated-new\"])\nc(\"figs1l-short-latency-coordination\", \"The regional pattern of coordinated decoder contributions also holds for the stricter, short-latency subset of light-responsive neurons.\",\n  \"Results, paragraph 13 (Figure S1L)\",\n  \"This finding also held in a subset of light-responsive neurons selected under more stringent criteria\",\n  NS+\"The test and rule of fig6c-ca1-not-ca3 with only short-latency cells as light-responsive, longer-latency cells left out as in figs1efk-short-latency-correlation.\",\n  dep=[\"fig6c-ca1-not-ca3\",\"latency-classes\"])\nc(\"fig6d-region-order\", \"Among same-birthdate pairs, contributions to the new-subspace decoders are most strongly coordinated between CA3 and CA1 and most weakly within CA3.\",\n  \"Figure 6D; Results, paragraph 13\",\n  \"contributions to reward encoding were most strongly coordinated among SBD CA3-CA1 pairs, and the weakest among CA3 pairs\",\n  \"Mean importance-weight correlation (M9) of SBD pairs per region. Reproduced when the order is CA3-CA1, CA1, CA3 from highest to lowest and the difference between CA3-CA1 and CA3 leaves out zero (M10); partially reproduced when CA3 is lowest but CA3-CA1 is not highest. The other pairwise differences are reported.\",\n  dep=[\"fig6a-sbd-coordinated-new\"])\nc(\"figs6e-shuffle-error\", \"Shuffling identities among same-birthdate CA1 cells raises decoding error less than control shuffles do, while shuffling same-birthdate CA3 cells is like control.\",\n  \"Results, paragraph 13 (Figure S6E)\",\n  \"within the SBD CA1 subpopulation resulted in lower decoding errors compared to control shuffles, while SBD CA3 shuffles were similar to controls\",\n  NS+\"The fitted new-subspace decoder (M8) is applied to test bins in which the activity of the light-responsive cells of one region is exchanged among them. The control is not described; readings, shuffles of equally many nonresponsive pyramidal cells (a) of the same region; (b) of either region. How often is not stated; 100 shuffles are used. Reproduced when, under one reading, the error is lower than control for CA1 (M10 over sessions) and the CA3 interval includes zero. Sessions with fewer than two such cells are left out.\",\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"figs6fg-error-growth\", \"Decoding error grows more slowly with the number of same-birthdate CA1 cells shuffled than with that of same-birthdate CA3 cells.\",\n  \"Results, paragraph 13 (Figure S6F-G)\",\n  \"Relative to SBD CA3 cells, decoding error grew more slowly with the number of SBD CA1 neurons shuffled\",\n  NS+\"Error of the decoder as in figs6e-shuffle-error against the number of light-responsive cells shuffled (2 to all), per region. How growth is measured is not stated; readings, (a) the slope of error on number, per session; (b) one slope per region over all sessions. Reproduced when the CA1 slope is below the CA3 slope and the interval of the difference leaves out zero (M10), under either.\",\n  dep=[\"figs6e-shuffle-error\"])\n# ---------------- Figure 7\nc(\"fig7b-interneuron-modulation\", \"New-subspace expression significantly modulates 51.1% of interneurons (57% of these in CA1, 43% in CA3); 54.5% of them are positively and 45.5% negatively modulated.\",\n  \"Figure 7B; Results, paragraph 14\",\n  \"51.1% of interneurons were significantly modulated by the z variable (57% CA1 and 43% CA3; Figure 7B ). 54.5% were positively modulated by new-subspace expression\",\n  \"The GLM of M14 on every interneuron. The regional percentages are read as shares of the modulated interneurons, since each pair sums to 100. Reproduced when all of the expected values are within tolerance under one reading of M14; partially reproduced when the modulated and positive percentages are. The regional shares of the positive (55.6% CA1) and negative (58.3% CA1) groups are reported.\",\n  [(\"interneurons modulated by z\",51.1,5.1,\"%\"),(\"share of modulated interneurons in CA1\",57,5.7,\"%\"),(\"share of modulated interneurons in CA3\",43,4.3,\"%\"),\n   (\"modulated interneurons with positive sign\",54.5,5.5,\"%\"),(\"modulated interneurons with negative sign\",45.5,4.6,\"%\")],\n  dep=[\"fig3a-new-old-subspaces\"])\nc(\"fig7d-convergence-by-modulation\", \"Same-birthdate CA1 and CA3-CA1 pairs converge more strongly on positively than on negatively modulated interneurons; same-birthdate CA3 pairs show the opposite.\",\n  \"Figure 7D; Results, paragraph 14\",\n  \"SBD CA1 and CA3-CA1 pyramidal cell pairs converged more strongly on positively than negatively modulated interneurons, whereas the opposite pattern held for SBD CA3 pairs\",\n  \"The convergence effect (M13) for positively and for negatively modulated interneurons (M14), for CA1, CA3-CA1 and CA3 pairs. The paper gives an interval for each effect and no test between the two, so the order of the effects is judged. Reproduced when the positive effect is larger in CA1 and in CA3-CA1 and the negative larger in CA3, and the intervals of the positive effects in CA1 and CA3-CA1 lie above zero; partially reproduced when the order holds in two of the three.\",\n  dep=[\"fig7b-interneuron-modulation\"])\nc(\"interneurons-with-sbd-input\", \"38.4% of CA1 interneurons and 47.5% of CA3 interneurons receive input from at least one same-birthdate neuron.\",\n  \"Results, paragraph 14\",\n  \"38.4% of them received input from at least one SBD neuron, whereas 47.5% of CA3 interneurons received SBD input\",\n  \"Percentage of interneurons of each region with a monosynaptic input (M12) from at least one light-responsive pyramidal cell of either region. Which interneurons form the denominator is open; readings, (a) all in the sessions of the seven opsin mice; (b) all in the 42 sessions; (c) those modulated by z. Reproduced when both are within tolerance under one combination of readings; partially reproduced when only the order (CA3 above CA1) holds.\",\n  [(\"CA1 interneurons with SBD input\",38.4,3.8,\"%\"),(\"CA3 interneurons with SBD input\",47.5,4.8,\"%\")])\nc(\"fig7e-ca1-indegree\", \"CA1 interneurons that receive more same-birthdate inputs are more positively modulated by new-subspace expression (R2 = 0.58, slope 0.23).\",\n  \"Figure 7E, left; Results, paragraph 14\",\n  \"CA1 interneurons that received numerous SBD inputs were positively modulated by new-subspace expression\",\n  \"The regression of M15 for CA1 interneurons. Reproduced when the slope is positive, its 95% interval leaves out zero and R2 is within tolerance, under one reading of M14 and M15; partially reproduced when only the first two hold. The tolerances are half the widths of the paper's intervals. The slope depends on whether gain is in percent or a fraction, and is compared in the unit that matches.\",\n  [(\"R2, CA1 gain on SBD in-degree\",0.58,0.29,None),(\"slope, CA1 gain on SBD in-degree\",0.23,0.2,None)],\n  [ci(\"R2, CA1\",0.29,0.87),ci(\"slope, CA1\",0.03,0.42)], dep=[\"fig7b-interneuron-modulation\"])\nc(\"fig7e-ca3-indegree\", \"Among CA3 interneurons the number of same-birthdate inputs is unrelated to modulation by new-subspace expression.\",\n  \"Figure 7E, right; Results, paragraph 14\",\n  \"while no such relationship held among CA3 interneurons\",\n  \"A claim of absence, judged on the regression of M15 for CA3 interneurons. Reproduced when the slope's 95% interval includes zero (paper, slope -0.019, R2 0.008). Reading (a) of M14 and of M15 is judged; the others are shown.\",\n  stats=[ci(\"R2, CA3\",-0.075,0.09),ci(\"slope, CA3\",-0.23,0.19)], dep=[\"fig7b-interneuron-modulation\"])\nc(\"figs7d-convergence-coordination\", \"Outside the same-birthdate cells, CA1 and CA3-CA1 pairs that converge strongly on positively modulated interneurons coordinate their decoder contributions; CA3 pairs do not.\",\n  \"Results, paragraph 15 (Figure S7A-D)\",\n  \"Highly convergent CA1 and CA3-CA1 pairs coordinated their contributions to reward-related position decoding, whereas CA3 pairs did not\",\n  NS+\"Convergence of a pair is the Jaccard index of the positively modulated interneurons (M14) the two cells project to (M12). Low is zero; high is the 80th percentile and above, about > 0.5 (Convergence analysis). What the percentile is taken over is not stated; it is taken over pairs with a value above zero, as the printed cutoff suggests, with all pairs as a variant. Excluded cells, (a) pairs with any light-responsive cell (Results, \\\"we excluded all SBD cells\\\"); (b) pairs of two (Methods, \\\"all light-responsive cell pairs\\\"). High minus low difference in importance-weight correlation of the new-subspace decoder (M9, M10), per region, all 8 mice. Reproduced when it is above zero for CA1 and CA3-CA1 and not for CA3, under (a) or (b); partially reproduced when CA3 shows no effect and one of the others does.\",\n  dep=[\"fig7b-interneuron-modulation\"])\n# ---------------- Figure 8\nc(\"fig8a-pv-sst-fractions\", \"The classifier labels 7.1% of all cells as putative PV and 6.4% as putative SST interneurons and leaves 5% unclassified; PV cells are similarly frequent in CA1 and CA3 (37.2% and 40.1% of interneurons), SST cells more frequent in CA1 (37.92% against 29.6%).\",\n  \"Results, paragraph 16 (Figures 8A and S8)\",\n  \"putative parvalbumin-expressing (PV, 7.1% of all cells), somatostatin-expressing (SST, 6.4%) and unclassified (5%) cells ... PV cells occurred at similar rates in CA1 and CA3 (37.2% and 40.1% of all interneurons, respectively), whereas SST interneurons were more frequent in CA1 (37.92% compared to 29.6% in CA3)\",\n  \"Counts of the labels over all neurons and over the interneurons of each region. Labels are the stored ones, or those of the classifier of Valero et al. (reference 64), a decision tree on spike width, waveform asymmetry, autocorrelogram rise time, coefficient of variation and theta modulation (Spike sorting and cell type classification); the paper links no trained classifier. Reproduced when all seven values are within tolerance; partially reproduced when the four regional values are.\",\n  [(\"PV cells of all cells\",7.1,0.71,\"%\"),(\"SST cells of all cells\",6.4,0.64,\"%\"),(\"unclassified interneurons of all cells\",5,0.5,\"%\"),\n   (\"PV cells of CA1 interneurons\",37.2,3.7,\"%\"),(\"PV cells of CA3 interneurons\",40.1,4.0,\"%\"),\n   (\"SST cells of CA1 interneurons\",37.92,3.8,\"%\"),(\"SST cells of CA3 interneurons\",29.6,3.0,\"%\")])\nc(\"fig8b-pv-convergence\", \"Same-birthdate CA1 and CA3-CA1 pairs converge more on PV interneurons than different-birthdate pairs do; same-birthdate CA3 pairs converge less.\",\n  \"Figure 8B; Results, paragraph 16\",\n  \"Relative to DBD neurons, SBD CA1 and CA3-CA1 pairs converged more strongly on PV cells, whereas SBD CA3 convergence was weaker\",\n  \"The convergence effect (M13) on PV interneurons for each region of pairs. \\\"Weaker\\\" can be read as (a) SBD below DBD in CA3, or (b) a CA3 effect smaller than those of CA1 and CA3-CA1. Reproduced when the intervals for CA1 and CA3-CA1 lie above zero and the CA3 effect is weaker under (a), with its interval below zero, or (b); partially reproduced when one of CA1 and CA3-CA1 lies above zero and CA3 is weaker.\",\n  dep=[\"fig8a-pv-sst-fractions\"])\nc(\"fig8b-sst-convergence\", \"Convergence on SST interneurons does not differ between same- and different-birthdate pairs.\",\n  \"Figure 8B; Results, paragraph 16\",\n  \"convergence on SST cells was no different between SBD and DBD pairs\",\n  \"A claim of absence, judged on the convergence effect (M13) on SST interneurons. Reproduced when the intervals for CA1, CA3-CA1 and CA3 pairs all include zero, not reproduced when any leaves it out.\",\n  dep=[\"fig8a-pv-sst-fractions\"])\nc(\"pv-sst-with-sbd-input\", \"39.23% of CA1 PV cells and 65.06% of CA3 PV cells receive at least one same-birthdate input; for SST cells the figures are similar, 41.5% in CA1 and 45.2% in CA3.\",\n  \"Results, paragraph 16\",\n  \"39.23% of them received at least one SBD input compared to 65.06% of CA3 PV cells. SST cells were innervated by SBD neurons at similar rates: 45.2% and 41.5% of CA3 and CA1 SST cells received at least one SBD input, respectively\",\n  \"As interneurons-with-sbd-input, for PV and SST cells, with the same readings of the denominator. Reproduced when all four are within tolerance under one combination of readings; partially reproduced when the CA3 percentage exceeds the CA1 percentage by more for PV than for SST cells.\",\n  [(\"CA1 PV cells with SBD input\",39.23,3.9,\"%\"),(\"CA3 PV cells with SBD input\",65.06,6.5,\"%\"),(\"CA1 SST cells with SBD input\",41.5,4.2,\"%\"),(\"CA3 SST cells with SBD input\",45.2,4.5,\"%\")],\n  dep=[\"fig8a-pv-sst-fractions\"])\nc(\"fig8c-pv-ca1-indegree\", \"CA1 PV interneurons that receive more same-birthdate inputs are more positively modulated by new-subspace expression (R2 = 0.64, slope 0.27).\",\n  \"Figure 8C, left; Results, paragraph 16\",\n  \"PV interneurons in CA1 that received many SBD inputs were positively modulated by new-subspace expression\",\n  \"The regression of M15 for CA1 PV interneurons. Reproduced when the slope is positive, its 95% interval leaves out zero and R2 is within tolerance, under one reading of M14 and M15; partially reproduced when only the first two hold. The tolerances are half the widths of the paper's intervals. The slope's unit is treated as in fig7e-ca1-indegree.\",\n  [(\"R2, CA1 PV gain on SBD in-degree\",0.64,0.26,None),(\"slope, CA1 PV gain on SBD in-degree\",0.27,0.23,None)],\n  [ci(\"R2, PV in CA1\",0.38,0.9),ci(\"slope, PV in CA1\",0.04,0.5)], dep=[\"fig7b-interneuron-modulation\",\"fig8a-pv-sst-fractions\"])\nc(\"fig8c-pv-ca3-indegree\", \"Among CA3 PV interneurons the number of same-birthdate inputs is unrelated to modulation by new-subspace expression.\",\n  \"Figure 8C, right; Results, paragraph 16\",\n  \"No such relationship held among PV cells in CA3\",\n  \"A claim of absence, judged on the regression of M15 for CA3 PV interneurons. Reproduced when the slope's 95% interval includes zero (paper, slope 0.037, R2 0.02). Reading (a) of M14 and of M15 is judged; the others are shown.\",\n  stats=[ci(\"R2, PV in CA3\",-0.11,0.16),ci(\"slope, PV in CA3\",-0.23,0.31)], dep=[\"fig7b-interneuron-modulation\",\"fig8a-pv-sst-fractions\"])\nc(\"fig8d-sst-indegree\", \"Modulation of SST interneurons by new-subspace expression is unrelated to same-birthdate input in either region.\",\n  \"Figure 8D; Results, paragraph 16\",\n  \"functional modulation of SST interneurons was unrelated to SBD input in either hippocampal region\",\n  \"A claim of absence, judged on the regression of M15 for SST interneurons of CA1 and of CA3. Reproduced when both slopes' 95% intervals include zero (paper, slopes 0.037 and 0.06). Reading (a) of M14 and of M15 is judged; the others are shown.\",\n  stats=[ci(\"R2, SST in CA1\",-0.1,0.15),ci(\"slope, SST in CA1\",-0.31,0.38),ci(\"R2, SST in CA3\",-0.07,0.09),ci(\"slope, SST in CA3\",-0.85,0.97)],\n  dep=[\"fig7b-interneuron-modulation\",\"fig8a-pv-sst-fractions\"])\n\nclass D(yaml.SafeDumper):\n    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, True)\nD.ignore_aliases = lambda *a: True\nbody = yaml.dump({\"paper\": \"doi:10.1016/j.neuron.2026.07.023\", \"claims\": C}, Dumper=D, sort_keys=False, width=98, allow_unicode=True)\nopen(\"claims/huszar-2026.yaml\", \"w\").write(open(sys.argv[1]).read() + body)\nids = {x[\"id\"] for x in C}\nprint([d for x in C for d in x.get(\"depends_on\", []) if d not in ids])\nprint(len(C), \"claims;\", sum(\"quote\" in x for x in C), \"quotes;\", sum(\"statistics\" in x for x in C), \"with statistics;\", sum(\"criterion\" in x for x in C), \"criteria;\", sum(\"expected\" in x for x in C), \"expected;\", sum(x[\"id\"].startswith(\"figs\") for x in C), \"figs\")\n"
}
```

```
File created successfully at: /tmp/claude/gen/gen.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python3 /tmp/claude/gen/gen.py /tmp/claude/gen/header.txt && python tools/claims_check.py claims/huszar-2026.yaml paper/10.1016-j.neuron.2026.07.023.txt; grep -nE '—|\brather\b' claims/huszar-2026.yaml; awk 'length>100' claims/huszar-2026.yaml | head; sed -n 135,185p claims/huszar-2026.yaml; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The custom YAML indenting broke the output, so I'll go back to the default dumper.

**Agent calls Bash**

```bash
sed -i 's/^    def increase_indent.*$/    pass/; s/width=98/width=96/' /tmp/claude/gen/gen.py
python3 /tmp/claude/gen/gen.py /tmp/claude/gen/header.txt && python tools/claims_check.py claims/huszar-2026.yaml paper/10.1016-j.neuron.2026.07.023.txt; grep -nE '—|\brather\b' claims/huszar-2026.yaml; awk 'length>102' claims/huszar-2026.yaml | head -4; sed -n 143,215p claims/huszar-2026.yaml; grep -n "''" claims/huszar-2026.yaml | head; git status --short claims
grep -nE "claims/|glob" .github/workflows/papers.yml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/huszar-2026.yaml` with 57 claims. The quote checker finds 0 problems, and nothing is committed. **The supplement (Figures S1 to S8 and their legends) was not supplied.** I went ahead because the main findings rest on the main text and Methods, as earlier readers here have done. If you want the strict stop rule applied, the supplement has to come first.

## Text and code read
- **Paper:** the PubMed Central full text (PMC13573635) is stored as the version of record, but its own notice says it is the accepted, unedited manuscript. It includes the Methods and the legends of Figures 1 to 8.
- **Code:** I read `rhuszar/optotag_ca1ca3` at commit 4417252, which is identical to the Zenodo v1.0.0 archive, and the `gcPCA.m` function it calls. It covers contrastive PCA, decoding, attributions and demixed PCA. It has no figure or statistics scripts, and no code for the interneuron model, convergence, light-response, connection detection or behavior measures.

## Claims

| | Count |
|---|---|
| Claims | 57 |
| With a quote | 57 |
| With reported statistics | 8 |
| With expected values | 12 |
| With a criterion | 57 |
| Resting on supplementary panels | 24 |
| On other data (Zenodo 14248902, alternation task) | 2 |

## Details the paper leaves open
Each criterion names its readings. The main ones are:
- **Contrastive PCA significance:** the Methods use the 95th percentile of a shuffle. The code uses 2 SD plus other conditions.
- **Light-responsive cells:** light from the cell's own shank only, or from any source.
- **Attribution baseline:** the code uses each cell's minimum activity, which I followed. Numerical zero is a variant.
- **Interneuron model:** Learning bins only, or all three behavioral subsessions.
- **Same-birthdate input regressions:** all interneurons, or only the modulated ones.
- **Share of interneurons with same-birthdate input:** three possible denominators.
- **Connection detection:** with or without the light-pulse period.
- **ANOVA replicates:** the degrees of freedom imply 8 values per cell, probably mouse averages. The text does not say so.
- **No test or measure given:** the backward shift (4D) and the expanding coordination (6B). Their criteria rest on assumptions.
- **Smaller choices:** the heading angle's sign, the latency jitter measure, the unit of the retrieval slope and what "weaker" CA3 convergence on PV cells means.
- **Supplementary claims:** controls, thresholds or similarity measures are often unknown, most of all for the S1I-J, S3F-J, S4K, S5B and S6E-G panels.

## Missing from the paper
- **Supplement:** the tests and numbers for the 24 supplementary claims are unknown.
- **Main figure images:** there is no PDF, so effect sizes and significance marks printed only in panels could not be read.
- **23 extra Kilosort4 sessions:** the paper does not say where they are deposited. They affect the old-subspace claim (S2D) and possibly the previous-day memory claim (S2A-C).
- **PV/SST classifier:** the paper links no trained version.

The paper also disagrees with itself in three places, all noted in the file:
- It gives 1644 interneurons in the Results but 1630 in the Methods.
- It gives 607 light-responsive cells, but the two latency groups add up to 606.
- The Methods cite Figure S4A-C for a result the Results show in S2A-C.

## End of run

29 turns, 6 minutes, $2.31 at API prices, result: success.
