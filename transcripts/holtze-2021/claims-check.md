# holtze-2021 · claims-check · run 51938784026

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/holtze-2021.yaml $f; done; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/holtze-2021.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
2	# 15:643705, on OpenNeuro ds003516.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
7	# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
8	# Supplementary Figures S1 and S2 with their legends).
9	#
10	# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
11	# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
12	# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
13	# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
14	# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
15	# 3B, the test of the attended against the ignored increase, any test of the change within one
16	# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
17	# Also read, for what its functions do: the TBT plugin at v2.5.0 (the version the Methods name;
18	# github.com/mattansb/TBT) and pop_eegfiltnew (github.com/widmann/firfilt, current master).
19	#
20	# Data the paper used: 25 native German speakers, 4 excluded (2 for hearing thresholds, 1 for
[... 527 more lines not kept]
```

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
cut -c1-9000 paper/10.3389-fnins.2021.643705.txt | sed -n 1,95p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 96,175p paper/10.3389-fnins.2021.643705.txt; pdftotext -layout paper/*.pdf - | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction r 2>&1; cd r && git log --oneline | head -5; ls -R . | head -60; wc -l $(git ls-files | grep '\.m$')
```

```
6f8f897 Added DOI of Paper
ada44ff Update README.txt
d43a5ff initial commit
.:
README.txt
bjh_00_main_BIDS.m
bjh_02_ica.m
bjh_03_iclabel.m
bjh_04_filter_lp_hp.m
bjh_04_reref_and_filter_lp_hp.m
bjh_05_add_control_events.m
bjh_05_tbt.m
bjh_06_create_struct_name_erp.m
bjh_06_create_struct_seg_xcorr.m
bjh_06_create_struct_seg_xcorr_name.m
bjh_07_create_struct_xcorr.m
bjh_07_create_struct_xcorr_name.m
bjh_08_get_p3_amp_lat.m
bjh_09_plot_name_erp_cond_pool.m
bjh_09_plot_name_erp_cond_sep.m
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9,40p paper/10.3389-fnins.2021.643705.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 41,68p paper/10.3389-fnins.2021.643705.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 69,95p paper/10.3389-fnins.2021.643705.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat bjh_00_main_BIDS.m bjh_0[2-5]*.m
```

```
%% bjh_00_main_BIDS
% author: Bjoern Holtze
% date: 12.05.2020
% adapted from: bjh_main_01.m

%% General Info %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    MAINPATH = fullfile(pwd, '..', filesep);
    
    % add EEGLAB path
    addpath(fullfile('C:\Users\bjh\Desktop\bjh_name\software\eeglab13_6_5b\'));  
    eeglab;
    close 'EEGLAB v13.6.5b';
    
    % add name of folder to which BIDS data was downloaded
    BIDS_dataset_name = 'bjh_name';
    
    SOURCEDATAPATH = [MAINPATH,BIDS_dataset_name,filesep,'sourcedata',filesep];
    STIMPATH = [MAINPATH,BIDS_dataset_name,filesep,'stimuli',filesep];
    DATAPATH = [MAINPATH,'analysis',filesep];
    mkdir(DATAPATH);
[... 522 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat bjh_0[678]*.m extract_envelope.m
```

```
function [] = bjh_06_create_struct_name_erp(PATHIN,PATHOUT,NAMEQUESTPATH,load_name,save_name,incl_subj,con_order)
%% creates a structure containing epochs for Name ERP and info about all subjects
% input:    PATHIN:         [string] path from which .set files will be loaded
%           PATHOUT:        [string] path in which name_struct will be stored
%           NAMEQUESTPATH   [string] path from which info about detecetd names is acquired
%           load_name:      [string] name of .set file to be loaded (without 'subj_x')
%           save_name:      [string] name of struct to be stored
%           incl_subj       [string cell array] all included subjects
%           con_order       [string] condition order of all participants
%                           {'OBOB','BOBO',...}
% 
% STRUCTURE:    data_ob     omni and beam pooled (subject x electrode x frame)
%               data_cob    control words pooled for omni and beam (subject x electrode x frame)
%               data_o      omni (subject x electrode x frame)
%               data_b      beam (subject x electrode x frame)
%               data_co     control omni (subject x electrode x frame)
%               data_cb     control beam (subject x electrode x frame)
%               incl_subj   string cell array with numbers of included subjects
%               con_order   string cell array with condition order of included subjects
%               times       time vector of epochs from EEG.times
[... 482 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat bjh_09_plot_name_erp_cond_pool.m bjh_09_plot_p3*.m bjh_09_plot_xcorr_cond_pool.m
```

