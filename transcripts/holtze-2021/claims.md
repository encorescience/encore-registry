# holtze-2021 · claims · run 51936914964

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools docs; wc paper/*.txt; cat docs/protocol.md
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

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*.txt; ls claims/holtze* ; ls claims/*.yaml | wc -l; grep -l "openneuro" claims/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnins.2021.643705.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnins.2021.643705.supp-Data_Sheet_1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; head -60 claims/dimakopoulos-2022.yaml; ls; ls papers | head; cat papers/datasets/holtze-2021.yaml; grep -rl "ds003516" --include=*.yaml --include=*.json . | head; ls api_schemas tools/api_schemas schemas 2>/dev/null
```

```
Exit code 2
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
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/match/openneuro-ds003516.yaml | cut -c1-1500; mkdir -p $TMPDIR/z; cd $TMPDIR/z; curl -sSL https://zenodo.org/api/records/4541039 | python3 -c "
import json,sys
d=json.load(sys.stdin);print(d['metadata'].get('title'),d['metadata'].get('version'),d['metadata'].get('description'),d['metadata'].get('related_identifiers'))
for f in d['files']:print(f['key'],f['size'],f['links'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/z; curl -sSL -o c.zip "https://zenodo.org/api/records/4626512/files/BjoernHoltze/EEGCompetingSpeakerNameDistraction-v1.2.zip/content"; md5sum c.zip; unzip -z c.zip|tail -1; unzip -q c.zip; find . -name "*.*" -type f | xargs wc -l; cat */README*
```

**Agent calls Bash**

```bash
git ls-remote https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction 2>&1 | head; curl -sSL https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds003516\"){snapshots{tag created} snapshot(tag:\"1.1.0\"){description{Name Authors} readme}}}"}' | python3 -c "
import json,sys
d=json.load(sys.stdin)['data']['dataset'];print(d['snapshots'],d['snapshot']['description']);print(d['snapshot']['readme'])"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The paper's full text and supplement are both present. The linked code (Zenodo v1.2, commit 6f8f897) is available, so I'm reading it now before writing criteria.

**Agent calls Bash**

```bash
cd $TMPDIR/z/*/; for f in bjh_00* bjh_02* bjh_03* bjh_04* bjh_05* bjh_06* bjh_07*; do echo "=== $f"; cat -n $f; done > ../a.txt; for f in bjh_08* bjh_09* extract*; do echo "=== $f"; cat -n $f; done > ../b.txt; wc -c ../a.txt ../b.txt; echo $TMPDIR; pwd
```

```
51967 ../a.txt
 60638 ../b.txt
112605 total
/tmp/claude-1001
/tmp/claude-1001/z/BjoernHoltze-EEGCompetingSpeakerNameDistraction-6f8f897
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/a.txt"
}
```

```
1	=== bjh_00_main_BIDS.m
2	     1	%% bjh_00_main_BIDS
3	     2	% author: Bjoern Holtze
4	     3	% date: 12.05.2020
5	     4	% adapted from: bjh_main_01.m
6	     5	
7	     6	%% General Info %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
8	     7	    MAINPATH = fullfile(pwd, '..', filesep);
9	     8	    
10	     9	    % add EEGLAB path
11	    10	    addpath(fullfile('C:\Users\bjh\Desktop\bjh_name\software\eeglab13_6_5b\'));  
12	    11	    eeglab;
13	    12	    close 'EEGLAB v13.6.5b';
14	    13	    
15	    14	    % add name of folder to which BIDS data was downloaded
16	    15	    BIDS_dataset_name = 'bjh_name';
17	    16	    
18	    17	    SOURCEDATAPATH = [MAINPATH,BIDS_dataset_name,filesep,'sourcedata',filesep];
19	    18	    STIMPATH = [MAINPATH,BIDS_dataset_name,filesep,'stimuli',filesep];
20	    19	    DATAPATH = [MAINPATH,'analysis',filesep];
[... 932 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z/b.txt"
}
```

```
1	=== bjh_08_get_p3_amp_lat.m
2	     1	function bjh_08_get_p3_amp_lat(PATHIN,PATHOUT,load_name,save_name,p3_min,p3_max,smoothwin,amp_win)
3	     2	%% determines the P3 amplitude and latency and stores it in a .txt file 
4	     3	% input:    PATHIN:         [string] path from which .set files will be loaded
5	     4	%           PATHOUT:        [string] path in which .txt files will be stored
6	     5	%           load_name:      [string] name of .mat file to be loaded 
7	     6	%           save_name:      [string] name of .txt file to be saved 
8	     7	%           p3_min:         [double] lower boundary of P3 time window in ms 
9	     8	%           p3_max:         [double] upper boundary of P3 time window in ms
10	     9	%           smoothwin:      [double] length of window for moving average filter in ms
11	    10	%           amp_win:        [double] length of time window around maximum peak in P3 
12	    11	%                           window from which the amplitude is averaged (ms)
13	    12	% 
14	    13	% author: Bjoern Holtze
15	    14	% date: 21.05.2020
16	    15	    
17	    16	    %%% load name_struct %%%
18	    17	    load([PATHIN, load_name, '.mat']);
19	    18	    
20	    19	    Pz = find(strcmp({name_struct.chanlocs.labels},'E04'));
[... 1079 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/t; cd $TMPDIR/t; curl -sSL -o t.zip https://codeload.github.com/mattansb/TBT/zip/refs/heads/master; unzip -qo t.zip; find . -name "*.m"; git ls-remote https://github.com/mattansb/TBT | grep -iE "HEAD|2.5"; cat */tbt_bcr.m */pop_TBT.m */pop_eegmaxmin.m */eegmaxmin.m 2>/dev/null | cut -c1-160 | head -520
```

