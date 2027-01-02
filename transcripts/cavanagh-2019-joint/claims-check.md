# cavanagh-2019-joint · claims-check · run 53233089653

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -R paper | head -50; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/cavanagh-2019-joint.yaml "$t"; done; cat claims/cavanagh-2019-joint.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/461c9f35-6600-42a1-ba5d-ccebaf032222/tool-results/be4cyze7m.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s11682-019-00171-y.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/cavanagh-2019-joint.yaml"
}
```

```
1	# Claims for Cavanagh et al. (2019), Brain Imaging and Behavior, doi:10.1007/s11682-019-00171-y,
2	# "Joint analysis of frontal theta synchrony and white matter following mild traumatic brain injury".
3	# Data in OPENNEURO:ds005114.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md. The dataset's files were not opened; what its archive page says
6	# was read only as quoted in papers/match/openneuro-ds005114.yaml.
7	#
8	# Text read: the full text as served by PubMed Central (PMC6992511, JATS flattened), main text with
9	# Methods, Tables 1 to 3, footnote and figure legends. NOT READ: the supplement (Supplemental Figures 1 to
10	# 11, Supplemental Table 1), which is cited but was not supplied and could not be fetched. The main text
11	# states in words every result that a claim below takes from it. What is lost is the flow diagrams
12	# (Supplemental Figures 1 to 3, the N of each analysis), the numbers behind the FA null results
13	# (Supplemental Figure 8), the posterior electrode sites (Supplemental Figure 11) and the TOPF
14	# correlations (Supplemental Figure 10). The behavioral shift index (Supplemental Table 1) has no result in
15	# the main text, so it has no claim. No PDF or figure image was at hand, so values shown only inside
16	# figures are not given here.
17	# Table 3 drops the decimal point of some p values ("p=78"); they are recorded as 0.78 and so on. The quote
18	# checker reports 0.18, 0.33 and 0.82 as not found for that reason; they were confirmed by reading.
19	#
20	# Code read: the paper says "Data and code for this experiment are available on the PRED+CT website:
[... 897 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "^#|^\\*\\*|^\\d+\\. ",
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
207:**Time.** An author run is stopped five hours after it starts, and whatever
215:### 1. Establish what can be tested
219:1. List the dataset's files and read its metadata from the archive. Open a
221:2. Work out which of the subjects, sessions, conditions and measured
228:3. Choose the version to pin. Pin the version the paper cites, as the claims
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
292:5. Decide now which claims are blocked, and why; a block that depends on a
318:6. Take from the paper what the claims file does not say. When a claim needs
357:**Notes from the paper's authors.** The authors of a paper can answer an
374:### 2. Check the data against its description
402:### 3. Write the entry
[... 24 more lines not kept]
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
grep -rl "^checks:" claims | head; f=$(grep -rl "^checks:" claims | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' $f; grep -n "check\|found\|norm" tools/claims_check.py | head -80; ls papers/match/*ds005114*; cat papers/match/openneuro-ds005114.yaml; grep -rn "checks" schema* docs/*.md tools/*.py | head -20
```

```
claims/jacobsen-2022-mobile.yaml
claims/raicevic-2023.yaml
claims/rodgers-2022.yaml
claims/johnson-2019.yaml
claims/sedlinska-2023.yaml
claims/marques-smith-2018.yaml
claims/keles-2024.yaml
claims/haley-2018.yaml
claims/speed-2020.yaml
claims/matran-fernandez-2017.yaml
checks:
- date: 2026-12-29
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added the dataset version the paper cites (1.0.2, Data availability statement) and the OSF record, which the author needs to choose the version to pin.
  - gpm-cz-pattern-all-conditions, criterion. Added detail (5). gait_ersp.m averages rejected gait cycles as rows of zeros, where the Methods average the kept cycles. This shifts each ERSP by a constant and leaves the GPMs unchanged. The Methods are followed and the code is a variant for the ERSP and footprint claims.
  - gpm-cz-pattern-all-conditions, criterion. Added detail (6). In gait_ersp.m the 0.5 s limit is compared with samples and has no effect, and the order check tests only that the events are present. The Methods are followed and the code is a variant.
  - gpm-cz-pattern-all-conditions, criterion. Added two steps of the code on which the Methods are silent, the second subtraction of the channel mean and the removal of standing samples over the threshold (baselineF.m, gait_ersp.m, task_sPCA_sensor.m).
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sIL -m 30 https://bit.ly/2GNej6D | head -20; curl -s -m 30 -o /dev/null -w "%{http_code}\n" https://pmc.ncbi.nlm.nih.gov/articles/PMC6992511/
```

Result: the fetched text is not kept.

**Agent**

The paper's code link is live. I'll read only the scripts there, to check the criteria that cite code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/c && cd $TMPDIR/c
curl -sL -m 60 -c jar -b jar -A "Mozilla/5.0" "https://bit.ly/2GNej6D" -o page.html -w "%{http_code} %{url_effective}\n"
B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu"
ls_(){ curl -s -m 60 -b jar -A "Mozilla/5.0" -H "Accept: application/json;odata=nometadata" --get "$B/_api/web/GetFolderByServerRelativePath(decodedurl='$1')/$2?\$select=Name,Length,TimeLastModified" | python3 -I -c "import json,sys
d=json.load(sys.stdin)
for v in d.get('value',[d]): print(v)"; }
R="/personal/jcavanagh_unm_edu/Documents/mTBI%20DPX"
for s in "" "/Scripts%20and%20Info" "/Scripts%20and%20Info/Dependencies"; do echo "== $s"; ls_ "$R$s" Folders; ls_ "$R$s" Files; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/c; mkdir -p m
B="https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu"; R="/personal/jcavanagh_unm_edu/Documents/mTBI%20DPX/Scripts%20and%20Info"
for f in STEP1_DPX_PreProc STEP2_DPX_PostProc STEP3_Manuscript_DPX Dependencies/{APPLE_DPX,s1_DPX_Load_Data,s2_DPX_Kill_Data,s3_DPX_Demographics,s4_DPX_Behavior,s4b_DPX_Output_to_Stats,s5_DPX_ERPs,s6_DPX_Spectral,s6b_DPX_Synch4Stats,s6c_DPX_EEG_Correlations,s7_DPX_Make_FA_Folders,s7a_DPX_Make_FA_Masks,s7b_DPX_FA_Diffs,s7c_DPX_FA_SSA,s8_DPX_Add_Synch_to_Folders,s8b_Interpret_jICA_variedZthresh_JHUmask}; do
curl -s -m 60 -b jar -A "Mozilla/5.0" "$B/_api/web/GetFileByServerRelativePath(decodedurl='$R/$f.m')/\$value" -o m/$(basename $f).m; done; wc -c m/*
cat m/s1_* m/s2_* m/s3_*
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat m/STEP2*
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat m/s4b* m/s6_* m/s6b* m/s6c*
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat m/s8b*; cat m/s8_*
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat m/s7a* m/s7b* m/s7c*; cat m/STEP3*
```

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat m/APPLE*; grep -n "pop_epoch\|'S *[0-9]\|chan\|SITES\|Kill\|=\[" m/STEP1* | head -90
```

```
14082 m/APPLE_DPX.m
 19343 m/STEP1_DPX_PreProc.m
 19171 m/STEP2_DPX_PostProc.m
  2393 m/STEP3_Manuscript_DPX.m
  7324 m/s1_DPX_Load_Data.m
  2990 m/s2_DPX_Kill_Data.m
  3199 m/s3_DPX_Demographics.m
  3426 m/s4_DPX_Behavior.m
  7059 m/s4b_DPX_Output_to_Stats.m
  4222 m/s5_DPX_ERPs.m
  5264 m/s6_DPX_Spectral.m
  5042 m/s6b_DPX_Synch4Stats.m
  1237 m/s6c_DPX_EEG_Correlations.m
  4329 m/s7_DPX_Make_FA_Folders.m
  2920 m/s7a_DPX_Make_FA_Masks.m
  4661 m/s7b_DPX_FA_Diffs.m
  9559 m/s7c_DPX_FA_SSA.m
  3495 m/s8_DPX_Add_Synch_to_Folders.m
 14874 m/s8b_Interpret_jICA_variedZthresh_JHUmask.m
134590 total
[... 283 more lines not kept]
```

```
%% Step 2 DPX

clear all; clc
addpath('Z:\EXPERIMENTS\mTBICoBRE\EEG\');
savedir='Z:\EXPERIMENTS\mTBICoBRE\EEG\DPX Processed\';

load('Z:\EXPERIMENTS\mTBICoBRE\EEG\BV_Chanlocs_60.mat');

datadir='Z:\EXPERIMENTS\mTBICoBRE\EEG\DPX Preproc\';
[D_DAT,D_HDR,D_ALL]=xlsread('Z:\EXPERIMENTS\mTBICoBRE\ANALYSIS\QUALITY_CHECK.xlsx','DPX_ICAs');
FILEENDER='_DPX.mat';

cd(datadir);

% ############# Set Params
srate=500;
tx=-2000:1000/srate:6998;
B1=find(tx==-300);  B2=find(tx==-200);
T1=find(tx==-500);  T2=find(tx==1000);
tx2disp=-500:2:1000;
[... 347 more lines not kept]
```

```
% Align DPX Behavior
for condii=3:6
    IDENTITY.RT(:,condii-2)=MEGA_BEH(:,condii,1);
    IDENTITY.ACC(:,condii-2)=MEGA_BEH(:,condii,2);
end

% For ANOVA or ICC
UNIQUE_SX=unique(IDENTITY.DEMO(~isnan(IDENTITY.DEMO(:,1)),1));
for sxi=1:length(UNIQUE_SX)
    thisguy=UNIQUE_SX(sxi);
    
    FIRST=[]; SECOND=[]; THIRD=[];
    
    FIRST=find(logical( double(IDENTITY.DEMO(:,1)==thisguy) .* double(IDENTITY.DEMO(:,2)==1) ));
    SECOND=find(logical( double(IDENTITY.DEMO(:,1)==thisguy) .* double(IDENTITY.DEMO(:,2)==2) ));
    THIRD=find(logical( double(IDENTITY.DEMO(:,1)==thisguy) .* double(IDENTITY.DEMO(:,2)==3) ));
     
    % for standard models
    if ~isempty(FIRST)  % B/C of bad EEG
        FORANOVA(sxi,1)=IDENTITY.DEMO(FIRST,1);                                          FORANOVA_HDR{1}='subno';
[... 326 more lines not kept]
```

```
%%  Check out synch

% ##############################
jICAdir='Z:\EXPERIMENTS\mTBICoBRE\jICA\FA 2Groups\F5F6 JHU Mask';
FAfile='\JHU_tbdti_FA.nii';
Synchfile='\SYNCH_F56.txt';
% ##############################

cd(jICAdir);

FILZ_synchICs_all=dir('JHU_joint_comp_ica_feature_1_0*');
FILZ_synchICs_ctl=dir('JHU_joint_comp_ica_feature_1_group_1_0*');  % CTL
FILZ_synchICs_tbi=dir('JHU_joint_comp_ica_feature_1_group_2_0*');  % mTBI

for ICi=1:length(FILZ_synchICs_all)
    
    ALL{ICi}=load(FILZ_synchICs_all(ICi).name);
    CTL{ICi}=load(FILZ_synchICs_ctl(ICi).name);
    TBI{ICi}=load(FILZ_synchICs_tbi(ICi).name);
    
[... 441 more lines not kept]
```

```
%%
addpath('Y:\Programs\NIfTI_20140122');

% Get templates  % C:\mricron\templates
FA_template=load_nii('Z:\EXPERIMENTS\mTBICoBRE\jICA\FA\M87108029\tbdti_FA.nii');

%% 1) Load FA data

clear MEGA_FA MEGA_FA_URSIs;
for groupi=1:2
    
    clear FADIR FAdirs dirFlags subFolders
    if     groupi==1, FADIR='Z:\EXPERIMENTS\mTBICoBRE\jICA\FA 2Groups\CTL\';
    elseif groupi==2, FADIR='Z:\EXPERIMENTS\mTBICoBRE\jICA\FA 2Groups\mTBI\';
    end 
    BAD{groupi}=[];
    
    FAdirs = dir(FADIR); dirFlags = [FAdirs.isdir]; subFolders = FAdirs(dirFlags);
    
    MEGA_FA{groupi}=nan(size(subFolders,1)-2,182,218,182);
[... 596 more lines not kept]
```

```
function [EEG,bad_chans,bad_epochs,bad_ICAs]=APPLE_DPX(EEG,eeg_chans,ref_chan,Do_ICA,subno,VEOG,session,BV_Chanlocs_60)
% Algorithmic Pre-Processing Line for EEG
% Intellectual Property of James F Cavanagh   [removed: an e-mail address]    2013
% Use eeglab12_0_2_1b and in the plugins folder include the following:
% FASTER 1.2.3:        http://sourceforge.net/projects/faster/ 
% ADJUST:     http://www.unicog.org/pm/pmwiki.php/MEG/RemovingArtifactsWithADJUST
% Gratton Eyeblink Correction:      can't find the website, but it doesn't work well and I'm going to remove it anyways.  Just have 1 for Do_ICA always.

% ===================
%   MANDATORY INPUT  
% ===================
% EEG        - The eponymous EEGLab array
% eeg_chans  - vector of EEG channels (exclude VEOG, HEOG, anything else here)
% ref_chan   - Call_APPLE should have re-ref'd the data to Fz or FCz     
% Do_ICA     - Do ICAs or not?  If no, it will run Gratton regression if there is VEOG
%             
% ====================
% OPTIONAL PARAMETERS
% ====================
% SubjID     - Subject ID for saving the output jpeg.  Optional - will be set to 0 if empty
[... 313 more lines not kept]
```

**Agent**

Everything the criteria cite is in the scripts. One last look at the parts of STEP1 that the header relies on, then the corrections.

**Agent calls Bash**

```bash
cd $TMPDIR/c; sed -n 60,148p m/STEP1*; cd - >/dev/null; grep -nP "—|–|\brather\b" claims/cavanagh-2019-joint.yaml; sed -n 200,250p schemas/claims.schema.json; git status --short | head
```

```
LOG2(sxi,sess)=subno;
            
            if ~exist([saveloc,num2str(subno),'_',num2str(sess),'_DPX.mat']);
                
                % Data are 65 chans: 1=63 is EEG, 64 is VEOG, 65 is EKG  Ref'd to CPz - - will want to retrieve that during re-referencing
                if subno==3002 && sess==2
                    load([thisdir,num2str(subno),'_',num2str(sess),'_DPX_merged.mat'],'EEG');  clc; disp(['Loading ',num2str(subno),'  s',num2str(sess)]);
                elseif subno==3017 && sess==1
                    A = pop_loadbv(thisdir,[num2str(subno),'_',num2str(sess),'_DPX.vhdr']);  clc; disp(['Loading ',num2str(subno),'  s',num2str(sess)]);
                    B = pop_loadbv(thisdir,[num2str(subno),'_',num2str(sess),'_DPX_pt2.vhdr']);  clc; disp(['Loading ',num2str(subno),'  s',num2str(sess)]);
                    EEG=pop_mergeset(A,B); clear A B;
                elseif subno==3007 && sess==3
                    A = pop_loadbv(thisdir,[num2str(subno),'_',num2str(sess),'_DPX.vhdr']);  clc; disp(['Loading ',num2str(subno),'  s',num2str(sess)]);
                    B = pop_loadbv(thisdir,[num2str(subno),'_',num2str(sess),'_DPXb.vhdr']);  clc; disp(['Loading ',num2str(subno),'  s',num2str(sess)]);
                    EEG=pop_mergeset(A,B); clear A B;
                elseif subno==3088 && sess==1
                    A = pop_loadbv(thisdir,[num2str(subno),'_',num2str(sess),'_DPX.vhdr']);  clc; disp(['Loading ',num2str(subno),'  s',num2str(sess)]);
                    B = pop_loadbv(thisdir,[num2str(subno),'_',num2str(sess),'_DPX_B.vhdr']);  clc; disp(['Loading ',num2str(subno),'  s',num2str(sess)]);
                    EEG=pop_mergeset(A,B); clear A B;                   
                elseif subno==3092 && sess==1
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/cavanagh-2019-joint.yaml'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#     and the author shows whether another seed changes the outcome.
""","""#     and the author shows whether another seed changes the outcome. STEP2 removes only trials marked as an
#     incorrect cue response, so a trial with no marked cue response stays in; that is a variant.
""")
r("""(2 pi f). Power in dB against the mean of -300 to -200 ms over all conditions. ISPC""","""(2 pi f). Power in dB against the mean of -300 to -200 ms over all conditions (in STEP2 the mean
#     over every epoch left after artifact rejection, also those not selected in D). ISPC""")
r("""#     number of voxels left in the group's mask, one number per group.
""","""#     number of voxels left in the group's mask, one number per group. The sign of an ICA component is
#     arbitrary, and the paper does not say how it was set. Here the component is signed so that its synchrony
#     weight at the peak in 400 to 700 ms is positive, and its FA map takes the same sign. This fixes the
#     direction of weighted ISPC and changes no p value.
""")
r("""  - quantity: patients with GCS 15
""","""  - quantity: interquartile range of loss of consciousness
    value: 13.25
    tolerance: 1.33
    unit: minutes
  - quantity: patients with GCS 15
""")
r("""The FrSBe score is the one scaled by age, sex and education (Methods,
    Questionnaires, paragraph 2).""","""The FrSBe score is the one scaled by age, sex and education (Methods,
    Questionnaires, paragraph 2). The code loads it as Tot_Now (s1), the total for the present state.""")
r("""    The models of fig1-more-symptoms-in-mtbi. Reproduced""","""    The models of fig1-more-symptoms-in-mtbi. The legend of Figure 1 speaks of "the NSI physical symptoms", but
    the Results and Table 3 say NSI and the code uses the NSI total for the figure and the models (s3, s4b), so
    the total is the test and the somatic sub-scale is shown as a variant. Reproduced""")
r("""sessions, (d)""","""sessions, (d)""") if 0 else None
r("""Voxelwise two-sample
    t tests with FDR correction; the level is not given, and 0.05 is the standard choice.""","""Voxelwise two-sample
    t tests with FDR correction. The text names neither the voxelwise test nor the FDR level, and the script is
    not in the folder; the t test is the one the paper uses for the regions, and 0.05 is the standard choice.""")
r("""The mask of the Methods (mean FA above 0.25) is the main one; that mask within the JHU mask, in the
    participants of the joint ICA only, is the code's variant.""","""The mask of the Methods (mean FA above 0.25), in all participants with FA, is the main analysis; that mask
    within the JHU mask, in the participants of the joint ICA only, is the code's variant.""")
r("""It was lower in the mTBI group on the left
    side and equal between groups on the right.""","""It was lower in the mTBI group on the left
    side and did not differ between groups on the right.""")
r("""    IC #4-weighted ISPC of J for F5 and F6. Two-way""","""    IC #4-weighted ISPC of J for F5 and F6, with the sign of the component set as in J. Two-way""")
r("""the left side alone has group, TOPF and group by TOPF. Then""","""the left side alone has group, TOPF and group by TOPF. With 61 participants that
    second model leaves 57 degrees of freedom and the paper prints 56, which it does not explain. Then""")
r("""Synchrony not weighted by the component is shown as a variant.""","""The text
    says only "ISPC" for the correlations; the weighted measure is taken because the sentence is about it, and
    synchrony not weighted by the component is shown as a variant.""")
r("""    threshold, the mTBI count is below the control count at the highest thresholds (|z| of 4 and above), and
    (a) or (b) holds.""","""    threshold, the mTBI count is below the control count at the higher thresholds, and (a) or (b) holds. The text
    does not say which thresholds are the higher ones; |z| of 4 and above is the registry's reading, and the
    counts at all thresholds are shown.""")
s=s.rstrip('\n')+"""
checks:
- date: 2027-01-02
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, D. Added that the code keeps trials with no marked cue response (STEP2 removes only those marked incorrect), as a variant of the Methods' correct trials.
  - Header, E. Added that the power baseline in the code is the mean over every epoch left after rejection, which "all conditions" did not say (STEP2).
  - Header, J, and fig6b-left-synchrony-lower-in-mtbi, criterion. Added a rule for the sign of the component. The sign of an ICA component is arbitrary and the direction of the group difference in weighted ISPC depends on it.
  - table2-injury-characteristics, expected. Added the interquartile range of loss of consciousness (13.25 minutes, Table 2), since the other interquartile range of the table was there.
  - fig1-more-symptoms-in-mtbi, criterion. Added the name of the FrSBe score in the code (Tot_Now, s1).
  - table3-only-nsi-converges, criterion. Added that the legend of Figure 1 says "NSI physical symptoms" where the Results, Table 3 and the code have the NSI total. The total is the test, the somatic sub-scale a variant.
  - suppfig8-no-fa-group-difference, criterion. The voxelwise t test was given as the paper's. The text does not name the test and no script has it, so it is now marked as open.
  - suppfig8-no-subject-specific-abnormalities, criterion. Said which participants enter the main analysis (all with FA, as the Methods set no other limit).
  - fig6b-left-synchrony-lower-in-mtbi, statement. "Equal between groups on the right" became "did not differ", which is what the test shows (t(59)=.04, p=.97).
  - topf-does-not-explain-synchrony, criterion. Added that the model named for the left side leaves 57 degrees of freedom with 61 participants where the paper prints 56, and that the text does not say which ISPC was correlated with TOPF.
  - fig6d-fewer-voxels-in-mtbi, criterion. Marked "|z| of 4 and above" as the registry's reading, since the paper does not say which thresholds are the higher ones.
  - Checked without change. The three values the quote checker does not find (0.18, 0.33, 0.82) are printed in Table 3 without the decimal point. The scripts cited in the header were read again at the paper's link and say what the file says they say. No data file was opened.
  - Not settled, fig3b-slower-rt-in-mtbi, fig3a-accuracy-not-different, table3-no-control-specific-deficit and table3-task-reliability-range. The code exchanges the RT and accuracy labels in the file for the mixed models (s1, s4b). The paper does not show whether this was put right before Table 3.
  - Not settled, fig4h-bilateral-synchrony-no-group-effect. The covariance of the stacked left and right rows is not given, and the script of the model is not in the folder.
  - Not settled, all EEG claims. The blink components were chosen by hand in a list that is not in the folder.
  - Not settled, fig6ab-one-component-separates-groups and the claims that depend on it. The ICA algorithm, the number of runs and how the two synchrony time courses entered are not given.
  - Not settled, suppfig11-no-posterior-difference, suppfig6-f5-misses-peak-session3, suppfig7-recovery-by-hemisphere, suppfig8-no-fa-group-difference, suppfig8-no-subject-specific-abnormalities and topf-does-not-explain-synchrony. The supplement was not available, so the posterior sites and the numbers behind these results could not be checked.
"""
open(p,'w',encoding='utf-8').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/cavanagh-2019-joint.yaml paper/*.txt; python3 -c "
import yaml;d=yaml.safe_load(open('claims/cavanagh-2019-joint.yaml'));print(len(d['claims']),all(isinstance(x,str) for x in d['checks'][0]['changes']))"; git diff --stat; git status --short|head
```

Result: not kept, because it reads the paper's text.

**Agent**

My `checks` entry overstates one thing: I didn't read s4, s5 or s7. I'll correct that line, and try once to fetch the supplement, since it would settle several open points.

**Agent calls Bash**

```bash
cd $TMPDIR/c; cat m/s4_*  m/s5_* m/s7_* | head -260; (curl -sL -m 40 -A "Mozilla/5.0" https://pmc.ncbi.nlm.nih.gov/articles/PMC6992511/ -o pmc.html; grep -oE 'href="[^"]*(/bin/|supp)[^"]*"' pmc.html | sort -u | head; wc -c pmc.html) & (curl -s -m 50 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6992511/supplementaryFiles" -o supp.zip -w "epmc %{http_code} %{size_download}\n"; file supp.zip; head -c 300 supp.zip | strings | head -5) & wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n '/Load average masked/,$p' $TMPDIR/c/m/s7_*
cat > $TMPDIR/e2.py <<'E'
p='claims/cavanagh-2019-joint.yaml'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("The paper does not show whether this was put right before Table 3.","The script of Figure 3 (s4) labels them correctly. The paper does not show whether this was put right before Table 3.")
r("The supplement was not available, so","The supplement was not available (Europe PMC, asked again in this check, does not serve it), so")
open(p,'w',encoding='utf-8').write(s)
E
python3 $TMPDIR/e2.py; python tools/claims_check.py claims/cavanagh-2019-joint.yaml paper/*.txt; git diff | grep '^[-+]'; git diff | grep '^+' | grep -nP "—|–|\brather\b"; rm -rf $TMPDIR/c $TMPDIR/e.py $TMPDIR/e2.py
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked the claims file against the paper. **It is ready for an attempt** (`ready: true`).

**Checker:** `claims/cavanagh-2019-joint.yaml: 33 claims, 31 quotes, 39 statistical values, 3 problems`

All quotes match word for word. The 3 problems are p values (0.18, 0.33, 0.82) that Table 3 prints without the decimal point ("p=18"). I confirmed each by reading.

I also reread the authors' scripts at the paper's link, without opening any data file. They support the method details the file cites. Every main finding has a claim, and none comes from outside the paper.

**Changes by claim**
- **Shared methods (header):**
  - D: trials with no marked cue response stay in the code's selection, now listed as a variant.
  - E: the code's power baseline uses every epoch left after rejection.
  - J: added a rule for the sign of the ICA component, which the paper leaves open.
- **`table2-injury-characteristics`:** added the missing interquartile range for loss of consciousness (13.25 minutes).
- **`fig1-more-symptoms-in-mtbi`:** named the FrSBe variable the code uses.
- **`table3-only-nsi-converges`:** the Figure 1 legend says "NSI physical symptoms", but the Results, Table 3 and the code use the total. The total is the test, and the somatic sub-scale is a variant.
- **`suppfig8-no-fa-group-difference`:** the voxelwise t test is now marked as an open choice, because the paper does not name the test.
- **`suppfig8-no-subject-specific-abnormalities`:** the main analysis now states its participants, all those with FA.
- **`fig6b-left-synchrony-lower-in-mtbi`:** "equal" on the right side became "did not differ", and the criterion now uses the sign rule.
- **`topf-does-not-explain-synchrony`:** noted that the left-side model gives 57 degrees of freedom where the paper prints 56, and that the synchrony measure correlated with TOPF is not named.
- **`fig6d-fewer-voxels-in-mtbi`:** "|z| of 4 and above" is now marked as the registry's reading.

**Still open**
- **RT and accuracy:** the code swaps these labels in the file made for the mixed models, so those rows of Table 3 may be exchanged. This affects four behavioral claims.
- **Bilateral synchrony model:** its covariance structure is not given.
- **Blink components:** they were picked by hand from a list that is not available. This affects all EEG claims.
- **Joint ICA:** the algorithm, the number of runs and how the two synchrony time courses entered are not given.
- **Supplement:** it could not be obtained, so the posterior electrode sites and the numbers behind the supplemental results are unchecked.

## End of run

21 turns, 3 minutes, $1.64 at API prices, result: success.