```
function bjh_09_plot_name_erp_cond_pool(PATHIN,PATHOUT,load_name,load_name_p3_amp_lat,save_name,p3_min,p3_max,smoothwin)
%% plots the grand average ERP (both conditioned pooled, topographies included)
% input:    PATHIN:         [string] path from which name_struct files will be loaded
%           PATHOUT:        [string] path in which .png figures will be stored
%           load_name:      [string] name of .mat file to be loaded 
%           load_name_p3_amp_lat: [string] name of file in which P3 amplitudes are stored
%           save_name:      [string] name of .png figures to be saved 
%           p3_min:         [double] lower boundary of P3 window
%           p3_max:         [double] upper boundary of P3 window
%           smoothwin:      [double] time window for movmean in ms
%
% author: Bjoern Holtze
% date: 20.05.2020    
    
    %%% load name_struct %%%
    load([PATHIN, load_name, '.mat']);
    load([PATHIN, load_name_p3_amp_lat, '.mat']);
    
    %%% identify channels %%%
    Pz = find(strcmp({name_struct.chanlocs.labels},'E04'));
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/r; cat bjh_09_plot_xcorr_name*.m
```

```
function bjh_09_plot_xcorr_name_att_diff_unatt_diff_cond_sep(PATHIN,PATHOUT,load_name,save_name,con_order)
%% plots GFP differences from before to after the name separately for each condition
% input:    PATHIN:         [string] path from which .mat files will be loaded
%           PATHOUT:        [string] path in which figure will be stored
%           load_name:      [string] name of .mat file to be loaded 
%           save_name:      [string] name of figure to be stored
%           con_order       [string] condition order of all participants
%           
% 
% author: Bjoern Holtze
% date: 26.05.2020
    
    % load xcorr_struct
    load([PATHIN,load_name,'.mat']);
    
    % separate crosscorr functions for omni and beam condition
    for s = 1:size(xcorr_struct.incl_subj,2)
        if strcmp(con_order{str2num(xcorr_struct.incl_subj{s})},'OBOB')
            cc_attend_omni(s,:,:,:,:) = xcorr_struct.attend(s,:,:,:,[1:10,21:30]);
            cc_attend_beam(s,:,:,:,:) = xcorr_struct.attend(s,:,:,:,[11:20,31:40]);
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import fitz" ; python -c "import pypdf"; which mutool qpdf gs; sed -n 175,244p paper/10.3389-fnins.2021.643705.txt | grep -n -i -A5 supp; which pdftoppm
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnins.2021.643705.supp-Data_Sheet_1.pdf"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat r/README.txt; git clone -q https://github.com/mattansb/TBT t 2>&1; cd t && git tag; git log --oneline | head -20; git checkout -q v2.5.0 2>&1 || git checkout -q 2.5.0; git log -1 --format='%h %ad %s'; ls; cat pop_TBT.m tbt_bcr.m; grep -rn "ersion" README.md | head; curl -sIL https://doi.org/10.5281/zenodo.4541039 | grep -i ^location
```

**Agent calls Bash**

```bash
tail -25 $(ls claims/*.yaml | grep -v holtze | head -3); grep -n "checks" -A25 tools/claims_check.py schemas/*claims* 2>/dev/null | head -60; python - <<'E'
import math
s=math.sqrt(21*22*43/24)
for z in (3.79,4,3.96,1.88,3.27,2.62,3.67,2.69,1.58,.92,.3): print(z,round(z*s,2))
E
```