**Agent calls Bash**

```bash
curl -sSL https://raw.githubusercontent.com/widmann/firfilt/master/pop_eegfiltnew.m | sed -n 1,190p
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/t2; cd $TMPDIR/t2; for f in tbt/pop_TBT.m tbt/tbt_bcr.m eegmaxmin/eegmaxmin.m eegmaxmin/pop_eegmaxmin.m; do echo "=== $f"; curl -sSL https://raw.githubusercontent.com/mattansb/TBT/v2.5.0/$f; done > all.txt; grep -v "^ *uilist" all.txt | cut -c1-170 | head -560
curl -sSL https://raw.githubusercontent.com/widmann/firfilt/master/pop_eegfiltnew.m | sed -n 190,290p
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sSL https://raw.githubusercontent.com/mattansb/TBT/v2.5.0/tbt/tbt_bcr2.m | grep -n -iE "badsegs|badchans|bads\b|interp" | head -50; grep -n "holtze-2021\|openneuro" -r docs/*.md | head -5; which python; sed -n 60,160p claims/dimakopoulos-2022.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/holtze-2021.yaml <<'EOF'
# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
# 15:643705, on OpenNeuro ds003516.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
# Supplementary Figures S1 and S2 with their legends).
#
# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
# 3B, the test of the attended against the ignored increase, any test of the change within one
# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
# Also read, for what its functions do: the TBT plugin at v2.5.0 (the version the Methods name;
# github.com/mattansb/TBT) and pop_eegfiltnew (github.com/widmann/firfilt, current master).
#
# Data the paper used: 25 native German speakers, 4 excluded (2 for hearing thresholds, 1 for
# asymmetric hearing, 1 for movement), 21 analysed (14 female, 24.19 +- 3.93 years). In the code
# the 21 are all but 004, 007, 010 and 016 (bjh_00_main_BIDS.m, incl_subj). Each heard two
# concurrent German narratives by two male speakers (-30 and 30 degrees) and attended to the same
# one throughout, in five 10-min blocks. Blocks 2 to 5 hold the participant's first name 10 times
# each in the ignored narrative (40 names, 20 per condition), and 10 control words each (nouns
# ending a sentence of the ignored narrative). Block 1 has no names. Two of blocks 2 to 5 have
# both narratives equally loud (higher name intelligibility, "omni" in the code), two have the
# ignored one attenuated (lower name intelligibility, "beam"), alternating. EEG: 64-channel cap at
# 500 Hz, nose-tip reference, 15 positions left empty, so 49 channels. Behaviour: a content
# questionnaire of 10 questions after each block, and at the end the number of names each
# participant reported to have detected, per condition. Speech envelopes of both narratives at
# 500 Hz. The code reads, beside the EEG, the stimuli files sig1_<block> and sig2_<block> (the
# envelopes), name_time, control_time, control_envelope_order and name_quest, and the sourcedata
# files with each participant's ICA weights and rejected components. In the code participants are
# numbered so that attended_ch (1 or 2, the attended narrative) is 1,1,2,2 repeated from 001, and
# odd participants have the condition order omni, beam, omni, beam, even ones the reverse.
#
# Methods shared by the criteria below, from the Methods and the code.
#
# "The cleaned EEG" (Methods, Neurophysiological Data, paragraph 1; bjh_02, bjh_03):
# - ICA on data low-passed at 40 Hz and high-passed at 2 Hz (pass-band edges), in 1-s segments
#   with atypical ones rejected (pop_jointprob, 2 SD local and global). The components were
#   rejected by visual inspection, which cannot be repeated by rule, so the deposited weights and
#   component lists are used (the code's run_mode "reproduce"), applied to the unfiltered data,
#   and all but the listed components are projected back.
# - The Methods correct a constant delay of 102 ms between EEG and event markers. The code applies
#   no shift to the events of the BIDS dataset, so they are taken as already corrected, as the
#   code does. A shift of the events by 102 ms, each way, is a variant.
# - Filters are zero-phase Hamming windowed sinc FIR filters (pop_eegfiltnew), low-pass first and
#   then high-pass. The edges in the paper are pass-band edges. With the orders the paper gives,
#   the -6 dB cut-offs are 11.25 and 0.05 Hz for the P3 (orders 660 and 16500), and 16.875 and
#   0.5 Hz for the envelope tracking (orders 440 and 1650).
#
# "The P3 method" (Methods, P3 Component; bjh_04_filter_lp_hp, bjh_05, bjh_06_create_struct_name_erp,
# bjh_08_get_p3_amp_lat):
# - The cleaned EEG, nose reference, 10 Hz low-pass then 0.1 Hz high-pass; epochs -500 to 1500 ms
#   around name and control word onsets in blocks 2 to 5; baseline -500 to 0 ms.
# - A channel is bad in an epoch when its maximum minus its minimum over the epoch exceeds 150 uV
#   ("min/max threshold", as pop_eegmaxmin computes it). With one or two bad channels, these are
#   interpolated (spherical splines) in that epoch; with more than two, the epoch is rejected; a
#   channel bad in more than 30% of epochs is interpolated throughout. This is the Methods' rule.
#   The code's comment says "more than 1 channel", and its call, with TBT v2.5.0, rejects an epoch
#   with two or more bad channels. That is a variant. The paper reports 15 epochs with a single
#   channel interpolated and 16 epochs rejected, over all participants, against which either can
#   be checked.
# - Each participant's average ERP over the kept epochs, at channel Pz (label E04 in the code),
#   smoothed with a 100 ms moving average (50 samples).
# - P3 latency = time of the maximum of the smoothed ERP from 500 to 1200 ms. P3 amplitude = mean
#   of the smoothed ERP within 50 ms either side of that latency. Per condition, or with the
#   conditions pooled, as each claim says.
#
# "The tracking method" (Methods, Speech Envelope Tracking; bjh_04_reref_and_filter_lp_hp, bjh_06,
# bjh_07, bjh_09):
# - The cleaned EEG re-referenced to the common average of the 49 channels, 15 Hz low-pass then
#   1 Hz high-pass, cut into 5-s segments, each channel's segment mean subtracted. No segment is
#   rejected.
# - The deposited envelopes (absolute Hilbert transform, 15 Hz low-pass, first derivative,
#   half-wave rectified, 500 Hz) cut into the same segments.
# - Cross-correlation of each channel with the envelope at lags -1000 to 1000 ms, a positive lag
#   meaning that the EEG follows the envelope. The Methods do not say how it is scaled. The code
#   divides by the root of the product of the two segments' energies (xcorr, "coeff"), followed.
# - Average the cross-correlation functions over segments, then take the SD over the 49 channels at
#   each lag (divided by N, std(...,1) in the code): the cross-correlation magnitude function.
#   Its mean over lags 0 to 500 ms is "the tracking value".
# - Relative to the name: "before" is -5 to 0 s and "after" is 0.6 to 5.6 s from name onset, and
#   "the change" is the after value minus the before value. Over all 40 names, or the 20 of one
#   condition, averaged before the SD is taken.
#
# Wilcoxon signed-rank tests are over the 21 participants, by the normal approximation (code,
# signrank with method "approximate"). MATLAB's own continuity correction of the one-sided tests
# cannot move Z by more than 0.02; if a p-value falls on the other side of 0.05 with and without
# it, both are shown. alpha is 0.05 throughout (Figure 5 to 7 legends). Where a claim gives a Z
# and p under statistics, the attempt reports its own beside them; the criterion decides.
schema_version: 2
paper: doi:10.3389/fnins.2021.643705
claims:
- id: content-questionnaire
  statement: Participants followed the instruction to attend to their assigned narrative,
    answering 88.66% (SD 6.82%) of the content questions on it correctly.
  source: Results, Detected Names and P3 Component, paragraph 1
  quote: Participants correctly answered 88.66% (SD 6.82%) of content questions related to their
    to-be-attended narrative
  expected:
  - quantity: mean percentage of content questions answered correctly
    value: 88.66
    tolerance: 6.82
    unit: '%'
  - quantity: SD over participants of the percentage correct
    value: 6.82
    tolerance: 0.682
    unit: '%'
  criterion: Per participant, the percentage of all content questions answered correctly, "I don't
    know" counted as incorrect (Methods, Behavioral Data under Data Analysis), over the 10
    questions after each of the five blocks (Methods, Behavioral Data under Data Acquisition);
    then the mean and SD over the 21 participants. The tolerance of the mean is the SD the paper
    gives, and of the SD 10%. Reproduced when both are within tolerance, partially reproduced when
    only the mean is.
- id: name-noticed-by-all-but-one
  statement: All but one of the 21 participants reported afterwards that they had noticed their
    name in the to-be-ignored narrative.
  source: Results, Detected Names and P3 Component, paragraph 1
  quote: All but one participant retrospectively reported that they noticed their name in the
    to-be-ignored narrative
  expected:
    quantity: participants who noticed their name, of 21
    value: 20
    tolerance: 0
  criterion: A participant who did not notice the name at all has both condition values set to
    zero (Methods, Behavioral Data under Data Analysis), so the count is of the 21 participants
    with a value above zero in at least one condition. Tolerance 0, as it is a count.
- id: fig3a-name-p3
  statement: One's name in the ignored stream elicits a P3, the mean amplitude from 500 to 1,200 ms
    being larger in response to the name than to the control words.
  source: Results, Detected Names and P3 Component, paragraph 1; Figure 3A
  quote: The mean amplitude in the time window from 500 to 1,200 ms was significantly larger in
    response to the name compared with the control words ( Z = 3.79, p < 0.001)
  statistics:
  - test: one-sided Wilcoxon signed-rank test
    statistic: Z = 3.79
    p: 0.001
    p_relation: "<"
    n: 21 participants
  criterion: By the P3 method (header), conditions pooled, the mean of the smoothed ERP at Pz from
    500 to 1,200 ms for the names and for the control words, per participant, compared with a
    one-sided Wilcoxon signed-rank test (Methods, P3 Component; code
    bjh_09_plot_name_erp_cond_pool.m, which fixes the channel). Reproduced when the name value is
    larger with p < 0.05. The code's epoch rejection rule is shown as a variant.
- id: fig3a-no-p3-to-control
  statement: No P3 is seen in response to the control words.
  source: Results, Detected Names and P3 Component, paragraph 1; Figure 3A
  quote: a P3 component in response to one's name was apparent in the participants' EEG activity,
    while no such effect could be observed in response to the control words
  criterion: The paper gives no test of the control words alone, so how the absence is judged is
    open. Its statistical procedure for the presence of a P3 is the one-sided Wilcoxon signed-rank
    test of the mean amplitude at Pz from 500 to 1,200 ms (Methods, P3 Component). Readings (a)
    that test applied to the control-word values against zero, the baseline level, the absence
    holding when p >= 0.05; (b) the paper's only stated test, name against control, the absence
    holding when the control value is lower with p < 0.05. Values by the P3 method (header),
    conditions pooled. Reproduced when both readings hold and not reproduced when neither does;
    when they differ the protocol's rule for open details applies. The grand mean control
    amplitude is given either way.
- id: fig3a-p3-latency-topography
  statement: The grand-average P3 to the name has a posterior scalp distribution and a latency of
    760 ms after name onset.
  source: Results, Detected Names and P3 Component, paragraph 1; Figure 3A
  quote: The grand average P3 component in response to the name had a posterior scalp distribution
    and a latency of 760 ms after name onset
  expected:
    quantity: latency of the grand-average P3 to the name
    value: 760
    tolerance: 76
    unit: ms
  criterion: By the P3 method (header), conditions pooled. The latency is the time of the maximum,
    from 500 to 1,200 ms, of the smoothed ERP at Pz averaged over participants, which is the
    definition the Methods give for the individual latencies applied to the grand average the
    sentence names; the code does not print it. The median individual latency is reported beside
    it. The paper gives no measure of "posterior". Readings, on the grand-average map at that
    latency, (a) the channel with the largest positive value lies behind the vertex (Cz); (b) the
    mean over the channels behind the vertex is larger than the mean over those in front of it.
    Reproduced when the latency is within tolerance and (a) and (b) both hold, partially
    reproduced when only the latency, or only the topography under both readings, does.
- id: fig3b-detected-names-p3-amplitude
  statement: Participants who reported more detected names tended to have a larger P3 to the name,
    a positive but non-significant correlation (rho = 0.37, p = 0.0516).
  source: Results, Detected Names and P3 Component, paragraph 1; Figure 3B
  quote: There was a positive, but non-significant, trend between the retrospectively reported
    number of detected names and the individual P3 amplitude ( Figure 3B , rho = 0.37, p = 0.0516)
  statistics:
  - test: one-sided Spearman rank correlation
    statistic: rho = 0.37
    p: 0.0516
    n: 21 participants
  expected:
    quantity: Spearman rho, detected names against P3 amplitude
    value: 0.37
    tolerance: 0.037
  criterion: One-sided Spearman rank correlation over the 21 participants (Methods, P3 Component)
    between the P3 amplitude to the name, conditions pooled (P3 method, header), and the reported
    number of detected names, which is the average of the two condition values (Methods, Behavioral
    Data under Data Analysis). The code's Figure 3B plots the higher intelligibility (omni) value
    in its place, which is run as a variant, as the paper's test itself is not in the code.
    Reproduced when rho is within tolerance, partially reproduced when rho is positive but outside
    it, not reproduced otherwise. The one-sided p is reported with whether it stays above 0.05.
    As the paper's p is within 0.002 of the threshold, its side alone does not decide the outcome.
- id: fig4-attended-above-control
  statement: The neural tracking of the to-be-attended speech envelope is stronger than that of a
    control envelope that does not match the EEG.
  source: Results, Validation of Cross-Correlation Approach, paragraph 1; Figure 4A
  quote: Results for this summary score showed a stronger cross-correlation magnitude for the
    to-be-attended than for the control speech envelope ( Z = 4, p < 0.001)
  statistics:
  - test: one-sided Wilcoxon signed-rank test
    statistic: Z = 4
    p: 0.001
    p_relation: "<"
    n: 21 participants
  criterion: By the tracking method (header), the last four 10-min blocks cut into consecutive 5-s
    segments (480 per participant), not time-locked to the name. The control correlates each EEG
    segment with a non-matching segment of the attended envelope (Methods, Speech Envelope
    Tracking, paragraph 2); the code takes another segment of the same block, in the order
    deposited in control_envelope_order, which is used. The tracking values are compared with a
    one-sided Wilcoxon signed-rank test. Reproduced when the attended value is larger with
    p < 0.05.
- id: fig4-ignored-above-control
  statement: The neural tracking of the to-be-ignored speech envelope is stronger than that of the
    control envelope.
  source: Results, Validation of Cross-Correlation Approach, paragraph 1; Figure 4A
  quote: a stronger cross-correlation magnitude for the to-be-ignored than for the control speech
    envelope ( Z = 3.96, p < 0.001)
  statistics:
  - test: one-sided Wilcoxon signed-rank test
    statistic: Z = 3.96
    p: 0.001
    p_relation: "<"
    n: 21 participants
  criterion: As in fig4-attended-above-control (same segments, control and test, from Methods,
    Speech Envelope Tracking, paragraph 2, and the code), for the ignored envelope. Reproduced
    when the ignored value is larger than the control value with p < 0.05.
- id: fig4-attended-above-ignored
  statement: The neural tracking of the to-be-attended speech envelope is stronger than that of the
    to-be-ignored one.
  source: Results, Validation of Cross-Correlation Approach, paragraph 1; Figure 4A
  quote: the neural tracking of the to-be-attended speech envelope was stronger than the neural
    tracking of the to-be-ignored speech envelope ( Z = 1.88, p = 0.03)
  statistics:
  - test: one-sided Wilcoxon signed-rank test
    statistic: Z = 1.88
    p: 0.03
    n: 21 participants
  criterion: As in fig4-attended-above-control (same segments and test, from Methods, Speech
    Envelope Tracking, paragraph 2, and the code), attended against ignored. Reproduced when the
    attended value is larger with one-sided p < 0.05, partially reproduced when its median
    difference is positive without reaching it.
- id: fig4-attended-peak
  statement: The cross-correlation magnitude function of the attended envelope has a prominent peak
    at a lag of 156 ms, with the strongest positive values at bilateral temporal channels.
  source: Results, Validation of Cross-Correlation Approach, paragraph 1; Figure 4A and 4B
  quote: the cross-correlation magnitude function of the to-be-attended speech envelope showed a
    prominent peak at 156 ms time lag with strongest positive cross-correlation values at bilateral
    temporal channels
  expected:
    quantity: lag of the attended peak
    value: 156
    tolerance: 15.6
    unit: ms
  criterion: By the tracking method (header), on the segments of fig4-attended-above-control, the
    magnitude function averaged over participants; the peak is its maximum from 100 to 200 ms (code
    bjh_09_plot_xcorr_cond_pool.m), and must lie inside that window, not at its edge. The map is
    the grand-average cross-correlation per channel at the peak lag, over the last four blocks as
    in the Methods; the code's maps average all five blocks, a variant. The paper does not say
    which channels are "temporal" nor how the strongest are found. Readings (a) in each hemisphere
    the channel with the largest value is among the outer half of that hemisphere's channels by
    distance from the midline; (b) in each hemisphere the mean over the outer half exceeds the
    mean over the inner half. Reproduced when the lag is within tolerance and both readings hold,
    partially reproduced when only the lag, or only the topography under both readings, does.
- id: fig4-ignored-peak
  statement: The cross-correlation magnitude function of the ignored envelope has a prominent peak
    at a lag of 50 ms, with the strongest positive values at fronto-central channels.
  source: Results, Validation of Cross-Correlation Approach, paragraph 1; Figure 4A and 4B
  quote: The cross-correlation magnitude function of the to-be-ignored speech envelope showed a
    prominent peak at 50 ms time lag with strongest positive cross-correlation values at
    fronto-central channels
  expected:
    quantity: lag of the ignored peak
    value: 50
    tolerance: 5
    unit: ms
  criterion: As in fig4-attended-peak, for the ignored envelope, the peak being the maximum of the
    grand-average magnitude function from 0 to 100 ms (code bjh_09_plot_xcorr_cond_pool.m), inside
    that window. The paper does not say which channels are "fronto-central". Readings, with the
    fronto-central channels taken as those in the inner half of their hemisphere or on the midline
    and at or in front of the vertex (Cz), (a) the channel with the largest value is one of them;
    (b) their mean exceeds the mean over the other channels. Reproduced when the lag is within
    tolerance and both readings hold, partially reproduced when only the lag, or only the
    topography under both readings, does.
- id: fig4-control-no-profile
  statement: The cross-correlation magnitude function of the control envelope has no clear temporal
    profile.
  source: Results, Validation of Cross-Correlation Approach, paragraph 1; Figure 4A
  quote: The cross-correlation magnitude function of the control speech envelope did not show a
    clear temporal profile
  criterion: The paper judges this by eye from Figure 4A and gives no test, so the measure is
    open. On the grand-average magnitude functions of fig4-attended-above-control, over the lags
    Figure 4A shows (-150 to 500 ms, code xlim_ms), readings (a) the range (maximum minus minimum)
    of the control function is smaller than that of the attended and of the ignored function; (b)
    the maximum of the control function is below the attended peak and the ignored peak of
    fig4-attended-peak and fig4-ignored-peak. Reproduced when both hold and not reproduced when
    neither does; the ranges and maxima are given.
- id: fig5-ignored-increase
  statement: The neural tracking of the to-be-ignored speech envelope increases from the 5 s before
    to the 5 s after the name.
  source: Results, Cross-Correlation Magnitude Relative to Name Onset, paragraph 1; Figure 5B
  quote: the cross-correlation magnitude of the to-be-ignored speech envelope significantly
    increased from before to after the name occurrence ( Figure 5B , Z = 3.67, p < 0.001)
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: Z = 3.67
    p: 0.001
    p_relation: "<"
    n: 21 participants
  criterion: By the tracking method (header), relative to the name, over all 40 names, the after
    value against the before value of the ignored envelope with a two-sided Wilcoxon signed-rank
    test (Methods, Speech Envelope Tracking, paragraph 3; code bjh_09_plot_xcorr_name_cond_pool.m,
    which fixes the two-sided form). Reproduced when the after value is larger with p < 0.05,
    partially reproduced when the median change is positive without reaching it.
- id: fig5-attended-increase
  statement: Against the authors' hypothesis, the neural tracking of the to-be-attended speech
    envelope also increases from before to after the name.
  source: Results, Cross-Correlation Magnitude Relative to Name Onset, paragraph 1; Figure 5B
  quote: in contrast to our hypothesis, the cross-correlation magnitude of the to-be-attended speech
    envelope did not decrease but increased significantly ( Figure 5B , Z = 2.69, p = 0.007)
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: Z = 2.69
    p: 0.007
    n: 21 participants
  criterion: As in fig5-ignored-increase (same segments and two-sided test, from Methods, Speech
    Envelope Tracking, paragraph 3, and the code), for the attended envelope. Reproduced when the
    after value is larger with p < 0.05, partially reproduced when the median change is positive
    without reaching it.
- id: fig5-increase-not-different
  statement: The increase in tracking after the name does not differ significantly between the
    ignored and the attended envelope.
  source: Results, Cross-Correlation Magnitude Relative to Name Onset, paragraph 1
  quote: The increase in cross-correlation magnitude from before to after the name did not differ
    significantly between the to-be-ignored and to-be-attended speech envelope (Wilcoxon
    signed-rank test, Z = 1.58, p = 0.114)
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: Z = 1.58
    p: 0.114
    n: 21 participants
  criterion: A claim of absence, judged on the paper's test. The change (header) of the ignored
    envelope against that of the attended envelope, over all 40 names, with a Wilcoxon signed-rank
    test over participants, two-sided as the printed Z and p imply (Z = 1.58 gives p = 0.114
    two-sided). Reproduced when p >= 0.05 and not reproduced when p < 0.05. The median difference
    is given either way.
- id: fig5b-most-participants-increase
  statement: The increase in tracking after the name is present in most participants for both
    envelopes, while some show no increase or a decrease.
  source: Results, Cross-Correlation Magnitude Relative to Name Onset, paragraph 1; Figure 5B
  quote: Although an increase in the neural tracking of the to-be-attended as well as the
    to-be-ignored speech stream was apparent for most participants, for some this increase was
    stronger than for others and still others showed no increase or even a decrease after the name
    occurrence
  criterion: From the changes of fig5-ignored-increase and fig5-attended-increase, the number of the
    21 participants with a change above zero, per envelope. "Most" is read as more than half, so
    11 or more. Reproduced when that holds for both envelopes and at least one participant has a
    change of zero or below in one of them, partially reproduced when it holds for one envelope.
- id: fig6-p3-attended-change
  statement: Participants with a larger P3 to their name show a larger increase in the tracking of
    the attended envelope (r = 0.48, p = 0.03).
  source: Results, Cross-Correlation Magnitude Relative to Name Onset, paragraph 2; Figure 6B
  quote: Pearson correlations revealed a statistically significant positive relation between the
    individual P3 amplitude and the individual change in cross-correlation magnitude of the
    to-be-attended speech envelope ( Figure 6B , r = 0.48, p = 0.03)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.48
    p: 0.03
    n: 21 participants
  expected:
    quantity: Pearson r, P3 amplitude against attended change
    value: 0.48
    tolerance: 0.048
  criterion: Pearson correlation over the 21 participants, two-sided (code
    bjh_09_plot_xcorr_name_att_diff_unatt_diff_p3_amp_cond_pool_3d.m), between the P3 amplitude to
    the name with conditions pooled (P3 method, header) and the change of the attended envelope
    over all 40 names (tracking method, header). Reproduced when r is within tolerance and
    p < 0.05, partially reproduced when r is positive and only one of these holds.
- id: fig6-p3-ignored-change
  statement: Participants with a larger P3 to their name show a larger increase in the tracking of
    the ignored envelope (r = 0.54, p = 0.01), a relation numerically stronger than for the
    attended envelope.
  source: Results, Cross-Correlation Magnitude Relative to Name Onset, paragraph 2; Figure 6B
  quote: A numerically stronger positive relation was observed between the individual P3 amplitude
    and the individual change in cross-correlation magnitude of the to-be-ignored speech envelope (
    Figure 6B , r = 0.54, p = 0.01)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.54
    p: 0.01
    n: 21 participants
  expected:
    quantity: Pearson r, P3 amplitude against ignored change
    value: 0.54
    tolerance: 0.054
  criterion: As in fig6-p3-attended-change (same code, measures and two-sided test), for the change
    of the ignored envelope. Reproduced when r is within tolerance and p < 0.05, partially
    reproduced when r is positive and only one of these holds. Whether r exceeds that of
    fig6-p3-attended-change is reported.
- id: fig6-changes-correlation
  statement: The changes of the attended and of the ignored envelope are positively related across
    participants, but not significantly (r = 0.41, p = 0.06).
  source: Results, Cross-Correlation Magnitude Relative to Name Onset, paragraph 2; Figure 6B
  quote: the Pearson correlation coefficient between the individual change in cross-correlation
    magnitude of the to-be-attended and the to-be-ignored speech envelope indicated a positive
    relation ( Figure 6B , r = 0.41, p = 0.06) which, however, was not significant
  statistics:
  - test: Pearson correlation
    statistic: r = 0.41
    p: 0.06
    n: 21 participants
  expected:
    quantity: Pearson r, attended change against ignored change
    value: 0.41
    tolerance: 0.041
  criterion: Two-sided Pearson correlation over the 21 participants between the two changes over all
    40 names (tracking method, header; same code as fig6-p3-attended-change). Reproduced when r is
    within tolerance, partially reproduced when r is positive but outside it, not reproduced
    otherwise. The p-value is reported with whether it stays above 0.05. As r at the upper end of
    the tolerance is significant with 21 participants, the side of the threshold alone does not
    decide the outcome.
- id: fig7a-fewer-names-detected
  statement: Participants reported fewer detected names when name intelligibility was lower (median
    30%) than when it was higher (median 40%).
  source: Results, Speech Intelligibility of the To-Be-Ignored Narrative, paragraph 1; Figure 7A
  quote: When name intelligibility was higher, the median number of detected names was 40%, while it
    was 30% when name intelligibility was lower ( Figure 7A ). This difference was statistically
    significant ( Z = 2.58, p = 0.005)
  statistics:
  - test: one-sided Wilcoxon signed-rank test
    statistic: Z = 2.58
    p: 0.005
    n: 21 participants
  expected:
  - quantity: median detected names, higher name intelligibility
    value: 40
    tolerance: 4
    unit: '%'
  - quantity: median detected names, lower name intelligibility
    value: 30
    tolerance: 3
    unit: '%'
  criterion: The reported number of names per 10-min block (0 to 10) for each condition, times 10
    for a percentage of the 10 names in a block (Figure 7A; code
    bjh_09_plot_p3_amp_p3_lat_det_name_cond_sep.m), with the Methods' rules for participants who
    noticed no name (both zero) or no difference between conditions (both the overall value)
    (Behavioral Data under Data Analysis). Medians over the 21 participants, and a one-sided
    Wilcoxon signed-rank test, higher above lower. Reproduced when both medians are within
    tolerance and p < 0.05, partially reproduced when only the test holds.
- id: fig7b-p3-amplitude-condition
  statement: The P3 to the name is larger when name intelligibility is higher than when it is
    lower.
  source: Results, Speech Intelligibility of the To-Be-Ignored Narrative, paragraph 1; Figure 7B
  quote: the P3 amplitude was larger in the higher name intelligibility condition than in the lower
    name intelligibility condition ( Figure 7B , Z = 3.27, p < 0.001)
  statistics:
  - test: one-sided Wilcoxon signed-rank test
    statistic: Z = 3.27
    p: 0.001
    p_relation: "<"
    n: 21 participants
  criterion: By the P3 method (header), the P3 amplitude per participant and condition, each around
    that condition's own latency, compared with a one-sided Wilcoxon signed-rank test, higher above
    lower (Methods, P3 Component; code bjh_08_get_p3_amp_lat.m and
    bjh_09_plot_p3_amp_p3_lat_det_name_cond_sep.m). Reproduced when p < 0.05, partially reproduced
    when the median difference is positive without reaching it. The code's epoch rejection rule is
    shown as a variant.
- id: fig7c-p3-latency-condition
  statement: The P3 to the name is earlier when name intelligibility is higher than when it is
    lower.
  source: Results, Speech Intelligibility of the To-Be-Ignored Narrative, paragraph 1; Figure 7C
  quote: The P3 latency was significantly shorter when the name intelligibility was higher (
    Figure 7C , Z = −2.62, p = 0.004)
  statistics:
  - test: one-sided Wilcoxon signed-rank test
    statistic: Z = -2.62
    p: 0.004
    n: 21 participants
  criterion: By the P3 method (header), the P3 latency per participant and condition, compared with
    a one-sided Wilcoxon signed-rank test, higher below lower (Methods, P3 Component; same code as
    fig7b-p3-amplitude-condition). Reproduced when p < 0.05, partially reproduced when the median
    difference is in that direction without reaching it. The number of latencies at an edge of the
    500 to 1,200 ms window is reported, and the code's epoch rejection rule is shown as a variant.
- id: figs2-attended-change-no-condition-effect
  statement: The change in tracking of the attended envelope after the name does not differ between
    the higher and the lower name intelligibility condition.
  source: Results, Speech Intelligibility of the To-Be-Ignored Narrative, paragraph 2;
    Supplementary Figure S2A
  quote: Cross-correlation magnitude change of the to-be-attended speech stream separately for the
    higher and lower name intelligibility condition (Wilcoxon signed rank test, Z = 0.92, p = 0.36)
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: Z = 0.92
    p: 0.36
    n: 21 participants
  criterion: A claim of absence, judged on the paper's test. By the tracking method (header), the
    change of the attended envelope over the 20 names of each condition, compared between
    conditions with a two-sided Wilcoxon signed-rank test (Supplementary Figure S2 legend; code
    bjh_09_plot_xcorr_name_att_diff_unatt_diff_cond_sep.m). Reproduced when p >= 0.05 and not
    reproduced when p < 0.05. The median difference is given either way.
- id: figs2-ignored-change-no-condition-effect
  statement: The change in tracking of the ignored envelope after the name does not differ between
    the higher and the lower name intelligibility condition.
  source: Results, Speech Intelligibility of the To-Be-Ignored Narrative, paragraph 2;
    Supplementary Figure S2B
  quote: Cross-correlation magnitude change of the to-be-ignored speech stream separately for the
    higher and lower name intelligibility condition (Wilcoxon signed rank test, Z = 0.3, p = 0.77)
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: Z = 0.3
    p: 0.77
    n: 21 participants
  criterion: As in figs2-attended-change-no-condition-effect (same legend, code and two-sided test),
    for the ignored envelope. Reproduced when p >= 0.05 and not reproduced when p < 0.05. The
    median difference is given either way.
- id: figs2-increase-in-both-conditions
  statement: In both name intelligibility conditions the tracking of the attended and of the ignored
    envelope increases after the name.
  source: Results, Speech Intelligibility of the To-Be-Ignored Narrative, paragraph 2;
    Supplementary Figure S2
  quote: In both conditions, there was an increase in the tracking of the to-be-attended narrative as
    well as an increase in the tracking of the to-be-ignored narrative after one's name occurred in
    the to-be-ignored narrative
  criterion: By the tracking method (header), the before and after values over the 20 names of each
    condition. The Methods say the before and after segments were also tested for each condition
    separately (Speech Envelope Tracking, paragraph 3), but the paper reports no result of those
    tests, so what "an increase" rests on is open. Readings (a) the median change over
    participants is above zero in all four combinations of envelope and condition, as the
    boxplots of Supplementary Figure S2 show; (b) the after value is larger by a two-sided
    Wilcoxon signed-rank test at p < 0.05 in all four. Reproduced when both hold and not
    reproduced when neither does. When only (a) holds, the paper best supports (a), since it
    gives no test for this sentence.
EOF
python tools/claims_check.py claims/holtze-2021.yaml paper/10.3389-fnins.2021.643705.txt
grep -niE "rather|—|–" claims/holtze-2021.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/holtze-2021.yaml'))['claims']
for k in('quote','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print(len(c))
from scipy.stats import t
for r in(.451,.369,.432,.48):
  print(r,2*t.sf(r*(19/(1-r*r))**.5,19))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/holtze-2021.yaml';s=open(p).read()
a=s.index("# signrank with method \"approximate\"). MATLAB's");b=s.index("# it, both are shown.")
s=s[:a]+'''# signrank with method "approximate"). Neither the paper nor the code mentions a continuity
# correction. With 21 untied differences the printed Z of the one-sided tests fit a correction of
# 0.5 on the rank sum, and those of the two-sided tests fit none (inferred from the printed
# values), so that is the main form; if a p-value falls on the other side of 0.05 with and without
'''+s[b:]
open(p,'w').write(s)
E
sed -n 92,106p claims/holtze-2021.yaml
python tools/claims_check.py claims/holtze-2021.yaml paper/10.3389-fnins.2021.643705.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/holtze-2021.yaml` with 25 claims. The quote checker reports 0 problems, and nothing is committed. I did not look at the dataset's data or files.

