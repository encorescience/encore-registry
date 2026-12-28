# kim-2024-combinatorial · claims-check · run 48263113641

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ claims/ | head -50; sed -n '/Reader/,/^## /p' docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Reader/,/^## Author/' docs/protocol.md; ls paper/ | grep -i kim; cat claims/kim-2024-combinatorial.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e082fc4a-89a7-4c4b-b97c-e7cd557cbaff/tool-results/bdxu570n0.txt; awk '/^## Author/{exit} {print}' $F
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
ls paper/; wc -l claims/kim-2024-combinatorial.yaml paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/kim-2024-combinatorial.yaml paper/10.1038-s41586-024-08193-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes everything except one p-value (7.4e-09 in fig4i). Now reading the paper and the claims file in full.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08193-3.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/kim-2024-combinatorial.yaml"
}
```

```
1	# Claims for Kim, Daie & Li (2024), Nature, "A combinatorial neural code for long-term motor
2	# memory", doi:10.1038/s41586-024-08193-3, on dandiset 001188.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
4	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11735397):
7	# main text, figure legends, Extended Data figure legends 1 to 12, Methods, Data and Code
8	# availability. The supplementary information is a Reporting Summary and a Peer Review file
9	# (neither under paper/; no result rests on them) and Source Data spreadsheets (not under paper/;
10	# no claim takes a number from them). The JATS text drops the display equations of the Methods
11	# (the per-time-point coding direction CD_t, the decision boundary DB, the uniform shift axis US,
12	# and the model equations); the code settles the first two (below), the third is named open. No
13	# PDF was supplied and no figure was read; no number below is read from a figure.
14	#
15	# Code read. https://github.com/NuoLiLabBCM/KimEtAl2024 at commit 221be13 (version 2, 6 Jan 2026),
16	# MATLAB. It holds STEP1 (gathers CellReg co-registered ROIs), STEP2 (reliability and selectivity
17	# tests, PSTH and population vector similarity), STEP3 Sample, Delay and Response CD (coding
18	# direction, projections, decoder, dot products) and helpers (KD_LDA2, Gram_Schmidt_process), all
19	# set up for one example field of view (mouse 160, FOV 8, sessions 2023_07_07 and 2023_07_25).
20	# There is no code for the behaviour, photoinhibition, video, bootstrap, US axis, memory trace or
[... 943 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08193-3.txt",
 "offset": 119,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08193-3.txt",
 "offset": 319,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/NuoLiLabBCM/KimEtAl2024 k24 2>&1 | tail -2; cd k24 && git log --oneline | head -3 && ls -R | head -40
```

```
221be13 Delete README_v2
2ae3524 Update README_v2
97efcad Update README.md
.:
README.md
STEP1_Postprocessing_after_CellReg.m
STEP2_PSTH_similarity.m
STEP3_Delay_CD.m
STEP3_Response_CD.m
STEP3_Sample_CD.m
Source_codes

./Source_codes:
Gram_Schmidt_process.m
KD_LDA2.m
basis_col.m
doAfWarpfast.m
is_orthogonal_set.m
is_orthonormal_set.m
ref.m
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/k24 && cat Source_codes/KD_LDA2.m; grep -n "15\|>0\|> 0\|0.5\|frame\|9:14\|22:25\|26:34\|KD_LDA\|Gram\|mean(" STEP3_Delay_CD.m | head -60; grep -n "15\|> *0\b\|0.5\|round" STEP1_Postprocessing_after_CellReg.m STEP2_PSTH_similarity.m | head -40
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
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/k24 && sed -n 95,150p STEP3_Delay_CD.m; sed -n 195,250p STEP3_Delay_CD.m; grep -n "i_timebin_d *=" STEP3_*.m
```

```
para_trial_no(tt,1) = size(dataset_ori{tt,1},3);  
    disp(strcat(num2str(para_trial_no(tt,1)),'(left correct trial number)-',sessions{tt,1}));
    
    para_trial_no(tt,2) = size(dataset_ori{tt,2},3);
    disp(strcat(num2str(para_trial_no(tt,2)),'(right correct trial number)-',sessions{tt,1}));
    
    % 0 possible, 1 discard
    para_trial_no_cri(1,tt) = length(find(para_trial_no(tt,:) < 50));
end

% deconvolved spike rate should be >0 & <=15
% over 15 is largely noise

for tt=1:size(dataset_ori,1)
    for ttt=1:length(real_id)
        clear temp_t1 temp_t2 temp_t3 temp_t4
        temp_t1(:,:) = dataset_ori{tt,1}(ttt,:,:);
        temp_t2(:,:) = dataset_ori{tt,2}(ttt,:,:);
        temp_t3 = mean(temp_t1,1);
        temp_t4 = mean(temp_t2,1);
[... 94 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/kim-2024-combinatorial.yaml",
 "old_string": "#       R >= 0.5, halves 1 to round(n/2) and round(n/2) to n). The code also drops neurons whose\n#       deconvolved activity is above 15 or never above 0 for a trial type in any session; this is\n#       part of the main method.",
 "new_string": "#       R >= 0.5, halves 1 to round(n/2) and round(n/2) to n). The code (STEP3) also drops neurons\n#       whose deconvolved activity is above 15 or never above 0 for a trial type in any session;\n#       the Methods state the inclusion rule without it, so this is a code variant."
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
 "old_string": "#   P6. Coding direction. The Methods equation for CD_t is missing from the text read; the code\n#       (KD_LDA2) takes at each frame the first Fisher LDA axis between lick right and lick left\n#       (or the two stimuli) on the training trials, signed so that right projects higher,\n#       averages these over the epoch window, and normalizes (first column of a Gram-Schmidt\n#       basis). This is the main method. Variant, CD_t as the difference of trial-averaged\n#       vectors (right minus left), averaged over the window and normalized (the Li et al. 2016\n#       method the README cites).",
 "new_string": "#   P6. Coding direction. The Methods equation for CD_t is missing from the text read, but the\n#       Methods define its terms only as \"n x 1 trial-averaged response vectors ... for each\n#       trial type at each time point\", and the Modelling section computes CD_Delay as the\n#       difference of activity between lick left and lick right trials, \"similar to the neural\n#       data\". Main method (Methods), CD_t as the difference of trial-averaged vectors (right\n#       minus left, or posterior minus anterior), averaged over the epoch window and normalized\n#       (the Li et al. 2016 method the README cites). Code variant (KD_LDA2), at each frame the\n#       first Fisher LDA axis between the two trial types on the training trials, signed so that\n#       right projects higher, averaged over the window and normalized (first column of a\n#       Gram-Schmidt basis)."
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
 "old_string": "    under one reading, R is within tolerance with p < 0.05. The difference-of-means CD (P6 variant)\n    is shown.",
 "new_string": "    under one reading, R is within tolerance with p < 0.05. The LDA CD (P6 code variant) is shown."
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
 "old_string": "  statement: Photoinhibition of left ALM in the home cage biased licking to the ipsilateral (lick\n    left) direction in a light-dose-dependent manner, impairing lick right trials most in the delay\n    epoch.",
 "new_string": "  statement: Photoinhibition of left ALM in the home cage biased licking to the ipsilateral (lick\n    left) direction in a light-dose-dependent manner; delay-epoch photoinhibition disrupted\n    performance."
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
 "old_string": "    against 0 over mice (legend of Extended Data Fig. 4). Reproduced when p >= 0.05; not reproduced\n    when p < 0.05 with a negative mean. The mean R is reported against the expected value. Open,\n    whether decoders below 0.7 within session are dropped here (P8 states it for analyses across\n    contexts); readings, kept and dropped; the outcome must hold under the test as run on both, and\n    a difference is reported.",
 "new_string": "    against 0 over mice (legend of Extended Data Fig. 4). Reproduced when p >= 0.05; not reproduced\n    when p < 0.05. The mean R is reported against the expected value. All decoders are kept, as\n    the Methods restrict the 0.7 rule (P8) to decoding across task contexts; dropping decoders\n    below 0.7 is shown as a variant."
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
 "old_string": "    between task contexts 1 and 2; many neurons lost or reversed selectivity and new selective\n    neurons emerged.",
 "new_string": "    between task contexts 1 and 2; many neurons lost or reversed selectivity while others kept it,\n    and new selective neurons emerged."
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
 "old_string": "    its readings. The bootstrap is not described; readings (a) neurons resampled with replacement\n    10,000 times in each data set,",
 "new_string": "    its readings. The bootstrap is not described; readings (a) neurons resampled with replacement\n    10,000 times (a standard choice) in each data set,"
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
 "old_string": "    and the across-context decoding accuracy. The paper gives",
 "new_string": "    and the across-context decoding accuracy (train context 1, test context 2; Extended Data Fig.\n    6a). The paper gives"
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
 "old_string": "    statistic: R = −0.1224",
 "new_string": "    statistic: R = -0.1224"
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
 "old_string": "    the readings of fig2e-selectivity-stable-within-context. Reproduced when, under one reading,\n    the 1 against 1' R is within tolerance with p < 0.05 and the 1 against 2 R is below 0.2.\n    Partially reproduced when 1 against 1' is positive with p < 0.05 and exceeds 1 against 2 but is\n    out of tolerance. The 1 against 2 value is reported against its tolerance.",
 "new_string": "    the readings of fig2e-selectivity-stable-within-context. Reproduced when, under one reading,\n    both R values are within tolerance with p < 0.05. Partially reproduced when 1 against 1' is\n    positive with p < 0.05 and exceeds 1 against 2, but a value is out of tolerance."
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
 "old_string": "    P8), tested on 1, 2, 1' and 2'. Reproduced when, for both, the mean accuracy on 2 is above 0.5\n    by a one-sample t-test at p < 0.05 and at least 90% of the accuracy on 1 (the bound is chosen\n    here).",
 "new_string": "    P8), tested on 1, 2, 1' and 2'. Reproduced when, for both, the mean accuracy on each of 2, 1'\n    and 2' is above 0.5 by a one-sample t-test at p < 0.05 and at least 90% of the accuracy on 1\n    (the bound is chosen here; 2' has 5 FOVs from 2 mice for CD_Sample)."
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
 "old_string": "    accuracy on 3 is below that on 1 by a two-tailed paired t-test at p < 0.05. Open, how tone maps",
 "new_string": "    accuracy on 3 is below that on 1 by a two-tailed paired t-test at p < 0.05 (test chosen here;\n    the legend gives none). Open, how tone maps"
}
```

```
The file claims/kim-2024-combinatorial.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now appending the check entry. First, a look at how other files format `checks`.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -15'
```

```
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
checks:
- date: 2026-12-08
  kind: agent
  mo
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> claims/kim-2024-combinatorial.yaml <<'EOF'
checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header P6. The LDA coding direction from the code was the main method and the difference of trial-averaged vectors a variant. The Methods define CD_t from trial-averaged response vectors alone, and the Modelling section computes CD_Delay as a difference between lick left and lick right activity "similar to the neural data"; the Methods come first (Reader, step 2), so difference of means is now the main method and the code's LDA (KD_LDA2, checked at commit 221be13) the variant. fig2k-cd-weights-correlated-across-sessions now names the LDA CD as the variant shown.
  - Header P2. The code's exclusion of neurons with deconvolved activity above 15 or never above 0 (STEP3, checked at 221be13) was called part of the main method; the Methods state the inclusion rule (reliable PSTH, R > 0.5) without it, so it is now a code variant.
  - fig1i-alm-photoinhibition. The statement said lick right trials were impaired most in the delay epoch; the paper does not say so. It now says, as the Results do, that delay-epoch photoinhibition disrupted performance.
  - fig2i-decoding-no-decline-with-time. The absence criterion counted only a negative trend at p < 0.05 as not reproduced; any effect found by the paper's test now counts. The 0.7 decoder rule was left open, but the Methods restrict it to decoding across task contexts, so all decoders are kept and dropping them is a variant.
  - fig3d-delay-selectivity-uncorrelated. The statement left out that other neurons kept their selectivity (Results, New representation emerges with learning, paragraph 3); added.
  - fig3h-cd-weights-weakly-correlated-across-contexts. The 10,000 bootstrap draws are now marked as a standard choice.
  - ed6-individual-variability. The across-context accuracy is now named as train context 1, test context 2 (Extended Data Fig. 6a,g).
  - fig4d-selectivity-reactivated. The criterion required the context 1 against 2 R below 0.2, a bound not in the paper and not marked as chosen, while expected gives -0.1224 with its tolerance; full reproduction now needs both R values within tolerance. The statistic's minus sign is now ASCII.
  - ed7-sample-response-decoding-stable. The statement covers contexts 1, 2, 1' and 2' but the criterion tested only context 2; it now tests 2, 1' and 2'.
  - ed9-sample-distinct-response-stable-auditory. The paired t-test for CD_Sample is now marked as chosen here, as the legend gives no test.
  - Checker flag, fig4i-cd-context2-reactivated p 7.40e-9. Not a fault; the legend prints "7.40 × 10 − 9" with spaces that the checker does not parse, and the value matches.
  - Open. The Methods equations for CD_t, DB and the US axis are missing from the text read (no PDF supplied); the P6 main method rests on the surrounding words and the Modelling section, and both P6 readings are run.
  - Open. ed8e-uniform-shift-not-decoding judges only the decoding part; the statement's part that US activity does not recover in previous contexts is only reported (dot products, Extended Data Fig. 8d), as the paper gives no test for it.
  - Open. The model claims (fig6-rnn-reuses-cd, fig6-aff-new-and-reactivated-cd) use no recorded data and carry the default data field; no data value in the protocol fits a simulation. The model-only result of Extended Data Fig. 12c (stimulus mode strength predicts reorganization in AFF networks) has no claim.
EOF
python tools/claims_check.py claims/kim-2024-combinatorial.yaml paper/10.1038-s41586-024-08193-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^checks:/,$p' claims/kim-2024-combinatorial.yaml | grep -n '^  - .*: ' ; grep -c '—' claims/kim-2024-combinatorial.yaml; grep -niw rather claims/kim-2024-combinatorial.yaml; git status --short
```

```
0
 M claims/kim-2024-combinatorial.yaml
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
?? scripts
```

**Agent**

The claims file is ready for an attempt (`ready: true`). I changed only `claims/kim-2024-combinatorial.yaml`, and nothing is committed.

**Checker result:** `37 claims, 36 quotes, 51 statistical values, 1 problems`. The one problem is fig4i-cd-context2-reactivated, p 7.40e-9. It is a parsing issue: the legend prints "7.40 × 10 − 9" with spaces, the checker can't read that, and the recorded value is correct. It is the same before and after my edits.

**Changes, by claim** (all recorded under `checks`):
- **Header P6 (coding direction):** the file made the code's per-frame LDA axis the main method. The Methods define CD_t from trial-averaged vectors only, and the Modelling section calls the model's difference-of-means CD "similar to the neural data". The protocol puts the Methods first, so difference of means is now the main method and LDA is the code variant. I confirmed in the code at commit 221be13 that it uses LDA. fig2k-cd-weights-correlated-across-sessions now names LDA as its variant.
- **Header P2 (neuron selection):** the code drops neurons whose deconvolved activity goes above 15 or never above 0. The file called this part of the main method, but the Methods give the inclusion rule without it, so it is now a code variant.
- **fig1i-alm-photoinhibition:** the statement said lick right trials were impaired most in the delay epoch, which the paper does not say. It now says that delay-epoch photoinhibition disrupted performance, as the Results do.
- **fig2i-decoding-no-decline-with-time:**
  - This is a claim of absence. Before, only a negative trend at p < 0.05 counted as a failure; now any effect the paper's test finds does.
  - The Methods apply the 0.7 decoder cut only across task contexts, so all decoders are kept here, and dropping them is shown as a variant.
- **fig3d-delay-selectivity-uncorrelated:** added that other neurons kept their selectivity, as the Results say.
- **fig3h-cd-weights-weakly-correlated-across-contexts:** the 10,000 bootstrap draws are now marked as a standard choice.
- **ed6-individual-variability:** the across-context decoder is now named as train on context 1, test on context 2 (Extended Data Fig. 6a).
- **fig4d-selectivity-reactivated:** the criterion used a "below 0.2" bound that is not in the paper and was not marked as chosen. Full reproduction now needs both R values within their tolerances. I also changed the minus sign to ASCII.
- **ed7-sample-response-decoding-stable:** the criterion tested only context 2; it now tests 2, 1′ and 2′, as the statement covers.
- **ed9-sample-distinct-response-stable-auditory:** the paired t-test is now marked as chosen here, since the legend gives no test.

**Still open:**
- The text has no equations for CD_t, the decision boundary or the uniform shift axis, and there is no PDF. The P6 main method therefore rests on the surrounding wording, and both readings are run.
- In ed8e-uniform-shift-not-decoding, the statement's "does not recover in previous contexts" is only reported, not judged, because the paper gives no test for it.
- The two model claims (fig6-rnn-reuses-cd, fig6-aff-new-and-reactivated-cd) use no recorded data, and no protocol `data` value fits a simulation. The model-only result of Extended Data Fig. 12c has no claim.

Every main finding has a claim, and I found nothing taken from outside this paper.

## End of run

28 turns, 3 minutes, $1.52 at API prices, result: success.
