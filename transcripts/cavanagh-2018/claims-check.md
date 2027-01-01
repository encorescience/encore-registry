# cavanagh-2018 · claims-check · run 52946595629

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; cat claims/cavanagh-2018.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/cavanagh-2018.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/791d6156-c78b-48b8-b1a3-1ccf111f458b/tool-results/bgf9q91nv.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/cavanagh-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023,
2	# "Diminished EEG habituation to novel events effectively classifies Parkinson's patients".
3	# Data in OPENNEURO:ds003490.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and
6	# README text on the archive were read.
7	#
8	# Text read: the accepted author manuscript in PubMed Central (PMC5999543, JATS flattened), main text
9	# with Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was at
10	# hand, so values shown only inside the figures (the accuracies other than 82%, the correlations of
11	# Figures 5C and 6C, the extent of the significance bars) are not given here. The permutation results
12	# are printed without p values, so the claims that rest on them have no `statistics`.
13	#
14	# Code read: the paper says "All data and code for this experiment are available on the PRED+CT
15	# website: www.predictsite.com". Tool t001 there ("PD Oddball Classification", http://bit.ly/2qs4KTF, a
16	# shared folder without version or commit, files dated 2017-05-12 and 2017-08-11). Read:
17	# Step1_PreProcess_ODDBALL.m (epochs), APPLE_PDDys.m (artifacts), Step2_Get_Random_Effects_ERPs.m (ERPs,
18	# tertiles, wavelets), Step3_Plot_TF_n_ERPs.m (tests, topographies, correlations), Run_Thresh_1D.m and
19	# Run_Thresh_2D.m (permutation tests), Step4_Prep_For_Classification.m, Step5_Classify.m, CLASSIFY.m,
20	# Step6_Plot_Classify_Outputs.m, Step7_PCA_and_Laplace_During_Revisions.m,
[... 694 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.clinph.2017.11.023.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/cavanagh-2018.yaml paper/*.txt; grep -n -i -A110 '^#.*reader' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 150,300p docs/protocol.md; grep -n "checks" -r docs tools/claims_check.py claims schema* 2>/dev/null | head -30
```

```
4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
     ones the claim rests on. With one dataset, leave it out; every claim
     rests on it. A claim on data in none of them is `data: elsewhere`, or
     rests on a dataset listed as not available.
   - A paper that reuses its datasets (`relation: reuses` in
     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
     its own findings, from its analysis of those data. Its findings on
     recordings of its own, or on other data, are `data: elsewhere` when they
     are public and blocked as `data_missing` when not; the claims the
     reused dataset can test are the ones the attempt is about.

### 4. Data from outside the paper's own recordings

Say, for each claim, what data the paper's test uses (`data`, above). When the
paper relies on outside data (a model, a reference dataset, measurements of
the same cells made by another method), or deposited part of its data in
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; curl -sSL -m 60 -o page.html -w '%{http_code} %{url_effective}\n' http://bit.ly/2qs4KTF; ls -la; curl -sSL -m 60 -o /dev/null -w '%{http_code} %{url_effective}\n' http://predictsite.com
```

Result: the fetched text is not kept.

**Agent**

The code link is an anonymous share that normally needs a cookie jar, as a browser has. I'll try that once.

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -sSL -m 60 -A 'Mozilla/5.0' -c jar -b jar -o page.html -w '%{http_code} %{url_effective}\n' http://bit.ly/2qs4KTF; wc -c page.html; grep -oE '"FileLeafRef": ?"[^"]*"|"FileRef": ?"[^"]*"|"\.spItemUrl": ?"[^"]*"' page.html | head -80; curl -sSI -m 60 http://bit.ly/2qs4KTF | grep -i location
```

Result: the fetched text is not kept.

**Agent**

The share opens. I'll list the folder and fetch only the scripts.

**Agent calls Bash**

```bash
cd $TMPDIR/code; B=https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu
curl -sS -m 60 -A 'Mozilla/5.0' -b jar -c jar -H 'Accept: application/json;odata=nometadata' "$B/_api/web/GetFolderByServerRelativeUrl('/personal/jcavanagh_unm_edu/Documents/PD%20Oddball%20Scripts')?\$expand=Files,Folders" -o list.json -w '%{http_code}\n'
python3 -I - <<'E'
import json
d=json.load(open('list.json'))
for f in d.get('Files',[]): print(f['Name'],f['Length'],f['TimeLastModified'])
print([x['Name'] for x in d.get('Folders',[])])
E
head -c 300 list.json
mkdir -p src
for f in Step1_PreProcess_ODDBALL APPLE_PDDys Step2_Get_Random_Effects_ERPs Step3_Plot_TF_n_ERPs Run_Thresh_1D Run_Thresh_2D Step4_Prep_For_Classification Step5_Classify CLASSIFY Step6_Plot_Classify_Outputs Step7_PCA_and_Laplace_During_Revisions Step8_Classify_WithDecrements CLASSIFY_DECREMENT; do
curl -sS -m 60 -A 'Mozilla/5.0' -b jar -o src/$f.m -w "$f %{http_code} %{size_download}\n" "$B/_api/web/GetFileByServerRelativeUrl('/personal/jcavanagh_unm_edu/Documents/PD%20Oddball%20Scripts/$f.m')/\$value"; done
```

```
200
Step5_Classify.m 1671 2017-08-11T15:31:12Z
Step2_Get_Random_Effects_ERPs.m 12748 2017-08-11T15:31:10Z
shadedErrorBar.m 4375 2017-05-12T17:23:07Z
Step8_Classify_WithDecrements.m 5193 2017-08-11T15:31:13Z
IMPORT_ME.xlsx 13321 2022-01-03T09:55:25Z
CLASSIFY.m 6846 2017-08-11T15:31:08Z
CLASSIFY_DECREMENT.m 2531 2017-08-11T15:31:08Z
Step4_Prep_For_Classification.m 7565 2017-08-11T15:31:11Z
BV_Chanlocs_60.mat 4818 2017-05-12T17:23:07Z
Step6_Plot_Classify_Outputs.m 2346 2017-08-11T15:31:12Z
Step3_Plot_TF_n_ERPs.m 32130 2017-08-11T15:31:11Z
Run_Thresh_2D.m 1981 2017-08-11T15:31:09Z
laplacian_perrinX.m 3294 2017-08-11T15:31:08Z
APPLE_PDDys.m 9864 2017-05-12T17:23:07Z
Step7_PCA_and_Laplace_During_Revisions.m 21715 2017-08-11T15:31:12Z
Step1_PreProcess_ODDBALL.m 5370 2017-08-11T15:31:09Z
Run_Thresh_1D.m 1700 2017-08-11T15:31:09Z
startup.m 148 2017-05-12T17:23:07Z
['Task and Trigger Timing']
[... 14 more lines not kept]
```

**Agent**

All scripts are there, so the code citations can be checked too.

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; cat Step1*.m Run*.m Step2*.m APPLE*.m | head -c 29500
```

```
%% PD Oddball
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\Raw BrainVision\';   % Data are here
cd(datalocation);
savedir='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';

PDsx=[804 805 806 807 808 809 810 811 813 814 815 816 817 818 819 820 821 822 823 824 825 826 827 828 829];   
CTLsx=[890 891 892 893 895 896 897 898 899 900 901 902 903 904 905 906 907 909 910 911 912 913 914 8060 8070];   

for subj=[PDsx,CTLsx]
    for session=1:2
        if (subj>850 && session==1) || subj<850  % If not ctl, do session 2
            if ~(exist([savedir,num2str(subj),'_',num2str(session),'_PDDys_ODDBALL.mat'])==2)
                disp(['Do Oddball --- Subno: ',num2str(subj),'      Session: ',num2str(session)]); disp(' ');
                
                % Data are 68 chans: 1=63 is EEG, 64 is VEOG, 66-68 is XYZ accelerometer.  Ref'd to CPz - - will want to retrieve that during re-referencing
                % Load BrainVision data
                if subj==810 && session==1
                    A = pop_loadbv(datalocation,[num2str(subj),'_',num2str(session),'_ODDBALL.vhdr']);
[... 618 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; cat Step4*.m CLASSIFY.m Step5*.m Step8*.m CLASSIFY_D*.m Step6*.m | head -c 29500
```

```
%%
clear all; clc
basepath='Y:\EEG_Data\PDDys\EEG\ODDBALL\';
datalocation=([basepath,'Processed Data\']);   % Data are here
cd(datalocation);

% Matrix for medication randomization (ON=on meds);
load([basepath,'ONOFF_4Oddball.mat']);

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([basepath,'IMPORT_ME']);

PDsx=data(:,1);
CTLsx=data(:,4);

for subj=1:length(PDsx)
    for sessioni=1:3
        if sessioni==1 % PD ON
            temp=ONOFF_4Oddball(find(ONOFF_4Oddball(:,1)==PDsx(subj)),:);
            ONsession=temp(temp(:,3)==1,2); 
[... 670 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; head -c 29000 Step3*.m
```

```
%%
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\';   % Data are here
cd(datalocation);
savedir=[datalocation,'Processed Data\'];

load('BV_Chanlocs_60.mat');
load('ONOFF_4Oddball.mat');
ONOFF=ONOFF_4Oddball;
BigN=size(ONOFF,1)./2;

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([datalocation,'IMPORT_ME']);

% ###################
ENDER='_FCz___1Hz.mat';
% ###################

row=1;
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; tail -c 3200 Step3*.m; echo =======7; cat Step7*.m
```

```
4],'xlim',[-500,1500],'ylim',[1 50],'YTick',1:4:length(frex),'YTickLabel',round(frex(1:4:end)));
title(['HB: CTL>ON ',CONDIS{condi}]); cbar

subplot(3,2,6); hold on
imagesc(tx2disp,[],squeeze( mean(CTL.TRI.ITPC(:,1,:,:,condi)-CTL.TRI.ITPC(:,3,:,:,condi),1) ) ...
    - squeeze( mean(ON.TRI.ITPC(:,1,:,:,condi)-ON.TRI.ITPC(:,3,:,:,condi),1) ) ); axis xy
[H,P,CI,STATS]=ttest2(CTL.TRI.ITPC(:,1,:,251:end,condi)-CTL.TRI.ITPC(:,3,:,251:end,condi),...
    ON.TRI.ITPC(:,1,:,251:end,condi)-ON.TRI.ITPC(:,3,:,251:end,condi)  );
A=squeeze(CTL.TRI.ITPC(:,1,:,251:end,condi)-CTL.TRI.ITPC(:,3,:,251:end,condi));
B=squeeze(ON.TRI.ITPC(:,1,:,251:end,condi)-ON.TRI.ITPC(:,3,:,251:end,condi));
[Corrected_P] = Run_Thresh_2D(A,B,ttesttype); clear A B
contour(tx2disp,1:50,[NaN*ones(50,250),Corrected_P],'k','linewidth',2); clear Corrected_P H P CI STATS;
plot([0 0],[1 50],'k:')
set(gca,'clim',[-.4 .4],'xlim',[-500,1500],'ylim',[1 50],'YTick',1:4:length(frex),'YTickLabel',round(frex(1:4:end)));
title(['HB: CTL>ON ',CONDIS{condi}]); cbar



%% Just observe ERP differences between groups

[... 467 more lines not kept]
```

**Agent**

The code citations hold up well so far. I'll check the last few: FASTER's threshold, the tone delay in the task script, and the style rules.

**Agent calls Bash**

```bash
cd $TMPDIR/code; tail -c 3000 src/APPLE_PDDys.m; grep -rn "min_z_JFC\|z *= *3\|measure" src | head; B=https://unmm-my.sharepoint.com/personal/jcavanagh_unm_edu
P="/personal/jcavanagh_unm_edu/Documents/PD%20Oddball%20Scripts"
curl -sS -m 60 -A 'Mozilla/5.0' -b jar -H 'Accept: application/json;odata=nometadata' "$B/_api/web/GetFolderByServerRelativeUrl('$P/Task%20and%20Trigger%20Timing')/Files" | python3 -I -c "import json,sys;[print(f['Name'],f['Length']) for f in json.load(sys.stdin)['value']]"
curl -sS -m 60 -A 'Mozilla/5.0' -b jar "$B/_api/web/GetFileByServerRelativeUrl('$P/Task%20and%20Trigger%20Timing/Rest_With_3AOB.m')/\$value" -o src/task.m; grep -niE "trig|440|660|450|WaitSecs|count" src/task.m | head -60
curl -sS -m 60 -A 'Mozilla/5.0' -b jar "$B/_api/web/GetFileByServerRelativeUrl('$P/laplacian_perrinX.m')/\$value" | head -c 2200
cd - >/dev/null; grep -n "—\|–\|[Rr]ather" claims/cavanagh-2018.yaml; ls claims | head; grep -n -A12 "^checks" claims/*.yaml | head -60
```

```
_chans{3})./dims(1))*100;
pBAD_EPOCHS=(sum(bad_epochs{3})./dims(3))*100;

% Show ERP and Topo after rejecting blink ICA, but don't actually remove that from the real EEG data
tempeeg=EEG; % archive real set 
EEG = pop_subcomp( EEG, bad_TEMPLATE_ICAs, 0); % remove TEMPLATE ICAs
PostFixERP=eegfilt(squeeze(mean(EEG.data(Vertex,:,:),3)),EEG.srate,[],20);  % Get ERP
PostFixERP=PostFixERP-repmat(mean(PostFixERP),1,length(PostFixERP)); % Ersatz Baseline 
PostFixTopo=squeeze(mean(mean(EEG.data(:,T1:T2,:),2),3));  % Topo w/o blinks
clear EEG; EEG=tempeeg; clear tempeeg;   % recover archive set for output
 
figure;
subplot(2,3,1)
pie([dims(1)-length(bad_chans{3}),length(bad_chans{3})],[0 1],{['Good=',num2str(dims(1)-length(bad_chans{3}))],['Bad=',num2str(length(bad_chans{3}))]})
title(['Subj: ',num2str(SubjID), ' Bad Chans']);
subplot(2,3,2)
pie([dims(3)-sum(bad_epochs{EP2REJ}),sum(bad_epochs{EP2REJ})],[0 1],{['Good=',num2str(dims(3)-sum(bad_epochs{EP2REJ}))],['Bad=',num2str(sum(bad_epochs{EP2REJ}))]})
title(['Subj: ',num2str(SubjID), ' Bad Epochs']);
subplot(2,3,3)
if Do_ICA==1
[... 240 more lines not kept]
```

**Agent**

Everything the file cites from the code checks out except a few points, which I'll correct now.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/cavanagh-2018.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""#     OFF. For a single group against zero the code permutes the data with an equal set of zeros;
#     flipping signs is the standard choice and is shown as a variant.
""","""#     OFF. For a single group against zero the code permutes the data with an equal set of zeros.
#     In its paired tests (ON against OFF, first against last third, a group against zero) the code
#     shuffles all 50 rows without keeping the pairs, then runs the paired t test on the shuffled
#     halves. The Methods say only "permutations of group labels", so the code is followed; swapping
#     labels within a pair (flipping signs) is the standard choice and is shown as a variant. Clusters
#     are found with bwlabel, which joins samples whatever the sign of t and, in two dimensions
#     (Run_Thresh_2D), joins diagonal neighbours too.
""")
r("""#      last minus first; claims on the correlation name both signs.
""","""#      last minus first; claims on the correlation name both signs. The Figure 4C legend again gives
#      first minus last.
""")
r("""#      a signed score. The absolute value is used and the signed one is a variant.
""","""#      a signed score, that of the control class (score(1,1), labels 0 for CTL and 1 for PD), so a patient
#      classed correctly has a negative one. The absolute value is used. The signed score is a variant,
#      turned so that positive is the PD side.
""")
r("""  statement: The ERP to novel sounds at FCz is significantly larger ON medication than in controls. OFF
    medication there is a similar trend that is not significant.
""","""  statement: The ERP to novel sounds at FCz is significantly larger ON medication than in controls. OFF
    medication there is a similar trend, with lower statistical power.
""")
r("""    over the time of the ON cluster has the same sign. Partially reproduced when the ON contrast holds
    and OFF is also significant or has the opposite sign. Open detail O1.
""","""    over the time of the ON cluster has the same sign. The paper prints no result for OFF; "trend" is
    read as not significant. Partially reproduced when the ON contrast holds and OFF is also significant
    or has the opposite sign. Open detail O1.
""")
r("""    lies at least partly in the 400 to 700 ms range the paper marks for the late effect (Figure 1
    legend). Partially reproduced when only one contrast has. The extent of every cluster is given, as
    "much of" the late duration has no number. Open detail O1.
""","""    lies at least partly in 400 to 700 ms. The paper gives no times for "late"; this is the range it
    marks for the topographic plots (Figure 1 legend), taken here as the late part. Partially reproduced
    when only one contrast has. The extent of every cluster is given, as "much of" the late duration has
    no number. Open detail O1.
""")
r("""    1 Hz (Results; Step3 loads files so filtered). The scripts make those files by the same filter step
    of Step2 (eegfiltfft) with the cutoff changed. Reproduced""","""    1 Hz (Results; Step3 loads files with "1Hz" in their names). No script read makes those files. That
    they come from the filter step of Step2 (eegfiltfft) with the cutoff changed is an inference, and is
    the choice used here. Reproduced""")
r("""    the surface Laplacian (Step3, Step7). Reproduced when none""","""    the surface Laplacian (Step3, Step7). The scripts run no ON against OFF test of the time-frequency
    data, though the sentence says "any". Reproduced when none""")
r("""    novelty, (b) at least one of the three, as Figure 5C shows each. Reproduced when under one reading of
    each ON has a significant positive correlation and OFF has none in the same condition or conditions.
""","""    novelty, (b) at least one of the three, as Figure 5C shows each. Reproduced when under one reading of
    each ON has a significant positive correlation and OFF has none, in novelty under (a) and in any of the
    three conditions under (b), since the Figure 5 legend says "only patients ON medication had significant
    relationships".
""")
r("""  quote: Parkinson’s and control participants did not differ on any measurements of education or
    premorbid intelligence
""","""  quote: Parkinson’s and control participants did not differ on any measurements of education or
    premorbid intelligence
  inferred: The quote covers education and premorbid intelligence. That age, MMSE and BDI do not differ
    is read from the t tests of Table 1, and the counts by sex from its first row.
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and against the scripts of tool t001, fetched again from the link in the
    opening comment. No figure image was available. Quotes, statistics and expected values needed no change.
  - Header E. The file named the code's way of permuting only for a single group against zero. Run_Thresh_1D
    and Run_Thresh_2D shuffle all 50 rows without keeping pairs in every paired test, which can change the
    threshold; now stated, with within-pair swapping as the variant. How bwlabel forms clusters was added.
  - Header O2. Added that the Figure 4C legend gives first minus last, against the Figure 2 legend.
  - Header O5. Added which class the signed score of CLASSIFY.m belongs to. It is the control class, so
    the variant would have come out with its sign reversed.
  - table1-groups-matched, inferred. Added, since the quoted sentence covers only education and premorbid
    intelligence and the rest is read from Table 1.
  - fig1-standard-enhanced-in-pd, criterion. It said the paper marks 400 to 700 ms for the late effect. The
    Figure 1 legend marks that range for the topographic plots; its use for "late" is now named as a choice.
  - fig1-novel-enhanced-on, statement and criterion. "Not significant" is not in the paper, which says "a
    similar trend, but with lower statistical power". The statement now says that, and the criterion names
    its reading of "trend".
  - p3a-highpass-1hz-reverses-trend, criterion. It said the scripts make the 1 Hz files with the filter
    of Step2. No script does; Step3 only loads them. Now marked as an inference.
  - no-on-off-eeg-differences, criterion. Added that the scripts hold no ON against OFF test of the
    time-frequency data, so the listed contrasts may be fewer than the paper's "any".
  - fig5c-confidence-years-dx-on-only, criterion. Reading (b) asked for no OFF correlation only in the
    conditions where ON had one. The Figure 5 legend says only patients ON had significant relationships, so
    OFF must now have none in any of the three.
  - Not settled, the sign of the change over trials (O2). Methods, Results and code say first minus last, the
    Figure 2 legend last minus first. Claims on direction follow the words of the Results, and a significant
    effect of the opposite sign counts as partial.
  - Not settled, the blink components (O1). The authors chose them by eye, so no new ICA can repeat them.
  - Not settled, the FFT feature (O3), "power" in the Methods and amplitude in the code. Both are run.
  - Not settled, how confidence was correlated with years since diagnosis (O6) and how the tertile
    difference was formed for classification (O7). Neither the paper nor the scripts say.
  - Not settled, the rules for "common pattern", "specific", "similarly" and "slightly", and the bounds for a
    partial outcome. The paper gives no numbers; those in the criteria are this file's.
"""
open(p,'w').write(s)
E
python3 $TMPDIR/ed.py; python tools/claims_check.py claims/cavanagh-2018.yaml paper/*.txt; grep -n "—\|–\|[Rr]ather" claims/cavanagh-2018.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/cavanagh-2018.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes']],d['checks'][0]['date'])"; git status --short; grep -rl "^  inferred" claims | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

The schema allows a quote or `inferred`, not both. I'll keep the quote and move the note into the criterion.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
p='claims/cavanagh-2018.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""  inferred: The quote covers education and premorbid intelligence. That age, MMSE and BDI do not differ
    is read from the t tests of Table 1, and the counts by sex from its first row.
""","")
r("""    notes and the rest are judged.
""","""    notes and the rest are judged. The quote covers only education and premorbid intelligence. The
    other measures and the counts by sex are read from Table 1.
""")
r("table1-groups-matched, inferred. Added, since the quoted sentence covers only education and premorbid\n    intelligence and the rest is read from Table 1.","table1-groups-matched, criterion. Added that the quoted sentence covers only education and premorbid\n    intelligence and that the rest is read from Table 1.")
open(p,'w').write(s)
E
python3 $TMPDIR/ed2.py; python tools/claims_check.py claims/cavanagh-2018.yaml paper/*.txt; git diff --stat; rm -rf $TMPDIR/code $TMPDIR/ed*.py
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file is ready for an attempt (`ready: true`).** Checker result: `claims/cavanagh-2018.yaml: 35 claims, 35 quotes, 15 statistical values, 0 problems`.

I read the file against the full text and against the authors' scripts, fetched again from the link it records. I had no figure images and did not look at the dataset. No quote, statistic, expected value, tolerance or claim id changed. Each main finding has a claim, and no claim comes from outside the paper.

**Changes to the shared methods**
- **E (permutation test):** the authors' code shuffles all 50 rows without keeping pairs in every paired test. The file said this only for a single group against zero. Swapping within pairs is now the variant for all paired tests, and how clusters are joined is stated.
- **O2 (sign of the change):** the Figure 4C legend gives first minus last, unlike the Figure 2 legend.
- **O5 (confidence):** the code's signed score belongs to the control class, so the signed variant would have come out reversed.

**Changes by claim**
- `table1-groups-matched`: notes that the quote covers only education and premorbid intelligence. The rest is read from Table 1.
- `fig1-standard-enhanced-in-pd`: the paper marks 400 to 700 ms for the topographic plots, not for the "late" effect. Using it for "late" is now named as a choice.
- `fig1-novel-enhanced-on`: the statement called the OFF trend "not significant", which the paper does not say. It now follows the paper's wording.
- `p3a-highpass-1hz-reverses-trend`: no script makes the 1 Hz files, so the filter used is now marked as an inference.
- `no-on-off-eeg-differences`: notes that the scripts hold no ON against OFF time-frequency test.
- `fig5c-confidence-years-dx-on-only`: under reading (b), OFF must now show no correlation in any of the three conditions, as the Figure 5 legend says.

**What remains open** (all recorded in the file)
- The sign of the change over trials: the paper contradicts itself. Claims on direction follow the words of the Results, and a significant effect of the opposite sign counts as partial.
- The blink components were chosen by eye, so they cannot be repeated exactly.
- The FFT feature is "power" in the Methods and amplitude in the code. Both are run.
- Neither the paper nor the scripts say how confidence was correlated with years since diagnosis, or how the tertile difference was formed for classification.
- The paper gives no numbers for "common pattern", "specific", "similarly" or "slightly". The rules for these and for partial outcomes are the file's own.

## End of run

18 turns, 2 minutes, $1.51 at API prices, result: success.
