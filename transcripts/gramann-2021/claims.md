# gramann-2021 · claims · run 53151168904

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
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

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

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
cat schemas/claims.schema.json; ls -la paper; ls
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
[... 367 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-97749-8.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt && wc $TMPDIR/supp.txt && cat $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | head -20; cat papers/datasets/gramann-2021.yaml; grep -rl "ds004460" --include=*.yaml --include=*.json --include=*.md . --exclude-dir=node_modules | head; ls claims | tail -5
```

```
papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml

papers/datasets:
abadchi-2020.yaml
abramson-2023.yaml
adams-2017.yaml
aerts-2018.yaml
agarwal-2018.yaml
aimon-2019.yaml
aksenov-2026.yaml
alagapan-2016.yaml
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import importlib
for m in ['pypdf','fitz','pdfplumber','pdfminer','PyPDF2']:
    try: importlib.import_module(m); print(m)
    except Exception as e: print('no',m)
"; which mutool qpdf gs
```

```
Exit code 1
no pypdf
no fitz
no pdfplumber
no pdfminer
no PyPDF2
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-97749-8.supp-41598_2021_97749_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/py $TMPDIR/work $TMPDIR/fig; pip install -q --target $TMPDIR/py pypdf 2>&1 | tail -3
cat > $TMPDIR/work/ext.py <<'E'
import sys,os
sys.path.insert(0,sys.argv[1])
import pypdf
r=pypdf.PdfReader(sys.argv[2])
open(sys.argv[3],'w').write("\n".join(p.extract_text() for p in r.pages))
E
python3 -I $TMPDIR/work/ext.py $TMPDIR/py paper/*.pdf $TMPDIR/work/supp.txt; wc $TMPDIR/work/supp.txt
for i in 1 2 3; do curl -sSL -m 60 -o $TMPDIR/fig/f$i.png -w "%{http_code} %{content_type} %{size_download}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-021-97749-8/MediaObjects/41598_2021_97749_Fig${i}_HTML.png"; done; echo $TMPDIR
```

**Agent calls Bash**

```bash
grep -n -i "github\|osf.io\|code avail\|data avail" paper/*.txt; cat claims/brandmeyer-2020.yaml | head -60; python - <<'E'
import yaml,glob
print([ (f,) for f in glob.glob('claims/*2021*.yaml')][:5])
E
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f2.png"
}
```

Result: no output.

## Prompt

[Image: original 1986x2382, displayed at 1668x2000. Multiply coordinates by 1.19 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f3.png"
}
```

Result: no output.

**Message**

[Image: original 1986x2595, displayed at 1531x2000. Multiply coordinates by 1.30 to map to original image.]

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/work/gql.json <<'E'
{"query":"{dataset(id:\"ds004460\"){name latestSnapshot{tag description{Name DatasetDOI ReferencesAndLinks} readme}}}"}
E
curl -sS -m 60 -H 'Content-Type: application/json' -d @$TMPDIR/work/gql.json https://openneuro.org/crn/graphql | head -c 9000; echo; curl -sS -m 60 "https://api.github.com/search/repositories?q=bemobil-pipeline" | grep -E '"(full_name|html_url|default_branch)"' | head; git ls-remote https://github.com/BeMoBIL/bemobil-pipeline | head -5
```

**Agent calls Bash**

```bash
cat $TMPDIR/work/supp.txt | sed -n 150,330p
```

Result: the fetched text is not kept.

```
(automatic detection, see above) and if the orientation yaw was > 5°. All “invalid” epochs were deleted 
7 
 
from all data sets (BEEG, Bvelocity, MEEG, Mvelocity). Subsequently, additional rigid EEG artefact rejection was 
applied, removing 20 % of MEEG epochs with the largest mean value (sorted in ascending order) from all 
data sets. Afterwards MEEG epochs from the remaining “valid” epoch pool were baseline-corrected 
(epoch-wise) by subtracting the mean value across the baseline interval in the respective epoch: EEGdiff =  
MEEG – mean(BEEG). 
 
Single trial movement velocity binning analysis. In order to assess modulation of EEG oscillations 
accompanying different movement velocities, a binning procedure was applied 16,17 for each epoch 
separately in each rotation condition: In a given Mvelocity epoch percentiles (10 percent steps; resulting in 
10 bins) were taken of all velocity values (sorted in ascending order). Subsequently, all the data samples 
were assembled that corresponded to each of the percentile categories. Notably, this “relative binning“ 
procedure by taking percentiles (in contrast to the “absolute binning“ of previous work, i.e., equidistant 
velocity binning 16 has the advantage of providing equal amounts of samples per velocity percentile bin. 
Therefore, this approach avoids a considerable drawback of absolute velocity binning which would 
provide only very few data samples for higher (i.e., less frequent) velocity values. 
After having obtained the velocity bins for the given epoch, EEGdiff was averaged across all data samples 
in a given percentile bin, obtaining EEGdiffMeanPerBin. Finally, the single-epoch EEGdiffMeanPerBin matrix was 
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work && git clone -q https://github.com/BeMoBIL/bemobil-pipeline bp 2>&1 | tail -2; git clone -q --depth 1 https://github.com/rsagroup/rsatoolbox_matlab rsa 2>&1 | tail -2
git -C rsa log -1 --format='%H %cd'; git -C bp log --reverse --format='%h %cd %s' | head -5
cd bp; find . -iname '*motion*' -o -iname '*mocap*' -o -iname '*cluster*' -o -iname '*ersp*' -o -iname '*epoch*' -o -iname '*detect*' | grep -v '.git/' | head -60
grep -rlniE "mahal" --include=*.m ../rsa . | head -20; grep -rlni "spot" --include=*.m . | head
```

**Agent calls Bash**

```bash
cd $TMPDIR/work/rsa; find . -name 'rankTransform_equalsStayEqual.m' -o -name 'scale01.m' -o -name 'constructRDMs.m' | while read f; do echo "== $f"; cat "$f"; done | head -260; grep -rn "signrank\|fdr" --include=*.m -il . | head
```

```
91ad43359c8a6355de1dd726e69038b7e798720a Sun Oct 14 12:37:50 2018 -0400
88c0319 Thu Dec 8 12:09:50 2016 -0800 Initial commit version 0.01
daa17c0 Thu Dec 8 12:36:31 2016 -0800 new folders created
1f3aab0 Thu Dec 15 13:44:42 2016 +0100 added wrapper function for merging the data sets and saving the merged set.
0b3d42f Sat Dec 17 02:24:43 2016 +0100 Changes in the merge function: No gui popup for the new set and automatic save set uses the filepath of the predecessors of the merged file.
3494ed5 Wed Jan 4 15:31:58 2017 +0100 Refined import and preprocess functions
./bemobil_process_all_motion.m
./EEG_preprocessing/bemobil_detect_bad_channels.m
./repeated_clustering
./repeated_clustering/bemobil_repeated_clustering.m
./repeated_clustering/bemobil_create_multivariate_data_from_cluster_solutions.m
./repeated_clustering/bemobil_clustering_rank_solutions.m
./repeated_clustering/bemobil_repeated_clustering_and_evaluation.m
./repeated_clustering/bemobil_precluster.m
./import/bemobil_bids_motionconvert.m
./wiki_images/analytics_plots/repeated-clustering-multivariate-data.bmp
./wiki_images/analytics_plots/EEG-preprocessing/sub-66_bad_channels_detection.png
./wiki_images/analytics_plots/epoch_rejection_example.png
./motion_processing
./motion_processing/bemobil_motion_unflipSigns.m
[... 30 more lines not kept]
```

```
== ./+rsa/+util/rankTransform_equalsStayEqual.m
function rankMat=rankTransform_equalsStayEqual(mat,scale01)

% transforms the matrix mat by replacing each element by its rank in the
% distribution of all its elements. if scale01 is set the ranked elements
% would be scaled between 0 to 1. One property of this function, as
% indicated by its name, is that equal values would stay equal after
% ranking and scaling. This feature is not present in the other function of
% the toolbox (rankTransform.m). The way the function does this is by
% assigning the mean scaled rank to all the equal entries of the input
% matrix (mat). NaNs are ignored in this process.
%__________________________________________________________________________
% Copyright (C) 2009 Medical Research Council

import rsa.*
import rsa.fig.*
import rsa.fmri.*
import rsa.rdm.*
import rsa.sim.*
import rsa.spm.*
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work/bp; git log -1 --format='%H %cd'; git log --format='%h %cd %s' --follow -- misc/bemobil_detect_motion_startstops.m | tail -4; cat misc/bemobil_detect_motion_startstops.m; sed -n 1,80p motion_processing/bemobil_motion_process_rigidbody_data.m
```

```
4161fd5fb8a72e9bae98c4c6e591457d2287ca75 Wed Dec 11 11:07:27 2024 +0100
5ae87d1 Fri Aug 19 17:54:02 2022 +0200 make fine relative to range the only option in the motion start stop detector
411524f Thu Aug 11 10:50:56 2022 +0200 added detectors for blinks/saccades, and steps based on IC, and foot gait cycle based on mocap
0fed573 Wed May 18 20:54:39 2022 +0200 renaming of the event creation of motion function, and minor changes to the plot
289275f Fri Apr 29 13:10:35 2022 +0200 added event creation for motion and heartbeats
% bemobil_detect_motion_startstops detects motion starts and stops based on a coarse and fine threshold of one or more
% given channels. If more than one channel is given, the square root of the sum of squares is taken as the detection
% data. A movement is detected firstly based on a coarse threshold of a given quantile of the data, then a fine
% threshold is applied afterwards based on the fine threshold quantile in a buffer around the detected coarse movement.
% Events and used parameters are stored in the EEG.etc struct!
%
% The algorithm was first used and published in Gramann, K., Hohlefeld, F.U., Gehrke, L. et al. Human cortical dynamics
% during full-body heading changes. Sci Rep 11, 18186 (2021). https://doi.org/10.1038/s41598-021-97749-8
%
% Input:
%       EEG_motion                  - EEGLAB dataset containing motion data
%       idx_detect                  - OPTIONAL channel index to detect (default = 1)
%       eventlabel                  - OPTIONAL label the events should receive (plus the suffixes "start" and "stop") (default = motion)
%       movement_threshold          - OPTIONAL coarse movement threshold. This is the quantile of the channel that needs 
%                                       to be exceeded for a motion to be detected (default = 0.65)
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work/bp; git log --all --format='%h %cd' --name-only -- '*ERSP*' '*ersp*' | grep -i ersp | sort | uniq -c; cat misc/bemobil_plot_ERSPs.m | head -330; grep -rn "statcond\|permut" --include=*.m . | head -20
```

```
5 bemobil_compute_single_trial_ERSPs.m
      1 bemobil_compute_single_trial_ERSPs_channels.m
      2 bemobil_compute_single_trial_ERSPs_with_timewarp.m
      5 bemobil_plot_ERSPs.m
      1 bemobil_plot_ERSPs_channels.m
      1 misc/bemobil_compute_single_trial_ERSPs.m
      2 misc/bemobil_compute_single_trial_ERSPs_channels.m
      1 misc/bemobil_plot_ERSPs.m
      1 misc/bemobil_plot_ERSPs_channels.m
function [averages_plot, single_subject_plots] = bemobil_plot_ERSPs(average_time_frequency_data,  all_subjects_time_frequency_data, STUDY, ALLEEG, scale)

% find residual variance info for title later
if ~isfield(STUDY.cluster, 'mean_rv')
    STUDY = bemobil_dipoles(STUDY,ALLEEG);
end



% find maximum or all ERSPs to plot

[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work/bp; cat misc/bemobil_reject_epochs.m | head -150; grep -n "baseline\|mean(\|log10\|timewarp" misc/bemobil_compute_single_trial_ERSPs.m misc/bemobil_load_time_frequency_data*.m | head -80
```

```
% bemobil_reject_epochs automatically detects bad epochs using the mean of channel means (to detect general large
% shifts), mean of channel SDs (to detect large fluctuations in many channels, e.g. large muscle activity), SD of
% channel means (to detect phases where single channels went off), and SD of channel SDs (to detect large fluctuations
% in single channels, even when not going off in one direction) as features.
% 
% All info is stored in EEG.etc.bemobil_reject_epochs.
%
% Color scheme was checked with https://www.color-blindness.com/coblis-color-blindness-simulator
%
% Usage:
%   EEG = bemobil_reject_epochs(EEG,0.1,[1 1 1 1],0,0,0,0,1,1);
% 
% Inputs:
%   EEG_epoched        - current EEGLAB EEG structure, needs to be epoched
%   fixed_threshold    - threshold in proportion of epochs to reject (e.g. 0.1 to reject 10%)
%   weights            - weights for the different features. recommended to keep at [1 1 1 1]
%   use_max_epochs     - if 1, don't reject based on % or kneepoint, but use a set number of maximum epochs that remains
%   max_epochs         - the number of best epochs that remain in the data if use_max_epochs is 1
%   use_kneepoint      - if 1, automatic kneepoint detection is used
%								instead of fixed threshold for rejection.
[... 211 more lines not kept]
```

**Agent**

This toolbox is very informative: it names this study's folder (`Spot_Rotation`) and credits the movement detector to this paper. I'm reading the group statistics and clustering code now.

**Agent calls Bash**

```bash
cd $TMPDIR/work/bp; sed -n 60,345p misc/bemobil_load_time_frequency_data_of_cluster.m; git log --format='%h %cd %s' -- misc/bemobil_load_time_frequency_data_of_cluster.m misc/bemobil_load_time_frequency_data.m; git log --all --format='%h %cd' | wc -l; git grep -il "spot_rot\|heading error\|headingerror" $(git log --all --format=%h | awk 'NR%40==1') | sed 's/^[^:]*://' | sort | uniq -c
```

**Agent calls Bash**

```bash
cd $TMPDIR/work/bp; cat repeated_clustering/bemobil_clustering_rank_solutions.m | head -120; sed -n 1,200p repeated_clustering/bemobil_repeated_clustering.m | grep -v '^$' | head -130; cat $TMPDIR/work/rsa/+rsa/+stat/FDRthreshold.m | head -50
```

```
% THIS IS HARD CODED BULLSHIT! NEXT EXPERIMENT WILL FAIL HERE, SUE ME...
    epoch_rejections_ersp = zeros(1,length(epochs_info));
    epoch_rejections_baseline = zeros(1,length(epochs_info));
    try
        % find out which epochs ought to be rejected based on "wrong" movement during the epoch based on merged checks
        if do_movement_based_check
            epoch_rejections_ersp = for_Marius_extract_removedTrials_MoCap_auto_onsetDetection(subject,epochs_info,[2 3]);
            epoch_rejections_baseline = for_Marius_extract_removedTrials_MoCap_auto_onsetDetection(subject,epochs_info,[1]);
        end
        
    catch
        warning('Epoch rejection based on checks failed! Using all epochs for ERSP and baseline...')
        do_movement_based_check = 0;
    end
    try
        if do_auto_epoch_cleaning
            
            epoch_rejection_auto_cleaning = zeros(1,length(epochs_info));
            
            % edit LG: catch Spot Rotation specific cleaning per cluster
[... 270 more lines not kept]
```

```
% bemobil_clustering_rank_solutions() - Ranks the complete multivariate data set of repeated clusterings according to a
% given set of weights for the quality measures derived from the multivariate data
% 
% Usage:
%   >>  ranked_solutions = bemobil_clustering_rank_solutions(cluster_multivariate_data,quality_measure_weights)
%
% Inputs:
%   cluster_multivariate_data   - multivariate data set for each solutions' best fitting cluster (to ROI). Struct with
%                               fields data (the data set consisting of these values: n_subjects,n_ICs,n_ICs/n_subjects,...
%                               normalized_spread,mean_rv,x,y,z,distance_from_ROI), best_fitting_cluster (the number of
%                               the best fitting cluster in the solution), and cluster_ROI_MNI (the input)
%   quality_measure_weights     - vector of weights for quality measures. 6 entries: subjects, ICs/subjects, normalized
%                               spread, mean RV, distance from ROI, mahalanobis distance from median of multivariate
%                               distribution (put this very high to get the most "normal" solution)
%
% Outputs:
%   
%   ranked_solutions            - the solutions sorted according to their rank. ranked_solutions(1) is the best
%                               solution's number in the clustering_solutions data set according to the given weights.
%   
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
grep -hiE "^#.*(supplement|pypdf|extract)" claims/*.yaml | head -25; echo ----; grep -hiE "tolerance.*(SD|spread|SEM|standard)|(SD|spread|SEM).*tolerance" claims/*.yaml | head -25; sed -n 1,60p $TMPDIR/work/bp/misc/bemobil_load_time_frequency_data_single_subject.m 2>/dev/null; cd $TMPDIR/work/bp; grep -rln "function.*single_subject" --include=*.m .; cd - >/dev/null
```

```
# and the legends of every figure supplement, video and source data file. No PDF was supplied, so
# the figure images (main figures and figure supplements) were read on the publisher's site
#   somatosensory cortex, and EMG. 4 of them are in the group data of Figure 2 supplement 5.
#    (Figure 7 supplement 1B). Deposited coordinates or region traces are used when there are any.
#    averaged (Figure 2 supplement 3C) cover RSC, V2M, PtA, AC/M2, V2L, V1, BC, M1, Aud, FLS2,
#    supplement 1A; (b) the whole -1 to 1 s trace. The trough is the minimum before the SWR
# Condition comparisons in the figure supplements do not name their test. The p-values printed in
# with its Methods and the legends of the figures and figure supplements. The equations and the
# published author response were read in eLife's own XML of version 2. The only supplementary file
# eLife lists is an MDAR checklist; the "supplementary Methods" the Results mention are the
# of Figure 3, figure supplement 2):
#   - The legend of Figure 3, figure supplement 3 counts 304 time and 374 distance cells (678);
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# paper/10.3389-fphar.2018.00332.txt): main text, Materials and Methods, legends, and the supplement
# (Data_Sheet_1.pdf, Supplementary Figures 1 to 4). The writer of this file read no figure image. The
# check of 2026-12-26 read the figures, in the supplement's PDF and in the publisher's open access PDF
# other two. Fig. 2D, all three. Figs. 4D, 5D, 6D and Supplementary Fig. 4, CAAX against each of the
# - dR/R0 in 100 uM MDL (Fig. 5D) -8, -15, -4 percent; in 30 uM MDL (Supplementary Fig. 4) -3, -8, -1.
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work/bp; f=$(git log --all --format=%h -- '*load_time_frequency_data_single_subject.m' | head -1); grep -n "function\|normaliz\|baseline\|mean(" $(find . -name '*load_time_frequency_data_single_subject.m') | head -70; sed -n 325,420p $TMPDIR/work/supp.txt | head -5
```

```
1:function time_frequency_data = bemobil_load_time_frequency_data_single_subject(input_path, subject, channels, epochs_info,...
2:    timewarp_name, trial_normalization, times, timeIndices, freqs, freqIndices, baseline_start_end, experiment_conditions_to_plot,...
3:    epoch_rejections, epoch_rejections_for_baseline,use_channel_data)
18:            epochs_info, timewarp_name, trial_normalization, times, timeIndices, freqs, freqIndices, baseline_start_end, experiment_conditions_to_plot,...
19:            epoch_rejections, epoch_rejections_for_baseline);
23:            epochs_info, timewarp_name, trial_normalization, times, timeIndices, freqs, freqIndices, baseline_start_end, experiment_conditions_to_plot,...
24:            epoch_rejections, epoch_rejections_for_baseline);
40:grand_average_base_power = mean(grand_averages_base_power,2);
44:grand_average_base_power_ersp = mean(cat(3,grand_averages_base_power_ersp{:}),3);
51:grand_average_raw_power = mean(cat(3,grand_averages_raw_power{:}),3);
64:grand_average_erspboot = nanmean(grand_averages_erspboot);
73:grand_average_n_epochs_baseline = grand_averages(1).n_epochs_baseline;
74:time_frequency_data.grand_average.n_epochs_baseline = grand_average_n_epochs_baseline;
76:time_frequency_data.grand_average.all_epochs_base_power_unnormalized = [grand_averages.all_epochs_base_power_unnormalized];
85:    this_condition_base_power = mean(this_conditions_base_power,2);
89:    this_condition_base_power_ersp = mean(cat(3,this_conditions_base_power_ersp{:}),3);
96:    this_condition_raw_power = mean(cat(3,this_conditions_raw_power{:}),3);
109:    this_condition_erspboot = nanmean(this_conditions_erspboot);
118:    this_condition_n_epochs_baseline = this_conditions(1).n_epochs_baseline;
119:    time_frequency_data.(['condition_' num2str(condition)]).n_epochs_baseline = this_condition_n_epochs_baseline;
[... 8 more lines not kept]
```

**Agent**

Everything needed is in hand, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/work/gen.py <<'PY'
import yaml,re,sys
HEAD='''# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
# quote checker needs its extracted text (pypdf was used) next to the main text.
#
# Code read. The paper links no code and has no code or data availability statement. Methods, Data
# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
# the paper names and not as its analysis scripts.
#   BP  github.com/BeMoBIL/bemobil-pipeline, commit 4161fd5f (2024-12-11), the authors' toolbox. Its
#       misc/bemobil_detect_motion_startstops.m says it is the movement detector of this paper, and
#       misc/bemobil_load_time_frequency_data_of_cluster.m has this study's folder (Spot_Rotation) in
#       it. It also holds the repeated clustering. It is later than the paper and may differ from what
#       was run. It has no heading error, reaction time, velocity binning or RSA script.
#   RT  github.com/rsagroup/rsatoolbox_matlab, commit 91ad4335 (2018-10-14), the RSA toolbox.
#
# Data the paper used. 20 healthy adults (11 women, mean age 30.25, SD 7.68); one left after the first
# block with motion sickness, so 19 are analysed. Two conditions per participant, order balanced. physR,
# whole-body rotation with an HTC Vive. joyR, standing before a monitor and turning the view with a
# joystick. 140 trials per condition in 5 blocks of 28, and a 3 min standing baseline before each. A
# trial is pole, button press, red sphere (moves at once, left or right, slow or fast profile), outward
# rotation, sphere stops and turns blue, backward rotation, button press at the remembered heading.
# Sphere end points are 30 to 60, 75 to 105 and 120 to 150 degrees in 3 degree steps, plus filler
# trials at 67 and 112 degrees. EEG 157 channels (129 scalp, 28 neck), 1000 Hz, reference near FCz,
# digitized electrode positions. Head position and orientation (HTC Lighthouse, 90 Hz) in physR, the
# joystick-controlled view rotation in joyR. Feet, hip and shoulder rigid bodies were recorded and not
# analysed. Questionnaires: simulator sickness (SSQ, 3 times) and presence (IPQ, once).
#
# Methods, cited in the criteria by number.
# M1 Movement markers (Methods, Motion capture data analysis). Quaternions, 6 Hz zero-lag low-pass FIR,
#    Euler angles, time derivatives. Absolute yaw velocity (head in physR, joystick-controlled view in
#    joyR). Coarse threshold, the 65% quantile of the complete data set; then onset and offset at a fine
#    threshold of 5% of the maximum velocity in a 2 s window around the movement; no new movement before
#    the last offset; minimum duration 285 ms. Open, and read from BP: the fine threshold is the
#    minimum plus 5% of the range in the 2 s after the coarse crossing (the Methods say 5% of the
#    maximum, the main reading; BP's is the variant). Open: whether "complete data set" is one
#    participant's whole recording or each condition apart. Run both.
# M2 Heading error (Methods, Absolute heading error; Supplement, Methods II). Per trial, yaw after the
#    backward rotation (button press) against the initial yaw. Filler trials out. Trials with errors
#    above 3 SD out, per participant and condition. Trials averaged in the categories 45 (30 to 60), 90
#    (75 to 105) and 135 (120 to 150). The signed error is positive for an overshoot, with its sign
#    inverted for anti-clockwise trials. The supplement reports 131 +/- 1 trials per condition. Open:
#    (i) the 3 SD rule is applied (a) to the absolute errors, above mean + 3 SD, or (b) to the signed
#    errors, beyond 3 SD either side of the mean; (ii) the initial yaw is taken at (a) the button press
#    that starts the sphere or (b) the 200 ms before it (the baseline of the other analyses), expected to
#    agree. Run each.
# M3 Behaviour statistics (Methods, Statistics). SPSS repeated measures ANOVA, condition (physR, joyR) x
#    direction (clockwise, anti-clockwise) x eccentricity (3 levels), Greenhouse-Geisser when sphericity
#    is violated (Mauchly's test, as SPSS gives it). The Methods print the levels as 15, 30 and 45
#    degrees; Results, Figure 1D and the category ranges say 45, 90 and 135, used here. Post hoc paired
#    t-tests, or Wilcoxon signed-rank tests when at least half of the data sets are not normal by the
#    Kolmogorov-Smirnov test; the test printed with each result is used here. Two-sided tests are a
#    standard choice. Raw p-values are judged at 0.05 over the number of comparisons. Open: that number.
#    Readings for the 3-level interaction (a) 9 (3 condition and 6 eccentricity pairs) or (b) 3 per family.
# M4 Components (Methods, ICA; Repetitive clustering approach; ICLabel). Bad channels removed by hand and
#    interpolated (mean 17.6), average reference, 1 Hz high-pass (order 827), bad segments removed by
#    hand, both conditions and baselines appended, AMICA with PCA to the data rank, DIPFIT dipoles with a
#    BEM and measured electrodes. 70 components per participant, clustered on dipoles (weight 6), ERSPs (3),
#    spectra (1) and topographies (1), 10 PCA dimensions, k-means with 50 clusters, 3 SD outliers, 10,000
#    repeats, best solution for the ROI at Talairach 0, -45, 10 with weights 2, -3, -1, -1, -3, -1.
#    ICLabel (classes "brain" and "other", threshold 0.7) then cleans each cluster. Open: the channels and
#    segments removed by hand are not listed, nor is the AMICA configuration. Readings: (a) the authors'
#    own cleaned data, decomposition or rejection lists, where deposited; (b) a new decomposition after
#    automatic rejection, which is a substitution and is to be named as one. Open also: how the other four
#    clusters were picked in the solution optimized for RSC. Only the 70% rule (14 of 19 participants) and
#    their centroids in the legend of Figure 1E are given, so take the qualifying cluster nearest to each.
# M5 ERSP (Methods, ERSP and ERSP group-level analysis; Results, Event-related spectral dynamics;
#    Supplement, Methods III). Epochs of 13 s from 1 s before sphere onset. newtimef, 3 to 100 Hz log
#    spaced, 3 cycles at the lowest frequency, factor 0.5. Linear time-warp to sphere onset, movement
#    onset and movement offset. Epochs out when yaw moves more than 5 degrees before movement onset or the
#    first marker is an offset, then the worst 10% by weighted ranks (Mahalanobis 3, SD 1, mean 1). Each
#    trial divided by its mean activity per frequency (BP), averaged per IC, divided by the mean of the 200
#    ms before sphere onset, averaged over ICs, then participants, then 10 x log10. Tests over
#    participants, against the baseline and between conditions, by permutation (2000) with FDR at 0.01.
#    BP computes them with statcond, paired, mode "bootstrap", on dB values, and EEGLAB's fdr
#    "Parametric"; the Methods say permutation, the main reading, with BP's as the variant. BP divides
#    after averaging power over participants; that is a variant too. Warp targets are the mean latencies
#    over epochs (BP; "mean rotation onset", legend of Figure 3). Open: the pre-stimulus interval of the 5
#    degree rule in the ERSP cleaning (the 500 ms of the reaction time analysis or the 200 ms baseline);
#    whether the 100 ms EEG shift of M6 was applied here too. Run both. The number of times and
#    frequencies is a plotting choice.
#    Bands. Theta 4 to 7 Hz, and alpha with beta 8 to 30 Hz (Results, paragraph 3 of the ERSP section).
#    Where alpha is judged alone its edges are open, (a) 8 to 12 Hz, the usual split of that range, or (b)
#    7 to 12.5 Hz, the alpha bands of M6. "Entire" or "wide" range is 3 to 60 Hz (Results).
#    Window. The outward rotation, from warped movement onset to offset.
#    Decision rule. The paper reads its contours by eye and gives no numbers. Set here: a
#    "desynchronization" or "synchronization" in a band and window is present when the group mean ERSP
#    over it has that sign and it holds FDR-significant bins of that sign. The share of such bins is reported.
# M6 Velocity binning and RSA (Supplement, Methods IV; Methods, EEG activity associated with varying head
#    movement velocity). Hilbert envelope of each IC in 9 bands (4-6.5, 7-9.5, 10-12.5, 13-15.5, 16-18.5,
#    19-21.5, 22-24.5, 25-27.5, 28-30.5 Hz; fourth-order Butterworth). EEG shifted back 100 ms. Movement
#    epochs from the first onset to offset after the sphere, 0.5 to 15 s; epochs with markers or more than
#    5 degrees of yaw in the 200 ms baseline out; then the 20% with the largest mean envelope out. Baseline
#    mean subtracted. Per epoch the samples are split in 10 velocity percentile bins, averaged per bin,
#    then over epochs, then over a participant's ICs, giving 180 values (2 conditions x 9 bands x 10 bins).
#    RDM of 180 x 180 Mahalanobis distances, rank transformed and scaled to 0 to 1 (RT,
#    rankTransform_equalsStayEqual). With one value per entry this is the rank of the absolute difference.
#    Noise estimate, the mean RDM of 1000 shuffles of the 180 values. Test I, each field over participants
#    against 0, right-tailed t-test, FDR 0.0001. Test II, the field's mean above its noise estimate,
#    right-tailed, 10,000 permutations, p = 0.05, uncorrected; Figure 2D shows this one. Percentages are of
#    4005 fields within a condition and 8100 between conditions. Open: what test II permutes, (a) the sign
#    of each participant's observed minus shuffled difference (paired) or (b) the labels of the pooled
#    values of both (unpaired). Run both. Open also: "largest mean value" per IC or per cluster; per IC
#    is taken, since the supplement repeats the procedure for each IC.
#    Velocity grading. "Larger velocity, larger distance" has no measure in the paper. Set here from its
#    description as striping per band: for a band in one condition, the mean distance of each velocity bin to
#    all other fields of that condition (group RDM) rises over the 10 bins (Spearman rho > 0) and
#    the band holds fields significant in test II. For amplitudes, the sign of Spearman's rho between bin
#    number and group mean amplitude.
#
# Tolerances. 10% of the printed value unless the criterion says otherwise. The "+/-" values are SDs
# between participants, not the uncertainty of a mean recomputed on the same participants, so they
# are not used as tolerances.
#
# Places where the paper disagrees with itself, named in the criteria they touch. (1) Supplement text
# against Supplement Figure 1 on where the signed error differs between conditions. (2) Discussion against
# Results on the RSC band modulated by velocity in physR. (3) Results on whether physR shows an initial
# theta synchronization in parietal cortex. (4) The neck cluster is right-sided throughout, except once
# in Supplement, Methods IV ("left-sided"). (5) The RSC centroid printed in Figure 1 is 11.7 units from the
# ROI by its rounded coordinates, and the Methods say 10.2. (6) The 1566 and 1880 ERSP epochs equal the
# printed means over 15 participants, so they are those of a cluster of 15 and not of all 19.
'''
C=[]
def c(id,statement,source,quote=None,stats=None,exp=None,crit=None,dep=None,inferred=None):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if stats:d['statistics']=stats
    if dep:d['depends_on']=dep
    if exp:d['expected']=exp
    if crit:d['criterion']=crit
    C.append(d)
def s(p,rel=None,test=None,stat=None,about=None,n=None,corr=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if n:d['n']=n
    return d
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
N='19 participants'; RA='repeated measures ANOVA'
H='Results, Heading estimation is more accurate for physical rotation, paragraph 1'
c('fig1d-physr-smaller-error','The mean absolute heading error is smaller after physical rotation (physR) than after joystick rotation (joyR), a main effect of rotation condition.',H+'; Figure 1D',
 'the performance data showed that physR resulted in higher accuracy for heading reproduction than joyR ... revealed a significant main effect of “rotation condition”',
 [s(.001,'<',RA+', main effect of rotation condition','F(1,18) = 33.78, partial eta squared = 0.65',n=N)],
 crit='Heading error as M2, ANOVA as M3. Reproduced when the main effect of condition has p < 0.05 and the physR mean is lower, under the readings of M2. F and partial eta squared are reported.')
c('fig1d-eccentricity-effect','The absolute heading error depends on the eccentricity of the outward rotation.',H+'; Figure 1D',
 'revealed a significant main effect of “rotation condition” ... and of “eccentricity”',
 [s(.001,'<',RA+', main effect of eccentricity','F(1.28,23.11) = 26.59, partial eta squared = 0.6',n=N,corr='Greenhouse-Geisser (sphericity)')],
 crit='M2 and M3. Reproduced when the main effect of eccentricity has p < 0.05 and the mean error over both conditions is largest at 135 degrees.')
c('fig1d-interaction','Rotation condition and eccentricity interact in the absolute heading error.',H+'; Figure 1D',
 'as well as a significant interaction between both factors',
 [s(.009,None,RA+', condition by eccentricity','F(1.78,31.97) = 5.75, partial eta squared = 0.24',n=N,corr='Greenhouse-Geisser (sphericity)')],
 crit='M2 and M3. Reproduced when the condition by eccentricity interaction has p < 0.05.')
v=[('physR',45,6.76),('joyR',45,14.4),('physR',90,7.79),('joyR',90,19.73),('physR',135,12.38),('joyR',135,23.83)]
c('fig1d-error-by-eccentricity','The absolute heading error is smaller in physR than in joyR in each eccentricity category (6.76 against 14.4 degrees at 45, 7.79 against 19.73 at 90, 12.38 against 23.83 at 135).',H+'; Figure 1D',
 'the absolute heading error was significantly smaller for the physR than for the joyR condition in all three eccentricity categories (45°: 6.76 ± 2.77 vs. 14.4 ± 8.9; 90°: 7.79 ± 2.21 vs. 19.73 ± 10.16; 135°: 12.38 ± 4.68 vs. 23.83 ± 7.1',
 [s(.001,'<','Wilcoxon signed-rank test',about='physR against joyR, each of the three categories',n=N,corr='judged at a Bonferroni-adjusted threshold')],
 [e(f'{a} mean absolute heading error, {b} degree category',x,round(x/10,2),'degrees') for a,b,x in v],
 'M2, averaged across rotation directions (legend of Figure 1D), Wilcoxon signed-rank tests as M3. How directions are averaged is open, (a) the mean of the two direction means or (b) all trials of the category pooled. Reproduced when, under one reading, the six means are within tolerance and the three tests are significant at the Bonferroni level. Partially reproduced when the three tests hold and a mean is out of tolerance. SDs are reported.')
c('fig1d-joyr-increases','In joyR the absolute heading error increases with eccentricity, with every pair of categories different.',H+'; Figure 1D',
 'an increase of absolute heading errors with increasing eccentricity in the joyR condition (p < 0.01 for all comparisons)',
 [s(.01,'<','Wilcoxon signed-rank test',about='each pair of eccentricity categories in joyR',n=N,corr='judged at a Bonferroni-adjusted threshold')],
 crit='M2, averaged across directions, tests as M3. Reproduced when the joyR means rise from 45 to 90 to 135 degrees and the three paired tests are significant at the Bonferroni level. Partially reproduced when the means rise and two of the three tests are significant.')
c('fig1d-physr-135-only','In physR the error at 135 degrees is larger than at 45 and at 90 degrees.',H+'; Figure 1D; Discussion, paragraph 1',
 'significant differences in the physR condition only for the most eccentric positions of 135° as compared to both 45° and 90°',
 [s(.01,'<','Wilcoxon signed-rank test',about='135 against 45 and against 90 degrees in physR (the level is that of the stars in Figure 1D)',n=N,corr='judged at a Bonferroni-adjusted threshold')],
 crit='M2, averaged across directions, tests as M3. Reproduced when both tests are significant at the Bonferroni level with the larger error at 135 degrees.')
c('fig1d-physr-45-90-same','In physR the absolute heading error does not differ between the 45 and 90 degree categories.',H+'; Figure 1D',
 'but significant differences in the physR condition only for the most eccentric positions of 135° as compared to both 45° and 90°',
 crit='A claim of absence, judged on the Wilcoxon signed-rank test of the paper (M2, M3). Reproduced when the 45 against 90 degree test in physR is not significant at the Bonferroni level. The paper gives no p-value for it. If the two family sizes of M3 disagree, the threshold 0.05/9 (all post hoc tests of the interaction) decides and the other is shown. The mean difference is reported.')
SH='Supplement, Results, Relative heading error'
c('supp-relative-eccentricity','The signed heading error depends on eccentricity, with overshoots at 45 degrees (6.73 degrees on average) and undershoots at 135 degrees (-6.67 on average) in both conditions.',SH+'; Supplement Figure 1',
 'of “eccentricity“ (F1.24,22.34 = 33.63; p < 0.001) ... for both rotation directions the smallest eccentricity category (45°) was associated with a positive error (i.e., overshoot, too far rotation), while the largest eccentricity category (135°) was associated with a negative error (i.e., undershoot, too short rotation)',
 [s(.001,'<',RA+', main effect of eccentricity','F(1.24,22.34) = 33.63',n=N,corr='Greenhouse-Geisser (sphericity)')],
 [e('mean signed heading error, 45 degree category, over conditions and directions',6.73,.67,'degrees'),e('mean signed heading error, 135 degree category, over conditions and directions',-6.67,.67,'degrees')],
 'Signed error as M2, ANOVA as M3. Reproduced when the main effect has p < 0.05 and both means are within tolerance. Partially reproduced when the effect holds and the means have the stated signs in both conditions.')
c('supp-relative-direction','The signed heading error differs between clockwise and anti-clockwise rotations.',SH,
 'The rANOVA revealed a significant main effect of “direction“ (F1,18 = 6.82; p = 0.018)',
 [s(.018,None,RA+', main effect of direction','F(1,18) = 6.82',n=N)],
 crit='Signed error as M2, ANOVA as M3. Reproduced when the main effect of direction has p < 0.05. Supplement Figure 1 shows the more positive values for clockwise rotations; the sign found is reported.')
c('supp-relative-interactions','In the signed heading error, rotation condition interacts with eccentricity, and condition, eccentricity and direction interact.',SH,
 'Two significant interaction effects were present: i) between “rotation condition“ and “eccentricity“ (F1.58,28.42 = 13.27; p < 0.001) and ii) between “rotation condition“, “eccentricity“, and “direction“ (F2,36 = 3.54; p = 0.039)',
 [s(.001,'<',RA,'F(1.58,28.42) = 13.27','condition by eccentricity',N,'Greenhouse-Geisser (sphericity)'),s(.039,None,RA,'F(2,36) = 3.54','condition by eccentricity by direction',N)],
 crit='Signed error as M2, ANOVA as M3. Reproduced when both interactions have p < 0.05, partially reproduced when one has.')
c('supp-relative-joyr-larger','The signed heading error is larger in joyR than in physR at 45 degrees for one rotation direction and at 135 degrees for the other.',SH+'; Supplement Figure 1',
 'the relative heading error was significantly larger for the joyR condition than for the physR condition, depending on the rotation direction and the eccentricity (anti-clockwise: 45°; clockwise: 135 °)',
 [s(.01,'<','paired t-test',about='joyR against physR in the two cells (stars in Supplement Figure 1)',n=N,corr='judged at a Bonferroni-adjusted threshold')],
 crit='Signed error as M2, paired t-tests as M3, joyR against physR in the six cells of direction and eccentricity. "Larger" is read as further from zero. The text and the figure disagree on the cells. Readings (a) anti-clockwise 45 and clockwise 135 (text), (b) clockwise 45 and anti-clockwise 135 (Supplement Figure 1B and 1A). The number of comparisons for this interaction is open too, (i) 6 condition pairs or (ii) 18 with the 12 eccentricity pairs. Reproduced when, under one reading, both cells are significant at the Bonferroni level with joyR further from zero. Partially reproduced when one is.')
c('supp-relative-flip-110','In both conditions and directions the signed error changes from overshoot to undershoot at an eccentricity of about 110 degrees.',SH+'; Supplement Figure 2A and 2B',
 'visual inspection of the relative heading errors in decimal steps revealed for both conditions and rotation directions a flip from “overshoot“ to “undershoot“ errors at about 110°',
 exp=[e('eccentricity at which the signed heading error changes sign',110,11,'degrees')],
 crit='Signed error as M2, in the 10 degree categories of Supplement Figure 2 (25 to 145 degrees, each +/- 5). The paper judged by eye. The sign change is taken where the line between category values crosses zero, last crossing from positive to negative. Open is the group value, (a) the median over participants, as the boxplots draw, or (b) the mean. Filler trials are excluded by the text and are needed for categories 65 and 115 to be full, so show both. Reproduced when, under one reading, the crossing is within tolerance in all four combinations of condition and direction; partially reproduced for two or three.')
c('supp-reaction-time','Rotation starts sooner after the sphere appears in physR (0.48 s) than in joyR (1.12 s).','Supplement, Results, Reaction times; Supplement Figure 3',
 'The rANOVA revealed a significant main effect of “rotation condition“ (F1,18 = 68.37; p < 0.001), showing significantly shorter reaction time for “physR“ (0.48 ± 0.22 s) than for “joyR“ (1.12 ± 0.31 s)',
 [s(.001,'<',RA+', main effect of rotation condition','F(1,18) = 68.37',n=N)],
 [e('mean reaction time, physR',.48,.048,'s'),e('mean reaction time, joyR',1.12,.112,'s')],
 'Reaction time is the time from sphere onset to the first movement onset (M1). Trials are rejected when the yaw range exceeds 5 degrees in the 500 ms before the sphere or between sphere and movement onset, when the first marker is an offset, or when there is no onset while the sphere is shown (Supplement, Methods II). Mean per participant, condition and direction, 2 x 2 repeated measures ANOVA. Reproduced when the condition effect has p < 0.05 and both means are within tolerance, under one reading of M1. Partially reproduced when the effect holds and a mean is out of tolerance. Valid trials (paper 110 +/- 20 and 127 +/- 20) are reported.')
c('supp-reaction-time-no-direction','Reaction time does not depend on rotation direction, and direction does not interact with condition.','Supplement, Results, Reaction times',
 'showing significantly shorter reaction time for “physR“ (0.48 ± 0.22 s) than for “joyR“ (1.12 ± 0.31 s). No further significant effects were obtained',
 crit='A claim of absence, judged on the 2 x 2 ANOVA of supp-reaction-time. Reproduced when neither the direction effect nor the interaction has p < 0.05. Effect sizes are reported.',dep=['supp-reaction-time'])
ip=[('general presence',3.63),('spatial presence',4.31),('involvement',2.75),('experienced realism',1.55)]
Q='Supplement, Results, Simulator Sickness Questionnaire (SSQ) and Igroup Presence Questionnaire (IPQ)'
c('supp-presence','Participants felt a degree of presence in the virtual environment of the physR condition (general 3.63, spatial 4.31, involvement 2.75, realism 1.55 on a 0 to 6 scale).',Q+', first paragraph',
 '(general presence: 3.63 ± 1.71; spatial presence: 4.31 ± 1.36; involvement: 2.75 ± 1.56; experienced realism: 1.55 ± 1.06)',
 exp=[e('mean IPQ score, '+a,x,round(x/10,3),'scale points (0 to 6)') for a,x in ip],
 crit='Per participant the mean over the items of each subscale, one item for general presence (Supplement, Methods II), then the mean over 19 participants. Reproduced when the four means are within tolerance.')
ss=[('nausea, baseline',.06),('nausea, physR',.26),('nausea, joyR',.3),('oculomotor, baseline',.23),('oculomotor, physR',.61),('oculomotor, joyR',.53),('disorientation, baseline',.05),('disorientation, physR',.27),('disorientation, joyR',.14)]
W='Wilcoxon signed-rank test, post hoc'
c('supp-sickness-increase','Simulator sickness scores are very low and rise slightly from baseline after both conditions, except that disorientation after joyR does not differ from baseline at the Bonferroni level.',Q+', SSQ paragraphs',
 'while overall the SSQ scores were very low (grand-averages < 1), SSQ in both rotation conditions was slightly increased compared to the baseline',
 [s(.004,None,RA,'F(1.48,26.57) = 7.93','nausea, effect of condition (baseline, physR, joyR)',N,'Greenhouse-Geisser (sphericity)'),
  s(.002,None,W,about='nausea, baseline against physR',n=N),s(.004,None,W,about='nausea, baseline against joyR',n=N),
  s(.001,'<',RA,'F(2,36) = 10.44','oculomotor, effect of condition',N),
  s(.002,None,W,about='oculomotor, baseline against physR',n=N),s(.006,None,W,about='oculomotor, baseline against joyR',n=N),
  s(.002,None,RA,'F(2,36) = 7.45','disorientation, effect of condition',N),
  s(.003,None,W,about='disorientation, baseline against physR',n=N),s(.03,None,W,about='disorientation, baseline against joyR, not significant after Bonferroni correction',n=N)],
 [e('mean SSQ score, '+a,x,max(.005,round(x/10,3)),'scale points (0 to 4)') for a,x in ss],
 'Per participant the mean over the items of each subscale (Supplement, Methods II). One-way repeated measures ANOVA on the three administrations, as the degrees of freedom show (the supplement names two levels), and Wilcoxon signed-rank tests at 0.05/3. Tolerance 10%, or half the last printed digit where that is larger. Reproduced when the means are within tolerance, the three ANOVAs have p < 0.05, and all post hoc tests against baseline are significant except disorientation in joyR. Partially reproduced when the three ANOVAs hold.')
c('supp-sickness-same','Simulator sickness does not differ between physR and joyR in any subscale.',Q+', SSQ paragraphs',
 'SSQ for both rotation conditions was similar in each of the subscores',
 crit='A claim of absence. Reproduced when none of the three Wilcoxon signed-rank tests of physR against joyR is significant at 0.05/3 (M3, three pairs per subscale). Mean differences are reported.')
M='Methods, Clustering results for RSC (cluster #16)'
CC=' Cluster as M4. The centroid is compared with the one in the legend of Figure 1E. It should lie within 17.2 units of it, the square root of the RSC spread of 296 (the average squared distance of a component from its centroid), the only measure of spread the paper gives; 10% of a coordinate near zero means nothing. '
c('fig1e-rsc-cluster','Source clustering gives a cluster in or near the retrosplenial complex (Talairach 8, -42, 18, BA30), with components from 15 of 19 participants.',M+', paragraph 1; Figure 1E',
 'The final solution for the RSC cluster contained the ICs from 15 participants, a ratio of 1.13 ICs per participant, a mean RV of 10.3%, and a spread of 296 with a distance of 10.2 units in the Talairach space',
 exp=[e('participants in the RSC cluster',15,1.5),e('components per participant, RSC cluster',1.13,.113),e('mean residual variance, RSC cluster',10.3,1.03,'percent'),e('spread of the RSC cluster',296,29.6,'squared Talairach units'),e('distance of the RSC centroid from the ROI',10.2,1.02,'Talairach units')],
 crit='Judged on the expected values.'+CC+'Reproduced when the five values are within tolerance and the centroid is as close as stated. Partially reproduced when the centroid is and at least 14 participants (70%) contribute. Under reading (b) of M4 the outcome rests on that substitution.')
ex=[]
for nm,p,r,rv in [('right parietal',14,1.43,12.4),('occipital',15,1.46,8.2)]:
    ex+=[e(f'participants in the {nm} cluster',p,p/10),e(f'components per participant, {nm} cluster',r,round(r/10,3)),e(f'mean residual variance, {nm} cluster',rv,round(rv/10,2),'percent')]
c('fig1e-parietal-occipital-clusters','The same solution holds a right inferior parietal cluster (Talairach 44, -63, 23, BA39; 20 components of 14 participants) and an occipital cluster (9, -81, 20, BA18; 22 components of 15 participants).',M+', paragraph 2; Figure 1E',
 'The final solution for the right parietal cluster contained 20 ICs from 14 participants, a ratio of 1.43 ICs per participant, and a mean RV of 12.4%. The final solution for the occipital cluster contained 22 ICs from 15 participants, a ratio of 1.46 ICs per participant, and a mean RV of 8.2%',
 exp=ex,dep=['fig1e-rsc-cluster'],crit='Judged on the expected values.'+CC+'Reproduced when this holds for both clusters, partially reproduced when both centroids are as close as stated with at least 14 participants each.')
ex=[]
for nm,p,r,rv in [('eye',14,1.86,23.1),('neck',16,1.25,34.8)]:
    ex+=[e(f'participants in the {nm} cluster',p,p/10),e(f'components per participant, {nm} cluster',r,round(r/10,3)),e(f'mean residual variance, {nm} cluster',rv,round(rv/10,2),'percent')]
c('fig1e-eye-neck-clusters','The same solution holds an eye movement cluster (Talairach 4, 46, -28; 26 components of 14 participants) and a right neck muscle cluster (54, -85, -10; 20 components of 16 participants).',M+', paragraph 2; Figure 1E',
 'For the eye cluster, 26 ICs from 14 participants were included with a ratio of 1.86 ICs per participant and a mean RV of 23.1%. The neck cluster contained 20 ICs from 16 participants, a ratio of 1.25 ICs per participant and a mean RV of 34.8%',
 exp=ex,dep=['fig1e-rsc-cluster'],crit='Judged on the expected values.'+CC+'Reproduced when this holds for both clusters, partially reproduced when both centroids are as close as stated with at least 14 participants each.')
SV='Supplement, Results, Single trial movement velocity binning'
b=[9,13,16,19,22,26,30,36,41,47]; t=[1,2,3,4,4,5,5,4,5,5]
c('supp-velocity-bins','The outward rotation lasts 3.9 s on average (3.8 s in physR, 4 s in joyR), and its velocity percentile bins span 0 to 47 degrees/s.',SV,
 'The average “movement“ epoch duration was 3.9 ± 0.7 s (physR: 3.8 ± 0.7 s; joyR: 4 ± 0.7 s). The ranges for the obtained velocity bins were on average',
 exp=[e('mean movement epoch duration, physR',3.8,.38,'s'),e('mean movement epoch duration, joyR',4,.4,'s')]+[e(f'upper edge of velocity bin {i+1}',x,y,'degrees/s') for i,(x,y) in enumerate(zip(b,t))],
 crit='Movement epochs and percentile bins as M6, markers as M1. Bin edges are averaged over epochs and participants. The tolerance of each edge is the spread printed with it. Epoch rejection by EEG amplitude needs a cluster; without one, all epochs that pass the movement rules are used and this is stated. Open is the average over conditions, (a) the mean of the two condition means or (b) all epochs pooled. Reproduced when, under one reading, both durations and all ten edges are within tolerance; partially reproduced when both durations and at least seven edges are.')
R='Results, Head rotation velocity differentiates oscillatory neural activity'
def rsa(id,nm,st,q,vals,n,cl):
    ex=[]
    for lab,x in zip(['physR','joyR','physR against joyR'],vals):
        ex.append(e(f'RDM fields significant against the noise estimate, {nm} cluster, {lab}',x,.5 if x==0 else round(x/10,1),'percent'))
    c(id,st,f'Supplement, Results, RSA group level statistics for cluster {nm}; Figure 2D',q,exp=ex,dep=[cl],
      crit='RSA as M6, test II. The tolerance of a printed 0% is 0.5 points, its rounding. The percentages of test I (testing against 0) are reported beside it. Reproduced when, under one reading of the permutation, the three percentages are within tolerance. Partially reproduced when they are not but have the same order as the paper'+"'s.")
c('fig2-neck-amplitude-velocity','In the neck muscle cluster amplitudes rise with rotation velocity over a wide frequency range, most in theta and beta, and the distance grows with velocity only in physR (beta, 13 to 27.5 Hz).',R+', paragraph 2; Figure 2, first row',
 'For the cluster representing activity of right-lateralized neck muscles, increasing grand average IC amplitudes were visible with increasing rotation velocities across a wide range of frequencies, most pronounced for the theta and beta bands ... was only observed for the physR condition with increasing Mahalanobis distance with increasing movement velocity for the neck muscle cluster (beta range 13–27.5 Hz)',
 dep=['fig1e-eye-neck-clusters'],crit='Amplitudes and velocity grading as M6, in physR. Reproduced when amplitude rises with velocity in at least five of the nine bands, among them 4-6.5 Hz and most of the five bands from 13 to 27.5 Hz, the distance is graded in most of those five in physR, and no band is graded in joyR. Partially reproduced when the amplitude part holds alone. "Most" and "wide" have no number in the paper; more than half is set here.')
rsa('supp-rsa-neck','right neck','In the neck cluster 39% of RDM fields exceed the noise estimate in physR, 0% in joyR and 30% between conditions.',
 'permutation-significant results were obtained for 39 % (physR) of RDM fields, 0 % (joyR), and 30 % (physR vs. joyR)',(39,0,30),16,'fig1e-eye-neck-clusters')
c('fig2-eye-amplitude-velocity','In the eye cluster theta amplitude falls with rotation velocity, and both conditions show velocity-graded distances in theta (4 to 6.5 Hz).',R+', paragraph 2; Figure 2, second row',
 'For the IC cluster representing eye movements, in contrast, decreased grand average amplitudes with increasing movement velocity, restricted to the theta frequency range, were observed ... for the eye cluster, both movement conditions revealed velocity-associated modulations (theta range 4–6.5 Hz)',
 dep=['fig1e-eye-neck-clusters'],crit='Amplitudes and velocity grading as M6 in the 4-6.5 Hz band. The paper does not say in which condition the amplitude falls. Readings (a) each condition, (b) the mean of both. Reproduced when, under one reading, amplitude falls with velocity and the distance is graded in both conditions. Partially reproduced when one of the two parts holds. The other eight bands are reported, for "restricted to".')
rsa('supp-rsa-eye','eye','In the eye cluster 20% of RDM fields exceed the noise estimate in physR, 35% in joyR and 40% between conditions.',
 'Permutation-significant results were obtained for 20 % (physR) of RDM fields, 35 % (joyR), and 40 % (physR vs. joyR)',(20,35,40),14,'fig1e-eye-neck-clusters')
BR=['fig1e-rsc-cluster','fig1e-parietal-occipital-clusters']
c('fig2-brain-amplitude-falls','In the RSC, parietal and occipital clusters amplitudes fall with increasing rotation velocity across 4 to 30.5 Hz in both conditions.',R+', paragraph 3; Figure 2B, rows 3 to 5',
 'In the brain clusters (RSC, right parietal, occipital) both joyR and physR conditions showed velocity dependent variations in Hilbert-transformed amplitudes throughout the entire frequency range with decreasing amplitudes associated with increasing velocities',
 dep=BR,crit='Amplitudes as M6. The paper gives no test for this. Reproduced when Spearman rho between velocity bin and group mean amplitude is negative in more than half of the nine bands in each of the six combinations of cluster and condition. Partially reproduced for three to five combinations. The number of bands is reported for each.')
c('fig2-joyr-broad-distance','In joyR the distance grows with velocity in broad ranges of about 4 to 21.5 Hz, in theta and alpha in all three brain clusters and in beta in RSC and occipital cortex.',R+', paragraph 3; Figure 2D, rows 3 to 5',
 'in joyR, increasing distance was observed in all three clusters in broad frequency ranges of approx. 4–21.5 Hz (theta, alpha bands: RSC, parietal, occipital; beta: RSC, occipital)',
 dep=BR,crit='Velocity grading as M6, joyR quadrant. Theta is the 4-6.5 Hz band, alpha 7-9.5 and 10-12.5, beta 13-15.5, 16-18.5 and 19-21.5. A range counts when at least one of its bands is graded. Reproduced when theta and alpha count in all three clusters and beta counts in RSC and occipital. Partially reproduced when alpha counts in all three.')
c('fig2-physr-narrow-distance','In physR the distance grows with velocity only in alpha in RSC (7 to 9.5 Hz) and in alpha and low beta in parietal cortex (10 to 15.5 Hz).',R+', paragraph 3; Figure 2D, rows 3 and 4',
 'for physR the effect was pronounced only in the alpha (RSC, 7–9.5 Hz) and alpha/beta frequency ranges (parietal: 10–15.5 Hz)',
 dep=BR,crit='Velocity grading as M6, physR quadrant. "Pronounced" is read as holding the largest share of significant fields. For RSC the band is 7-9.5 Hz; for parietal cortex it is one of 10-12.5 and 13-15.5 Hz. Reproduced when in each cluster the band with the most significant fields is a named one and is graded. Partially reproduced in one cluster. The Discussion (paragraph 3) instead puts the RSC modulation in physR mainly in theta; the 4-6.5 Hz result is shown as a variant.')
c('fig2-occipital-physr-none','In occipital cortex velocity does not modulate the distances in physR.',R+', paragraph 3; Figure 2D, row 5; Discussion, paragraph 3',
 'without significant velocity-associated distance modulations in the occipital cortex',
 dep=['fig1e-parietal-occipital-clusters'],crit='A claim of absence, judged on test II of M6 in the physR quadrant of the occipital cluster, where the supplement prints 0% of fields. Reproduced when the share of significant fields is below 0.5%, its rounding, under the paired reading of the permutation; the unpaired reading is shown. The share and the largest mean distance are reported.')
rsa('supp-rsa-rsc','RSC','In the RSC cluster 7% of RDM fields exceed the noise estimate in physR, 14% in joyR and 15% between conditions.',
 'Permutation-significant results were obtained for 7 % (physR) of RDM fields, 14 % (joyR), and 15 % (physR vs. joyR)',(7,14,15),15,'fig1e-rsc-cluster')
rsa('supp-rsa-parietal','right parietal cortex','In the parietal cluster 5% of RDM fields exceed the noise estimate in physR, 16% in joyR and 33% between conditions.',
 'Permutation-significant results were obtained for 5 % (physR) of RDM fields, 16 % (joyR), and 33 % (physR vs. joyR)',(5,16,33),14,'fig1e-parietal-occipital-clusters')
rsa('supp-rsa-occipital','occipital cortex','In the occipital cluster 0% of RDM fields exceed the noise estimate in physR, 22% in joyR and 44% between conditions.',
 'Permutation-significant results were obtained for 0 % (physR) of RDM fields, 22 % (joyR), and 44 % (physR vs. joyR)',(0,22,44),15,'fig1e-parietal-occipital-clusters')
E='Results, Event-related spectral dynamics differ between physical and visual flow only rotation'
def f(t,about): return s(.01,'<','permutation test, 2000 permutations',about=about,corr='FDR',n=t)
c('fig3-neck-ersp','Neck muscle activity desynchronizes over the whole frequency range during the joyR outward rotation, most in theta and alpha, and synchronizes up to 10 Hz during physR.',E+', paragraph 2; Figure 3B, row 1',
 'For the clusters representing neck muscle activity (Fig. 3 B, 1st row), significant desynchronizations in the entire frequency range, most pronounced for the theta and alpha bands, were visible in the joyR condition while in the physR condition significant and long-lasting synchronizations up to 10 Hz',
 [f('16 participants','ERSP against baseline, within each condition')],dep=['fig1e-eye-neck-clusters'],
 crit='ERSP and decision rule as M5. Reproduced when joyR shows desynchronization in theta, alpha and 13 to 60 Hz, lower in theta and alpha than above 13 Hz, and physR shows synchronization in 3 to 10 Hz. Partially reproduced when one condition holds.')
c('fig3-eye-ersp','Eye movement activity desynchronizes over the whole frequency range during joyR, and synchronizes in alpha and high beta during physR.',E+', paragraph 2; Figure 3B, row 2',
 'the time-warped ERSPs revealed pronounced desynchronizations in the entire frequency range during joystick rotations while no clear modulation in the lower frequency bands but significant synchronization in the alpha and higher beta bands were observed for the physical outward rotation',
 [f('14 participants','ERSP against baseline, within each condition')],dep=['fig1e-eye-neck-clusters'],
 crit='ERSP and decision rule as M5. "Higher beta" has no edges in the paper; 22 to 30.5 Hz, the top three bands of M6, is taken, and 20 to 30 Hz is shown. Reproduced when joyR shows desynchronization in theta, alpha and 13 to 60 Hz, and physR shows synchronization in alpha and higher beta. Partially reproduced when one condition holds. The theta result in physR is reported.')
c('fig3-rsc-difference','In RSC spectral power differs between physR and joyR over 3 to 60 Hz, with the largest relative increases for physR in theta (4 to 7 Hz) and in alpha and beta (8 to 30 Hz).',E+', paragraph 3; Figure 3B, row 3',
 'For the RSC (Fig. 3 B, 3rd row), power differences between physR and joyR were present in a wide frequency range from 3 to 60 Hz. The largest differences in terms of power increases in the RSC were observed in the 4–7 Hz theta range, as well as in the alpha and beta frequency ranges (8–30 Hz)',
 [f('15 participants','joyR minus physR')],dep=['fig1e-rsc-cluster'],
 crit='ERSP and difference test as M5, in the outward rotation. Reproduced when physR exceeds joyR with FDR-significant bins in 4 to 7 Hz and in 8 to 30 Hz, significant bins of either sign occur between 30 and 60 Hz, and the mean difference in each of the first two ranges is larger than that in 30 to 60 Hz. Partially reproduced when physR exceeds joyR with significant bins in one of the first two ranges.')
c('fig3-rsc-physr-synchronization','During physical rotation RSC shows wide-band synchronization.','Abstract; Figure 3B, row 3; Results, Event-related spectral dynamics, paragraph 3',
 'During physical rotation, varying rotation velocities were accompanied by pronounced wide frequency band synchronization in RSC, the parietal and occipital cortices',
 [f('15 participants','physR ERSP against baseline')],dep=['fig1e-rsc-cluster'],
 crit='ERSP and decision rule as M5, physR. Only RSC is judged here; the other two clusters have their own claims. "Wide" is read as both theta and alpha to beta (8 to 30 Hz). Reproduced when both show synchronization, partially reproduced when one does. The Discussion (paragraph 5) names theta and beta as the main bands; each band is reported.')
c('fig3-parietal-joyr','In parietal cortex joyR gives an initial theta synchronization after sphere onset, then a desynchronization that starts below 9 Hz and later extends to beta and gamma.',E+', paragraph 3; Figure 3B, row 4',
 'In parietal cortex, both movement conditions led to an initial synchronization in the theta band with onset of the sphere. In the joyR condition, this was followed by an early desynchronization of frequencies up to 9 Hz that later extended to higher frequencies including the beta and gamma band',
 [f('14 participants','joyR ERSP against baseline')],dep=['fig1e-parietal-occipital-clusters'],
 crit='ERSP and decision rule as M5, joyR. The initial window is sphere onset to movement onset. Reproduced when theta synchronizes in it, 3 to 9 Hz and 13 to 30 Hz desynchronize during the outward rotation, and the first significant negative bin comes earlier in 3 to 9 Hz than in 13 to 30 Hz. Gamma (30 to 60 Hz) is reported. Partially reproduced when the desynchronization holds in both ranges without the rest.')
c('fig3-parietal-physr','In parietal cortex physR gives an initial synchronization that moves from theta and alpha to alpha and beta, without the wide-band desynchronization of joyR.',E+', paragraph 3; Figure 3B, row 4',
 'For physical outward rotations, an initial burst of synchronization shifted from the theta and alpha band to the alpha and beta bands',
 [f('14 participants','physR ERSP against baseline')],dep=['fig1e-parietal-occipital-clusters'],
 crit='ERSP and decision rule as M5, physR. Reproduced when theta and alpha synchronize between sphere onset and movement onset, and alpha and beta (13 to 30 Hz) synchronize during the outward rotation. Partially reproduced when only the second holds. An earlier sentence of the paragraph denies an initial synchronization in physR for both posterior clusters; the sentence quoted here is the specific one and is followed.')
c('fig3-occipital-joyr','In occipital cortex joyR gives an early theta synchronization, then desynchronization over the whole frequency range during the outward rotation.',E+', paragraph 3; Figure 3B, row 5',
 'we observed desynchronization in the entire frequency range during joystick rotations following a short burst of low frequency synchronization after onset of the sphere ... For the occipital cluster, a similar pattern of early synchronization in the theta range followed by desynchronization during outward rotation like in the parietal cluster was visible',
 [f('15 participants','joyR ERSP against baseline')],dep=['fig1e-parietal-occipital-clusters'],
 crit='ERSP and decision rule as M5, joyR. Reproduced when theta synchronizes between sphere onset and movement onset, and theta, alpha and 13 to 60 Hz desynchronize during the outward rotation. Partially reproduced when the desynchronization holds alone.')
c('fig3-occipital-physr','In occipital cortex physR desynchronizes only theta, around the middle of the outward rotation, with short initial alpha bursts and longer gamma synchronization.',E+', paragraph 3; Figure 3B, row 5',
 'For the physical outward rotation, in contrast only the theta range demonstrated significant desynchronizations approximately during the apex of the outward rotations accompanied by shorter initial bursts of alpha and longer lasting bursts of gamma synchronization',
 [f('15 participants','physR ERSP against baseline')],dep=['fig1e-parietal-occipital-clusters'],
 crit='ERSP as M5, physR. Gamma is 30 to 60 Hz. The time of the apex has no definition in the paper; the middle half of the warped rotation is set here. Reproduced when FDR-significant negative bins occur in theta within it, the significant bins in alpha are positive, and those in gamma are mostly positive. Partially reproduced when the theta part or the gamma part holds.')
c('fig3-alpha-desync-joyr','Alpha desynchronizes over the joyR outward rotation in occipital and parietal cortex, and less in RSC.','Discussion, paragraph 5; Figure 3B, rows 3 to 5',
 'ERSPs over the entire time course of the outward rotation in the joyR condition displayed pronounced desynchronization of alpha oscillations in the occipital and parietal areas and, to a lesser degree, also in the RSC',
 [f('15 (RSC, occipital) and 14 (parietal) participants','joyR ERSP against baseline')],dep=BR,
 crit='ERSP and decision rule as M5, joyR, alpha. Reproduced when all three clusters show desynchronization and the mean alpha ERSP is least negative in RSC. Partially reproduced when occipital and parietal cortex show it and RSC does not, or the order fails. The two alpha readings of M5 apply.')
c('fig3-no-alpha-desync-physr','Alpha desynchronization is absent in RSC, parietal and occipital cortex during physical rotation.','Abstract; Discussion, paragraph 5; Figure 3B, rows 3 to 5',
 'The present study used a baseline in which participants stood still before the rotation revealing no alpha desynchronization during active physical rotations',
 dep=BR,crit='A claim of absence, judged on the test of the paper (M5, FDR at 0.01 over the time-frequency plane, physR against baseline). Reproduced when no cluster has a significant negative bin in 8 to 12 Hz during the outward rotation; the 7 to 12.5 Hz result is shown as a variant. The mean alpha ERSP of each cluster is reported.')
doc=dict(schema_version=2,paper='doi:10.1038/s41598-021-97749-8',claims=C)
for x in C:
    for k in('statement','source','criterion'):
        assert ': ' not in x.get(k,''),(x['id'],k)
        assert ' #' not in x.get(k,'') or k=='source',x['id']
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
body=yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=98)
full=HEAD+body
for bad in ('—',):assert bad not in full
assert not re.search(r'\brather\b',full,re.I)
open(sys.argv[1],'w').write(full)
print(len(C),sum('quote' in x for x in C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
PY
python3 $TMPDIR/work/gen.py claims/gramann-2021.yaml && python tools/claims_check.py claims/gramann-2021.yaml paper/*.txt $TMPDIR/work/supp.txt; echo ==; python tools/claims_check.py claims/gramann-2021.yaml paper/*.txt; awk 'length>104' claims/gramann-2021.yaml | head; git status --short | head; sed -n '/^schema/,$p' claims/gramann-2021.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/ (the baseline of the other analyses), expected to$/ (the baseline of the other/; s/^#    agree\. Run each\.$/#    analyses). Run each./' claims/gramann-2021.yaml; grep -n -A1 "b) the 200 ms before it" claims/gramann-2021.yaml; python tools/claims_check.py claims/gramann-2021.yaml paper/*.txt $TMPDIR/work/supp.txt; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gramann-2021.yaml` with 42 claims. The quote checker reports 0 problems when it is given the main text and the supplement together.

**To check it:** the prescribed command, with the main text only, reports 26 problems (18 quotes and 8 p-values). All of them come from the supplement, which is stored only as a PDF. The second reader has to extract its text and pass it as a second file. I did that with pypdf, and the extracted file is not kept.

## Text read
- **Main text:** the version of record (PMC8440696), including Methods.
- **Supplement:** MOESM1, all 23 pages.
- **Figures:** there is no PDF of the main text, so I read Figures 1 to 3 as images on the publisher's site.
- **Code:** the paper links none. I read two toolboxes it relies on: the authors' `bemobil-pipeline` (4161fd5f) and the RSA toolbox (91ad4335). The first is later than the paper, so it may differ from what was run. It names this paper as the source of its movement detector.
- **Dataset:** I saw only its title, description and README on the archive.

## Claims

| | Count |
|---|---|
| Claims | 42 |
| With a quote | 42 |
| With statistics | 21 |
| With a criterion | 42 |
| With expected values | 15 |

They cover heading error, reaction time, questionnaires, source clusters, velocity binning with RSA, and the time-frequency results (ERSPs).

## Details the paper leaves open
- **Movement markers:** the threshold quantile is taken over the whole recording or per condition. The toolbox's fine threshold is a variant.
- **Heading error:**
  - The 3 SD outlier rule applies to absolute or signed errors.
  - The initial heading is taken at the button press or over the 200 ms before it.
  - Directions are averaged as two means or pooled.
- **Bonferroni family:** 9 or 3 comparisons for absolute error, and 6 or 18 for signed error.
- **Overshoot to undershoot at about 110°:** group median or mean.
- **ICA:** the channels and segments removed by hand are not listed, nor are the AMICA settings. The readings are the authors' deposited cleaning, or an automatic one named as a substitution.
- **Other four clusters:** the paper does not say how they were picked. I take the qualifying cluster nearest each printed centroid.
- **RSA:** the permutation is paired or unpaired. The condition in which eye-cluster theta amplitude falls is also open.
- **Velocity-bin averages:** the mean of the two conditions, or all epochs pooled.
- **ERSP:**
  - Alpha is 8 to 12 or 7 to 12.5 Hz.
  - The pre-stimulus movement check covers 500 or 200 ms.
  - The 100 ms EEG shift is applied or not.

**Rules I set:** the paper judges ERSP contours and velocity "striping" by eye, without numbers. The decision rules for those claims, and the allowed distance from a printed centroid, are mine and are marked as such.

## Contradictions in the paper
- **Signed error:** the supplement's text and its Figure 1 disagree on which cells differ between conditions. Both are readings.
- **RSC during physical rotation:** Results say velocity modulates alpha, while the Discussion says mainly theta. I follow Results and show theta as a variant.
- **Parietal cortex:** Results both deny and describe an initial synchronization in physical rotation. I follow the more specific sentence.
- **RSC centroid:** it is 11.7 units from the target by its printed coordinates, but the Methods say 10.2.

## Missing from the paper
No text or supplement needed for the claims was missing. The gaps that matter most are the analysis scripts and the manual rejection lists, because every EEG claim except the velocity bins rests on the clusters.

## End of run

33 turns, 5 minutes, $2.49 at API prices, result: success.