Result: the fetched text is not kept.

```
error: unexpected argument '-2' found

  tip: to pass '-2' as a value, use '-- -2'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
tools/claims_check.py:5:Validates the file against schemas/claims.schema.json, checks every quote word for word
tools/claims_check.py-6-(fragments split on "...", found in order) and looks for every recorded p-value and
tools/claims_check.py-7-confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
tools/claims_check.py-8-files (a paper and its supplement) are searched together. A value printed in a form the
tools/claims_check.py-9-checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
tools/claims_check.py-10-confirmed by reading. Exits non-zero on any problem.
tools/claims_check.py-11-"""
tools/claims_check.py-12-
tools/claims_check.py-13-from __future__ import annotations
tools/claims_check.py-14-
tools/claims_check.py-15-import html
tools/claims_check.py-16-import re
tools/claims_check.py-17-import sys
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/t; cat tbt/pop_TBT.m tbt/tbt_bcr.m 2>/dev/null || ls -R tbt eegmaxmin; sed -n 1,60p NEWS.md; grep -n "" eegmaxmin/eegmaxmin.m 2>/dev/null| sed -n 1,90p
```

```
% pop_TBT() - Rejects and iterpolates channels on a epoch by epoch basis.
%
% Usage:
%   >>  EEG = pop_TBT(EEG,bads,badsegs,badchans,plot_bads,chanlocs);
%
%   only interpolate channels according to `bads`:
%   >>  EEG = pop_TBT(EEG,bads,EEG.nbchan,1,plot_bads,chanlocs); 
%
%   pop-up interative window mode:
%   >> [EEG, com, badlist]   = pop_TBT(EEG);
%
%
% When called from the eeglab GUI, the pop-up window will require the
% following:
%   Rejection Methods:
%       Rejection Method    - select which of the 5 standard eeglab
%                             rejection method (+1) to use.
%       Method argument     - Arguments to me passed to the rejection
%                             method function (the text below specifiys
%                             what needs to be defined).
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(ls claims/*.yaml | grep -v holtze | head -40); do grep -q '^checks:' $f && { echo "== $f"; sed -n '/^checks:/,$p' $f | head -30; }; done | head -70; sed -n 30,110p tools/claims_check.py; sed -n 205,260p schemas/claims.schema.json
```

```
== claims/adams-2017.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and 
[... 190 more lines not kept]
```

**Agent**

The 25 quotes and all printed statistics check out, and the Methods and code match most of the header. I'm checking one last code detail, TBT's rejection comparison, and then I'll make the edits.

**Agent calls Bash**

```bash
cd $TMPDIR/code/t; ls tbt; grep -n "badsegs\|badchans" tbt/tbt_bcr2.m; python - <<'E'
import math
# W consistent with printed two-sided Z values, with / without 0.5 correction, no ties
s=math.sqrt(21*22*43/24)
for z,d,side in ((3.79,2,1),(4,2,1),(3.96,2,1),(1.88,2,1),(3.27,2,1),(2.62,2,1),(3.67,2,2),(2.69,2,2),(1.58,2,2),(.92,2,2),(.3,2,2)):
    un=[w for w in range(116,232) if round((w-115.5)/s,2)==z]; co=[w for w in range(116,232) if round((w-116)/s,2)==z]
    print(z,side,'uncorrected',un,'corrected',co)
E
```

