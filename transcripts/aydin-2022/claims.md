# aydin-2022 · claims · run 52092650537

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; head -30 paper/*.txt | cut -c1-600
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

**Agent calls Bash**

```bash
ls -laR paper; ls claims tools schemas; wc paper/*.txt; for f in paper/*.txt; do echo "== $f"; head -25 "$f" | cut -c1-800; done; cat schemas/claims.schema.json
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 24,
 "limit": 176
}
```

```
24	the paper before anyone analyses the data, and every method the analysis uses
25	comes from the paper. Where the paper leaves a method open, the choice made is
26	stated as an assumption, and the outcome is marked as resting on it.
27	
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
[... 156 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2200205119.txt",
 "offset": 20
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf $TMPDIR/supp.txt && cat $TMPDIR/supp.txt; git log --stat -1 | head -20; grep -rl 5804933 --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The text, Methods and supplement are all present. Next I'll read the paper's code, listing file names first so I don't open any data it bundles.

**Agent calls Bash**

```bash
cat papers/datasets/aydin-2022.yaml; mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q --filter=blob:none --no-checkout https://github.com/alike-aydin/InitialDip_AydinEtAl repo; cd repo && git log --format='%H %ad %s' | head; git ls-tree -r -l HEAD
```

**Agent calls Bash**

```bash
python -c "import fitz; print(fitz.__doc__)"; python -c "import pypdf"; which pdftoppm mutool
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1073/pnas.2200205119
title: The oxygen initial dip in the brain of anesthetized and awake mice
datasets:
- archive: zenodo
  id: '5804933'
  relation: primary
d87d8258bce5defe98f3a2038b1ef0cb5e616522 Thu Mar 31 15:57:59 2022 +0200 Update README.md
1c690195772183d5e61d4f94e84bb130b37b2568 Tue Feb 22 12:18:57 2022 +0100 Update README.md
3cf2d0121da27f0659814cbefda878d34be95de3 Tue Feb 22 12:18:49 2022 +0100 Typo correction
131058153b27371a2ef01b86db512d1eb9c94767 Mon Feb 21 11:15:20 2022 +0100 Revisions
a96758759b940e6b946f8e2326fcd43cbd6b46c0 Sat Dec 25 11:58:44 2021 +0100 Add files to generate figures
eaf15ed267dc8322c8b27b22c6f00deb76d467b5 Sat Dec 25 11:57:10 2021 +0100 Initial commit
100644 blob eb7e8a2c77dc502ec0fbf71a63dcaca3980d3201      36	.gitignore
100644 blob 1bdf26a4c3b804d94ee8cc696c2752f89cb65cd3   21688	Fig1.m
100644 blob 43aa2af54209b45546c4687aaf9308ed1138e9fd   16059	Fig2.m
100644 blob ad5fcae3e063232ecd0673345cd6d297e21490dd    5723	Fig3.m
100644 blob 789234c7e959ae9d2745e78b8bfce52f7c65dc3e   56827	Fig4.m
100644 blob f20748d65f2e43325e2158690452155ed5a092c4   17822	Fig5.m
[... 8 more lines not kept]
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && git checkout -q HEAD && cat README.md Functions/*.m Fig2.m Fig3.m
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1c62accd-2268-4ddd-a14f-0b46b6061f1b/tool-results/bvgi5o84y.txt

Preview (first 2KB):
# InitialDip_AydinEtAl

This repository complements [**The oxygen initial dip in the brain of anesthetized and awake mice**, A.-K. Aydin *et al.*, PNAS, 2022](https://doi.org/10.1073/pnas.2200205119). It provides the scripts necessary to generate the main and supplementary figures.

## Procedure

1. Download the repository [HERE](https://github.com/alike-aydin/InitialDip_AydinEtAl/archive/refs/heads/main.zip) or through your usual Git tools ([https://github.com/alike-aydin/InitialDip_AydinEtAl.git](https://github.com/alike-aydin/InitialDip_AydinEtAl.git)).
2. Download the data from the [Zenodo repository](https://doi.org/10.5281/zenodo.5804933) by clicking [HERE](https://zenodo.org/record/5804933/files/Data.zip?download=1) and unzip the files in the same folder as the scripts.
3. Run the *Fig(1->5).m* or *SuppFig1.m* files in MATLAB to generate the panels from the corresponding figures.

## Contents

### GitHub repository

+ **Fig(1->5).m & SuppFig1.m**: Scripts generating the panels from the corresponding figure (except for the images in Fig. 1A, Fig. 3A and Supplementary Fig. 1A).
+ **Functions**: Folder containing necessary functions for the analysis and figures to run.
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat Fig5.m SuppFig1.m
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1c62accd-2268-4ddd-a14f-0b46b6061f1b/tool-results/b2a54mdm4.txt

Preview (first 2KB):
function Fig5()
% FIG5 Generates the panels of the Figure 5 of Aydin et al.
%
% function Fig5() = []
%
%   Author: Ali-Kemal Aydin, PhD student & Camille Verdier, Master's intern
%   Mail: [removed: an e-mail address]
%   Affiliations: 
%       * INSERM, CNRS, Institut de la Vision, Sorbonne Universit�, Paris, France
%   License:  Creative Commons Attribution 4.0 International (CC BY 4.0)
%       See LICENSE.txt or <a href="matlab:web('https://creativecommons.org/licenses/by/4.0/')">here</a>
%       for a human-readable version.
%
%   DESCRIPTION: Generates the panels from Figure 5 in Aydin et al.
%
%__________________________________________________________________________
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat Fig1.m
```

```
function Fig1()
% FIG1 Generating Figure 1 from Aydin et al.
%
% function Fig1() = []
%
%   Author : Ali-Kemal Aydin, PhD student
%   Date : December 30th, 2020
%   Mail: [removed: an e-mail address]
%   Affiliation : U968, Institut de la Vision, Paris
%   License:  Creative Commons Attribution 4.0 International (CC BY 4.0)
%       See LICENSE.txt or <a href="matlab:web('https://creativecommons.org/licenses/by/4.0/')">here</a> 
%       for a human-readable version.
%
%   DESCRIPTION : Generates the panels from Figure 1 in Aydin et al.
%
%__________________________________________________________________________
% PARAMETERS:
%
%__________________________________________________________________________
% RETURN:
[... 514 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && head -c 29000 Fig4.m
```

```
function Fig4()
% FIG4 Generating Figure 4 from Aydin et al.
%
% function Fig4() = []
%
%   Author : Ali-Kemal Aydin, PhD student
%   Date : April 19th, 2021
%   Mail: [removed: an e-mail address]
%   Affiliation : U968, Institut de la Vision, Paris
%   License:  Creative Commons Attribution 4.0 International (CC BY 4.0)
%       See LICENSE.txt or <a href="matlab:web('https://creativecommons.org/licenses/by/4.0/')">here</a>
%       for a human-readable version.
%
%   DESCRIPTION : Generates the panels from Figure 4 in Aydin et al.
%
%__________________________________________________________________________
% PARAMETERS:
%
%__________________________________________________________________________
% RETURN:
[... 572 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && tail -c +29001 Fig4.m
```

```
Threshold_fitSig(squeeze(d.M1854_090321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(1, tIndexVasc)), squeeze(d.M1854_090321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(end-1, tIndexVasc))', [5 10], [8 18], 0.2, false);
flowsDelay.Oxy(5) = getThreshold_fitSig(squeeze(d.M1873_220321.(typeVasc).Oxygen_ET_1p5V_2sec.Flow(1, tIndexVasc)), squeeze(d.M1873_220321.(typeVasc).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexVasc))', [5 10], [8 18], 0.2, false);
flowsDelay.NoOxy(5) = getThreshold_fitSig(squeeze(d.M1873_220321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(1, tIndexVasc)), squeeze(d.M1873_220321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(end-1, tIndexVasc))', [5 10], [8 18], 0.2, false);
flowsDelay.Oxy(6) = getThreshold_fitSig(squeeze(d.M1952_240321.(typeVasc).Oxygen_ET_1p5V_2sec.Flow(1, tIndexVasc)), squeeze(d.M1952_240321.(typeVasc).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexVasc))', [5 10], [8 18], 0.2, false);
flowsDelay.NoOxy(6) = getThreshold_fitSig(squeeze(d.M1952_240321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(1, tIndexVasc)), squeeze(d.M1952_240321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(end-1, tIndexVasc))', [5 10], [1 18], 0.2, false);
flowsDelay.Oxy(7) = getThreshold_fitSig(squeeze(d.M1954_240321.(typeVasc).Oxygen_ET_1p5V_2sec.Flow(1, tIndexVasc)), squeeze(mean([d.M1954_240321.(typeVasc).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexVasc); d.M1954_010421.(typeVasc).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexVasc)], 1))', [5 10], [8 18], 0.2, false);
flowsDelay.NoOxy(7) = getThreshold_fitSig(squeeze(d.M1954_240321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(1, tIndexVasc)), squeeze(mean([d.M1954_240321.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(end-1, tIndexVasc); d.M1954_010421.(typeVasc).NoOxy_ET_1p5V_2sec.Flow(end-1, tIndexVasc)], 1))', [5 10], [8 18], 0.2, false);

rbcDelay.Oxy(1) = getThreshold_fitSig(squeeze(d.M1397_041120.(typeVasc).Oxygen_ET_1p5V_2sec.RBC(1, :)), squeeze(d.M1397_041120.(typeVasc).Oxygen_ET_1p5V_2sec.RBC(end-1, :))', [5 10], [1 20], 0.2, false);
rbcDelay.NoOxy(1) = getThreshold_fitSig(squeeze(d.M1397_041120.(typeVasc).N
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat Functions/*.m; head -c 9000 Fig2.m
```

```
%% LoadDataAndSetVar.m
% LOADDATAANDSETVAR Load dataset and set some useful variables for the scripts
%
%   Author : Ali-Kemal Aydin, PhD student
%   Date : July 4th, 2021
%   Mail: [removed: an e-mail address]
%   Affiliation : U968, Institut de la Vision, Paris
%   License:  Creative Commons Attribution 4.0 International (CC BY 4.0)
%       See LICENSE.txt or <a href="matlab:web('https://creativecommons.org/licenses/by/4.0/')">here</a> 
%       for a human-readable version.
%
%__________________________________________________________________________

colors = {[0, 0.4470, 0.7410]; [0.8500, 0.3250, 0.0980]; ...
    [0.9290, 0.6940, 0.1250]; [0.4940, 0.1840, 0.5560]; ...
    [0.4660, 0.6740, 0.1880]; [0.3010, 0.7450, 0.9330]; ...
    [0.6350, 0.0780, 0.1840]};
colorStim = [0.7 0.7 0.7];

load('data.mat');
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && tail -c +9001 Fig2.m; cat Fig3.m
```

```
[8 18], thresh, false);
flowsDelay(3) = getThreshold_fitSig(squeeze(d.M1854_090321.(type).Oxygen_ET_1p5V_2sec.Flow(1, tIndexPO2)), squeeze(d.M1854_090321.Delta.Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2))', [5 10], [8 18], thresh, false);
flowsDelay(4) = getThreshold_fitSig(squeeze(d.M1873_220321.(type).Oxygen_ET_1p5V_2sec.Flow(1, tIndexPO2)), squeeze(d.M1873_220321.Delta.Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2))', [5 10], [8 18], thresh, false);
flowsDelay(5) = getThreshold_fitSig(squeeze(d.M1954_240321.(type).Oxygen_ET_1p5V_2sec.Flow(1, tIndexPO2)), squeeze(mean([d.M1954_240321.(type).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2); d.M1954_010421.(type).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2)], 1))', [5 10], [8 18], thresh, false);
flowsDelay(6) = getThreshold_fitSig(squeeze(d.M1512_281020.(type).Oxygen_ET_1p5V_2sec.Flow(1, tIndexPO2)), squeeze(d.M1512_281020.(type).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2))', [5 10], [5 18], thresh, false);
flowsDelay(7) = getThreshold_fitSig(squeeze(d.M1511_211020.(type).Oxygen_ET_1p5V_2sec.Flow(1, tIndexPO2)), squeeze(d.M1511_211020.(type).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2))', [5 10], [5 15], 0.2, false);
flowsDelay(8) = getThreshold_fitSig(squeeze(d.M1804_080221.(type).Oxygen_ET_1p5V_2sec.Flow(1, tIndexPO2)), squeeze(d.M1804_080221.(type).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2))', [5 10], [8 18], 0.2, false);
flowsDelay(9) = getThreshold_fitSig(squeeze(d.M1952_240321.(type).Oxygen_ET_1p5V_2sec.Flow(1, tIndexPO2)), squeeze(d.M1952_240321.(type).Oxygen_ET_1p5V_2sec.Flow(end-1, tIndexPO2))', [5 10], [8 18], 0.2, false);

% Computation of the onsets for the PO2
PO2Delay(1) = getThreshold_fitSig(squeeze(d.M1393_021020.(type).Oxygen_ET_1p5V_2sec.PO2All(1, tIndexPO2)), squeeze(d.M1393_021020.Delta.Oxygen_ET_1p5V_2sec.PO2All(end-1, tIndexPO2))', [5 10], [5 15], thresh, false);
PO2Delay(2) = getThreshold_fitSig(squeeze(d.M1514_051120.(type).Oxygen_ET_1p5V_2sec.PO2All(1, tIndexPO2)), squeeze(mean([d.M1514_051120.(type).Oxyge
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && tail -c +2000 Fig5.m
```

```
;
set(gca, 'FontSize', 13); xlim(xL); ylim(yL);

subplot(222); hold on;
d = fluxfiltre.m1951.capi2.d20210520.B6_10p; yL = [0 100];
patch('XData', [10 12 12 10], 'YData', [yL(1) yL(1) yL(2) yL(2)], ...
    'FaceColor', colorStim, 'EdgeColor', 'none', 'FaceAlpha', 0.5, ...
    'DisplayName', 'Stimulus');
allFlow = [d.d13(:, 2) d.d14(:, 2) d.d18(:, 2)]; 
plot(d.d13(:, 1), allFlow, 'LineWidth', 1, 'Color', [0.5 0.5 0.5]);
plot(d.d13(:, 1), mean(allFlow, 2, 'omitnan'), 'LineWidth', 2, 'Color', 'k');
xlabel('Time (s)'); ylabel('RBC flow (RBC.s^{-1})'); 
set(gca, 'FontSize', 13); xlim(xL); ylim(yL);

subplot(224); hold on;
d = po2filtre.m1951.capi2.d20210520.B6_10p; yL = [0 60];
patch('XData', [10 12 12 10], 'YData', [yL(1) yL(1) yL(2) yL(2)], ...
    'FaceColor', colorStim, 'EdgeColor', 'none', 'FaceAlpha', 0.5, ...
    'DisplayName', 'Stimulus');
allPO2 = [d.d13(:, 2) d.d14(:, 2) d.d18(:, 2)];
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && tail -c +900 SuppFig1.m
```

```
DataAndSetVar;

%% Panel A
% This panel is not reproduced here as it is only an image.

%% Panel B

m = 'M1514_191120';
type = 'Interp';
xL = [0 29]; yL = [20 80];

% n = 3 acquisitions for this mouse
figure;
% Individual mouse
subplot(221); hold on;
patch('XData', [10 12 12 10], 'YData', [yL(1) yL(1) yL(2) yL(2)], ...
    'FaceColor', colorStim, 'EdgeColor', 'none', 'FaceAlpha', 0.5);
plot(d.(m).(type).Oxygen_ET_1p5V_2sec.PO2All(1, :), ...
    d.(m).(type).Oxygen_ET_1p5V_2sec.PO2All(2:end-2, :), 'Color', ...
    [0.5 0.5 0.5]);
[... 223 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2200205119.supp-pnas.2200205119.sapp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Everything needed is in hand. One lookup remains: the Fig. 4 saturation estimate cites "ref. 38", and the supplied text has no reference list.

**Agent calls Bash**

```bash
curl -s -m 60 https://api.crossref.org/works/10.1073/pnas.2200205119 | python3 -I -c "
import json,sys
r=json.load(sys.stdin)['message'].get('reference',[])
for i,x in enumerate(r,1):
    if i in (29,32,38,57,58): print(i,{k:x.get(k) for k in ('key','DOI','author','year','article-title','journal-title','unstructured')})"; head -60 claims/yang-2025.yaml; tail -12 claims/yang-2025.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/aydin-2022.yaml <<'EOF'
# Claims for Aydin, Verdier, Chaigneau & Charpak (2022), PNAS, doi:10.1073/pnas.2200205119, "The
# oxygen initial dip in the brain of anesthetized and awake mice"; data in ZENODO:5804933.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# its files. The field names and session names below come from the paper's code, not from the data.
#
# Text read: the open access full text as served by Europe PMC (PMC9169103, JATS XML flattened),
# main text and Methods, with its one supplement, the SI Appendix (one page, SI Appendix Fig. 1 and
# its legend), read as text and as the PDF page. No PDF of the main text was supplied, so Figures 1
# to 5 were not seen; what they show is taken from the legends, the Results and the code that draws
# them. The text has no reference list. Its ref. 38 is doi:10.7554/eLife.12024 (from Crossref).
#
# Code read: https://github.com/alike-aydin/InitialDip_AydinEtAl, commit
# d87d8258bce5defe98f3a2038b1ef0cb5e616522 (31 March 2022). MATLAB scripts Fig1.m to Fig5.m and
# SuppFig1.m draw the panels and run the tests from processed traces; Functions/ holds the bootstrap
# (matrixBootstrap.m), the onset fit (getThreshold_fitSig.m) and the Z-score of the awake data
# (zscoreData.m). The code does not hold the steps from raw acquisitions to traces, except for the
# calcium extraction of Fig. 1C.
#
# Data the paper used. Adult mice (3 to 12 months, both sexes), Thy1-GCaMP6f (GP5.11) crossed with
# M72-S50-IRES-hChRVenus, chronic glass window over the olfactory bulb. Ethyl tiglate (ET) for 2 s.
# In each glomerulus: linescans (30 s; Ca2+ of mitral cell dendrites and red blood cell, RBC,
# velocity) and point acquisitions in a capillary (pO2 Mean, pO2 RBC, pO2 Inter RBC, RBC flow, and
# the Ca2+ used for alignment), Oxyphor 2P. One pO2 point is the average decay over 250 ms.
# - Anesthetized (ketamine-medetomidine), 37% oxygen, glomerulus most sensitive to ET: ET 6% in 14
#   mice, 1% in 4 mice, 0.1% in 6 mice (Figs. 1, 2). In the code, data.mat, conditions
#   Oxygen_ET_1p5V_2sec (6%), Oxygen_ET_200mV_2sec (1%), Oxygen_ET_20mV_2sec (0.1%). Three of the
#   14 mice have two sessions each at 6% (M1514, M1952, M1954), averaged per mouse.
# - Anesthetized, other ("nonspecific") glomeruli, ET 6%, 22 glomeruli, 4 mice (Fig. 3).
# - Anesthetized, same capillary with (37%) and without (21%) oxygen supplementation, ET 6%, 10 mice
#   for pO2 (Fig. 4). In the code the condition without it is NoOxy_ET_1p5V_2sec.
# - Awake, head-fixed: 16 glomeruli, 3 mice in capillaries; 9 glomeruli, 2 mice in tissue after
#   laser damage of the capillary (Fig. 5). In the code, awakeData.mat and parts of data.mat. The
#   text gives no ET concentration for these; the code's labels B6_10p and B6_20p are not explained.
#
# Methods shared by several claims.
# - Traces (Methods, Point Acquisition Data Analysis; Linescan Data Analysis). Aligned so the Ca2+
#   onset is at 10 s; vascular traces upsampled to 100 ms; the mean baseline before onset
#   subtracted (Delta); averaged over trials, then per mouse. Z-score = that trace divided by the
#   baseline SD. "Dividing the trace by the average baseline SD" does not say if the SD is each
#   acquisition's own or the average over the acquisitions of a condition; the code's awake traces
#   (zscoreData.m) use each acquisition's own, and the anesthetized Z-scores enter the code ready
#   made (field ZScore). Those ready-made traces are the paper's; recomputing is a check.
# - Dip value (Methods, Statistical Analysis). Mean of the Z-score trace between 10.5 and 11.5 s.
# - Bootstrap test (Methods, Statistical Analysis). Baseline values before stimulus onset; draw 40
#   values, take their average, 10,000 times; 95% CI of these averages; a dip is significant when
#   the dip value is below the lower limit of the CI; P = the share of the 10,000 averages below the
#   dip value. For one mouse the baseline values are those of all its trials.
#   For a mean over mice the Methods do not say which values are pooled. The code settles it, the
#   per-mouse average traces (Fig2.m, variable exps). The legend of Fig. 2A can also be read as the
#   averaged trace alone ("the baseline values (black trace)"); this is a second reading.
#   The Methods do not say if the 40 are drawn with replacement; the code draws with replacement
#   (randi in matrixBootstrap.m), so this is followed.
#   The code differs from the Methods in two ways, kept together as the variant "code bootstrap":
#   the baseline is 1 to 10 s, not the first 10 s, and each of the 10,000 averages takes one value
#   per 100 ms time point, from a randomly chosen row (trial or mouse), so about 90 values, not 40.
#   The random seed cannot matter beyond the last digit; MATLAB's default in the code.
# - Onset (Methods, Vascular Onset Computation; getThreshold_fitSig.m). Sigmoid
#   a + b/(1 + exp((c - x)/d)) fitted by nonlinear least squares to the average Delta trace; onset =
#   time where the fit reaches 20% of the way from its value at time 0 to its upper limit, minus
#   10 s. Fit windows are set by hand per trace (written in the code: mostly 8 to 18 s or 5 to 15 s)
#   and starting values come from the trace. The Methods add that each fit was checked by hand.
#
# Findings without a claim of their own: the wide variability of nonspecific responses (Fig. 3B,
# no measure given), stabilization within about 15 min after oxygen removal (Fig. 4A, one mouse),
# and the comparison with acutely operated animals (Discussion, from other papers).
schema_version: 2
paper: doi:10.1073/pnas.2200205119
claims:
- id: fig1a-most-sensitive-glomerulus
  statement: At a low ethyl tiglate concentration (0.02%) only one glomerulus, near the M72
    glomerulus, shows a fast calcium response of mitral cell dendrites.
  source: Figure 1A; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented with
    Oxygen, paragraph 1
  quote: by lowering the ET concentration to the range of 0.02%, this glomerulus was the only
    glomerulus showing a fast Ca 2+ response from mitral cell dendrites
  criterion: An example of single trials in one mouse. Fig1.m draws the calcium change of nine
    regions at 1% and at 0.02% (2 s of odor, at 3 to 5 s on the plotted axis) and names the most
    sensitive one. Neither the paper nor the code says what counts as a response, and this could
    change the outcome. The readings are (a) no other region's maximum during the odor exceeds its
    own maximum before the odor, while the most sensitive region's does; (b) the most sensitive
    region has the largest maximum during the odor at 0.02% and the mean change during the odor of
    every other region is within 2 SD of its own values before the odor. Both thresholds are
    choices the paper does not make. Reproduced when both hold, not reproduced when both fail. The
    position near the M72 glomerulus is seen only in an image and is not judged.
- id: fig1bd-concentration-dependence
  statement: In a single capillary of the most sensitive glomerulus, the calcium, red blood cell
    velocity and capillary pO2 responses all increase with ethyl tiglate concentration (0.1%, 1%,
    6%), and pO2 rises even at the lowest.
  source: Figure 1B and 1D; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented
    with Oxygen, paragraph 1
  quote: ET-generated, concentration-dependent Ca 2+ and red blood cell (RBC) velocity responses in
    this glomerulus ... odor triggered a concentration-dependent increase in pO 2 , even at low ET
    concentration (same capillary as in Fig. 1 B )
  criterion: The mouse of Figures 1B and 1D (session M1393_021020 in Fig1.m), averages over its
    acquisitions (two for calcium and velocity; five, three and three for pO2 at 0.1%, 1% and 6%,
    Figure 1 legend), baseline subtracted (Methods). The paper reports no test and does not name the
    measure of response size. The readings are (a) the maximum of the average trace after 10 s; (b)
    the area under the curve after 10 s, the measure of Figure 1F, to the end of the trace at 29 s.
    Reproduced when, for calcium, velocity and pO2, the size is ordered 0.1% < 1% < 6% and is above
    zero for pO2 at 0.1%. Partially reproduced when this holds for pO2 but not for one of the other
    two.
- id: fig1c-point-scan-calcium
  statement: The calcium response recovered from point acquisitions aimed at the capillary center
    superimposes on the one from linescans (R2 = 0.97), so pO2 traces can be aligned to the neuronal
    onset.
  source: Figure 1C legend; Methods, Alignment of Data from Point Acquisitions
  quote: Normalized average responses from point (orange) and linescan (black) acquisitions are
    superimposable ( R 2 = 0.97)
  expected:
    quantity: R2 between the normalized average point-scan and linescan calcium traces
    value: 0.97
    tolerance: 0.097
  criterion: As in the Methods and Fig1.m. Green channel of the four point acquisitions of session
    M1804_220221, keeping in each 30 ms chunk the samples below 30% of the range between that chunk's
    minimum and maximum (the Methods say below 30% of the maximum; the code measures from the
    minimum), smoothed (Savitzky-Golay, order 3, 599 samples), shifted by the alignment times written
    in the code, interpolated to 50 ms, baseline subtracted, divided by the maximum and averaged. The
    linescan average is divided by its maximum. R2 = 1 - SSresidual/SStotal with the linescan as
    reference, from 5 to 15 s (Fig1.m). Settled by the expected value.
- id: fig1ef-no-obvious-dip
  statement: Averaged over all anesthetized mice, the capillary pO2 responses (in mmHg) to 0.1%, 1%
    and 6% ethyl tiglate show no obvious dip before the increase, including in the first 0.5 s bins
    after the neuronal onset.
  source: Figure 1E and 1F; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented
    with Oxygen, paragraph 1
  quote: No obvious initial dip was detected prior to increase in pO 2 , even when averaging the
    responses from all mice ( Fig. 1 E ) or when comparing pO 2 values immediately after neuronal
    activation (see the first three bins preceding pO 2 increase, Fig. 1 F )
  criterion: As in Figure 1F and Fig1.m. Delta pO2 Mean per acquisition, summed in 0.5 s bins,
    averaged over acquisitions and then over mice (6, 4 and 14 mice at 0.1%, 1% and 6%). The three
    bins are those from 10 to 11.5 s. The paper reports no test here and does not say what the bins
    are compared with, which could change the outcome. The readings are (a) none of the three bins is
    below the lowest baseline bin (bins before 10 s); (b) none of the three bins is below zero, the
    baseline mean. Reproduced when both hold at all three concentrations, not reproduced when both
    fail at any. The bootstrap test of fig2a-mean-dip is not a reading of this claim, as the paper
    itself reports a significant dip with it at 6%; its result on these traces is shown.
- id: fig2a-mean-dip
  statement: Averaged over 14 anesthetized mice, the capillary pO2 response to 6% ethyl tiglate in
    the most sensitive glomerulus has a small but significant initial dip, about 0.26 to 0.3 SD of
    the baseline.
  source: Figure 2A legend; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented
    with Oxygen, paragraph 2
  quote: the initial dip, calculated as the average value of the signal between 10.5 and 11.5 s, is
    out of the 95% CI of the baseline distribution ( Methods ) but is small (0.26 SD, n = 14 mice, P
    = 0)
  statistics:
  - test: bootstrap of the baseline values, 95% CI
    p: 0
    n: 14 mice
  expected:
    quantity: size of the dip below baseline (sign reversed), mean Z-score from 10.5 to 11.5 s over
      14 mice
    value: 0.26
    tolerance: 0.026
    unit: SD
  criterion: Z-scored pO2 Mean traces, one average per mouse, the two sessions of a mouse averaged
    first (Fig2.m). Dip value and bootstrap test as in the Methods, Statistical Analysis (40 values,
    10,000 draws with replacement, baseline before 10 s). The values pooled are (a) the baseline
    values of the 14 per-mouse averages, as in the code; or (b) those of the mean trace alone, as the
    legend can be read. Reproduced when the dip value is within tolerance and below the lower limit
    of the 95% CI. Partially reproduced when it is a significant dip with a size outside the
    tolerance. The code bootstrap (1 to 10 s, one value per time point) is shown as a variant. The
    text's 0.3 SD is taken as the same number rounded.
- id: fig2b-half-of-mice
  statement: Tested mouse by mouse, 7 of the 14 anesthetized mice (50%) show a significant initial
    dip.
  source: Figure 2B; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented with
    Oxygen, paragraph 2
  quote: By focusing on individual mice, we found that 7 of the 14 mice exhibited the initial dip (
    Fig. 2 B )
  expected:
    quantity: mice with a significant initial dip, of 14
    value: 7
    tolerance: 0
    unit: mice
  criterion: A count, so the tolerance is zero. For each mouse, the dip value is the mean over its
    trials of the Z-score from 10.5 to 11.5 s, and the bootstrap test of the Methods draws from the
    baseline values of all its trials (40 values, 10,000 draws, with replacement as in the code). The
    threshold can be read as (a) the lower limit of the 95% CI, the 2.5th percentile (Methods); (b)
    the 5th percentile, from "one-sided test" in the Figure 2B legend; (c) P < 0.05/14/2, the
    Bonferroni correction for 14 mice that Fig2.m applies and the text does not mention. Reproduced
    when the count is 7 under any of the three. The code bootstrap with threshold (c), which is what
    Fig2.m runs, is shown as a variant, and the claim is partially reproduced when only it gives 7.
    The mice with a dip in Fig2.m (its list ss, in the order of its variable all) are M1512, M1397,
    M1594, M1875, M1854, M1951 and M1873; whether the same mice are found is reported.
- id: fig2d-flow-precedes-po2
  statement: In anesthetized mice the red blood cell flow response starts about 1 s before the pO2
    response.
  source: Figure 2D, top; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented
    with Oxygen, paragraph 2
  quote: the flow response precedes the pO 2 response by a delay of ≈ 1 s ( P < 0.02, one-sided
    Wilcoxon signed rank test)
  statistics:
  - test: one-sided Wilcoxon signed rank test, flow onset before pO2 onset
    p: 0.02
    p_relation: "<"
  expected:
    quantity: mean over mice of pO2 onset minus flow onset
    value: 1
    tolerance: 0.5
    unit: s
  criterion: Onsets at 20% of a sigmoid fit to each mouse's average Delta trace (Methods, Vascular
    Onset Computation), with the fit windows of Fig2.m. The paper gives no n; the code uses six mice
    (M1393, M1514, M1854, M1873, M1954, M1512) and says onsets could not be measured correctly in
    three others with flow (M1511, M1804, M1952). The tolerance is 0.5 s because the value is
    printed as about 1 s, to the whole second. Reproduced when the mean difference is within
    tolerance and the one-sided Wilcoxon signed rank test (signrank, flow before pO2) has p < 0.05,
    the level of the figure's star. Partially reproduced when only the test holds.
- id: fig2d-dip-when-flow-delayed
  statement: Mice with an initial dip have a longer delay between the calcium and flow onsets (1.2
    to 1.6 s) than mice without one.
  source: Figure 2D, bottom; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented
    with Oxygen, paragraph 2
  quote: mice in which an initial dip was detected also were found to have a greater flow delay (1.2
    to 1.6 s), i.e., delayed functional hyperemia
  statistics:
  - test: one-sided two-sampled t test, flow delay without a dip against with a dip
    p: 0.001
    p_relation: "<"
    n: 3 mice with a dip and 6 without
  expected:
  - quantity: shortest flow delay among mice with a dip (lower end of the reported range)
    value: 1.2
    tolerance: 0.12
    unit: s
  - quantity: longest flow delay among mice with a dip (upper end of the reported range)
    value: 1.6
    tolerance: 0.16
    unit: s
  depends_on:
  - fig2b-half-of-mice
  criterion: Flow onsets as in fig2d-flow-precedes-po2, for the nine mice with calcium and flow
    recorded together (Figure 2 legend; in Fig2.m the six named there and M1511, M1804, M1952). The
    groups are the paper's own, with a dip M1854, M1873 and M1512, the other six without (Fig2.m).
    One-sided two-sample t test with equal variances (ttest2 default). Reproduced when p < 0.05,
    the level of the figure's star, with longer delays in mice with a dip, and all three delays with
    a dip lie from 1.08 to 1.76 s, the reported range widened by 10%. Partially reproduced when only
    the test holds. The result with the groups found in fig2b-half-of-mice, if different, is shown.
- id: figs1c-dip-in-inter-rbc
  statement: The small initial dip is also present in the pO2 measured between red blood cells (pO2
    Inter RBC), averaged over nine anesthetized mice.
  source: SI Appendix Fig. 1C
  quote: A small initial dip is observed for the average pO Inter RBC (P = 0, using the same method
    as in Fig. 2A)
  statistics:
  - test: bootstrap of the baseline values, as in Fig. 2A
    p: 0
    n: 9 mice
  criterion: Z-scored pO2 Inter RBC at 6%, one average per mouse, for the nine mice of SuppFig1.m
    (there M1514 enters with its second session only and M1952 with its first only). The method is
    that of Figure 2A by the legend, so the dip value and bootstrap test of fig2a-mean-dip, with the
    same two readings of the pooled baseline. SuppFig1.m draws the traces but does not run the test.
    Out-of-range points (changes over 100 mmHg for one point) are removed (Methods). Reproduced
    when the dip value is below the lower limit of the 95% CI.
- id: figs1d-independent-of-resting-po2
  statement: Whether a mouse shows a dip does not depend on its resting pO2, neither pO2 Mean nor pO2
    Inter RBC.
  source: SI Appendix Fig. 1D; Results, pO2 Responses in Capillaries of Anesthetized Mice
    Supplemented with Oxygen, paragraph 2
  quote: the capillary initial dip is independent of resting pO 2 Mean or pO 2 Inter RBC
  statistics:
  - about: resting pO2 Mean, mice with against without a dip
    test: two-sided two-sampled t-test
    p: 0.36
    n: 7 mice with and 7 without a dip
  - about: resting pO2 Inter RBC, mice with against without a dip
    test: two-sided two-sampled t-test
    p: 0.69
    n: 5 and 3 mice
  depends_on:
  - fig2b-half-of-mice
  criterion: A claim of absence. Resting pO2 is the mean before 10 s of each mouse's average absolute
    trace at 6% (SuppFig1.m), compared between mice with and without a dip by a two-sided two-sample
    t test with equal variances (ttest2 default). Reproduced when both tests have p >= 0.05, not
    reproduced when either is below. The groups are the mice with and without a dip in Figure 2B
    (the list in fig2b-half-of-mice). SuppFig1.m appears to group them wrongly. It applies the index
    lists of Fig2.m, which follow the order of the variable all, to mice listed in another order, so
    M1511, M1514 and M1804 count as with a dip and M1397, M1594 and M1875 as without; for pO2 Inter
    RBC it groups six and three mice (M1511, M1512, M1514, M1804, M1854, M1873 against M1393, M1952,
    M1954), while the legend prints five and three. With the Figure 2B groups pO2 Inter RBC has three
    mice with a dip (M1512, M1854, M1873) and six without. The code's groups, with and without M1804
    (whose Inter RBC values a code comment calls out of line), are shown as a variant with the
    printed p values.
- id: fig3c-no-dip-nonspecific
  statement: In 22 other responding glomeruli of four anesthetized mice, the average capillary pO2
    response to 6% ethyl tiglate shows no initial dip, so the dip is exclusive to the most sensitive
    glomerulus.
  source: Figure 3C; Results, pO2 Responses in Capillaries of Anesthetized Mice Supplemented with
    Oxygen, paragraph 3
  quote: the average pO 2 response did not show any indication of an initial dip in vascular pO 2 (
    Fig. 3 C ), suggesting that the initial pO 2 dip detected is exclusive to capillaries in the
    glomerulus most sensitive to the odor used (ET)
  statistics:
  - test: bootstrap of the baseline values, 95% CI
    p: 0.9
    n: 22 glomeruli, 4 mice
  criterion: A claim of absence, on the bootstrap test of the Methods, "As in Fig. 2A" (Figure 3
    legend). Z-scored pO2 Mean, one average per glomerulus, pooled over the sessions of Fig3.m
    (M1951_110321, M1873_080321, M1854_160321, M1952_070421). The dip value is the mean from 10.5 to
    11.5 s over glomeruli; 40 baseline values per draw, from all glomerulus averages (as the code
    pools them). Reproduced when the dip value is not below the lower limit of the 95% CI, not
    reproduced when it is. Pooling the mean trace alone, and the code bootstrap, are variants. The
    dip value and P are given either way.
- id: fig4b-resting-po2-falls
  statement: Removing the oxygen supplementation (37% to 21% inhaled oxygen) lowers resting pO2 Mean,
    pO2 RBC and pO2 Inter RBC in anesthetized mice.
  source: Figure 4B; Results, Removal of Oxygen Supplementation, paragraph 1
  quote: Reducing the oxygen inhaled from 37 to 21% resulted in decreased resting pO 2 mean, pO 2
    RBC, and pO 2 inter RBC ... Summary bar graphs for all pO 2 resting values (one-sided Wilcoxon
    signed rank test, P < 0.001, P = 0.002, P = 0.002)
  statistics:
  - about: resting pO2 Mean
    test: one-sided Wilcoxon signed rank test
    p: 0.001
    p_relation: "<"
  - about: resting pO2 RBC
    test: one-sided Wilcoxon signed rank test
    p: 0.002
  - about: resting pO2 Inter RBC
    test: one-sided Wilcoxon signed rank test
    p: 0.002
  criterion: Resting value = mean of the absolute trace up to 10 s, per trial, then averaged per
    session and per mouse (Fig4.m). One-sided Wilcoxon signed rank test, with above without oxygen.
    The paper gives no n. The readings are (a) the points of Fig4.m, 12 for pO2 Mean and 9 for the
    other two, where three resting-state sessions (M1594_161220, M1594_211220, M1514_181220) count
    apart from the odor sessions of the same mice; (b) one value per mouse, all its sessions
    averaged. Reproduced when all three tests have p < 0.05 under both readings, or under (a), which
    the figure's code supports, with (b) reported.
- id: fig4b-inter-rbc-halves
  statement: Resting pO2 Inter RBC falls by about 50% when the oxygen supplementation is removed.
  source: Discussion, paragraph 2; Results, Removal of Oxygen Supplementation, paragraph 1
  quote: pO 2 Inter RBC decreased by 50%, without affecting neuronal responses
  expected:
    quantity: decrease of resting pO2 Inter RBC without oxygen supplementation
    value: 50
    tolerance: 5
    unit: "%"
  depends_on:
  - fig4b-resting-po2-falls
  criterion: Resting values and mice as in fig4b-resting-po2-falls. The paper does not say how the
    percentage is formed. The readings are (a) the change of the group means, the bars of Figure 4B;
    (b) the mean over mice of each one's percentage change. Reproduced when either is within
    tolerance.
- id: fig4-hemoglobin-saturation
  statement: The hemoglobin saturation estimated from resting pO2 RBC drops from 73% to 42% when the
    oxygen supplementation is removed.
  source: Results, Removal of Oxygen Supplementation, paragraph 1; Discussion, paragraph 2
  quote: the drop of hemoglobin saturation from 73 to 42% as estimated from pO 2 RBC values in both
    conditions ( Methods and ref. 38 )
  expected:
  - quantity: hemoglobin saturation with oxygen supplementation
    value: 73
    tolerance: 7.3
    unit: "%"
  - quantity: hemoglobin saturation without oxygen supplementation
    value: 42
    tolerance: 4.2
    unit: "%"
  depends_on:
  - fig4b-resting-po2-falls
  criterion: The paper points to its Methods for this estimate, but neither the Methods nor the code
    gives the conversion from pO2 RBC to saturation (curve, P50, exponent, temperature). It is to be
    taken from ref. 38 (doi:10.7554/eLife.12024) and cited there; if that does not give it, the
    claim is methods_underspecified. Two readings of the average are allowed, (a) saturation at the
    group mean pO2 RBC of each condition, (b) the mean of the saturations of each mouse. Reproduced
    when both values are within tolerance under either.
- id: fig4c-resting-velocity-flow-rise
  statement: Removing the oxygen supplementation raises resting red blood cell velocity and flow.
  source: Figure 4C; Results, Removal of Oxygen Supplementation, paragraph 1
  quote: all pO 2 values decreased (pO 2 Mean, RBC pO 2 , and pO 2 Inter RBC), whereas RBC velocity
    and flow increased
  statistics:
  - about: resting RBC velocity
    test: one-sided Wilcoxon signed rank test
    p: 0.005
  - about: resting RBC flow
    test: one-sided Wilcoxon signed rank test
    p: 0.02
  criterion: Resting values as in fig4b-resting-po2-falls, one-sided Wilcoxon signed rank test,
    without above with oxygen (Fig4.m). In the three resting-state sessions Fig4.m takes velocity and
    flow from fields KPtSpeed and KPtDensity, flow being their product. The readings of n are (a) the
    12 velocity and 9 flow points of Fig4.m; (b) one value per mouse. Reproduced when both tests
    have p < 0.05 under (a), which the figure's code supports, with (b) reported; partially
    reproduced when one does.
- id: fig4af-odor-responses-reduced
  statement: Without oxygen supplementation the odor-evoked increases in red blood cell velocity and
    flow are smaller and the pO2 increase is canceled or suppressed.
  source: Figure 4A and 4F; Results, Removal of Oxygen Supplementation, paragraph 1
  quote: it reduced functional hyperemia and canceled or suppressed odor-evoked increase in pO 2 ,
    without changing the neuronal response
  criterion: Delta traces at 6% with and without oxygen, averaged over the paired mice of Figure 4F
    (in Fig4.m, 9 mice for velocity, 6 for flow, 10 for pO2 Mean), and over the acquisitions of the
    mouse of Figure 4A (M1954, two sessions). The paper reports no test and names no measure of
    response size. The readings are (a) the maximum after 10 s; (b) the area under the curve after
    10 s, as in Figure 1F. Reproduced when, in the averages of Figure 4F, velocity, flow and pO2
    are all smaller without oxygen under both. The share of the pO2 response that remains is
    reported, as "canceled or suppressed" has no threshold in the paper.
- id: fig4d-calcium-unchanged
  statement: Removing the oxygen supplementation does not change the time to peak or the amplitude of
    the odor-evoked calcium response.
  source: Figure 4D
  quote: Oxygen reduction did not affect Ca 2+ response time peak and amplitude (two-sided Wilcoxon
    signed rank test, P = 0.36, P = 0.2, Top to Bottom )
  statistics:
  - about: calcium time to peak
    test: two-sided Wilcoxon signed rank test
    p: 0.36
  - about: calcium amplitude
    test: two-sided Wilcoxon signed rank test
    p: 0.2
  criterion: A claim of absence, on the paper's test (Methods, Statistical Analysis). Per mouse, the
    average Delta calcium trace at 6%; amplitude = its maximum before 12 s, time to peak = the time
    of that maximum minus 10 s (Fig4.m), in the nine paired mice of the code. Two-sided Wilcoxon
    signed rank test, with against without oxygen. Reproduced when both have p >= 0.05, not
    reproduced when either is below. The median paired differences are given either way.
- id: fig4e-onsets-unchanged
  statement: Removing the oxygen supplementation does not change the onset times of the red blood cell
    velocity and flow responses.
  source: Figure 4E; Results, Removal of Oxygen Supplementation, paragraph 1
  quote: Oxygen reduction did not affect flow and velocity onsets (two-sided Wilcoxon signed rank
    test, P = 0.4, P = 0.11, Top to Bottom )
  statistics:
  - about: top panel (velocity in Fig4.m; the legend's word order would make it flow)
    test: two-sided Wilcoxon signed rank test
    p: 0.4
  - about: bottom panel (flow in Fig4.m; the legend's word order would make it velocity)
    test: two-sided Wilcoxon signed rank test
    p: 0.11
  criterion: A claim of absence, on the paper's test. Onsets at 20% of the sigmoid fit (Methods,
    Vascular Onset Computation), with the fit windows of Fig4.m, for its nine mice with velocity and
    seven with flow. Two-sided Wilcoxon signed rank test, with against without oxygen. Reproduced
    when both have p >= 0.05, not reproduced when either is below. For the condition without oxygen
    of mouse M1514, Fig4.m averages the session M1514_051120 without oxygen with M1514_191120 with
    oxygen, for both velocity and flow, which looks like a slip; the main result uses both sessions
    without oxygen, as the text describes, and the code's version is shown as a variant. Which p
    value belongs to which measure is reported.
- id: fig4f-vascular-responses-slower
  statement: Averaged over mice, red blood cell velocity and flow responses are slightly slower without
    oxygen supplementation, while the time course of the neuronal response is not affected.
  source: Figure 4F; Results, Removal of Oxygen Supplementation, paragraph 1
  quote: whereas neuronal response dynamics were not sensitive to the drop of resting pO 2 , RBC
    velocity and flow responses slowed down slightly
  criterion: The mean Delta traces over mice of Figure 4F, with and without oxygen. The paper shows
    them without a test or a measure of speed, which could change the outcome. The readings are (a)
    the time from 10 s to the maximum of the mean trace, as Figure 4D measures calcium; (b) the
    onset at 20% of a sigmoid fit to the mean trace, as the Methods measure vascular onsets. For
    calcium the paper's test is that of fig4d-calcium-unchanged (time to peak). Reproduced when
    velocity and flow are both later without oxygen under both readings and the calcium test has p
    >= 0.05; not reproduced when neither velocity nor flow is later under either.
- id: fig4g-dip-slightly-larger
  statement: Removing the oxygen supplementation makes the capillary pO2 initial dip slightly larger,
    from 0.34 to 0.47 SD, a change of about 0.14 SD.
  source: Figure 4G; Results, Removal of Oxygen Supplementation, paragraph 1; Discussion, paragraph 2
  quote: removing O 2 supplementation increased the pO 2 initial dip, but only by 0.14 SD ( Fig. 4 G )
    ... it is modestly enhanced (0.34 SD to 0.47 SD) upon removal of oxygen supplementation
  expected:
  - quantity: size of the dip with oxygen supplementation (sign reversed), 10 paired mice
    value: 0.34
    tolerance: 0.034
    unit: SD
  - quantity: size of the dip without oxygen supplementation (sign reversed), 10 paired mice
    value: 0.47
    tolerance: 0.047
    unit: SD
  - quantity: increase of the dip without oxygen supplementation
    value: 0.14
    tolerance: 0.014
    unit: SD
  criterion: Dip value as in fig2a-mean-dip, on the Z-scored pO2 Mean averages of the 10 mice of
    Figure 4G recorded in both conditions (Fig4.m, two sessions of a mouse averaged). The paper does
    not test the difference. Reproduced when the three values are within tolerance (0.34 and 0.47
    differ by 0.13, so 0.14 is taken as computed before rounding). Partially reproduced when the dip
    is larger without oxygen but a value is outside its tolerance. The bootstrap test of
    fig2a-mean-dip in each condition, which Fig4.m runs and the paper gives no P for, is reported.
- id: discussion-peak-response
  statement: In anesthetized mice the peak of the pO2 response reaches about 2.5 SD of resting pO2,
    against about 0.3 SD for the dip.
  source: Discussion, paragraph 2
  quote: it is about 0.3 SD of resting pO 2 , whereas the peak pO 2 response reached 2.5 SD of resting
    pO 2
  expected:
    quantity: peak of the Z-scored pO2 Mean response to 6% ethyl tiglate
    value: 2.5
    tolerance: 0.25
    unit: SD
  criterion: The Z-scored traces of the 14 mice of fig2a-mean-dip, the ones the 0.3 SD comes from.
    The paper does not say how the peak is taken. The readings are (a) the maximum after 10 s of the
    mean trace over mice; (b) the mean over mice of each mouse's maximum after 10 s. Reproduced when
    either is within tolerance. The dip of 0.3 SD is judged in fig2a-mean-dip.
- id: fig5b-awake-capillary-no-dip
  statement: In awake mice the average capillary pO2 response to ethyl tiglate shows no initial dip
    (16 glomeruli, 3 mice).
  source: Figure 5B, bottom; Results, pO2 Responses in Vessels and Tissue of Awake Head-Fixed Mice
  quote: Averaging pO 2 responses from all capillaries did not reveal any initial dip prior to pO 2
    increase ( Fig. 5 B , Bottom , blue trace)
  criterion: A claim of absence. The legend gives no test, but the Methods (Statistical Analysis) say
    the bootstrap test was used for Figure 5. Z-scored pO2, one average per glomerulus, the 16
    glomeruli of Fig5.m (14 others and 2 most sensitive). Dip value = mean from 10.5 to 11.5 s over
    glomeruli; 40 baseline values per draw from all glomerulus averages, pooled as Fig3.m does for
    glomeruli, as Fig5.m does not run the test. Reproduced when the dip value is not below the lower
    limit of the 95% CI, not reproduced when it is. Pooling the mean trace alone, and the code
    bootstrap, are variants. The dip value and P are given either way.
- id: fig5b-awake-tissue-no-dip
  statement: In awake mice the average pO2 response in the glomerular tissue next to the capillary
    shows no initial dip (9 glomeruli, 2 mice).
  source: Figure 5B, bottom; Results, pO2 Responses in Vessels and Tissue of Awake Head-Fixed Mice
  quote: Average pO 2 responses revealed no initial dip in capillaries ( n = 16 glomeruli, 3 mice) or
    in the neuropil ( n = 9 glomeruli, 2 mice)
  criterion: A claim of absence, judged as fig5b-awake-capillary-no-dip on the nine tissue averages
    of Fig5.m (7 others and 2 most sensitive), recorded after laser damage of the capillary.
    Reproduced when the dip value is not below the lower limit of the 95% CI, not reproduced when it
    is. The text says the increases were never preceded by a detectable decrease, so the same test
    on each glomerulus (baseline values of all its trials, as the Methods do per mouse) is reported.
- id: fig5b-tissue-po2-increases
  statement: In awake mice odor still raises pO2 in the neuropil after the capillary wall is damaged,
    in every glomerulus measured.
  source: Figure 5B, top; Results, pO2 Responses in Vessels and Tissue of Awake Head-Fixed Mice
  quote: Neural responses were maintained and systematically associated with pO 2 increases in the
    neuropil ( Fig. 5 B , Top )
  criterion: The nine tissue averages of Fig5.m, Z-scored. The paper gives no test or threshold for
    an increase, which could change the outcome. The readings are (a) the mean from 10 s to the end
    of the trace (29 s) is above zero, the baseline mean; (b) the maximum after 10 s is above the
    highest value before 10 s. Reproduced when all nine glomeruli increase under both, partially
    reproduced when most do.
- id: fig5b-calcium-unchanged-by-lesion
  statement: The calcium response in awake mice is the same before and after the thermal lesion of the
    blood brain barrier.
  source: Figure 5B, top, inset
  quote: Ca 2+ responses remain identical before and after the thermal lesion
  criterion: Average normalized calcium traces before (vessel) and after (tissue) the lesion, as in
    Fig5.m (each acquisition baseline subtracted, divided by its maximum, interpolated to 50 ms from
    1 to 29 s, averaged per glomerulus, then over glomeruli, divided by the maximum). The paper
    reports no test or measure of agreement for this panel. The one it uses elsewhere for calcium
    traces it calls superimposable is R2 from 5 to 15 s (Figure 1C, Fig1.m, 0.97), so this is used,
    as an assumption. Reproduced when R2 is at least 0.873, the 0.97 of Figure 1C less 10%. The
    legend says four glomeruli, two mice. The code does not match it. It overwrites one vessel
    glomerulus (M1951 of 20 May 2021) with another, leaving two, and loads the same tissue recordings
    (M1951 of 6 May 2021) twice, among five. The readings are (a) the sets as Fig5.m averages them;
    (b) only glomeruli with calcium both before and after. Reproduced when both hold.
- id: fig5b-tissue-delayed
  statement: In awake mice the pO2 increase starts later in the tissue than in the capillaries.
  source: Figure 5B, bottom, inset
  quote: In the tissue, the pO 2 increase is delayed (one-sided paired t test, P = 0.006, one-sided
    two-sampled t test, P = 0.025)
  statistics:
  - about: glomeruli measured in both capillary and tissue
    test: one-sided paired t test
    p: 0.006
  - about: all capillaries against all tissue sites
    test: one-sided two-sampled t test
    p: 0.025
  criterion: Onsets at 20% of a sigmoid fit (Methods, Vascular Onset Computation) to each glomerulus
    average of Z-scored pO2, with the fit windows of Fig5.m. The code fits 12 of the 16 capillary and
    6 of the 9 tissue averages, four of them paired, and the paper does not say why the others are
    left out; the main result uses the code's glomeruli and the fits of all others are reported.
    One-sided paired t test on the pairs and one-sided two-sample t test with equal variances (ttest2
    default), capillary before tissue. Reproduced when both have p < 0.05, partially reproduced when
    one does.
EOF
python tools/claims_check.py claims/aydin-2022.yaml paper/10.1073-pnas.2200205119.txt; grep -n '—\|–\|\brather\b' claims/aydin-2022.yaml; grep -c 'criterion:' claims/aydin-2022.yaml; grep -c 'statistics:' claims/aydin-2022.yaml; grep -c 'expected:' claims/aydin-2022.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/aydin-2022.yaml` with 26 claims. The quote checker reports 0 problems, and I have not committed anything.

**Text read**
- I read the open-access full text from Europe PMC (PMC9169103), including the Methods. I also read the one-page SI Appendix (Fig. 1 and its legend), as text and as the PDF page.
- I read all of the paper's figure scripts and functions (GitHub `alike-aydin/InitialDip_AydinEtAl`, commit `d87d825`). I did not open the dataset or its files.

**Claims**
- All 26 have a quote and a criterion.
- 11 have statistics (18 p-values), and 9 have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Baseline values pooled in the bootstrap for a mean over mice | Per-mouse averages (code), or the mean trace alone (legend) |
| Threshold for "7 of 14 mice" | 2.5th percentile, 5th percentile, or the Bonferroni level found only in the code |
| Resting values: what counts as n | Sessions as in the code, or one value per mouse |
| "Decreased by 50%" | Change of the group means, or mean of each mouse's change |
| Peak of 2.5 SD | Peak of the mean trace, or mean of the peaks |
| Response size (Figs. 1B/D, 4A/F) | Maximum, or area under the curve |
| "Slowed down slightly" | Time to peak, or onset |
| "No obvious dip" (Fig. 1E/F) | Bins against the lowest baseline bin, or against zero |
| "Only responding glomerulus" (Fig. 1A); tissue pO2 "increases" | Two readings each; the thresholds are mine and are not in the paper |
| Calcium "identical" after the lesion | The R² measure of Fig. 1C, borrowed as an assumption, on two sets of glomeruli |

**Where the code and paper disagree**
- **Bootstrap:** the code uses a 1 to 10 s baseline and about 90 values per draw. The Methods say the first 10 s and 40 values. The criteria follow the Methods, with the code's version as a variant.
- **SI Fig. 1D:** the code appears to assign mice to the wrong dip and no-dip groups.
- **Fig. 4E:** for one mouse, the code mixes a with-oxygen session into the without-oxygen average.
- **Fig. 5B calcium:** the code overwrites one glomerulus and loads another twice.

**Missing from the paper**
- **Hemoglobin saturation (73% to 42%):** neither the Methods nor the code gives the pO2-to-saturation conversion. The criterion sends the author to ref. 38 (`doi:10.7554/eLife.12024`, which I found through Crossref), and otherwise marks the claim as underspecified.
- **Main-text PDF:** none was supplied, so I did not see Figures 1 to 5. The only effect is on Fig. 4E, where it is unclear which p-value belongs to velocity and which to flow.
- **Awake mice:** the odor concentration is not stated.

**For the second reader:** the flow-to-pO2 delay has a tolerance of 0.5 s, not 10%, because the paper prints it only as "≈ 1 s".

## End of run

22 turns, 4 minutes, $2.10 at API prices, result: success.
