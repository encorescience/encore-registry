# kim-2024-combinatorial · claims · run 48260340910

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; cat claims/fouke-2025.yaml
```

```
<persisted-output>
Output too large (74.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/350441fb-dedd-4a56-8935-b3c271cefee6/tool-results/b37xzrmmz.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -50; ls paper claims tools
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
[... 484 more lines not kept]
```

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
cd  wc -l paper/*.txt; head -30 paper/*.txt; cat papers/datasets/kim-2024-combinatorial.yaml 2>/dev/null; ls -t claims | head -5; grep -l "kim-2024-combinatorial" -r papers | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08193-3.txt",
 "offset": 30,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08193-3.txt",
 "offset": 30,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08193-3.txt",
 "offset": 150,
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08193-3.txt",
 "offset": 259,
 "limit": 360
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and Extended Data legends are present (equations for CD, decision boundary and US axis are dropped by extraction). Next, the paper's code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/NuoLiLabBCM/KimEtAl2024 && cd KimEtAl2024 && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100 && cat README* 2>/dev/null | head -60
```

```
221be134413f1b80b1cbb554fff958cd064263dd Tue Jan 6 22:48:51 2026 -0500
./STEP3_Sample_CD.m
./STEP3_Delay_CD.m
./Source_codes/is_orthogonal_set.m
./Source_codes/is_orthonormal_set.m
./Source_codes/Gram_Schmidt_process.m
./Source_codes/basis_col.m
./Source_codes/doAfWarpfast.m
./Source_codes/KD_LDA2.m
./Source_codes/ref.m
./README.md
./STEP3_Response_CD.m
./STEP1_Postprocessing_after_CellReg.m
./STEP2_PSTH_similarity.m
# KimEtAl2024
Data analysis coder for "A combinatorial neural code for long-term motor memory." Jae-Hyun Kim, Kayvon Daie, Nuo Li. Nature 2024

Updated 6 Jan 2026 by Jae-Hyun Kim (version 2)
- I further included information about 'co-registration result across sessions (CellReg output)' to run the codes.

[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/KimEtAl2024 && wc -l *.m Source_codes/*.m && cat STEP2_PSTH_similarity.m STEP3_Delay_CD.m
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/350441fb-dedd-4a56-8935-b3c271cefee6/tool-results/b3ye1b065.txt

Preview (first 2KB):
  122 STEP1_Postprocessing_after_CellReg.m
  406 STEP2_PSTH_similarity.m
  444 STEP3_Delay_CD.m
  444 STEP3_Response_CD.m
  444 STEP3_Sample_CD.m
   60 Source_codes/Gram_Schmidt_process.m
   38 Source_codes/KD_LDA2.m
   55 Source_codes/basis_col.m
   61 Source_codes/doAfWarpfast.m
   41 Source_codes/is_orthogonal_set.m
   48 Source_codes/is_orthonormal_set.m
   39 Source_codes/ref.m
 2202 total
%%% Kim, Daie, Li 2024. Written by Jae-Hyun Kim
%%% Calculating concatenated PSTH similarity within session 
%%% Saving mat file for further data analyses
[... 47 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/KimEtAl2024/STEP3_Delay_CD.m"
}
```

```
1	%%% Kim, Daie, Li 2024. Written by Jae-Hyun Kim
2	%%% Delay CD analysis within and across imaging sessions
3	% Trial number >= 50
4	
5	clear;clc;
6	nplanes = 5;
7	addpath('.\Source_codes')   % Functions in this folder are used in this script
8	
9	% Basic information of the imaging sessions
10	session_ori{1,1} = ["2023_07_07"];  % tactile 1
11	session_ori{2,1} = ["2023_07_25"];  % tactile 1
12	session_ori{3,1} = ["xx"];  % tactile 1'
13	session_ori{4,1} = ["xx"];  % tactile 2'
14	session_ori{5,1} = ["xx"];  % auditory 1
15	
16	mouse_id = 160;
17	FOV = 8;
18	case_id = 'ooxxx';
19	rep_no = 2;         % repeat number for estimating CD
20	sr = 30/nplanes;
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/KimEtAl2024 && cat Source_codes/KD_LDA2.m Source_codes/Gram_Schmidt_process.m && cat STEP1_Postprocessing_after_CellReg.m && diff STEP3_Delay_CD.m STEP3_Sample_CD.m | head -80
```

```
function v=KD_LDA2(rr,ll,rs)

 
if nargin==3;
    x = [ll;rr;rs];
    groupVar = [ones(size(ll,1),1); ones(size(rr,1),1)*2; ones(size(rs,1),1)*3];
else
    x = [ll;rr];
    groupVar = [ones(size(ll,1),1); ones(size(rr,1),1)*2];
end

xm = mean(x);
n=size(x,1);
x = x - xm(ones(n,1),:);       % done with the original x
T = x'*x;

% Now compute the Within sum of squares matrix
W = zeros(size(T));
for j=1:2
    r = find(groupVar == j);
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/KimEtAl2024 && diff STEP3_Delay_CD.m STEP3_Response_CD.m | sed -n '1,20p'; grep -n "ttest\|epoch_bin\|i_timebin\|0.001\|half\|odd\|even\|corr(" STEP2_PSTH_similarity.m | head -80
```

```
2c2
< %%% Delay CD analysis within and across imaging sessions
---
> %%% Response CD analysis within and across imaging sessions
22c22
< savefnn = strcat('mouse',num2str(mouse_id),'_FOV',num2str(FOV),'_case_',case_id,'_delay.mat');
---
> savefnn = strcat('mouse',num2str(mouse_id),'_FOV',num2str(FOV),'_case_',case_id,'_response.mat');
157,159c157,159
< % define Delay CD time window (4 bins)
< epoch_bin = floor([1.57 4.17 4.37]*sr);
< i_timebin_d = [epoch_bin(2)-3:1:epoch_bin(2)];    % delay CD time window
---
> % define response CD time window (9 bins)
> epoch_bin = floor([1.57 3.17 4.37]*sr);
> i_timebin_r = [epoch_bin(3):1:epoch_bin(3)+8];    % response CD time window
211c211
<         disp(strcat('Estimating Delay CD, round=',num2str(zzt),'/',num2str(rep_no)))
---
>         disp(strcat('Estimating Response CD, round=',num2str(zzt),'/',num2str(rep_no)))
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/KimEtAl2024 && sed -n 110,260p STEP2_PSTH_similarity.m
```

```
% original dataset
        ROI_sessions_ori{tt,1}{i,1}(:,:) = plane_all_decon_re{i,1};
        ROI_sessions_ori{tt,1}{i,2}(:,:) = plane_all_decon_re{i,2};
        ROI_sessions_ori{tt,1}{i,3}(:,:) = plane_all_decon_re{i,3};
        ROI_sessions_ori{tt,1}{i,4}(:,:) = plane_all_decon_re{i,4};
     
    end
    clear plane_all plane_all_decon_re
    
    cd(default_cd)    
end
cd(default_cd)    

% Responsiveness statistics (non-paired t-test, p<0.01)
clear epoch epoch2    
epoch(1,:) = round([1.57 3.5 4.27]*6);      % start of each epoch
epoch2(1,:) = round([2.3 4.17 5.27]*6);     % end of each epoch
epoch = horzcat(1,epoch);    
epoch2 = horzcat(9,epoch2);    
   
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/KimEtAl2024 && grep -n "resp_all\|sel_idx\|SI\b\|save" STEP2_PSTH_similarity.m | head; sed -n 40,108p STEP2_PSTH_similarity.m | grep -v "^\s*$" | head -40
```

```
18:savefn = strcat('mouse',num2str(mouse_id),'_FOV',num2str(FOV),'_case_',case_id,'.mat');
228:        resp_all{tt,ttt}(:,1) = mean(stat_left2{tt,ttt},2);
229:        resp_all{tt,ttt}(:,2) = mean(stat_right2{tt,ttt},2);
405:save(savefn,'sessions','PSTH_combined3','ROI_sessions','PSTH_simil_across_alltoge',...
406:    'case_id','PSTH_simil_within_12','take_home','rel_cell_id','non_rel_cell_id','stat_sel','stat_nonsel','stat_p','resp_all')
% Importing dF/F0 dataset from imaging sessions
% Separately accumulating all trials, odd/even trials, 1st/2nd half trials
for tt=1:size(sessions,1)
    disp(tt)
    cd(sessions{tt,1})
    cd(session_folder)
    load plane_all_matched_3sessions.mat plane_all plane_all_decon_re
    cell_no = size(plane_all,1);
    for i=1:size(plane_all,1)
        % mean yes correct
        ROI_sessions{tt,1}{1,1}(i,:) = mean(plane_all{i,7},1);              % all trials (dF/F0)
        ROI_sessions{tt,1}{6,1}(i,:) = mean(plane_all_decon_re{i,1},1);     % all trials (deconvolved by OASIS package)
        n_tr = size(plane_all{i,7},1);  % total trial number
        % odd trials
        ROI_sessions{tt,1}{2,1}(i,:) = mean(plane_all{i,7}([1:2:n_tr],:),1);
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "with_inputs\|with_labels\|elsewhere" docs/protocol.md | head -20; ls docs; grep -rn "kind:" claims/*.yaml | awk -F'kind:' '{print $2}' | sort | uniq -c
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 215,
 "limit": 160
}
```

```
215	### 1. Establish what can be tested
216	
217	Do this before any analysis.
218	
219	1. List the dataset's files and read its metadata from the archive. Open a
220	   file and list everything it holds, including every column of every table.
221	2. Work out which of the subjects, sessions, conditions and measured
222	   variables that the claims file describes are in the dataset. A dataset
223	   that names a paper may hold only part of its data. Check for recordings
224	   deposited more than once (identical traces, frame counts or annotations),
225	   report each pair, and count each recording once. Where the analysis treats
226	   a unit as the same across sessions, show that it is, or state it as an
227	   assumption and also give results per session.
228	3. Choose the version to pin. Pin the version the paper cites, as the claims
229	   file gives it. If it cites none, pin the most recent published version,
230	   unless an earlier one matches the claims file's description better. Say
231	   why in the notebook's header. If versions differ in content the analysis
232	   uses, show the difference. When the version you pin is not the newest
233	   published one, look for each problem you find in the data in the newest
234	   version too, and record which versions have it (step 5, `findings`): a
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git log --format=%H -n 30 --diff-filter=A --name-only -- claims | grep yaml | head -5; head -60 claims/zynudheen-2026.yaml; grep -n "^[a-z_]*:" claims/zynudheen-2026.yaml; grep -ho "^  [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alasfour-2024.yaml
claims/allen-2026.yaml
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11735397/fullTextXML" -o kim.xml; ls -la kim.xml; grep -o '<disp-formula[^>]*>.\{0,600\}' kim.xml | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n -B3 -A8 "model\b\|simulat" claims/*.yaml | grep -i "data:\|criterion: .*model\|criterion: .*simul" | head -10; sed -n 1,80p tools/claims_check.py
```

```
claims/allen-2026.yaml-12-# data: DET Results" and "GSEA results") are not under paper/; only the claim
claims/alonso-2020.yaml:77:  criterion: Each model named in the Methods' list (Parameters used in this study) is found
claims/alonso-2020.yaml:100:  criterion: Model 4?6W66 simulated at 16 temperatures from 10 to 25 degrees C (1 degree
claims/alonso-2020.yaml-123-  criterion: Models WWZ3CN, FGFKQS and 71G6LA, the same analysis and the same readings of
claims/alonso-2020.yaml-179-  criterion: Model PLKTEM ramped linearly from 10 to 25 degrees C over 60 min, spike times of
claims/alonso-2020.yaml-195-  criterion: The supplement's legend is not in the text read. For each of the 36 models, the
claims/alonso-2020.yaml:208:  criterion: Model G7P2WE, LP cell, 101 temperatures from 10 to 25 degrees C, each simulated
claims/alonso-2020.yaml-231-  criterion: Models G7P2WE (left), 4?6W66 (middle) and MAXTTP (right), voltage distributions
claims/alonso-2020.yaml-257-  criterion: Model 4?6W66 (Figure 3A) and SJR46Y (Figure 3B), PD cell, at 10 and 25 degrees C.
claims/alonso-2020.yaml-281-  criterion: Model WWZ3CN at 10 and 25 degrees C. Currentscape shares are each current's
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'));
c=s['\$defs'] if '\$defs' in s else s.get('definitions');print(json.dumps(s,indent=0)[:5000])"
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
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=0)[:3500])"; grep -n "model\|simulat" claims/alonso-2020.yaml | head -5; grep -n "data:" claims/alonso-2020.yaml | head -3
```

```
{
"expected": {
"type": "object",
"additionalProperties": false,
"required": [
"quantity",
"value"
],
"properties": {
"quantity": {
"type": "string"
},
"value": {
"type": "number"
},
"tolerance": {
"type": "number",
"minimum": 0
},
"unit": {
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/KimEtAl2024 && sed -n 255,300p STEP2_PSTH_similarity.m; sed -n 340,405p STEP2_PSTH_similarity.m
```

```
% similarity of concatenated PSTH (across sessionss)
    
    for kk=1
        for tt=1:size(sessions,1)
            for zz=1:size(sessions,1)
                if zz > tt
                    clear r p
                    % calculating similarity across sessionss, all trials
                    [r p] = corrcoef(PSTH_combined{1,tt}(i,:),PSTH_combined{1,zz}(i,:));            
                    PSTH_simil_across_all{tt,zz}(i,1) = r(1,2);
                    clear r p
                    % calculating similarity across sessionss, odd trials
                    [r p] = corrcoef(PSTH_combined{2,tt}(i,:),PSTH_combined{2,zz}(i,:));            
                    PSTH_simil_across_odd{tt,zz}(i,1) = r(1,2);
                    clear r p
                    % calculating similarity across sessionss, even trials
                    [r p] = corrcoef(PSTH_combined{3,tt}(i,:),PSTH_combined{3,zz}(i,:));            
                    PSTH_simil_across_even{tt,zz}(i,1) = r(1,2);
                end
            end
[... 92 more lines not kept]
```

**Agent**

I have what I need: full text (version of record via Europe PMC JATS, Extended Data legends included, display equations missing) and the code at commit 221be13. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/kim-2024-combinatorial.yaml",
 "content": "# Claims for Kim, Daie & Li (2024), Nature, \"A combinatorial neural code for long-term motor\n# memory\", doi:10.1038/s41586-024-08193-3, on dandiset 001188.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11735397):\n# main text, figure legends, Extended Data figure legends 1 to 12, Methods, Data and Code\n# availability. The supplementary information is a Reporting Summary and a Peer Review file\n# (neither under paper/; no result rests on them) and Source Data spreadsheets (not under paper/;\n# no claim takes a number from them). The JATS text drops the display equations of the Methods\n# (the per-time-point coding direction CD_t, the decision boundary DB, the uniform shift axis US,\n# and the model equations); the code settles the first two (below), the third is named open. No\n# PDF was supplied and no figure was read; no number below is read from a figure.\n#\n# Code read. https://github.com/NuoLiLabBCM/KimEtAl2024 at commit 221be13 (version 2, 6 Jan 2026),\n# MATLAB. It holds STEP1 (gathers CellReg co-registered ROIs), STEP2 (reliability and selectivity\n# tests, PSTH and population vector similarity), STEP3 Sample, Delay and Response CD (coding\n# direction, projections, decoder, dot products) and helpers (KD_LDA2, Gram_Schmidt_process), all\n# set up for one example field of view (mouse 160, FOV 8, sessions 2023_07_07 and 2023_07_25).\n# There is no code for the behaviour, photoinhibition, video, bootstrap, US axis, memory trace or\n# network model analyses. Its README says the dandiset holds Suite2p output for 233 imaging\n# sessions from 14 mice, and that CellReg (v1.4.5) and OASIS must be run on it to obtain\n# co-registered neurons and deconvolved activity.\n#\n# Data the paper used, as it reports them. 36 mice. Fifteen GP4.3 (Thy1-GCaMP6s) mice imaged with\n# two-photon microscopy over left ALM, one removed for failed co-registration, so 14 mice and 78\n# fields of view (FOVs) in the neuronal analyses. Five GAD2-IRES-Cre mice with ChRmine for\n# photoinhibition in the home cage, five more GAD2-IRES-Cre mice for behaviour only, eleven\n# Slc17a7-Cre x Ai148 mice trained but not imaged. Task, tactile delayed directional licking;\n# sample epoch 1.3 s (pole at an anterior or posterior position), delay 1.3 s, auditory go cue\n# 0.1 s, then response. Task context 1 is anterior to lick left, posterior to lick right; context 2\n# reverses it; 1' and 2' are re-learning of 1 and 2; context 3 is an auditory task (2 kHz to lick\n# left, 10 kHz to lick right). Imaging, 5 planes at 6 Hz each, 600 x 600 um, 120 to 500 um deep.\n# Experiments, within context 1 (expert-early and expert-late sessions, 50 FOVs, 8 mice);\n# contexts 1 to 2 (58 FOVs, 10 mice); 1, 2, 1' (26 FOVs, 5 mice); 1, 2, 1', 2' (7 FOVs, 3 mice);\n# 1, 2, 3 (8 FOVs, 3 mice in Fig. 5; the Methods say 8 mice). Measured variables, Suite2p\n# fluorescence per ROI, trial epochs and types (pole position or tone, lick direction, outcome).\n# Home-cage behaviour logs, photoinhibition trials and 400 fps orofacial videos were also recorded;\n# whether the dandiset holds them is the author's to find. The paper cites the dandiset at version\n# 0.240912.1925.\n#\n# Methods common to the imaging claims (Methods, Preprocessing and Two-photon imaging data\n# analysis; code as cited). Each criterion names the labels it uses.\n#   P1. ROIs with skewness above 1; F_neuropil_corrected = F - 0.7 F_neuropil; dF/F0 (type 2) with\n#       F0 the running median over 60 s on all trials concatenated; OASIS deconvolution with an\n#       AR(1) model. dF/F0 (type 1) has F0 the mean of the 1.57 s before each trial.\n#   P2. Neurons are matched across sessions with CellReg (centroid distance and footprint\n#       correlation, 10 um neighbourhood). Kept, matched neurons whose PSTH (type 1 dF/F0, lick\n#       left and lick right trial averages concatenated) from the first half of trials correlates\n#       above 0.5 with that from the second half in at least one session (Methods; the code uses\n#       R >= 0.5, halves 1 to round(n/2) and round(n/2) to n). The code also drops neurons whose\n#       deconvolved activity is above 15 or never above 0 for a trial type in any session; this is\n#       part of the main method.\n#   P3. Correct trials only. Windows (Methods), early sample = first 5 frames (0.83 s) after sample\n#       onset; late delay = last 4 frames (0.67 s) before the go cue; early response = first 8\n#       frames (1.33 s) after the go cue. Sample onset is 1.57 s into the trial and the go cue at\n#       4.17 s (code). The code's CD windows are frames 9 to 14 (6 frames) for the sample, 22 to 25\n#       for the delay and 26 to 34 (9 frames) for the response, at 6 Hz from trial start; these\n#       are variants for the sample and response windows.\n#   P4. Selective neurons, two-tailed unpaired t-test on correct trials in the epoch window, P <\n#       0.001, using part of the trials; the selectivity index on independent trials (Methods).\n#       Variant (code STEP2), p < 0.01 on even trials, index on odd trials, windows frames 9 to 14,\n#       21 to 25 and 26 to 32.\n#   P5. Selectivity index = difference in mean activity between trial types over their sum\n#       (anterior against posterior in the sample epoch, lick left against lick right in delay\n#       and response). Open, its sign. Readings (a) a fixed sign, (R - L)/(R + L) (posterior minus\n#       anterior for the sample), the same in both sessions; (b) preferred minus non-preferred,\n#       the preference fixed in the reference session (task context 1, or expert-early).\n#   P6. Coding direction. The Methods equation for CD_t is missing from the text read; the code\n#       (KD_LDA2) takes at each frame the first Fisher LDA axis between lick right and lick left\n#       (or the two stimuli) on the training trials, signed so that right projects higher,\n#       averages these over the epoch window, and normalizes (first column of a Gram-Schmidt\n#       basis). This is the main method. Variant, CD_t as the difference of trial-averaged\n#       vectors (right minus left), averaged over the window and normalized (the Li et al. 2016\n#       method the README cites).\n#   P7. Training trials, a random 50% of correct trials of each type; testing within a session on\n#       the other 50%, across sessions on a random 50% of the other session's correct trials;\n#       two random splits, accuracies averaged (code, rep_no = 2). The random seed is a standard\n#       choice. Code variant, sessions with fewer than 50 correct trials of either type excluded\n#       (STEP3 comment \"Trial number >= 50\"; the flag is computed but not applied in the code).\n#   P8. Decoder. Each test trial's projection averaged over the epoch window; the decision boundary\n#       is the inverse-variance weighted mean of the two training-class mean projections (code;\n#       the Methods say DB uses the within-type variance). Accuracy is the fraction of test trials\n#       on the correct side. For analyses across task contexts, only decoders with cross-validated\n#       accuracy above 0.7 in their own session are kept (Methods).\n#   P9. Session pairs. Single-neuron analyses use only the first and second imaging sessions of a\n#       FOV in that comparison; population projection and decoding use every pair (Methods).\n#       Neurons are pooled over all FOVs and mice for single-neuron correlations.\n#\n# Data from outside the dandiset that the code relies on (Reader, step 4). The README links the\n# CellReg output for the example FOV (Zenodo record 18168327) and two imaging sessions on Zenodo\n# (uploads 10402559 and 10402610, upload links that may not be public). No co-registration table for\n# the other FOVs is published; claims across sessions rest on running CellReg on the dandiset. The\n# Source Data spreadsheets that come with the paper are not used by any claim here.\nschema_version: 2\npaper: doi:10.1038/s41586-024-08193-3\nclaims:\n- id: methods-imaging-cohort\n  statement: Neuronal analyses use 14 GP4.3 mice (15 imaged, one removed for failed co-registration)\n    and 78 fields of view.\n  source: Methods, Mice, paragraph 1; Methods, Statistics and reproducibility\n  quote: Fifteen GP4.3 mice (Thy1-GCaMP6s; Jackson laboratory, JAX 024275) were used for\n    longitudinal two-photon calcium imaging. Among them, one mouse was removed from subsequent\n    neuronal data analyses ... reproduced across all FOVs ( n = 78 fields of view, 14 mice)\n  expected:\n  - quantity: mice in neuronal analyses\n    value: 14\n    tolerance: 0\n  - quantity: fields of view\n    value: 78\n    tolerance: 0\n  criterion: Counts of distinct imaged GP4.3 mice and distinct FOVs with imaging sessions. Counts\n    are exact. If the dandiset holds the removed fifteenth mouse, 15 mice is also a match, and the\n    count of the other 14 is reported.\n- id: fig1f-faster-reversals\n  statement: Mice reached the 75% criterion in fewer trials for later reversals; task context 2 was\n    learned faster than 1, and 1' faster than 2, while 1' and 2' did not differ.\n  source: Figure 1f; Results, A continual learning paradigm, paragraph 2\n  quote: Mice were faster to reach criterion performance (>75% correct) for subsequent reversals\n  statistics:\n  - about: task context 1 against 2\n    test: two-tailed paired t-test\n    p: 0.0286\n    n: 23 mice\n  - about: task context 2 against 1'\n    test: two-tailed paired t-test\n    p: 0.0431\n    n: 19 mice\n  - about: task context 1' against 2'\n    test: two-tailed paired t-test\n    p: 0.3425\n    n: 13 mice\n  criterion: Home-cage training data. Trials to criterion per mouse and context, the number of\n    trials until performance first exceeds 75% correct with under 50% early licks over 100 trials,\n    performance excluding early-lick and no-lick trials, and the head-fixation training trials\n    left out of the first context (Methods, Behaviour data analysis). Open, whether the 100 trials\n    are a sliding or a consecutive block; readings (a) a sliding window of 100 trials, (b)\n    consecutive non-overlapping blocks of 100. Reproduced when, under one reading, context 2 needs\n    fewer trials than 1 and 1' fewer than 2 by two-tailed paired t-tests at p < 0.05 and 1' against\n    2' gives p >= 0.05. Partially reproduced when one of the two decreases holds.\n- id: ed1c-context-specific-saving\n  statement: Re-learning task context 2' was faster than first learning context 2, while re-learning\n    1' and 2' did not differ, consistent with a context-specific saving effect.\n  source: Extended Data Fig. 1c\n  quote: Re-learning of task context 2' is significantly faster than initial learning of task\n    context 2 (top). P = 0.0487, paired t-test.\n  statistics:\n  - about: context 2' against 2\n    test: paired t-test\n    p: 0.0487\n    n: 13 mice\n  - about: context 1' against 2'\n    test: two-tailed paired t-test\n    p: 0.3425\n    n: 13 mice\n  depends_on:\n  - fig1f-faster-reversals\n  criterion: Trials to criterion as in fig1f-faster-reversals, under the same readings. Reproduced\n    when 2' needs fewer trials than 2 by a two-tailed paired t-test at p < 0.05 and 1' against 2'\n    gives p >= 0.05.\n- id: fig1i-alm-photoinhibition\n  statement: Photoinhibition of left ALM in the home cage biased licking to the ipsilateral (lick\n    left) direction in a light-dose-dependent manner, impairing lick right trials most in the delay\n    epoch.\n  source: Figure 1i; Results, A continual learning paradigm, paragraph 4\n  quote: Left ALM photoinhibition biased future licking to the ipsilateral direction (lick left) in\n    a light dose-dependent manner\n  statistics:\n  - about: sample epoch, lick right, 1.77 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 0.7574\n    p: 0.0248\n  - about: sample epoch, lick right, 3.54 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 0.8402\n    p: 0.0349\n  - about: sample epoch, lick left, 0.35 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 1.0334\n    p: 0.036\n  - about: delay epoch, lick right, 1.77 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 0.7212\n    p: 0.0054\n  - about: delay epoch, lick right, 3.54 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 0.3909\n    p: 0.0012\n  - about: response epoch, lick right, 0.35 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 0.4940\n    p: 0.0249\n  - about: response epoch, lick right, 3.54 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 0.6863\n    p: 0.0093\n  - about: response epoch, lick left, 3.54 mW/mm2\n    test: two-tailed t-test against control\n    statistic: F = 1.0702\n    p: 0.0423\n  criterion: Five GAD2-IRES-Cre mice, per mouse the fraction correct on control trials and on each\n    of the 9 photostimulation conditions (epoch by power), separately for instructed lick right and\n    lick left; a two-tailed paired t-test of each condition against control across mice (Methods,\n    Behaviour data analysis; the legend says t-test against control). Reproduced when, for\n    instructed lick right, both delay-epoch conditions at 1.77 and 3.54 mW/mm2 are below control at\n    p < 0.05 and the drop grows with power over the three delay powers; partially reproduced when\n    one of the two delay-epoch tests holds. The other conditions are reported against the paper's.\n- id: ed1ab-movements-consistent\n  statement: Tongue and jaw trajectories during licking were consistent across sessions and across\n    task contexts 1 and 2.\n  source: Extended Data Fig. 1a,b; Results, A continual learning paradigm, paragraph 2\n  quote: High-speed videography showed that tongue and jaw movements were consistent over time and\n    across contingency reversals\n  criterion: DeepLabCut tracking of tongue and jaw (Methods, Video data analysis); single lick\n    events from the continuous presence of tongue area; per event x, y position and velocity of the\n    tongue tip (mean of the frontal tongue markers) and jaw tip (mean of three frontal jaw\n    markers); Pearson correlation for all pairs of events of the same lick direction and\n    duration, averaged over the four series, within session and across sessions. The paper's\n    trained DeepLabCut models are not published, so tracking must be redone or taken from the\n    dataset. Reproduced when, for each mouse, the mean correlation across sessions (and across\n    contexts 1 and 2) is at least 90% of the mean within session (the bound is chosen here; the\n    paper shows a scatter near the diagonal and gives no test).\n- id: methods-matched-neurons-within-context\n  statement: Across expert-early and expert-late sessions, 42,739 neurons were confidently matched\n    across days in 50 fields of view from 8 mice, about 855 per field of view, 12.8 days apart on\n    average.\n  source: Results, Stable representation of action, paragraph 1; Extended Data Fig. 2e,h\n  quote: We identified 42,739 neurons that could be confidently matched across days based on their\n    shapes and centroid locations\n  expected:\n  - quantity: co-registered neurons, within context 1\n    value: 42739\n    tolerance: 4274\n  - quantity: fields of view\n    value: 50\n    tolerance: 0\n  - quantity: mice\n    value: 8\n    tolerance: 0\n  - quantity: matched neurons per FOV, mean\n    value: 855\n    tolerance: 85.5\n  - quantity: neurons per FOV, expert-early, mean\n    value: 1690\n    tolerance: 169\n  - quantity: days between expert-early and expert-late, mean\n    value: 12.8\n    tolerance: 1.28\n    unit: days\n  criterion: CellReg on the dandiset's Suite2p ROIs (P1, P2), before the reliability filter. The\n    tolerance is 10%; the paper's plus or minus values are standard deviations across FOVs, not an\n    uncertainty of the mean. Open, which sessions are counted for a FOV imaged more than twice;\n    readings (a) the first and second sessions (P9), (b) neurons matched across all its sessions.\n    FOV and mouse counts are exact.\n- id: fig2e-selectivity-stable-within-context\n  statement: Neurons with significant selectivity in expert-early sessions largely kept it in\n    expert-late sessions, in the sample, delay and response epochs.\n  source: Figure 2e; Results, Stable representation of action, paragraph 2; Extended Data Fig. 4d-f\n  quote: Neurons showing significant trial-type selectivity ( P < 0.001, two-tailed t -test) in\n    expert-early sessions largely maintained their selectivity in expert-late sessions (Fig. 2e ;\n    Pearson's correlation, sample epoch: R = 0.9404, P = 0; delay epoch: R = 0.8861, P = 0; response\n    epoch: R = 0.9001, P = 0)\n  statistics:\n  - about: sample epoch\n    test: Pearson's correlation\n    statistic: R = 0.9404\n    p: 0\n  - about: delay epoch\n    test: Pearson's correlation\n    statistic: R = 0.8861\n    p: 0\n  - about: response epoch\n    test: Pearson's correlation\n    statistic: R = 0.9001\n    p: 0\n  expected:\n  - quantity: Pearson R, sample epoch\n    value: 0.9404\n    tolerance: 0.094\n  - quantity: Pearson R, delay epoch\n    value: 0.8861\n    tolerance: 0.0886\n  - quantity: Pearson R, response epoch\n    value: 0.9001\n    tolerance: 0.09\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: Matched reliable neurons (P1, P2), first and second sessions of each FOV in context 1\n    (P9), pooled over FOVs. Selectivity and index as P3 to P5. Open, which neurons enter the\n    correlation; readings (a) only neurons significant in the expert-early session (Fig. 2e\n    legend), (b) all matched neurons (Extended Data Fig. 4d-f also plot the non-selective ones),\n    each under index readings P5 (a) and (b). Reproduced when, under one reading, all three R values\n    are within tolerance with p < 0.05. Partially reproduced when all three are positive with p <\n    0.05 but not all within tolerance. The code's test (P4 variant) is shown as well.\n- id: ed3c-cd-contributors-more-stable\n  statement: Neurons that contribute most to the delay coding direction (top 10% of weights) have\n    more stable PSTHs across sessions than the other neurons; activity changes concentrate in\n    non-selective neurons.\n  source: Extended Data Fig. 3a-c; Results, Stable representation of action, paragraph 2\n  quote: A subset of ALM neurons exhibited altered activity across days, but these changes mainly\n    occurred in non-selective neurons\n  statistics:\n  - test: two-sample Kolmogorov-Smirnov test, two-tailed\n    p: 2.85e-114\n    n: 3,542 top 10% and 31,878 other neurons\n  expected:\n  - quantity: neurons in top 10% of CD_Delay weights\n    value: 3542\n    tolerance: 354\n  - quantity: other neurons\n    value: 31878\n    tolerance: 3188\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: Per neuron, Pearson correlation between its PSTHs in expert-early and expert-late\n    sessions; the top 10% are those with the largest weight contribution to CD_Delay (P6, from the\n    expert-early session, pooled over FOVs). Open, the PSTH; readings (a) concatenated lick left and\n    lick right trial-averaged deconvolved activity (Methods, deconvolved for all analyses); (b) the\n    same in type 1 dF/F0, the mean of odd-trial and even-trial correlations (code STEP2). Open,\n    whether the weight is taken in absolute value; readings, absolute weight, and absolute weight\n    averaged over the two sessions' CD_Delay. Reproduced when, under one reading, the top 10% have\n    higher median PSTH correlation and a two-sided KS test gives p < 0.05.\n- id: ed3f-cd-projection-more-stable-than-population\n  statement: Correlation of population activity along CD_Delay across sessions declines less with\n    the days between sessions than correlation of the whole population activity vector.\n  source: Extended Data Fig. 3d-f; Results, Stable representation of action, paragraph 3\n  quote: ALM activity along the CD Delay was maintained over time (Fig. 2h ), despite moderate\n    changes in population activity vector (Extended Data Fig. 3d–f )\n  statistics:\n  - about: R of linear regressions on delta days, population vector against CD projection\n    test: two-tailed paired t-test\n    p: 0.0156\n    n: 8 mice\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: All session pairs in context 1 (P9). Per pair, (d) Pearson correlation between the two\n    sessions' population PSTH vectors; (e) the same for the activity projected on CD_Delay (P6,\n    P7). Per mouse, Pearson R of each measure against delta days; a two-tailed paired t-test of the\n    two R values over mice. Open, the population vector; readings (a) concatenated lick left and\n    lick right PSTHs of all neurons (legend), (b) lick right minus lick left PSTHs, mean of odd\n    and even trials, in dF/F0 (code STEP2). Reproduced when, under one reading, the R values are\n    more negative for the population vector with p < 0.05.\n- id: fig2i-decoding-no-decline-with-time\n  statement: A CD_Delay decoder from one session predicted lick direction in other sessions of the\n    same context regardless of the time between them, up to 2 months, with no trend over delta\n    days.\n  source: Figure 2i; Results, Stable representation of action, paragraph 3; Extended Data Fig. 4n\n  quote: A decoder defined in one session could accurately predict lick direction in other sessions\n    regardless of the timespan between sessions, even up to 2 months apart (Fig. 2i ; linear\n    regression: −0.08 ± 0.11, mean ± s.e.m. across mice; P = 0.4870, t -test against 0)\n  statistics:\n  - test: t-test against 0 of per-mouse regression R values\n    statistic: R = -0.08 ± 0.11 (mean ± s.e.m. across mice)\n    p: 0.487\n  expected:\n  - quantity: mean R across mice of across-session decoding accuracy against delta days\n    value: -0.08\n    tolerance: 0.11\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: A claim of absence. All session pairs in context 1 (P9); CD_Delay decoder (P6 to P8);\n    across-session accuracy per pair as the mean of train early, test late and train late, test\n    early. Per mouse, Pearson R of accuracy against delta days; two-tailed one-sample t-test of R\n    against 0 over mice (legend of Extended Data Fig. 4). Reproduced when p >= 0.05; not reproduced\n    when p < 0.05 with a negative mean. The mean R is reported against the expected value. Open,\n    whether decoders below 0.7 within session are dropped here (P8 states it for analyses across\n    contexts); readings, kept and dropped; the outcome must hold under the test as run on both, and\n    a difference is reported.\n- id: fig2j-decoding-within-across-sessions\n  statement: Decoders from expert-early or expert-late sessions predicted lick direction in the other\n    session about as well as within session.\n  source: Figure 2j; Results, Stable representation of action, paragraph 3\n  quote: A decoder from expert-early or late sessions could similarly predict lick direction in\n    expert-late or early sessions, respectively (Fig. 2j )\n  expected:\n  - quantity: session pairs\n    value: 113\n    tolerance: 11\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: All session pairs in context 1 (P9), CD_Delay decoder (P6 to P8). Mean accuracy of\n    train early, test early; train late, test late; train early, test late; train late, test early.\n    The paper gives no test or number for \"similarly\". Reproduced when all four means are above\n    0.5 by a one-sample t-test at p < 0.05 and each across-session mean is at least 90% of the\n    within-session mean of the training session (the bound is chosen here). The legend gives 10\n    mice and Extended Data Fig. 4q gives 8 for the same 113 pairs; the count found is reported.\n- id: fig2k-cd-weights-correlated-across-sessions\n  statement: Weights of individual neurons in CD_Delay were highly correlated between expert-early\n    and expert-late sessions.\n  source: Figure 2k; Results, Stable representation of action, paragraph 3\n  quote: Individual neurons contributing to the CD Delay were highly correlated across sessions\n    (Fig. 2k ; Pearson's correlation, R = 0.6053, P = 0)\n  statistics:\n  - test: Pearson's correlation\n    statistic: R = 0.6053\n    p: 0\n    n: 35,420 neurons from 8 mice\n  expected:\n  - quantity: Pearson R of CD_Delay weights, early against late\n    value: 0.6053\n    tolerance: 0.0605\n  - quantity: neurons\n    value: 35420\n    tolerance: 3542\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: First and second sessions per FOV (P9); CD_Delay from each (P6, P7), weights pooled\n    over FOVs. Open, which CD for a session, as the code computes one per random split; readings\n    (a) the mean of the two splits' CDs, renormalized, (b) the CD of one split. Reproduced when,\n    under one reading, R is within tolerance with p < 0.05. The difference-of-means CD (P6 variant)\n    is shown.\n- id: ed4-sample-response-cd-stable\n  statement: Decoding along CD_Sample and CD_Response is similarly stable across sessions, with no\n    trend over delta days.\n  source: Extended Data Fig. 4m-r; Results, Stable representation of action, paragraph 4\n  quote: We analysed ALM activity during the sample and response epochs and found similarly stable\n    selectivity along the coding directions\n  statistics:\n  - about: CD_Sample, R of linear regression on delta days\n    test: two-tailed t-test against 0\n    p: 0.4203\n  - about: CD_Response, R of linear regression on delta days\n    test: two-tailed t-test against 0\n    p: 0.0886\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: A claim of absence, as fig2i-decoding-no-decline-with-time with CD_Sample (stimulus,\n    anterior against posterior, early sample window) and CD_Response (lick direction, early\n    response window). Reproduced when both t-tests give p >= 0.05. The legend prints \"( o )\" for\n    both P values; P = 0.4203 is read as CD_Sample (panel m), as the panels are in order.\n- id: fig3-performance-similar-across-contexts\n  statement: Performance during imaging was similar in task contexts 1 and 2.\n  source: Results, New representation emerges with learning, paragraph 2\n  quote: Performance was similar in the two task contexts (85.59 ± 1.00% versus 84.06 ± 0.99% correct\n    rate, mean ± s.e.m.; P = 0.1862, paired t -test)\n  statistics:\n  - test: paired t-test\n    p: 0.1862\n  expected:\n  - quantity: percent correct, task context 1\n    value: 85.59\n    tolerance: 1.0\n    unit: '%'\n  - quantity: percent correct, task context 2\n    value: 84.06\n    tolerance: 0.99\n    unit: '%'\n  criterion: A claim of absence, judged on a two-tailed paired t-test at p < 0.05. Performance per\n    imaging session is the fraction correct excluding early-lick and no-lick trials (Methods,\n    Behaviour data analysis). Open, the unit paired; readings (a) FOV session pairs in 1 and 2 (58),\n    (b) mice, mean over their sessions (10). Reproduced when the test gives p >= 0.05 under the\n    reading used; the means are compared with tolerance (the s.e.m.) under each reading.\n- id: methods-matched-neurons-across-contexts\n  statement: Across task contexts 1 and 2, 1,118 ± 500 neurons were matched per field of view (58\n    fields of view, 10 mice), imaged 31.88 ± 13.88 days apart.\n  source: Results, New representation emerges with learning, paragraph 2\n  quote: We identified 1,118 ± 500 matched neurons in each field of view (58 fields of view, 10 mice;\n    31.88 ± 13.88 days between imaging sessions, mean ± s.d. across sessions)\n  expected:\n  - quantity: matched neurons per FOV, mean\n    value: 1118\n    tolerance: 112\n  - quantity: fields of view\n    value: 58\n    tolerance: 0\n  - quantity: mice\n    value: 10\n    tolerance: 0\n  - quantity: days between context 1 and 2 sessions, mean\n    value: 31.88\n    tolerance: 3.19\n    unit: days\n  criterion: CellReg (P2) between the context 1 and context 2 sessions of each FOV. Tolerance 10%; the\n    stated spread is a standard deviation across FOVs. Open, as in methods-matched-neurons-within-\n    context, which sessions are matched when a FOV has several per context, and whether the count\n    is before or after the reliability filter; each reading is reported.\n- id: fig3d-delay-selectivity-uncorrelated\n  statement: Delay-epoch lick direction selectivity of individual neurons was not correlated\n    between task contexts 1 and 2; many neurons lost or reversed selectivity and new selective\n    neurons emerged.\n  source: Figure 3c,d; Results, New representation emerges with learning, paragraph 3; Extended Data\n    Fig. 5e\n  quote: Across the population, neuronal selectivity across the two task contexts were not\n    correlated (Fig. 3d and Extended Data Fig. 5e ; Pearson's correlation, R = −0.0057, P = 0.6774)\n  statistics:\n  - test: Pearson's correlation\n    statistic: R = -0.0057\n    p: 0.6774\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: A claim of absence. Matched reliable neurons in contexts 1 and 2 (P2, P9), delay\n    selectivity index (P3 to P5) in each, pooled over FOVs; Pearson correlation. The neuron set is\n    open as in fig2e-selectivity-stable-within-context (the Fig. 3d legend names neurons\n    significant in context 1; Extended Data Fig. 5e also plots the others). As absence is judged on\n    the paper's test, the main reading is neurons significant in context 1 under P5 (a);\n    reproduced when p >= 0.05, not reproduced when p < 0.05, with R reported. The other readings are\n    shown as variants.\n- id: ed5-sample-response-selectivity-stable-across-contexts\n  statement: In contrast to the delay epoch, sample and response epoch selectivity of individual\n    neurons stayed correlated across task contexts 1 and 2.\n  source: Extended Data Fig. 5d,f; Results, New representation emerges with learning, paragraph 4\n  quote: In contrast to the reorganization of ALM preparatory activity, selectivity during the sample\n    and response epochs remained remarkably stable across task contexts\n  statistics:\n  - about: sample epoch\n    test: Pearson's correlation\n    statistic: R = 0.8707\n    p: 0\n  - about: response epoch\n    test: Pearson's correlation\n    statistic: R = 0.6804\n    p: 0\n  expected:\n  - quantity: Pearson R, sample epoch, context 1 against 2\n    value: 0.8707\n    tolerance: 0.0871\n  - quantity: Pearson R, response epoch, context 1 against 2\n    value: 0.6804\n    tolerance: 0.068\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: As fig2e-selectivity-stable-within-context, for contexts 1 and 2, with its readings.\n    For the response epoch the index is lick left against lick right; in the sample epoch,\n    anterior against posterior pole. Reproduced when, under one reading, both R are within\n    tolerance with p < 0.05; partially reproduced when both are positive with p < 0.05.\n- id: ed5q-selectivity-distance-across-contexts\n  statement: The delay-epoch selectivity vector differs more across task contexts than between\n    split halves within a context, and across contexts the delay epoch differs more than the sample\n    and response epochs.\n  source: Extended Data Fig. 5q,r\n  quote: Euclidean distance between the delay epoch selectivity vectors calculated within task\n    context (1 vs. 1) and across task contexts (1 vs. 2)\n  statistics:\n  - about: delay epoch, within context (split halves) against across contexts\n    test: two-tailed paired t-test\n    p: 4.03e-20\n  - about: across contexts, sample against delay epoch\n    test: two-tailed paired t-test\n    p: 9.21e-13\n  - about: across contexts, delay against response epoch\n    test: two-tailed paired t-test\n    p: 1.71e-12\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: Per FOV pair, the vector of selectivity indices (P5) of its matched neurons in the\n    epoch window; Euclidean distance between the vectors of context 1 and 2, and between split\n    halves of the context 1 session. Open, which neurons and which split; readings (a) all matched\n    reliable neurons, (b) neurons selective in context 1; splits, first and second half, and odd\n    and even trials. Reproduced when, under one reading, all three paired t-tests over FOV pairs\n    give p < 0.05 with the across-context delay distance larger than within, and larger than the\n    sample and the response distances.\n- id: fig3g-cross-context-decoding-near-chance\n  statement: Across fields of view, a CD_Delay decoder from one task context predicted lick\n    direction at near chance level in the other context, while decoding within context was\n    reliable.\n  source: Figure 3f,g; Results, New representation emerges with learning, paragraph 4\n  quote: Across all fields of view, a CD Delay decoder predicted lick direction at near chance level\n    on average in the other task context (Fig. 3g )\n  expected:\n  - quantity: session pairs, contexts 1 and 2\n    value: 58\n    tolerance: 0\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: Context 1 and 2 sessions of each FOV (P9); CD_Delay decoder (P6 to P8, with the 0.7\n    rule). Mean accuracy across pairs for train 1, test 2 and train 2, test 1, and within each\n    context. The paper gives no bound for near chance; it calls 52.75 ± 5.24% near chance in\n    Extended Data Fig. 10c. Reproduced when the mean across-context accuracy is within 10\n    percentage points of 50% (the bound is chosen here) and below the within-context accuracy by a\n    two-tailed paired t-test at p < 0.05 (the test the paper uses for the same comparison in Fig.\n    4h). Partially reproduced when it is below within-context accuracy but more than 10 points\n    above chance.\n- id: fig3h-cd-weights-weakly-correlated-across-contexts\n  statement: Neuron weights in CD_Delay of task contexts 1 and 2 were weakly correlated, less than\n    within a context over time.\n  source: Figure 3h; Results, New representation emerges with learning, paragraph 4\n  quote: Individual neurons supporting the CD Delay vectors in the two task contexts were weakly\n    correlated (Fig. 3h ; Pearson's correlation, R = 0.3; significantly less than the correlation\n    within task context over time in Fig. 2k , P = 0, bootstrap)\n  statistics:\n  - about: R across contexts against R within context (Fig. 2k)\n    test: bootstrap\n    p: 0\n    n: 44,409 neurons from 10 mice\n  expected:\n  - quantity: Pearson R of CD_Delay weights, context 1 against 2\n    value: 0.3\n    tolerance: 0.03\n  - quantity: neurons\n    value: 44409\n    tolerance: 4441\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  - fig2k-cd-weights-correlated-across-sessions\n  criterion: As fig2k-cd-weights-correlated-across-sessions for the context 1 and 2 sessions, with\n    its readings. The bootstrap is not described; readings (a) neurons resampled with replacement\n    10,000 times in each data set, p the fraction of draws with the across-context R at or above\n    the within-context R; (b) FOVs resampled in place of neurons. Reproduced when, under one\n    reading, R is within tolerance and the bootstrap p is below 0.05.\n- id: ed6-individual-variability\n  statement: CD_Delay reorganization across task contexts varied across mice (nearly orthogonal in\n    some, maintained or reversed in others) but was consistent across fields of view within a\n    mouse, and was not explained by performance, learning speed, interval, neuron count or FOV\n    location.\n  source: Results, New representation emerges with learning, paragraph 5; Extended Data Fig. 6a-c,g\n  quote: Within each mouse, similar pattern of reorganization was consistently observed across\n    different fields of view (Extended Data Fig. 6a–c ), indicating that the variability was not\n    due to heterogeneous sampling of neurons\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: Per FOV pair, the dot product of the context 1 and 2 CD_Delay vectors (P6, code dot_all)\n    and the across-context decoding accuracy. The paper gives no test for the variability across\n    mice. A one-way ANOVA of the dot product with mouse as factor (chosen here) at p < 0.05, and the\n    range of mouse means including a value near 0 (below 0.2) and one near or above 0.5 or below\n    -0.2 (bounds chosen here, from \"nearly orthogonal\", \"maintained\" and \"reversed\"), make the\n    first part reproduced. The second part, Pearson correlations of across-context accuracy with\n    each of the 7 parameters of Extended Data Fig. 6g over FOVs, none with p < 0.05 (two-sided,\n    Methods). Reproduced when both parts hold; partially reproduced when one does.\n- id: fig4d-selectivity-reactivated\n  statement: Neurons selective for lick direction in task context 1 were reconfigured in context 2\n    but their selectivity reappeared in context 1', about two months later.\n  source: Figure 4c,d; Results, Stable retention of learned representations, paragraph 2; Extended\n    Data Fig. 7h\n  quote: Individual neurons showing lick direction selectivity in task context 1 were reconfigured\n    in task context 2 but reappeared in task context 1′ (Fig. 4c,d and Extended Data Fig. 7h ;\n    Pearson's correlation, task context 1 versus 1′, R = 0.7675, P = 0)\n  statistics:\n  - about: delay selectivity, context 1 against 1'\n    test: Pearson's correlation\n    statistic: R = 0.7675\n    p: 0\n  - about: delay selectivity, context 1 against 2\n    test: Pearson's correlation\n    statistic: R = −0.1224\n    p: 1.38e-8\n  expected:\n  - quantity: Pearson R, delay, context 1 against 1'\n    value: 0.7675\n    tolerance: 0.0768\n  - quantity: Pearson R, delay, context 1 against 2 (1, 2, 1' FOVs)\n    value: -0.1224\n    tolerance: 0.0122\n  - quantity: days between contexts 1 and 1', mean across FOVs\n    value: 57.19\n    tolerance: 5.72\n    unit: days\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: The 26 FOVs (5 mice) imaged in 1, 2 and 1'; neurons matched across the three, with\n    the readings of fig2e-selectivity-stable-within-context. Reproduced when, under one reading,\n    the 1 against 1' R is within tolerance with p < 0.05 and the 1 against 2 R is below 0.2.\n    Partially reproduced when 1 against 1' is positive with p < 0.05 and exceeds 1 against 2 but is\n    out of tolerance. The 1 against 2 value is reported against its tolerance.\n- id: ed7-sample-response-stable-1-2-1prime\n  statement: Sample and response epoch selectivity stayed correlated across task contexts 1, 2 and\n    1'.\n  source: Extended Data Fig. 7b,n; Results, Stable retention of learned representations, paragraph 4\n  quote: Unlike preparatory activity, selectivity during the sample and response epochs were stably\n    maintained across all task contexts\n  statistics:\n  - about: sample, context 1 against 2\n    test: Pearson's correlation\n    statistic: R = 0.8912\n    p: 0\n  - about: sample, context 1 against 1'\n    test: Pearson's correlation\n    statistic: R = 0.8290\n    p: 0\n  - about: response, context 1 against 2\n    test: Pearson's correlation\n    statistic: R = 0.6220\n    p: 0\n  - about: response, context 1 against 1'\n    test: Pearson's correlation\n    statistic: R = 0.7624\n    p: 0\n  expected:\n  - quantity: R sample 1 against 2\n    value: 0.8912\n    tolerance: 0.0891\n  - quantity: R sample 1 against 1'\n    value: 0.829\n    tolerance: 0.0829\n  - quantity: R response 1 against 2\n    value: 0.622\n    tolerance: 0.0622\n  - quantity: R response 1 against 1'\n    value: 0.7624\n    tolerance: 0.0762\n  depends_on:\n  - fig4d-selectivity-reactivated\n  criterion: As fig4d-selectivity-reactivated for the sample and response epochs, same readings.\n    Reproduced when, under one reading, all four R values are within tolerance with p < 0.05;\n    partially reproduced when all four are positive with p < 0.05.\n- id: fig4h-cd-context1-decoding-recovers\n  statement: A CD_Delay decoder trained in task context 1 predicted lick direction near chance in\n    context 2, recovered in context 1', and fell again in 2'.\n  source: Figure 4h; Results, Stable retention of learned representations, paragraph 3\n  quote: Across all fields of view, a CD Delay decoder trained on task context 1 predicted lick\n    direction at near chance level in task context 2, but performance recovered in task context 1′\n  statistics:\n  - about: tested on 1 against 2\n    test: two-tailed paired t-test\n    p: 1.12e-10\n  - about: tested on 2 against 1'\n    test: two-tailed paired t-test\n    p: 3.46e-7\n  - about: tested on 1' against 2'\n    test: two-tailed paired t-test\n    p: 0.0091\n  depends_on:\n  - fig4d-selectivity-reactivated\n  criterion: CD_Delay of context 1 (P6 to P8, with the 0.7 rule), tested on 1 (within session), 2,\n    1' and 2', on 26 FOVs from 5 mice (7 FOVs from 3 mice for 2'). Reproduced when accuracy is lower\n    in 2 than 1, higher in 1' than 2, and lower in 2' than 1', each by a two-tailed paired t-test\n    over FOVs at p < 0.05; partially reproduced when the first two hold.\n- id: fig4i-cd-context2-reactivated\n  statement: A CD_Delay decoder trained in task context 2 showed the mirror pattern, good in 2 and\n    2', poor in 1 and 1'.\n  source: Figure 4i; Results, Stable retention of learned representations, paragraph 4\n  quote: We found consistent reorganization and re-activation of CD Delay vectors across the\n    reversals (Fig. 4i )\n  statistics:\n  - about: tested on 1 against 2\n    test: two-tailed paired t-test\n    p: 4.87e-10\n  - about: tested on 2 against 1'\n    test: two-tailed paired t-test\n    p: 7.40e-9\n  - about: tested on 1' against 2'\n    test: two-tailed paired t-test\n    p: 0.0496\n  depends_on:\n  - fig4d-selectivity-reactivated\n  criterion: As fig4h-cd-context1-decoding-recovers, with the CD_Delay of context 2. Reproduced when\n    accuracy is higher in 2 than in 1 and in 1', and higher in 2' than 1', each at p < 0.05;\n    partially reproduced when the first two hold.\n- id: ed7-sample-response-decoding-stable\n  statement: Unlike CD_Delay, decoding along CD_Sample and CD_Response from context 1 stays high\n    across contexts 1, 2, 1' and 2'.\n  source: Extended Data Fig. 7c-f, 7o-r\n  inferred: The Extended Data Fig. 7 legend describes the panels as the sample and response analogues\n    of Fig. 4f-i without stating an outcome; the statement is read from the Results sentence on\n    selectivity in all task contexts (claim ed7-sample-response-stable-1-2-1prime) and the\n    Discussion.\n  depends_on:\n  - fig4d-selectivity-reactivated\n  criterion: CD_Sample (24 FOVs, 5 mice) and CD_Response (26 FOVs, 5 mice) from context 1 (P6 to\n    P8), tested on 1, 2, 1' and 2'. Reproduced when, for both, the mean accuracy on 2 is above 0.5\n    by a one-sample t-test at p < 0.05 and at least 90% of the accuracy on 1 (the bound is chosen\n    here). For CD_Sample the trial type is the pole position, which switches lick direction across\n    contexts; the stimulus label is used.\n- id: ed8e-uniform-shift-not-decoding\n  statement: Activity changes across task contexts also occur along a movement-irrelevant uniform\n    shift (US) axis that does not discriminate lick direction and does not recover in previous\n    contexts.\n  source: Extended Data Fig. 8c-e; Results, Stable retention of learned representations, paragraph 5\n  quote: Activity along these dimensions did not discriminate lick direction (Extended Data Fig. 8e ;\n    'movement-irrelevant subspace'), and activity did not recover in previous task contexts\n  statistics:\n  - about: decoding accuracy, CD_Delay against US_Delay\n    test: two-tailed paired t-test\n    p: 5.64e-39\n    n: 58 pairs of imaging sessions, 10 mice\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: The US equation is missing from the text read and the code has none. Reading, US for a\n    change from context A to B is the mean of the lick right and lick left trial-averaged late-delay\n    vectors in B minus that in A, normalized; for projections it is orthogonalized to the CD_Delay\n    of both contexts by Gram-Schmidt (Methods). Open, whether the US used for decoding in Extended\n    Data Fig. 8e is orthogonalized; readings, orthogonalized and not. Decoding along US as P7 and\n    P8. Reproduced when, under one reading, US decoding is below CD_Delay decoding by a two-tailed\n    paired t-test over the 58 pairs at p < 0.05 and its mean is within 10 points of 50% (bound\n    chosen here). The dot products of Extended Data Fig. 8d (9 FOVs, 3 mice; 1 to 2 against 2 to 1'\n    and 1' to 2') are reported.\n- id: fig5c-auditory-selectivity-distinct\n  statement: Neurons with significant delay selectivity in the tactile task showed a distinct pattern\n    of selectivity in the auditory task, less correlated than within a context over time.\n  source: Figure 5c; Results, Learning creates parallel representations, paragraph 2\n  quote: Individual neurons with significant lick direction selectivity during the delay epoch in\n    tactile task showed distinct pattern of selectivity in auditory task (Fig. 5c ; Pearson's\n    correlation, task context 1 versus 3, R = 0.3435; significantly less than the correlation\n    within task context over time in Fig. 2e , P = 0, bootstrap)\n  statistics:\n  - about: R context 1 against 3, against R within context (Fig. 2e)\n    test: bootstrap\n    statistic: R = 0.3435\n    p: 0\n  expected:\n  - quantity: Pearson R, delay selectivity, context 1 against 3\n    value: 0.3435\n    tolerance: 0.0344\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  - fig2e-selectivity-stable-within-context\n  criterion: FOVs imaged in contexts 1, 2 and 3 (8 FOVs, 3 mice); neurons selective in context 1\n    (P4), delay index (P5) in 1 and 3, pooled. Bootstrap as the readings of\n    fig3h-cd-weights-weakly-correlated-across-contexts, against the delay R of Fig. 2e. Reproduced\n    when, under one reading, R is within tolerance and the bootstrap p is below 0.05.\n- id: fig5f-auditory-new-cd\n  statement: CD_Delay decoders from the tactile tasks predicted lick direction poorly in the\n    auditory task, while a decoder trained within the auditory task did significantly better.\n  source: Figure 5f; Results, Learning creates parallel representations, paragraph 3\n  quote: By contrast, a decoder trained within the auditory task could decode lick direction\n    significantly better than the decoders from tactile task 1 and 2 ( P = 0.0022 and P = 0.002,\n    two-tailed paired t -test)\n  statistics:\n  - about: context 1 decoder, tested on 1 against 3\n    test: two-tailed paired t-test\n    p: 5.56e-5\n    n: 8 fields of view, 3 mice\n  - about: context 2 decoder, tested on 2 against 3\n    test: two-tailed paired t-test\n    p: 6.08e-4\n    n: 8 fields of view, 3 mice\n  - about: context 3 decoder against context 1 decoder, tested on 3\n    test: two-tailed paired t-test\n    p: 0.0022\n    n: 8 fields of view, 3 mice\n  - about: context 3 decoder against context 2 decoder, tested on 3\n    test: two-tailed paired t-test\n    p: 0.002\n    n: 8 fields of view, 3 mice\n  depends_on:\n  - methods-matched-neurons-across-contexts\n  criterion: CD_Delay decoders of contexts 1, 2 and 3 (P6 to P8, with the 0.7 rule) tested on 3 and\n    on their own context, over the 8 FOVs. Reproduced when all four paired t-tests give p < 0.05 in\n    the reported direction; partially reproduced when two or three do. The Methods say 8 mice for\n    the 1, 2, 3 experiment and the legend 8 FOVs from 3 mice; the counts found are reported.\n- id: ed9-sample-distinct-response-stable-auditory\n  statement: Sample epoch activity was distinct between the tactile and auditory tasks, while\n    response epoch lick direction selectivity stayed stable across all contexts.\n  source: Extended Data Fig. 9a,b,e,f; Results, Learning creates parallel representations,\n    paragraph 4\n  quote: Finally, ALM activity during the sample epoch was distinct across tactile and auditory tasks\n    (Extended Data Fig. 9a,b ). Lick direction selectivity during the response epoch remained stable\n    across all task contexts\n  depends_on:\n  - fig5f-auditory-new-cd\n  criterion: CD_Sample of context 1 (pole position; 4 FOVs, 2 mice) tested on context 3 with the tone\n    mapped by lick direction (anterior with 2 kHz, posterior with 10 kHz); CD_Response of context 1\n    (8 FOVs, 3 mice) tested on 2 and 3. Reproduced when CD_Response accuracy on 3 is above 0.5 by a\n    one-sample t-test at p < 0.05 and at least 90% of that on 1 (bound chosen here), and CD_Sample\n    accuracy on 3 is below that on 1 by a two-tailed paired t-test at p < 0.05. Open, how tone maps\n    to pole for CD_Sample; the reading above follows the shared lick direction of context 1, and the\n    opposite mapping is shown.\n- id: ed10b-memory-trace\n  statement: Learning task context 2 left a persistent trace, activity in context 1' had more lick\n    direction selectivity along the context 2 CD_Delay than in context 1.\n  source: Extended Data Fig. 10a,b; Results, Preparatory activity reflects motor memory, paragraph 2\n  quote: ALM activity in task context 1′ exhibited increased lick direction selectivity along the CD\n    Delay compared with task context 1 (Extended Data Fig. 10b ; P = 0.005, paired t -test)\n  statistics:\n  - test: two-tailed paired t-test\n    p: 0.005\n    n: 26 fields of view from 5 mice\n  depends_on:\n  - fig4d-selectivity-reactivated\n  criterion: Per FOV, CD_Delay of context 2 (P6); late-delay activity of contexts 1 and 1' projected\n    on it; selectivity as the mean projection of lick right minus lick left trials (correct, test\n    half, P7). Open, the sign convention; reading, signed so that context 2 selectivity is positive\n    (the context 2 CD is signed right above left, which is the same lick direction in 1 and 1').\n    Reproduced when selectivity in 1' exceeds that in 1 by a two-tailed paired t-test over FOVs at\n    p < 0.05.\n- id: ed10c-memory-trace-decoding\n  statement: Decoding with the context 2 CD_Delay was near chance in context 1 (52.75%) and rose to\n    58.66% in context 1'.\n  source: Extended Data Fig. 10c; Results, Preparatory activity reflects motor memory, paragraph 2\n  quote: Decoding was near chance level in task context 1 (52.75 ± 5.24%, mean ± s.e.m. across\n    sessions) but significantly increased to 58.66 ± 4.63% in task context 1′ (Extended Data Fig.\n    10c ; P = 0.0199, paired t -test)\n  statistics:\n  - test: two-tailed paired t-test\n    p: 0.0199\n    n: 26 fields of view from 5 mice\n  expected:\n  - quantity: accuracy in context 1, context 2 CD_Delay\n    value: 52.75\n    tolerance: 5.24\n    unit: '%'\n  - quantity: accuracy in context 1', context 2 CD_Delay\n    value: 58.66\n    tolerance: 4.63\n    unit: '%'\n  depends_on:\n  - fig4i-cd-context2-reactivated\n  criterion: Accuracy of the context 2 CD_Delay decoder (P6 to P8, with the 0.7 rule) on 1 and 1'\n    over the 26 FOVs; tolerance is the stated s.e.m. Reproduced when both means are within\n    tolerance and 1' is higher by a two-tailed paired t-test at p < 0.05; partially reproduced when\n    the test holds and one mean is out of tolerance.\n- id: ed10d-distinct-cd-faster-relearning\n  statement: Mice with more distinct CD_Delay vectors across task contexts 1 and 2 (lower dot\n    product) re-learned task context 1' faster.\n  source: Extended Data Fig. 10d; Results, Preparatory activity reflects motor memory, paragraph 3\n  quote: Remarkably, mice with distinct CD Delay vectors in different task contexts (lower dot\n    product) re-learned the previously learned task faster (Extended Data Fig. 10d ; P = 0.0002,\n    Pearson's correlation)\n  statistics:\n  - test: Pearson's correlation\n    p: 0.0002\n  depends_on:\n  - fig1f-faster-reversals\n  - ed6-individual-variability\n  criterion: One point per FOV; x, dot product of the context 1 and 2 CD_Delay vectors; y, trials to\n    criterion in 1' over trials in the first learning of 1 (fig1f-faster-reversals, same readings).\n    Reproduced when Pearson R is positive with p < 0.05. Open, the FOVs included; readings (a) the 26\n    FOVs imaged in 1, 2, 1'; (b) all FOVs imaged in 1 and 2 of mice that re-learned 1'.\n- id: ed2l-error-trials-predict-lick\n  statement: On error trials, delay and response epoch activity of most selective ALM neurons\n    switched to predict the actual lick direction, not the instructed one.\n  source: Extended Data Fig. 2k,l; Results, Stable representation of action, paragraph 2\n  quote: On error trials, when mice licked in the opposite direction to the instruction provided by\n    pole location, ALM activity during the delay epoch predicted the licking direction\n  depends_on:\n  - methods-matched-neurons-within-context\n  criterion: Sessions with more than ten error trials of each trial type; neurons with significant\n    trial-type selectivity (P < 0.001, P4); selectivity as the trial-averaged instructed lick right\n    minus lick left activity, on correct and on error trials separately, in the early sample, late\n    delay and response windows (Methods). The selectivity angle is not defined in the text read;\n    the measure here is Pearson R of correct against error selectivity and the fraction of neurons\n    whose sign flips. Reproduced when, for the delay and response epochs, R is negative with p <\n    0.05 and more than half the neurons flip sign. The sample epoch is reported.\n- id: ed12d-stimulus-activity-predicts-reorganization\n  statement: Stronger stimulus activity in ALM in task context 1 predicted greater CD_Delay\n    reorganization across task contexts.\n  source: Extended Data Fig. 12d; Results, A feedforward network for stable memory storage,\n    paragraph 4\n  quote: Remarkably, stimulus activity strength measured in task context 1 predicted whether a mouse\n    would exhibit context-dependent reorganization of CD Delay across task contexts\n  depends_on:\n  - ed6-individual-variability\n  criterion: One point per FOV; stimulus strength as (a) CD_Sample decoding accuracy within context\n    1, or (b) the fraction of neurons with significant sample selectivity in context 1 (P4)\n    (legend); reorganization as the dot product of the context 1 and 2 CD_Delay. The R and P\n    values are in the figure only. Reproduced when both measures correlate negatively with the\n    dot product by Pearson correlation at p < 0.05; partially reproduced when one does.\n- id: fig6-rnn-reuses-cd\n  statement: Trained RNNs solved contingency reversal by re-association, keeping the same CD_Delay,\n    unlike the neural data.\n  source: Figure 6a-d; Results, A feedforward network for stable memory storage, paragraph 2\n  quote: RNN dynamics were therefore constrained to the previously learned CD Delay and the networks\n    solved the contingency reversal by re-association\n  criterion: A simulation (Methods, Recurrent neural networks); 50 randomly initialized RNNs of 50\n    units, tanh, tau 200 ms, recurrent weights scaled to a maximum eigenvalue of 0.9, inputs\n    Gaussian with s.d. 0.3, fixed dense Gaussian readouts, BPTT for 100 iterations to a linear ramp.\n    The model code is not published and the dataset holds no simulations, so it is tested only by\n    re-implementation from the Methods. Reproduced when the mean dot product of CD_Delay in\n    contexts 1 and 2 is above 0.8 in absolute value (bound chosen here; the paper says networks\n    were constrained to the same CD_Delay).\n- id: fig6-aff-new-and-reactivated-cd\n  statement: Amplifying feedforward networks learned a new CD_Delay upon reversal and re-activated\n    the previous one when re-trained in the first contingency; resetting hidden weights prevented\n    re-activation.\n  source: Figure 6e-h; Extended Data Fig. 11g,h; Results, A feedforward network for stable memory\n    storage, paragraph 3\n  quote: AFF networks readily captured both features of the neural data\n  criterion: A simulation (Methods, Amplifying feedforward network); 50 AFF networks with layers of\n    30, 200, 5 and 2 units, stabilization layers of 200 and 5, linear units, targets of 6 and 0 at\n    the end of the delay. Equations are missing from the text read and the model code is not\n    published, so it is tested only by re-implementation. Reproduced when the mean dot product of\n    CD_Delay in 1 and 2 is below that of 1 and 1', and resetting hidden layers lowers the 1 against\n    1' dot product.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import re
for i,l in enumerate(open('claims/kim-2024-combinatorial.yaml'),1):
    if l.lstrip().startswith('#'): continue
    s=l.strip()
    s=re.sub(r'^(- )?[a-z_]+: ','',s)
    if ': ' in s or s.endswith(':') and not re.match(r'^(- )?[a-z_]+:$',l.strip()): print(i,l.rstrip())
EOF
python tools/claims_check.py claims/kim-2024-combinatorial.yaml paper/10.1038-s41586-024-08193-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kim-2024-combinatorial.yaml",
 "old_string": "    expert-early sessions largely maintained their selectivity in expert-late sessions (Fig. 2e ;\n    Pearson's correlation, sample epoch: R = 0.9404, P = 0; delay epoch: R = 0.8861, P = 0; response\n    epoch: R = 0.9001, P = 0)",
 "new_string": "    expert-early sessions largely maintained their selectivity in expert-late sessions (Fig. 2e ;\n    Pearson's correlation, sample epoch ... R = 0.9404, P = 0; delay epoch ... R = 0.8861, P = 0;\n    response epoch ... R = 0.9001, P = 0)"
}
```

```
The file claims/kim-2024-combinatorial.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kim-2024-combinatorial.yaml",
 "old_string": "    regardless of the timespan between sessions, even up to 2 months apart (Fig. 2i ; linear\n    regression: −0.08 ± 0.11, mean ± s.e.m. across mice; P = 0.4870, t -test against 0)",
 "new_string": "    regardless of the timespan between sessions, even up to 2 months apart (Fig. 2i ; linear\n    regression ... −0.08 ± 0.11, mean ± s.e.m. across mice; P = 0.4870, t -test against 0)"
}
```

```
The file claims/kim-2024-combinatorial.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/kim-2024-combinatorial.yaml paper/10.1038-s41586-024-08193-3.txt 2>&1 | tail -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "—\|rather" claims/kim-2024-combinatorial.yaml; grep -c "^- id:" claims/kim-2024-combinatorial.yaml; grep -c "^  criterion:" claims/kim-2024-combinatorial.yaml; grep -c "^  statistics:" claims/kim-2024-combinatorial.yaml; git status --short
```

```
37
37
24
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/kim-2024-combinatorial.yaml
?? scripts
```

**Agent**

I wrote `claims/kim-2024-combinatorial.yaml` with 37 claims. The quote checker passes on all of them except one p-value it can't parse, which I checked by hand and which is correct. Nothing is committed.

**Text read.** I read the version of record, the open-access text from Europe PMC (PMC11735397). It has the main text, Methods and the legends of Extended Data Figs. 1 to 12. The paper's supplementary files are a Reporting Summary, the Peer Review file and Source Data spreadsheets. None of these is under `paper/` and no claim rests on them. There was no PDF, so I read no figure.

I also read the paper's code, https://github.com/NuoLiLabBCM/KimEtAl2024 at commit 221be13. It is MATLAB scripts for one example field of view: neuron matching across sessions, reliability and selectivity tests, and the coding-direction (CD) decoders.

**Counts.**
- **Claims:** 37, of which 36 have a quote. The one without is `ed7-sample-response-decoding-stable`, whose legend states no outcome, so it carries an `inferred` note.
- **Statistics:** 24 claims have them, 51 recorded values in all.
- **Criteria:** all 37 claims have one, and 24 also have expected values.
- **Unparsed value:** the checker flagged P = 7.40 × 10⁻⁹ in Fig. 4i because the text prints it as "10 − 9". It matches the legend.

**Details the paper leaves open, with the readings named:**
- **Missing equations:** the text drops the display equations for the per-time-point coding direction, the decision boundary and the uniform shift (US) axis.
  - The code settles the coding direction: a Fisher LDA axis per frame, averaged over the epoch window and normalized. The variant is the difference of class means.
  - The code also settles the decision boundary: the two class means weighted by inverse variance.
  - The US axis has no code. I named one reading, and whether it is orthogonalized for Extended Data Fig. 8e is left open (orthogonalized, or not).
- **Methods and code disagree:** the selectivity test is P < 0.001 in the Methods and p < 0.01 on even trials in the code. The sample and response windows are 5 and 8 frames in the Methods, 6 and 9 in the code. The Methods are the main reading and the code is a variant. The code's rule of at least 50 trials per type is computed but never applied; I named it as a variant.
- **Selectivity index sign:** a fixed sign (right minus left), or preferred minus non-preferred.
- **Neurons in the single-neuron correlations:** only significantly selective neurons, or all matched neurons.
- **PSTH and population vector (Extended Data Fig. 3):** deconvolved activity with left and right concatenated, which is what the Methods say. The code instead uses ΔF/F0, right minus left, averaged over odd and even trials.
- **Which CD per session for the weight correlations:** the mean of the two random splits, or one split.
- **Bootstrap (Figs. 3h and 5c):** resampling neurons, or resampling fields of view.
- **0.7 decoder-accuracy rule in Fig. 2i:** applied, or not. The Methods state it only for comparisons across contexts.
- **Trials to criterion:** a sliding window of 100 trials, or consecutive blocks.
- **Unit for the performance test:** session pairs, or mice.
- **Fields of view in Extended Data Fig. 10d:** the 26 imaged in contexts 1, 2 and 1′, or all those imaged in 1 and 2.
- **Tone-to-pole mapping for the sample CD in the auditory task.**

**Bounds I chose:** the paper gives no number for "near chance", "similarly" or "consistent". I set 10 percentage points of 50% for near chance and 90% of within-session accuracy for similar decoding. Each criterion that uses one says so.

**Missing or inconsistent in the paper:**
- The selectivity angle in Extended Data Fig. 2l is not defined. I replaced it with the correlation sign and the fraction of neurons that flip sign.
- The R and P values for Extended Data Figs. 6g and 12d are only in the figures.
- The mouse counts disagree. Fig. 2j says 10 mice and Extended Data Fig. 4q says 8 for the same 113 session pairs. The auditory experiment is 8 mice in the Methods and 3 mice in Fig. 5.
- The Extended Data Fig. 4 legend labels both P values "(o)". I read the first as the sample CD.
- The network model code is not published, so the two model claims can only be tested by re-implementing the model.
- The code's README says the dandiset holds only Suite2p output. Neuron matching across sessions (CellReg) and deconvolution (OASIS) must be rerun. The published matching output covers only the example field of view (Zenodo record 18168327). I don't know whether the dandiset holds the home-cage behaviour, photoinhibition and video data; that is for the author to check.

## End of run

31 turns, 7 minutes, $2.62 at API prices, result: success.