```
pop_TBT.m
tbt_bcr.m
tbt_bcr2.m
tbt_bool2cell.m
tbt_cell2bool.m
tbt_plot.m
4:%   >>  [EEG, nbadchan, nbadtrial] = tbt_bcr2(EEG,bads,badsegs,badchans,plot_bads,chanlocs);
11:%   badsegs     - Number of max bad channels per epoch. If an epoch has
14:%   badchans    - Proportion (e.g., 0.3) of max bad epochs per channel. If
23:%                 dataset (according to the badchans critirion) will not be
49:function [EEG, nbadchan, nbadtrial] = tbt_bcr2(EEG,bads,badsegs,badchans,plot_bads,chanlocs)
68:bTrial_ind  = sum(bads,1)>=badsegs;     % boolean list
73:bChan_ind           = (sum(bads,2)/EEG.trials)>=badchans;   % boolean list
3.79 1 uncorrected [] corrected [225]
4 1 uncorrected [] corrected [231]
3.96 1 uncorrected [] corrected [230]
1.88 1 uncorrected [] corrected [170]
3.27 1 uncorrected [] corrected [210]
2.62 1 uncorrected [191] corrected []
3.67 2 uncorrected [221] corrected []
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/holtze-2021.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''# correction. With 21 untied differences the printed Z of the one-sided tests fit a correction of
# 0.5 on the rank sum, and those of the two-sided tests fit none (inferred from the printed
# values), so that is the main form; if a p-value falls on the other side of 0.05 with and without
# it, both are shown. alpha''','''# correction. With 21 untied differences the printed Z of the one-sided tests of Figures 3A, 4 and
# 7B (3.79, 4, 3.96, 1.88, 3.27) fit a correction of 0.5 on the rank sum, and those of the
# two-sided tests fit none (inferred from the printed values), so that is the main form. The other
# two one-sided tests do not settle it: Z = -2.62 (Figure 7C) fits only without a correction if
# untied, and Z = 2.58 (Figure 7A) fits neither, so ties or zero differences are likely there. If a
# p-value falls on the other side of 0.05 with and without the correction, both are shown. Zero
# differences are dropped and the variance is adjusted for ties, as MATLAB's signrank does; the
# paper does not mention either. alpha''')
r('''one-sided Wilcoxon signed-rank test (Methods, P3 Component; code
    bjh_09_plot_name_erp_cond_pool.m, which fixes the channel).''','''one-sided Wilcoxon signed-rank test (Methods, P3 Component; the channel from the Figure 3A
    legend and the code, bjh_09_plot_name_erp_cond_pool.m).''')
a=s.index("  criterion: The paper gives no test of the control words alone"); b=s.index("- id: fig3a-p3-latency-topography")
s=s[:a]+'''  criterion: A claim of absence, judged on the paper's test. The only test the paper gives for the
    presence of a P3 is the one-sided Wilcoxon signed-rank test of the mean amplitude at Pz from
    500 to 1,200 ms, name against control words (Methods, P3 Component; Figure 3A legend), by the
    P3 method (header), conditions pooled. Reproduced when the control value is lower than the name
    value with p < 0.05, and not reproduced otherwise. The paper gives no test of the control words
    alone and judges them from Figure 3A, so this outcome rests on the same test as fig3a-name-p3
    and does not by itself exclude a smaller P3 to the control words. To show that, the grand mean
    control amplitude is given and, as a variant that is not the paper's, the same one-sided test
    of the control values against zero, the baseline level. The variant does not decide the
    outcome, and the notes say what it shows.
'''+s[b:]
r('''change of zero or below in one of them, partially reproduced when it holds for one envelope.''','''change of zero or below in one of them, partially reproduced when "most" holds for only one
    envelope, or for both with no participant at zero or below, and not reproduced when it holds
    for neither.''')
s=s.rstrip('\n')+'''
checks:
- date: '2026-12-26'
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, Wilcoxon tests. It said that the printed Z of all one-sided tests fit a continuity correction of 0.5. Recomputed for n = 21 without ties, this holds for 3.79, 4, 3.96, 1.88 and 3.27, but -2.62 (Figure 7C) fits only without it and 2.58 (Figure 7A) fits neither. The header now says so.
  - Header, Wilcoxon tests. Added how zero differences and ties are handled (MATLAB's signrank, which the code calls), since participants who noticed no difference between conditions have equal values by the Methods' rule, which gives zero differences in fig7a-fewer-names-detected.
  - fig3a-no-p3-to-control, criterion. Reading (a), the control values tested against zero, is not a test the paper makes, and the criterion let it decide the outcome through the rule for several readings, which the protocol excludes for claims of absence. The paper's test (name against control) now decides, and the test against zero is a variant that is reported.
  - fig3a-name-p3, criterion. It said the code fixes the channel; the Figure 3A legend states Pz too, and is now cited.
  - fig5b-most-participants-increase, criterion. No outcome was given for most participants increasing in both envelopes with none at zero or below, nor for neither envelope; both are now defined.
  - Checked without change. Code at commit 6f8f897 (windows, channel, tails of the tests, SD divided by N, lags, xcorr scaling, peak windows, five-block maps, control order) and TBT v2.5.0 (tbt_bcr2 rejects an epoch with as many bad channels as the limit or more) match the header.
  - Open. fig3a-no-p3-to-control rests on the same test as fig3a-name-p3, because the paper tests the control words in no other way; the two outcomes are not independent.
  - Open. The measures of "posterior", "bilateral temporal", "fronto-central" and "no clear temporal profile" (fig3a-p3-latency-topography, fig4-attended-peak, fig4-ignored-peak, fig4-control-no-profile) are this file's readings; the paper judges them by eye, and each criterion says that the paper gives no measure.
  - Open. Whether the 102 ms delay is already corrected in the deposited events cannot be told from the paper; the header follows the code, which applies no shift, and keeps the shift as a variant.
  - Open. The figures of the main text are not under paper/, so panels were checked from their legends and the code only; Supplementary Figure S2 was viewed.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/holtze-2021.yaml paper/*.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/holtze-2021.yaml'));print(all(isinstance(x,str) for x in d['checks'][0]['changes']),d['checks'][0]['date'])"; grep -n -i "—\|rather" claims/holtze-2021.yaml; rm -rf $TMPDIR/code $TMPDIR/e.py; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `holtze-2021` is **ready for an attempt**. I made five corrections, none to a statement, quote, expected value or claim id.

**Checker:** `claims/holtze-2021.yaml: 25 claims, 25 quotes, 16 statistical values, 0 problems` (same result before and after my edits)

I read every claim against the main text, legends, supplement and the authors' code (commit 6f8f897, plus the TBT plugin v2.5.0). The main findings each have a claim, and no claim comes from outside the paper.

**Changes**
- **Header, Wilcoxon tests:**
  - It said all the one-sided Z values fit a 0.5 continuity correction. Recomputed, that holds for Figures 3A, 4 and 7B. Without ties, −2.62 (Figure 7C) fits only without the correction, and 2.58 (Figure 7A) fits neither way. The header now says so.
  - I added how zero differences and ties are handled, following MATLAB's `signrank`. This matters for `fig7a-fewer-names-detected`.
- **`fig3a-no-p3-to-control`:** the criterion let a test against zero, which the paper never makes, help decide a claim of absence. The paper's own test (name against control) now decides, and the test against zero is a reported variant.
- **`fig3a-name-p3`:** channel Pz is now credited to the Figure 3A legend as well as the code.
- **`fig5b-most-participants-increase`:** two possible results had no outcome defined, and now do.

**Still open** (recorded under `checks`)
- `fig3a-no-p3-to-control` rests on the same test as `fig3a-name-p3`, so the two outcomes are not independent.
- "Posterior", "bilateral temporal", "fronto-central" and "no clear temporal profile" have no measure in the paper. The criteria use readings chosen by the file and say that the paper gives none.
- The paper does not say whether the 102 ms delay is already corrected in the deposited events. The file follows the code, which applies no shift, and keeps the shift as a variant.
- The main-text figures were not supplied, so I checked those panels from legends and code only. I did view Supplementary Figure S2.

Nothing was committed or pushed.

## End of run

22 turns, 2 minutes, $1.54 at API prices, result: success.