**Text read**
- **Paper:** the published article in full from Europe PMC (PMC8019946), including Methods and figure legends.
- **Supplement:** Data Sheet 1, which holds Figures S1 and S2.
- **Authors' code:** GitHub v1.2, commit `6f8f897`, archived on Zenodo as record 4626512.
- **Library code:** the artifact-rejection plugin at the version the paper names (TBT v2.5.0), and the current version of the EEGLAB filter function.

**Counts**

| Field | Claims |
|---|---|
| Quote | 25 of 25 |
| Criterion | 25 of 25 |
| Statistics | 16 |
| Expected values | 10 |

**Left open by the paper, with the readings named**
- **No P3 to control words:** the paper gives no test of the control words alone. The readings are the paper's P3 test against zero, or name against control.
- **"Posterior", "temporal" and "fronto-central" maps:** the paper gives no measure. The readings are where the strongest channel lies, or a comparison of regional means. The channel groupings are my own operational choice.
- **Control envelope has "no clear temporal profile":** this was judged by eye. The readings compare either the range or the maximum with the other two curves.
- **Increase "in both conditions":** the Methods mention tests per condition, but no results are reported. The readings are a positive median change, or significance in all four cases.
- **Continuity correction in the Wilcoxon tests:** neither the paper nor the code states one. I inferred its form from the printed Z values, and both forms are shown if they fall on different sides of 0.05.

**Where the Methods and code differ or one is silent**
- **Epoch rejection:** the Methods reject an epoch with more than two bad channels, but the code rejects at two or more. The Methods are followed and the code's rule is a variant.
- **Figure 3B:** the Methods average the detected names over both conditions, but the code plots the higher-intelligibility value only. The Methods are followed and the code's choice is a variant.
- **Peak maps:** the Methods use the last four blocks, but the code averages all five. The Methods are followed and the code's choice is a variant.
- **102 ms delay:** the Methods correct for it, but the code applies no shift. I take the deposited events as already corrected, with a shift each way as a variant.
- **Cross-correlation scaling:** only the code gives it, so the code is followed.

**Missing from the paper or code**
- No text that a claim needed was missing.
- The code lacks the Figure 3B correlation, the attended-against-ignored increase test, the 760 ms latency calculation and the questionnaire scoring. Those criteria rest on the text.
- Artifact components were chosen by eye, so the P3 and tracking claims need the authors' component lists, which the code reads from the dataset's `sourcedata` folder.

## End of run

20 turns, 4 minutes, $2.24 at API prices, result: success.
