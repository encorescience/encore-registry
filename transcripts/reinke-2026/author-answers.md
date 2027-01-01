# reinke-2026 · author-answers · run 52797551784

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R entries/reinke-2026 paper | head -100; cat questions/reinke-2026.yaml
```

**Agent calls Bash**

```bash
git log --stat -3 | head -60; ls; ls questions claims* 2>/dev/null | head -50
```

```
<persisted-output>
Output too large (52.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/bv79cx2an.txt

Preview (first 2KB):
Wed Dec 30 17:20:00 UTC 2026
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
[... 19 more lines not kept]
```

```
commit 07cc8b5c9fc8e978dabb5a6824b83f0ca79926b8
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Wed Dec 30 16:59:43 2026 +0000

    Agent run on reinke-2026: answer (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/52791153258
    
    Account: unverified

 .github/ISSUE_TEMPLATE/author-response.yml         |     88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |     39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |     22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |     54 +
 .github/workflows/attempt.yml                      |     63 +
 .github/workflows/check.yml                        |    246 +
 .github/workflows/colab.yml                        |     80 +
 .github/workflows/intake.yml                       |    117 +
 .github/workflows/manifest.yml                     |     92 +
 .github/workflows/notify.yml                       |     69 +
[... 120 more lines not kept]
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
ls -laR entries/reinke-2026 paper | head -60; cat questions/reinke-2026.yaml; wc claims/reinke-2026.yaml attempts/reinke-2026*; ls transcripts executed | grep -i reinke
```

```
entries/reinke-2026:
total 328
drwxr-xr-x   2 runner runner   4096 Dec 30 17:01 .
drwxr-xr-x 741 runner runner  28672 Dec 30 17:01 ..
-rw-r--r--   1 runner runner   5805 Dec 30 17:01 README.md
-rw-r--r--   1 runner runner  28990 Dec 30 17:01 criteria.py
-rw-r--r--   1 runner runner    807 Dec 30 17:01 entry.yaml
-rw-r--r--   1 runner runner 136542 Dec 30 17:01 reproduce_reinke_2026.ipynb
-rw-r--r--   1 runner runner     90 Dec 30 17:01 requirements.in
-rw-r--r--   1 runner runner  92911 Dec 30 17:01 requirements.lock.txt
-rw-r--r--   1 runner runner  16170 Dec 30 17:01 segregation.py

paper:
total 3796
drwxr-xr-x  2 runner runner    4096 Dec 30 17:19 .
drwxr-xr-x 21 runner runner    4096 Dec 30 17:20 ..
-rw-r--r--  1 runner runner 1477489 Dec 30 17:19 10.3389-fpsyg.2026.1879495.supp-Data_Sheet_1.docx
-rw-r--r--  1 runner runner 2321978 Dec 30 17:19 10.3389-fpsyg.2026.1879495.supp-Data_Sheet_2.docx
-rw-r--r--  1 runner runner   74105 Dec 30 17:19 10.3389-fpsyg.2026.1879495.txt
paper: doi:10.3389/fpsyg.2026.1879495
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,520p claims/reinke-2026.yaml
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/bidn0yzra.txt

Preview (first 2KB):
# Claims for the Reinke 2026 paper "Hemispheric segregation is evident in early perception, not
# just higher cognition", Frontiers in Psychology (2026), 1879495, on OPENNEURO:ds007172.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by PubMed Central (PMC13627375, JATS
# flattened to paper/10.3389-fpsyg.2026.1879495.txt), with Methods, Results, Tables 1 to 5 and
# legends, and both supplements: Supplement A (Data_Sheet_1.docx, the P1 analysis) and Supplement B
# (Data_Sheet_2.docx, other amplitude measures), text and figures. No PDF was supplied, so main
# Figures 1 to 7 were not seen. Nothing rests on them alone. Figures 2 to 7 are printed as numbers in
# the text and Tables 1 to 5; the emotional faces and faces rows of Figure 1 are repeated in
# Supplementary Figure 1 of Supplement B, and its words row in Supplementary Figure 4 there.
# Quotes from the supplements are in the two .docx files, not in the .txt. To check them, extract the
# text of each .docx and give it to tools/claims_check.py after the paper's text.
# The dataset's page on OpenNeuro could not be reached from this run; what it holds is taken from
# the paper's own Dataset section.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,1100p claims/reinke-2026.yaml
```

```
is beyond |2|; partially reproduced when p is 0.05 or more and a residual is beyond |2|; not reproduced
    when p is below 0.05. V is given.
  depends_on:
  - link-osf-participants
- id: fig3-tfs-share-two-handedness
  statement: Descriptively, TFS is more frequent in right-handers (42.6%) than in left-handers (29.5%),
    divided at an EHI of zero.
  source: Results, Hemispheric segregation by handedness (left and right), paragraph 1; Figure 3
  quote: while 42.6% of the right-handers showed an TFS pattern, only 29.5% of the left-handers showed
    TFS
  expected:
  - quantity: TFS, right-handers (EHI above 0)
    value: 42.6
    tolerance: 4.26
    unit: '%'
  - quantity: TFS, left-handers (EHI 0 or below)
    value: 29.5
    tolerance: 2.95
    unit: '%'
  criterion: Patterns from [M] and [P]. Two groups from [H]. Reproduced when every value is within tolerance
[... 561 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1100,1663p claims/reinke-2026.yaml
```

```
value: 9.1
    tolerance: 4.60
    unit: '%'
  - quantity: language reversed, mixed-handed males
    value: 20
    tolerance: 10.0
    unit: '%'
  - quantity: language reversed, left-handed males
    value: 23.1
    tolerance: 7.75
    unit: '%'
  - quantity: language reversed, right-handed females
    value: 27
    tolerance: 6.39
    unit: '%'
  - quantity: language reversed, mixed-handed females
    value: 4.8
    tolerance: 4.82
    unit: '%'
  - quantity: language reversed, left-handed females
[... 544 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/reinke-2026/criteria.py
```

```
"""The criteria of claims/reinke-2026.yaml as code, one function per tested claim.

Each function takes the participants' classes (segregation.classes) and a generator, and returns the
outcome the criterion gives, the values in the order of `expected`, and a line of details. Keeping them
as functions lets the notebook apply the same criterion under every reading of the open details.
EXPECTED holds the paper's values and tolerances, copied from the claims file. They are only compared
with what is measured.
"""
import numpy as np
import pandas as pd

from segregation import (AGG, PAT4, PAT8, binom18, chi_gof, chi_ind, count_table, holm, patterns,
                         six_label, stdres, typical, within)

EXPECTED = {
    "task-compliance": [
        ('median errors, words task', 2, 0.2),
        ('median errors, faces and emotional faces tasks', 1, 0.1),
    ],
    "fig1-typical-most-common": [
[... 687 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/reinke-2026/segregation.py entries/reinke-2026/entry.yaml entries/reinke-2026/README.md; ls -laR executed/reinke-2026 transcripts/reinke-2026
```

**Agent calls Bash**

```bash
sed -n 1,700p attempts/reinke-2026-01.yaml
```

```
<persisted-output>
Output too large (1.7MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/b07d0q0yx.txt

Preview (first 2KB):
"""Loading, preprocessing, lateralization classes and tests for Reinke et al. (2026) on ds007172.

Where each parameter comes from. "Paper" is doi:10.3389/fpsyg.2026.1879495. "Cited study" is
Reinke, Deneke and Ocklenburg (doi:10.1080/1357650X.2025.2591660), to which the paper's Methods refer
for "exact information on all preprocessing steps"; its accepted preprint was read,
doi:10.31234/osf.io/mvpwj_v4, section 2.5 "EEG Processing". [M], [P], [H], [B], [W], [N] and [O] are
the paragraphs of the shared method in claims/reinke-2026.yaml.

- Common average reference, 1 Hz high pass, 40 Hz low pass, 50 Hz notch, epochs -300 to 800 ms,
  baseline -300 to 0 ms: paper, Data preparation ([M]).
- ICA with Fp1 and Fp2 as EOG channels: cited study, 2.5 ("FP1 and FP2 were chosen as EOG channels").
  The components were chosen "semiautomatically" there, and the manual part is not described.
  ASSUMPTION: only the automatic part is run, with the defaults of MNE-BIDS-Pipeline 1.10.1 (picard,
  at most 500 iterations, components up to 0.999999 of the variance, EOG correlation z above 3).
- Rejection: cited study, 2.5: "autorejct_local (which finds an individual peak-to-peak threshold per
  EEG channel). Channels were interpolated if fewer than five (maximally four) channels were marked as
[... 8 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
sed -n 700,1400p attempts/reinke-2026-01.yaml
```

```
<persisted-output>
Output too large (50.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/b8u2sxow5.txt

Preview (first 2KB):
  output: claim:fig4-rtfs-least-common
  measured:
  - 2.63
  - 34.62
  notes: '1 of 2 values are within tolerance. In percent, rTFS, right-handers 2.63 (paper 2.5); 2rFS,
    left-handers 34.62 (paper 40.7, outside). 3 of the 3 further conditions of the criterion hold. Of
    the 16 readings of the open details, it is partially reproduced under 15, reproduced under 1, and
    the main reading decides. By seed the outcome is partially reproduced, partially reproduced, partially
    reproduced, reproduced, partially reproduced (ranges 2.6 to 5.3, 30.8 to 38.5). With the paper''s
    group sizes (EHI scores of 60 and -60 not mixed) it is reproduced. On the authors'' own amplitudes
    it is reproduced with the paper''s group sizes and reproduced by the claims file''s rule. So the difference
    comes from the assignment of three participants to handedness groups, and not from the tests. Open
    question for the paper''s authors: which ICA components were removed by hand, how peaks were corrected,
    and which trials entered the ERP (see the methods finding).'
  assumed: true
  seed_sensitive: true
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1400,1962p attempts/reinke-2026-01.yaml
```

```
<persisted-output>
Output too large (37.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/by4do1ets.txt

Preview (first 2KB):
    group sizes and reproduced by the claims file''s rule. So the difference comes from the preprocessing
    or the group boundary, and not from the later steps. Open question for the paper''s authors: which
    ICA components were removed by hand, how peaks were corrected, and which trials entered the ERP (see
    the methods finding).'
  assumed: true
  deviations:
  - Assumption. The cited study removed ICA components "semiautomatically" and detected peaks "semi-automatically
    using custom Python scripts" (doi:10.31234/osf.io/mvpwj_v4, 2.5), and the manual part of neither is
    described. Only the automatic part is run, with Fp1 and Fp2 as EOG channels as there, the defaults
    of MNE-BIDS-Pipeline 1.10.1, and the extreme sample of each window as the peak. Of the readings run,
    this one is nearest to the authors' own amplitudes.
  - Epochs are repaired and rejected by autoreject local with at most four interpolated channels (same
    passage, "maximally four"). The text says that epochs with more than four bad channels were rejected,
    while the pipeline cross-validates that number. The pipeline's way is the main reading, and the literal
    one is run beside it.
  - The paper does not say whether target trials enter the ERP or how the emotional faces are averaged.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/reinke-2026/segregation.py"
}
```

```
1	"""Loading, preprocessing, lateralization classes and tests for Reinke et al. (2026) on ds007172.
2	
3	Where each parameter comes from. "Paper" is doi:10.3389/fpsyg.2026.1879495. "Cited study" is
4	Reinke, Deneke and Ocklenburg (doi:10.1080/1357650X.2025.2591660), to which the paper's Methods refer
5	for "exact information on all preprocessing steps"; its accepted preprint was read,
6	doi:10.31234/osf.io/mvpwj_v4, section 2.5 "EEG Processing". [M], [P], [H], [B], [W], [N] and [O] are
7	the paragraphs of the shared method in claims/reinke-2026.yaml.
8	
9	- Common average reference, 1 Hz high pass, 40 Hz low pass, 50 Hz notch, epochs -300 to 800 ms,
10	  baseline -300 to 0 ms: paper, Data preparation ([M]).
11	- ICA with Fp1 and Fp2 as EOG channels: cited study, 2.5 ("FP1 and FP2 were chosen as EOG channels").
12	  The components were chosen "semiautomatically" there, and the manual part is not described.
13	  ASSUMPTION: only the automatic part is run, with the defaults of MNE-BIDS-Pipeline 1.10.1 (picard,
14	  at most 500 iterations, components up to 0.999999 of the variance, EOG correlation z above 3).
15	- Rejection: cited study, 2.5: "autorejct_local (which finds an individual peak-to-peak threshold per
16	  EEG channel). Channels were interpolated if fewer than five (maximally four) channels were marked as
17	  bad ... If more than four channels were marked as bad, the epoch was rejected". Two readings:
18	  "pipeline", the step as MNE-BIDS-Pipeline runs it, AutoReject(n_interpolate=[4]), in which the number
19	  of bad channels that rejects an epoch is cross-validated; "literal", the same per-channel thresholds
20	  with every epoch of more than four bad channels rejected. ASSUMPTION: "pipeline" is the main reading,
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/reinke-2026/entry.yaml entries/reinke-2026/README.md; ls -la executed/reinke-2026 transcripts/reinke-2026
```

**Agent calls Bash**

```bash
sed -n 25,190p claims/reinke-2026.yaml
```

```
# present paper describes no such step, so none is applied. The data folders of that project were
# not opened.
#
# Data the paper used: 100 native German speakers of 18 to 39 years. One was excluded for bad data
# quality and one for being of diverse gender, leaving 98 (53 females, 45 males). By the Edinburgh
# Handedness Inventory (EHI) 40 are right-handed (18 F, 22 M), 31 mixed-handed (21 F, 10 M) and 27
# left-handed (14 F, 13 M). EEG from 32 active electrodes at 500 Hz, online reference between Fz and
# Cz. Three tasks of 160 stimuli each are used: words (go/no-go to animal names, 20%, two blocks,
# one per response hand), faces (neutral; go to female faces, 20%) and emotional faces (80 happy, 40
# angry, 40 fearful; go to female faces, 20%). The EHI scores and the preprocessed ERP data are said
# to be on the OSF; whether the dataset itself holds the EHI is the author's to find.
#
# Shared method, cited by letter in the criteria. All of it is from the paper except where it says
# "open" or "from the arithmetic".
#
# [M] Measure and classification (Methods, Data preparation). Common average reference, 1 Hz high
#   pass, 40 Hz low pass, 50 Hz notch; epochs -300 to 800 ms, baseline the pre-stimulus interval;
#   ICA for ocular and other artifacts; remaining bad epochs rejected by an automatic peak-to-peak
#   procedure; a participant needs more than 100 valid epochs in each task. From each participant's
#   ERP per task, per electrode: for faces and emotional faces, the peak-to-peak amplitude, the
[... 146 more lines not kept]
```

```
schema_version: 1
name: reinke-2026
type: reproduction
title: Hemispheric segregation in early ERPs (Reinke et al. 2026)
description: Tests the findings of Reinke et al. (2026) on the lateralization of the N1/N170 and the P1
  for words, faces and emotional faces, and on patterns of hemispheric segregation by sex and
  handedness, from the raw EEG of OpenNeuro ds007172. The handedness scores come from the authors' OSF
  project, whose amplitudes are used for comparison.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_reinke_2026.ipynb
  title: Reproducing Reinke et al. (2026) from OpenNeuro ds007172
  runtime_minutes: 30
helpers:
- segregation.py
- criteria.py
related:
- id: openneuro:ds007172/1.0.0
  relation: uses_data
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p attempts/reinke-2026-01.yaml
```

```
schema_version: 3
id: reinke-2026-01
datasets:
- archive: openneuro
  id: ds007172
  version: 1.0.0
  doi: 10.18112/openneuro.ds007172.v1.0.0
  relation: primary
paper: doi:10.3389/fpsyg.2026.1879495
date: '2026-12-30'
entry: reinke-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/reinke-2026/reproduce_reinke_2026.ipynb'))
for i,c in enumerate(n['cells'][:26]):
    print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags')} {c.get('id')}"); print(''.join(c['source']))
print(len(n['cells']))
E
```

```
=== 0 markdown None c000
# Reproducing Reinke et al. (2026) from OpenNeuro ds007172

**Paper.** Reinke et al. (2026). Hemispheric segregation is evident in early perception, not just higher
cognition. *Frontiers in Psychology*, 1879495. [doi:10.3389/fpsyg.2026.1879495](https://doi.org/10.3389/fpsyg.2026.1879495).
The claims file was written from the version of record in PubMed Central (PMC13627375) and Supplements A and B.

**Dataset.** [OPENNEURO:ds007172](https://openneuro.org/datasets/ds007172/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds007172.v1.0.0. The paper cites no version. 1.0.0 is the only published snapshot.
The `id` (checksum) of every file read is summarized by a digest in the data check.

**What the dataset holds.** Raw EEG of 100 participants in the words, faces, emotional faces (`emotions`) and houses
tasks and at rest. It holds no preprocessed ERPs and no EHI scores.

**What comes from outside.** The paper says that it used "the already preprocessed ERP data published on the OSF" and
that the handedness data are there too. The authors' OSF project [osf.io/g74vq](https://osf.io/g74vq) is public. Its table
`01_Data/Final_DF.xlsx` (version 1, SHA-256 `299cf4fc...`) gives the EHI score, used in every claim on handedness groups,
and the authors' own amplitudes per electrode, used only for comparison. A link claim tests that its participants are
those of the dataset.

[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/reinke-2026/reproduce_reinke_2026.ipynb'))
for i,c in enumerate(n['cells'][26:],26):
    print(f"=== {i} {c['cell_type'][:2]} {c['metadata'].get('tags')} {c.get('id')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (76.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/bakgotr7l.txt

Preview (first 2KB):
=== 26 ma None c026
A flat baseline is followed by a P1 and an N1 in the expected windows, so the events and the recordings share
a clock. In the face tasks the N1 stays positive on both sides on average (0.60 to 1.15 uV), which is the
large P1 the paper describes.
=== 27 ma None c027
## Link: are the participants of the authors' table those of the dataset?

> The participants of ds007172 are the participants of the authors' table on the OSF (osf.io/g74vq, 01_Data/Final_DF.xlsx), which supplies the EHI scores that the dataset lacks.

Added by this attempt. Added by the author (protocol, Author, step 1.4). Participants are matched by their identifier (sub-001 and so on), which both sources use. Reproduced when all 98 analysed participants agree on sex and self-reported hand, and for at least 95% of them the row of the table with their own identifier is the best match, by correlation over the 98 rows, of the 18 mean amplitudes at 130 to 220 ms (six electrodes by three tasks, each standardized over participants) measured from the raw recordings. Partially reproduced when the best match is the own row for at least 80%.
=== 28 co ['claim:link-osf-participants'] c028
have = people.index
sex_ok = (participants.sex.reindex(have) == o.Sex.reindex(have)).sum()
hand_ok = (participants.hand.reindex(have) == o.Handedness.reindex(have)).sum()
A = pd.concat([wide[(0, "pipeline", t, "n1mean", "all", "pooled")][S.POST].add_prefix(t) for t in S.TASKS], axis=1).reindex(have)
B = pd.concat([osf[osf.Task == S.TASKS[t]].pivot(index="Subjects", columns="Channels", values="Mean_Amplitude_N170")[S.POST].add_prefix(t)
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^outcomes/,$d;p' attempts/reinke-2026-01.yaml >/dev/null; grep -n '^[a-z]' attempts/reinke-2026-01.yaml; sed -n '/^findings/,$p' attempts/reinke-2026-01.yaml; cat transcripts/reinke-2026/author-report.md; cat executed/reinke-2026/result.json executed/reinke-2026/.clean-run.json; ls executed/reinke-2026/handover; grep -n "compare\|yaml.*attempts" transcripts/reinke-2026/author.md | tail -40
```

```
1:schema_version: 3
2:id: reinke-2026-01
3:datasets:
9:paper: doi:10.3389/fpsyg.2026.1879495
10:date: '2026-12-30'
11:entry: reinke-2026
12:provenance:
23:inputs:
32:outcomes:
1882:findings:
findings:
- kind: metadata_error
  severity: critical
  statement: The README swaps the sex of the open-mouth happy faces in the emotions task. It gives codes
    113 and 213 as male and 123 and 223 as female. With these labels 35% of the faces are female, where
    the paper and the README's design have 20% female targets. The response to targets shows the labels
    are the wrong way round. At Pz, CP1 and CP2, 350 to 650 ms, code 13 evokes 3.98 uV, like the three
    other female codes (4.30 to 4.75), and code 23 evokes 0.53 uV, like the male ones (0.32 to 0.92),
    in 33 participants. An analysis of targets, or of the sex of the faces, by the README's labels is
    wrong.
[... 168 more lines not kept]
```

**Agent**

The answer adopts reading (a): scores of exactly 60 count as right and -60 as left. This affects every claim on three handedness groups. I'm reading the remaining claim sections before editing.

**Agent calls Bash**

```bash
date -u; f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/bakgotr7l.txt; wc $f; head -c 29000 $f
```

```
Wed Dec 30 17:20:27 UTC 2026
 1064 11381 78152 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/bakgotr7l.txt
=== 26 ma None c026
A flat baseline is followed by a P1 and an N1 in the expected windows, so the events and the recordings share
a clock. In the face tasks the N1 stays positive on both sides on average (0.60 to 1.15 uV), which is the
large P1 the paper describes.
=== 27 ma None c027
## Link: are the participants of the authors' table those of the dataset?

> The participants of ds007172 are the participants of the authors' table on the OSF (osf.io/g74vq, 01_Data/Final_DF.xlsx), which supplies the EHI scores that the dataset lacks.

Added by this attempt. Added by the author (protocol, Author, step 1.4). Participants are matched by their identifier (sub-001 and so on), which both sources use. Reproduced when all 98 analysed participants agree on sex and self-reported hand, and for at least 95% of them the row of the table with their own identifier is the best match, by correlation over the 98 rows, of the 18 mean amplitudes at 130 to 220 ms (six electrodes by three tasks, each standardized over participants) measured from the raw recordings. Partially reproduced when the best match is the own row for at least 80%.
=== 28 co ['claim:link-osf-participants'] c028
have = people.index
sex_ok = (participants.sex.reindex(have) == o.Sex.reindex(have)).sum()
hand_ok = (participants.hand.reindex(have) == o.Handedness.reindex(have)).sum()
A = pd.concat([wide[(0, "pipeline", t, "n1mean", "all", "pooled")][S.POST].add_prefix(t) for t in S.TASKS], axis=1).reindex(have)
B = pd.concat([osf[osf.Task == S.TASKS[t]].pivot(index="Subjects", columns="Channels", values="Mean_Amplitude_N170")[S.POST].add_prefix(t)
               for t in S.TASKS], axis=1).reindex(have)
z = lambda x: (x - x.mean()) / x.std()
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/bakgotr7l.txt; tail -c +29001 $f | head -c 25000
```

```
d), paragraph 2; Table 2. Criterion: see `criteria.py` and claims/reinke-2026.yaml.
=== 104 co ['claim:table2-left-no-pattern-difference'] c104
show("table2-left-no-pattern-difference")
=== 105 ma None c105
**Result: reproduced.** Counts TFS 6, 1rFS 9, 2rFS 9, rTFS 2 X2=5.08 p=0.1816. Of the 16 readings of the open
details, it is reproduced under 14, not reproduced under 2, and the main reading decides. All five seeds
agree. With the paper's group sizes (EHI scores of 60 and -60 not mixed) it is reproduced, counts TFS 6, 1rFS
9, 2rFS 10, rTFS 2 X2=5.74 p=0.1325. On the authors' own amplitudes it is reproduced with the paper's group
sizes and reproduced by the claims file's rule.
=== 106 ma None c106
### table2-right-rtfs-rarer

> Among right-handers (EHI above 60) the patterns differ in frequency, with rTFS rarer than TFS, 1rFS and 2rFS and no difference among those three.

Results, Hemispheric segregation by handedness (left, right, and mixed), paragraph 2; Table 2. Criterion: see `criteria.py` and claims/reinke-2026.yaml.
=== 107 co ['claim:table2-right-rtfs-rarer'] c107
show("table2-right-rtfs-rarer")
=== 108 ma None c108
**Result: reproduced.** Counts TFS 15, 1rFS 11, 2rFS 11, rTFS 1 X2=11.26 p=0.0114; p_adj TFS/1rFS 1.000,
TFS/2rFS 1.000, TFS/rTFS 0.004, 1rFS/2rFS 1.000, 1rFS/rTFS 0.025, 2rFS/rTFS 0.031. Of the 16 readings of the
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/bakgotr7l.txt; tail -c +54001 $f
```

```
es and language reversed (14.3%), mixed-handed females showing TFS (66.7%) and right-handed females showing language reversed (27.8%), each more often than expected.

Results, Hemispheric segregation by handedness and sex across all patterns, paragraph 2; Figure 7; Table 5. Criterion: see `criteria.py` and claims/reinke-2026.yaml.
=== 167 co ['claim:fig7-females-eight-patterns-residuals'] c167
show("fig7-females-eight-patterns-residuals")
=== 168 ma None c168
**Result: partially reproduced.** 2 of 3 values are within tolerance. In percent, emotional faces and language
reversed, left-handed females 7.14 (paper 14.3); TFS, mixed-handed females 54.55 (paper 66.7, outside);
language reversed, right-handed females 23.53 (paper 27.8). Residuals 0.77, 1.87, 1.93. 0 of the 3 further
conditions of the criterion hold. All 16 readings of the open details give this outcome. By seed the outcome
is partially reproduced, partially reproduced, partially reproduced, partially reproduced, not reproduced
(ranges 0.0 to 7.1, 50.0 to 54.5, 17.6 to 23.5). With the paper's group sizes (EHI scores of 60 and -60 not
mixed) it is partially reproduced. On the authors' own amplitudes it is reproduced with the paper's group
sizes and reproduced by the claims file's rule. So the difference comes from the preprocessing or the group
boundary, and not from the later steps.
=== 169 ma None c169
### supa-p1-right-handers-right

> For the mean P1 amplitude, right-handers of both sexes are mostly right-lateralized in all three tasks, most clearly for faces and emotional faces.

[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat questions/README.md; ls -t docs | head -40; grep -n "author-answers" -r docs tools --include=* | head -20; grep -ln "answered" questions/*.yaml | head; grep -l "reader answered\|reader's answer\|After the answer\|the answer" attempts/*.yaml | head
```

```
Wed Dec 30 17:20:43 UTC 2026
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
pilot-notes
queue.md
pilot-notes.md
conversion-tracker.md
fixing-conversions.md
badges.md
pipeline.md
design.md
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/reinke-2026/reproduce_reinke_2026.ipynb'))
for i in (7,47,86,113,203):
    c=n['cells'][i]
    print(i,c['metadata'].get('tags')); print(''.join(''.join(o.get('text',[])) for o in c['outputs']))
E
git status --short | head; nproc; free -g | head -2; python tools/entry.py --help | head -30
```

```
7 ['finding-ehi-boundary']
Participants with an EHI score of exactly 60 or -60:
               sex    LQ g3 g3_paper EHI_group
participant_id                                
sub-042          M -60.0  M        L         L
sub-061          M  60.0  M        R         R
sub-066          F  60.0  M        R         R

Sizes, 60 and -60 counted as mixed:         {('F', 'L'): 14, ('F', 'M'): 22, ('F', 'R'): 17, ('M', 'L'): 12, ('M', 'M'): 12, ('M', 'R'): 21}
Sizes, 60 counted as right and -60 as left: {('F', 'L'): 14, ('F', 'M'): 21, ('F', 'R'): 18, ('M', 'L'): 13, ('M', 'M'): 10, ('M', 'R'): 22}
Paper: F 14 left, 21 mixed, 18 right; M 13 left, 10 mixed, 22 right
Authors' own label EHI_group agrees with the second in 98 of 98

47 ['claim:fig1-words-no-residual']
fig1-words-no-residual: not_reproduced  (raw recordings, main reading, claims file's handedness rule)
   residuals FL -0.84, FM 2.10, FR -0.90, ML -1.27, MM -0.57, MR 0.88
16 readings of the open details: {'not_reproduced': 16}
   only rejection changed to literal: not_reproduced; residuals FL -1.61, FM 2.56, FR -0.41, ML -0.66, MM 0.04, MR -0.36
   only peak changed to local: not_reproduced; residuals FL -0.84, FM 2.10, FR -0.90, ML -1.27, MM -0.57, MR 0.88
   only trials changed to nontarget: not_reproduced; residuals FL -1.41, FM 2.78, FR -0.88, ML -1.82, MM -0.32, MR 0.90
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cp -r entries/reinke-2026 $TMPDIR/w/old_entry; cp attempts/reinke-2026-01.yaml $TMPDIR/w/old.yaml; cp executed/reinke-2026/reproduce_reinke_2026.ipynb $TMPDIR/w/old_exec.ipynb
cat > $TMPDIR/w/edit1.py <<'E'
import json
P='entries/reinke-2026/reproduce_reinke_2026.ipynb'
raw=open(P).read(); n=json.loads(raw)
cells={c['id']:c for c in n['cells']}
def sub(cid,*prs):
    s=''.join(cells[cid]['source'])
    for a,b in prs:
        assert s.count(a)==1,(cid,s.count(a),a); s=s.replace(a,b)
    cells[cid]['source']=s.splitlines(True)
sub('c001',("""- **Handedness.** The claims file's rule puts EHI scores of exactly 60 and -60 in the mixed group. The paper's printed group
  sizes need them in the right and left groups. The file's rule decides the outcome. The paper's sizes are shown beside it,
  and a reader is asked.
""","""- **Handedness.** The paper does not say where EHI scores of exactly 60 and -60 go. The claims file ([H]) gives two readings:
  (a) 60 is right and -60 is left, (b) both are mixed. The one that gives the six printed group sizes (paper, Methods,
  Participants) decides the outcome. That is (a), as the cell `finding-ehi-boundary` shows, and (b) is shown as a variant.
  The first run of this attempt used (b), which the claims file then asked for. A reader changed the file in answer to a
  question of this attempt (`questions/reinke-2026.yaml`), and all claims were run again.
"""))
sub('c005',("""people["g3"] = np.where(people.LQ > 60, "R", np.where(people.LQ < -60, "L", "M"))        # claims file, [H]
people["g3_paper"] = np.where(people.LQ >= 60, "R", np.where(people.LQ <= -60, "L", "M"))
""","""people["g3"] = np.where(people.LQ >= 60, "R", np.where(people.LQ <= -60, "L", "M"))        # claims file [H], reading (a)
people["g3_mixed"] = np.where(people.LQ > 60, "R", np.where(people.LQ < -60, "L", "M"))    # reading (b), a variant
"""))
cells['c007']['source']='''edge = people[people.LQ.abs() == 60][["sex", "LQ", "g3", "g3_mixed", "EHI_group"]]
print("Participants with an EHI score of exactly 60 or -60:")
print(edge.to_string())
PRINTED = {("F", "L"): 14, ("F", "M"): 21, ("F", "R"): 18, ("M", "L"): 13, ("M", "M"): 10, ("M", "R"): 22}  # paper, Methods, Participants
six = lambda g: pd.crosstab(people.sex, people[g]).stack().to_dict()
print("\\nPaper:                                        ", PRINTED)
print("Reading (a), 60 counted as right, -60 as left:", six("g3"), "; the six printed sizes:", six("g3") == PRINTED)
print("Reading (b), 60 and -60 counted as mixed:     ", six("g3_mixed"), "; the six printed sizes:", six("g3_mixed") == PRINTED)
print("Totals left, mixed, right (paper 27, 31, 40): (a)", [int((people.g3 == g).sum()) for g in "LMR"], "; (b)", [int((people.g3_mixed == g).sum()) for g in "LMR"])
print("Authors' own label EHI_group agrees with (a) in", (people.g3 == people.EHI_group).sum(), "and with (b) in",
      (people.g3_mixed == people.EHI_group).sum(), "of", len(people))
assert six("g3") == PRINTED  # the claims file's condition for the reading that decides'''.splitlines(True)
sub('c019',("""# The handedness groups with the sizes the paper prints: scores of exactly 60 and -60 not mixed.
as_paper = lambda D: D.assign(g3=people.g3_paper.reindex(D.index))
""","""# The variant of the handedness groups, reading (b) of [H]: scores of exactly 60 and -60 are mixed.
as_mixed = lambda D: D.assign(g3=people.g3_mixed.reindex(D.index))
"""),
("""five seeds, the
    paper's group sizes, and the authors' own amplitudes.""","""five seeds, the
    other reading of the handedness groups, and the authors' own amplitudes."""),
("(raw recordings, main reading, claims file's handedness rule)","(raw recordings, main reading, groups of the paper's sizes)"),
("""    p = test(cid, as_paper(CLASSES[(MAIN, 0)]))
    print(f"with the paper's group sizes: {p[0]}; {np.round(p[1], 1).tolist() or ''} {p[2]}")
    pr = Counter(test(cid, as_paper(CLASSES[(rd, 0)]))[0] for rd in r)
    print("   16 readings with the paper's group sizes:", dict(pr))
    q = test(cid, D_osf), test(cid, as_paper(D_osf))
    print(f"authors' own amplitudes (OSF): {q[0][0]} by the claims file's rule, {q[1][0]} with the paper's group sizes"
          f"; {np.round(q[1][1], 1).tolist() or ''} {q[1][2]}")
""","""    p = test(cid, as_mixed(CLASSES[(MAIN, 0)]))
    print(f"variant, scores of 60 and -60 mixed: {p[0]}; {np.round(p[1], 1).tolist() or ''} {p[2]}")
    pr = Counter(test(cid, as_mixed(CLASSES[(rd, 0)]))[0] for rd in r)
    print("   16 readings with the variant:", dict(pr))
    q = test(cid, D_osf), test(cid, as_mixed(D_osf))
    print(f"authors' own amplitudes (OSF): {q[0][0]} with the paper's group sizes, {q[1][0]} with the variant"
          f"; {np.round(q[0][1], 1).tolist() or ''} {q[0][2]}")
"""),
("paper_groups=p, osf_file_rule=q[0][0], osf=q[1],","mixed=p, osf_mixed=q[1][0], osf=q[0],"))
sub('c031',("D0, Dp = as_paper(CLASSES[(MAIN, 0)]), as_paper(D_osf)","D0, Dp = CLASSES[(MAIN, 0)], D_osf"))
sub('c032',("seeds, with the paper's group sizes, and on the authors' amplitudes.","seeds, with the other reading of the handedness groups (scores of exactly 60 and -60 mixed), and on the authors' amplitudes."))
sub('c103',("(EHI below -60)","(of three groups, cut-offs -60 and 60)"))
sub('c106',("(EHI above 60)","(of three groups, cut-offs -60 and 60)"))
sub('c203',('r["paper_groups"][0], r["osf"][0], r["osf_file_rule"])','r["mixed"][0], r["osf"][0], r["osf_mixed"])'),
('"paper\'s groups", "authors\' amplitudes", "authors\' amplitudes, file\'s rule"])','"60 mixed", "authors\' amplitudes", "authors\' amplitudes, 60 mixed"])'),
('("outcome", "paper\'s groups", "authors\' amplitudes", "authors\' amplitudes, file\'s rule")','("outcome", "60 mixed", "authors\' amplitudes", "authors\' amplitudes, 60 mixed")'))
s=json.dumps(n,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else '')
assert 'as_paper' not in s and 'g3_paper' not in s and 'paper_groups' not in s
open(P,'w').write(s)
E
python3 $TMPDIR/w/edit1.py && git diff --stat -- entries; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/reinke-2026.yaml'));import json
n=json.load(open('entries/reinke-2026/reproduce_reinke_2026.ipynb'));t='\n'.join(''.join(c['source']) for c in n['cells'])
for c in d['claims']:
    if ' '.join(c['statement'].split()) not in t: print('statement differs',c['id'])
import sys,re
src=open('entries/reinke-2026/criteria.py').read().split('\n')
import importlib
# expected copy
ns={}
exec(src and '\n'.join(src[14:src.index('R, P, N = "reproduced", "partially_reproduced", "not_reproduced"')]),ns)
for c in d['claims']:
    if c.get('expected') and [(e['quantity'],e['value'],e['tolerance']) for e in c['expected']]!=[tuple(x) for x in ns['EXPECTED'].get(c['id'],[])]: print('expected differs',c['id'])
E
python tools/entry.py lock entries/reinke-2026 2>&1 | tail -5; git diff --stat -- entries; date -u
```

```
entries/reinke-2026/reproduce_reinke_2026.ipynb | 64 ++++++++++++++-----------
 1 file changed, 35 insertions(+), 29 deletions(-)
wrote reinke-2026/requirements.lock.txt (Python 3.13, with hashes)
 entries/reinke-2026/reproduce_reinke_2026.ipynb | 64 ++++++++++++++-----------
 1 file changed, 35 insertions(+), 29 deletions(-)
Wed Dec 30 17:21:15 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py run entries/reinke-2026 2>&1 | tail -15; cat executed/reinke-2026/result.json; date -u
```

```
Installed kernelspec registry-reinke-2026 in executed/reinke-2026/.venv/share/jupyter/kernels/registry-reinke-2026
pass  reproduce_reinke_2026.ipynb  (1619 s)
{
 "entry": "reinke-2026",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_reinke_2026.ipynb",
   "ok": true,
   "seconds": 1619,
   "error": null
  }
 ]
}
Wed Dec 30 17:48:25 UTC 2026
```

**Agent**

The run passed. Next I'm comparing its outputs with the previous run, to see what changed and confirm nothing else moved.

**Agent calls Bash**

```bash
cp executed/reinke-2026/reproduce_reinke_2026.ipynb $TMPDIR/w/new_exec.ipynb
cat > $TMPDIR/w/p.py <<'E'
import json,os
W=os.environ['TMPDIR']+'/w/'
def outs(f):
    n=json.load(open(f)); return {c['id']:(c['metadata'].get('tags'),''.join(''.join(o.get('text',[])) for o in c['outputs'])) for c in n['cells'] if c['cell_type']=='code'}
O,N=outs(W+'old_exec.ipynb'),outs(W+'new_exec.ipynb')
def split(t):
    i=t.index('\nvariant,') if '\nvariant,' in t else t.index("\nwith the paper's group sizes:")
    return t[:i].split('\n',1)[0].split(':')[1].split('(')[0].strip(), t[:i].split('\n',1)[1], t[i+1:]
OC={};NC={}
for D,R in((O,OC),(N,NC)):
    for k,(tg,t) in D.items():
        if tg and tg[0].startswith('claim:') and 'link' not in tg[0]: R[tg[0][6:]]=split(t)
E
cd $TMPDIR/w && python3 - <<'E'
from p import *
for k in O:
    if not (O[k][0] and O[k][0][0].startswith('claim:') and 'link' not in O[k][0][0]) and O[k][1]!=N[k][1]: print('DIFF',k,O[k][0]);
print(N['c007'][1]); print(N['c203'][1][-900:])
aff=[c for c in NC if NC[c][1]!=OC[c][1] ]
var=[c for c in NC if NC[c][2].split('\n')[0].split(':',1)[1]!=NC[c][2] and c]
print(len(aff)); 
for c in NC:
    if c in aff: print('#####',c,OC[c][0],'->',NC[c][0]); print(NC[c][1]); print(NC[c][2])
print('unaffected',[c for c in NC if c not in aff])
E
```

```
<persisted-output>
Output too large (60.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/882a32b2-3413-4821-a5dc-5155ffc3a189/tool-results/b18cwc3ah.txt

Preview (first 2KB):
DIFF c002 None
DIFF c007 ['finding-ehi-boundary']
DIFF c016 None
DIFF c203 ['summary']
Participants with an EHI score of exactly 60 or -60:
               sex    LQ g3 g3_mixed EHI_group
participant_id                                
sub-042          M -60.0  L        M         L
sub-061          M  60.0  R        M         R
sub-066          F  60.0  R        M         R

Paper:                                         {('F', 'L'): 14, ('F', 'M'): 21, ('F', 'R'): 18, ('M', 'L'): 13, ('M', 'M'): 10, ('M', 'R'): 22}
Reading (a), 60 counted as right, -60 as left: {('F', 'L'): 14, ('F', 'M'): 21, ('F', 'R'): 18, ('M', 'L'): 13, ('M', 'M'): 10, ('M', 'R'): 22} ; the six printed sizes: True
Reading (b), 60 and -60 counted as mixed:      {('F', 'L'): 14, ('F', 'M'): 22, ('F', 'R'): 17, ('M', 'L'): 12, ('M', 'M'): 12, ('M', 'R'): 21} ; the six printed sizes: False
Totals left, mixed, right (paper 27, 31, 40): (a) [27, 31, 40] ; (b) [26, 34, 38]
Authors' own label EHI_group agrees with (a) in 98 and with (b) in 95 of 98
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
from p import *
import re
new=[]
for c in NC:
    if (NC[c][1]!=OC[c][1]) or c=='supb-tfs-reduced-by-group':
        t=NC[c][1]+'\n'+NC[c][2]
        t=t.replace('partially_reproduced','P').replace('not_reproduced','N').replace('reproduced','R')
        t=re.sub(r'within tolerance ','within ',t); t=re.sub(r'\n +only .*','',t) if 'only peak changed' in t and False else t
        t=re.sub(r' {3,}','  ',t)
        new.append(f'## {c} {OC[c][0]} -> {NC[c][0]}\n{t}')
open('aff.txt','w').write('\n'.join(new)); print(len(new))
E
head -c 28000 $TMPDIR/w/aff.txt
```

```
36
## fig1-no-group-difference reproduced -> reproduced
  emotions X2=6.73 p_adj=0.718 V=0.13; faces X2=4.40 p_adj=0.718 V=0.00; words X2=6.82 p_adj=0.718 V=0.13
16 readings of the open details: {'R': 16}
  only rejection changed to literal: R; emotions X2=7.89 p_adj=0.499 V=0.17; faces X2=4.63 p_adj=0.499 V=0.00; words X2=7.35 p_adj=0.499 V=0.15
  only peak changed to local: R; emotions X2=8.46 p_adj=0.409 V=0.19; faces X2=4.53 p_adj=0.494 V=0.00; words X2=6.82 p_adj=0.479 V=0.13
  only trials changed to nontarget: R; emotions X2=4.91 p_adj=0.792 V=0.00; faces X2=5.33 p_adj=0.792 V=0.05; words X2=11.33 p_adj=0.129 V=0.25
  only emotional ERP changed to by_expression: R; emotions X2=5.93 p_adj=0.718 V=0.10; faces X2=4.40 p_adj=0.718 V=0.00; words X2=6.82 p_adj=0.718 V=0.13
five seeds (preprocessing and simulated p): ['R', 'R', 'R', 'R', 'R']
  emotions X2=8.50 p_adj=0.388 V=0.19; faces X2=4.53 p_adj=0.618 V=0.00; words X2=6.05 p_adj=0.618 V=0.10
  emotions X2=8.50 p_adj=0.385 V=0.19; faces X2=4.40 p_adj=0.511 V=0.00; words X2=6.97 p_adj=0.447 V=0.14
  emotions X2=6.48 p_adj=0.537 V=0.12; faces X2=4.66 p_adj=0.537 V=0.00; words X2=9.21 p_adj=0.302 V=0.21
  emotions X2=7.20 p_adj=0.641 V=0.15; faces X2=3.98 p_adj=0.748 V=0.00; words X2=5.49 p_adj=0.748 V=0.07
variant, scores of 60 and -60 mixed: R;  emotions X2=5.68 p_adj=0.648 V=0.08; faces X2=7.13 p_adj=0.648 V=0.15; words X2=7.01 p_adj=0.648 V=0.14
  16 readings with the variant: {'R': 16}
authors' own amplitudes (OSF): R with the paper's group sizes, R with the variant;  emotions X2=11.64 p_adj=0.132 V=0.26; faces X2=5.70 p_adj=0.347 V=0.08; words X2=8.06 p_adj=0.303 V=0.18

## fig1-emotional-faces-female-residuals not_reproduced -> not_reproduced
  quantity  paper  tolerance  measured  within
 typical, emotional faces, left-handed females  28.6  7.20  42.86  False
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/w/aff.txt
```

```
1.000, 1rFS/rTFS 1.000, 2rFS/rTFS 0.640
five seeds (preprocessing and simulated p): ['R', 'R', 'R', 'R', 'P']
  counts {'TFS': 11, '1rFS': 6, '2rFS': 3, 'rTFS': 1} X2=10.81 p=0.0126; p_adj TFS/1rFS 0.991, TFS/2rFS 0.289, TFS/rTFS 0.041, 1rFS/2rFS 0.999, 1rFS/rTFS 0.486, 2rFS/rTFS 0.999
  counts {'TFS': 12, '1rFS': 5, '2rFS': 3, 'rTFS': 1} X2=13.10 p=0.0038; p_adj TFS/1rFS 0.565, TFS/2rFS 0.178, TFS/rTFS 0.024, 1rFS/2rFS 1.000, 1rFS/rTFS 0.650, 2rFS/rTFS 1.000
  counts {'TFS': 11, '1rFS': 5, '2rFS': 4, 'rTFS': 1} X2=10.05 p=0.0166; p_adj TFS/1rFS 0.819, TFS/2rFS 0.573, TFS/rTFS 0.041, 1rFS/2rFS 1.000, 1rFS/rTFS 0.819, 2rFS/rTFS 0.819
  counts {'TFS': 11, '1rFS': 5, '2rFS': 3, 'rTFS': 2} X2=9.29 p=0.0260; p_adj TFS/1rFS 0.821, TFS/2rFS 0.291, TFS/rTFS 0.153, 1rFS/2rFS 1.000, 1rFS/rTFS 1.000, 2rFS/rTFS 1.000
variant, scores of 60 and -60 mixed: R;  counts {'TFS': 12, '1rFS': 3, '2rFS': 6, 'rTFS': 1} X2=12.55 p=0.0043; p_adj TFS/1rFS 0.186, TFS/2rFS 0.713, TFS/rTFS 0.016, 1rFS/2rFS 1.000, 1rFS/rTFS 1.000, 2rFS/rTFS 0.497
  16 readings with the variant: {'R': 15, 'N': 1}
authors' own amplitudes (OSF): R with the paper's group sizes, R with the variant;  counts {'TFS': 14, '1rFS': 2, '2rFS': 4, 'rTFS': 1} X2=20.33 p=0.0001; p_adj TFS/1rFS 0.026, TFS/2rFS 0.123, TFS/rTFS 0.004, 1rFS/2rFS 1.000, 1rFS/rTFS 1.000, 2rFS/rTFS 1.000

## table4-other-groups-no-pattern-difference reproduced -> reproduced
  ML [2, 5, 6, 0] X2=7.00 p=0.065; MM [1, 2, 5, 2] X2=3.60 p=0.436; FR [5, 6, 7, 0] X2=6.44 p=0.106; FL [4, 4, 4, 2] X2=0.86 p=0.901
16 readings of the open details: {'R': 13, 'N': 3}
  only rejection changed to literal: R; ML [2, 6, 5, 0] X2=7.00 p=0.065; MM [1, 2, 6, 1] X2=6.80 p=0.112; FR [6, 6, 6, 0] X2=6.00 p=0.131; FL [3, 5, 4, 2] X2=1.43 p=0.801
  only peak changed to local: R; ML [1, 6, 5, 1] X2=6.38 p=0.114; MM [1, 2, 5, 2] X2=3.60 p=0.436; FR [5, 6, 7, 0] X2=6.44 p=0.106; FL [4, 4, 4, 2] X2=0.86 p=0.901
  only trials changed to nontarget: R; ML [3, 5, 5, 0] X2=5.15 p=0.1
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
from p import *
import yaml
d=yaml.safe_load(open('old.yaml'))
print(set(tuple(o.keys()) for o in d['outcomes']))
for o in d['outcomes']:
    if len(o.get('deviations',[]))!=5 or not o['deviations'][-1].startswith('Scores'): print(o['claim'],[x[:60] for x in o.get('deviations',[])])
print(N['c031'][1])
E
python3 -c "
import yaml
d=yaml.safe_load(open('$TMPDIR/w/old.yaml'))
o=[o for o in d['outcomes'] if o['claim']=='link-osf-participants'][0];print(o)"; grep -rn "width" tools/*.py | grep -i yaml | head
```

```
{('claim', 'outcome', 'notebook', 'output', 'notes', 'assumed', 'deviations'), ('claim', 'outcome', 'blocked_by', 'notebook', 'output', 'notes'), ('claim', 'outcome', 'notebook', 'output', 'notes', 'assumed', 'seed_sensitive', 'deviations'), ('claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'assumed', 'seed_sensitive', 'deviations'), ('claim', 'outcome', 'notebook', 'output', 'notes', 'deviations'), ('claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'assumed', 'deviations')}
task-compliance []
fig1-typical-most-common ['Assumption. The cited study removed ICA components "semiauto', 'Epochs are repaired and rejected by autoreject local with at', 'The paper does not say whether target trials enter the ERP o']
fig2-tfs-most-common ['Assumption. The cited study removed ICA components "semiauto', 'Epochs are repaired and rejected by autoreject local with at', 'The paper does not say whether target trials enter the ERP o']
fig2-pattern-distribution ['Assumption. The cited study removed ICA components "semiauto', 'Epochs are repaired and rejected by autoreject local with at', 'The paper does not say whether target trials enter the ERP o']
fig2-crowding-common ['Assumption. The cited study removed ICA components "semiauto', 'Epochs are repaired and rejected by autoreject local with at', 'The paper does not say whether target trials enter the ERP o']
fig2-rtfs-not-rarest ['Assumption. The cited study removed ICA components "semiauto', 'Epochs are repaired and rejected by autoreject local with at', 'The paper does not say whether target trials enter the ERP o']
fig2-two-reversals-not-rarer ['Assumption. The cited study removed ICA components "semiauto', 'Epochs are repaired and rejected by autoreject local with at', 'The paper does not say whether target trials enter the ERP o']
disc-language-faces-same-hemisphere ['Assumption. The cited study removed ICA components "semiauto', 'Epochs are repaired and rejected by autoreject local with at', 'The pap
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit2.py <<'E'
P='entries/reinke-2026/'
def sub(f,*prs):
    s=open(P+f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(P+f,'w').write(s)
sub('segregation.py',
('- P1 90 to 130 ms, N1/N170','''- Handedness groups: [H]. The paper gives the cut-offs (above 60, between, below -60) and not the group of a
  score of exactly 60 or -60. The groups are the ones with the paper's printed sizes (Methods, Participants:
  40 right, 31 mixed and 27 left, by sex 18 and 22, 21 and 10, 14 and 13), which are those with 60 counted as
  right and -60 as left. The notebook forms them and shows both readings.
- P1 90 to 130 ms, N1/N170'''),
('def within(k4, rng):','''def exact_gof(k):
    """Exact p of the same statistic, over every way to share n people among the patterns. [W] asks for it
    beside a simulated p close to 0.05; it decides no outcome."""
    k = np.asarray(k, int)
    n, m = int(k.sum()), len(k)
    if n == 0:
        return 1.0
    g = np.stack(np.meshgrid(*[np.arange(n + 1)] * (m - 1), indexing="ij"), -1).reshape(-1, m - 1)
    g = g[g.sum(1) <= n]
    g = np.c_[g, n - g.sum(1)]
    lf = np.r_[0, np.cumsum(np.log(np.arange(1, n + 1)))]
    p = np.exp(lf[n] - lf[g].sum(1) - n * np.log(m))
    s = (g ** 2).sum(1)  # the statistic rises with the sum of squares
    return float(p[s >= (k ** 2).sum()].sum())


def within(k4, rng):'''))
sub('criteria.py',
('from segregation import (AGG, PAT4, PAT8, binom18, chi_gof, chi_ind, count_table, holm, patterns,\n                         six_label, stdres, typical, within)',
 'from segregation import (AGG, PAT4, PAT8, binom18, chi_gof, chi_ind, count_table, exact_gof, holm, patterns,\n                         six_label, stdres, typical, within)'),
('f"counts {k.to_dict()} X2={x2:.2f} p={p:.4f}"\n    return f','f"counts {k.to_dict()} X2={x2:.2f} p={p:.4f} (exact {exact_gof(k):.4f})"\n    return f'),
('X2={x2:.2f} p={p:.4f}; p_adj "','X2={x2:.2f} p={p:.4f} (exact {exact_gof(k):.4f}); p_adj "'),
('X2={x2:.2f} p={p:.3f}")','X2={x2:.2f} p={p:.3f} (exact {exact_gof(k):.3f})")'))
E
python3 $TMPDIR/w/edit2.py
cat > $TMPDIR/w/ex.py <<'E'
import sys,time; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, numpy as np
from scipy import stats
t=time.time()
for k in ([13,5,10,3],[13,6,12,3],[10,6,5,1],[10,5,5,1],[13,11,15,5],[21,15,17,1],[6,9,10,2],[15,12,12,1],[21,13,16,3],[13,13,16,3],[12,3,5,1],[2,5,6,0],[1,2,5,2],[5,6,7,0],[4,4,4,2]):
    x2=((np.array(k)-sum(k)/4)**2/(sum(k)/4)).sum()
    print(k,round(x2,2),'sim',round(S.chi_gof(k,np.random.default_rng(1),200000)[1],4),'exact',round(S.exact_gof(k),4),'asym',round(stats.chi2.sf(x2,3),4))
print(time.time()-t)
E
PYTHONDONTWRITEBYTECODE=1 executed/reinke-2026/.venv/bin/python $TMPDIR/w/ex.py
python3 - <<'E'
import yaml
s=open('attempts/reinke-2026-01.yaml').read();d=yaml.safe_load(s)
for w in (96,98,99,100,101,102,104): print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
print(max(map(len,s.split('\n'))))
E
```

```
[13, 5, 10, 3] 8.1 sim 0.0446 exact 0.0441 asym 0.0441
[13, 6, 12, 3] 8.12 sim 0.0448 exact 0.0444 asym 0.0436
[10, 6, 5, 1] 7.45 sim 0.0705 exact 0.0705 asym 0.0587
[10, 5, 5, 1] 7.76 sim 0.0505 exact 0.0501 asym 0.0512
[13, 11, 15, 5] 5.09 sim 0.1617 exact 0.1619 asym 0.1653
[21, 15, 17, 1] 16.81 sim 0.0007 exact 0.0007 asym 0.0008
[6, 9, 10, 2] 5.74 sim 0.1324 exact 0.1328 asym 0.1249
[15, 12, 12, 1] 11.4 sim 0.0099 exact 0.0098 asym 0.0097
[21, 13, 16, 3] 13.04 sim 0.0042 exact 0.0043 asym 0.0046
[13, 13, 16, 3] 8.6 sim 0.0354 exact 0.0353 asym 0.0351
[12, 3, 5, 1] 13.1 sim 0.0036 exact 0.0038 asym 0.0044
[2, 5, 6, 0] 7.0 sim 0.0666 exact 0.0662 asym 0.0719
[1, 2, 5, 2] 3.6 sim 0.432 exact 0.4312 asym 0.308
[5, 6, 7, 0] 6.44 sim 0.1059 exact 0.1056 asym 0.0919
[4, 4, 4, 2] 0.86 sim 0.9068 exact 0.906 asym 0.8358
0.7253966331481934
96 False
98 False
99 False
100 True
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/gen.py <<'E'
import json,os,re,sys,textwrap,subprocess,yaml
sys.path.insert(0,os.environ['TMPDIR']+'/w')
from p import *
import ast
OLD=yaml.safe_load(open(W+'old.yaml'))
oldo={o['claim']:o for o in OLD['outcomes']}
WD={'reproduced':'reproduced','partially_reproduced':'partially reproduced','not_reproduced':'not reproduced'}
exp={c['id']:c for c in yaml.safe_load(open('claims/reinke-2026.yaml'))['claims']}
AFF=[c for c in NC if NC[c][1]!=OC[c][1] or c=='supb-tfs-reduced-by-group']
assert len(AFF)==36
# all exact p needed
cs=set()
for c in AFF:
    for m in re.findall(r"\{'TFS': (\d+), '1rFS': (\d+), '2rFS': (\d+), 'rTFS': (\d+)\}",NC[c][1]+NC[c][2]): cs.add(tuple(map(int,m)))
    for m in re.findall(r"\[(\d+), (\d+), (\d+), (\d+)\] X2",NC[c][1]+NC[c][2]): cs.add(tuple(map(int,m)))
code="import sys,json;sys.dont_write_bytecode=True;sys.path.insert(0,'entries/reinke-2026');import segregation as S;print(json.dumps([[k,S.exact_gof(k)] for k in json.loads(sys.argv[1])]))"
EX={tuple(k):v for k,v in json.loads(subprocess.run(['executed/reinke-2026/.venv/bin/python','-c',code,json.dumps(sorted(cs))],capture_output=True,text=True,check=True).stdout)}
def num(x,nd=2): return f'{round(float(x),nd):g}'
def pretty(t):
    t=t.strip()
    t=re.sub(r"counts \{'TFS': (\d+), '1rFS': (\d+), '2rFS': (\d+), 'rTFS': (\d+)\} (X2=\S+) p=([\d.]+)",lambda m:f"counts TFS {m[1]}, 1rFS {m[2]}, 2rFS {m[3]}, rTFS {m[4]}, {m[5]} p={m[6]} (exact {EX[tuple(map(int,m.groups()[:4]))]:.4f})",t)
    t=re.sub(r"\[(\d+), (\d+), (\d+), (\d+)\] (X2=\S+) p=([\d.]+)",lambda m:f"[{m[1]}, {m[2]}, {m[3]}, {m[4]}] {m[5]} p={m[6]} (exact {EX[tuple(map(int,m.groups()[:4]))]:.3f})",t)
    t=t.replace('largest |residual|','largest absolute residual')
    t=re.sub(r"\('(\w+)', '(\w+)'\)",r'\1 \2',t)
    t=re.sub(r'p2p: ','p2p ',re.sub(r'mean: TFS','mean TFS',t))
    t=re.sub(r"\{([^}]*)\}",lambda m:m[1].replace("'",'').replace(': ',' '),t)
    t=t.replace("(rarest in ['L', 'M', 'R'])",'').strip()
    return t
def conds(t):
    m=re.search(r'conditions (\[[^\]]*\])',t)
    return ast.literal_eval(m[1]) if m else None
def rest(t):
    t=re.sub(r'values within tolerance \d+/\d+; conditions \[[^\]]*\](; )?','',t).strip()
    return pretty(t)
def cs_(k,n):
    if n==0: return ''
    if n==1: return 'The further condition of the criterion '+('holds.' if k else 'does not hold.')
    return f'{k} of the {n} further conditions of the criterion hold.'
def cap(s): return s[0].upper()+s[1:]
def read(d,o,var=False):
    d=ast.literal_eval(d)
    if len(d)==1: return 'all 16 readings of the open details give this outcome'
    items=sorted(d.items(),key=lambda x:-x[1])
    return 'of the 16 readings of the open details, it is '+', '.join(f'{WD[k]} under {v}' for k,v in items)
# comments, each backed by the outputs
COM={
'fig1-emotional-faces-female-residuals':"The two shares go in the direction of the paper (fewer typical in left- than in mixed-handed females) but both are nearer to the overall share.",
'fig1-faces-mixed-male-residual':"The residual of mixed-handed males is close to the limit of -2, and half of the readings put it or another group on the other side.",
'fig1-words-no-residual':"The largest residual, that of mixed-handed females, is 1.99, just inside the limit of 2, and 2.10 with scores of 60 mixed. The outcome turns on one participant with an EHI score of exactly 60 (sub-066). It is not robust to the preprocessing either. With the literal rejection rule or with non-target epochs only, a residual is beyond 2 (2.46 and 2.70).",
'fig1-words-typical-two-groups':"Mixed-handed females are above chance. Right-handed males have the share the paper gives, within tolerance, but the corrected p is above 0.05.",
'disc-atypical-majority-groups':"Atypical lateralization is in the majority in all four groups, as the paper says, but less so in left-handed females.",
'fig4-tfs-share-three-handedness':"Left-handers show TFS least often, as in the paper, but the residual does not reach -2.",
'table2-mixed-tfs-over-rtfs':"TFS against rTFS does not survive the correction. The omnibus p lies close to 0.05.",
'disc-right-handers-model-order':"Every share is within tolerance, but 1rFS and 2rFS are tied in right-handers, and the paper's order rests on one participant.",
'fig6-females-handedness-difference':"The effect of handedness among females is absent under every reading and seed. In the paper it has p = 0.036.",
'fig6-mixed-females-tfs':"Mixed-handed females show TFS more often than expected, as in the paper, but in a smaller share, and the residual of 1rFS does not reach -2.",
'fig6-males-2rfs-most-common':"In left-handed males 2rFS leads 1rFS by one participant (6 against 5), so the outcome is not robust to the readings.",
'table4-right-males-tfs-over-rtfs':"The omnibus test misses 0.05. TFS is ten times as frequent as rTFS (10 against 1), as in the paper (11 against 1), and one participant more or less decides the test. The outcome of the first run, partially reproduced, rested on a simulated p of 0.0497 whose exact value is 0.0501.",
'table4-other-groups-no-pattern-difference':"No left-handed male shows rTFS, as the paper says.",
'fig7-males-2rfs-left-crowding':"One right- or mixed-handed male shows another 2rFS pattern, where the paper has none.",
'fig7-females-2rfs-left-crowding':"The rare patterns rest on one or two participants. Emotional faces and language reversed also occurs once in mixed-handed females, which is the condition that fails.",
'fig7-females-eight-patterns-difference':"The test passes the threshold under some readings of the open details (with the literal rejection rule, p = 0.0242) and not under the main one.",
'supa-p1-mixed-females-emotional-faces':"The share is just outside its tolerance (77.13 is the lower bound), and the corrected p is above 0.05 in the main reading and under every seed.",
'supa-p1-males-all-right':"The three shares are within tolerance and go in the direction of the paper, but only the residual of right-handers passes 2, and it does so narrowly.",
'supb-tfs-reduced-by-group':"With peak-to-peak TFS is more frequent than in the main analysis in one group, which is why the criterion does not hold in full.",
}
TAIL="Open question for the paper's authors: which ICA components were removed by hand, how peaks were corrected, and which trials entered the ERP (see the methods finding)."
DEV="Scores of exactly 60 and -60 (sub-042, sub-061, sub-066) are in the right and left groups, reading (a) of the claims file's [H]. The Methods give no group for them (\"above 60\", \"between – 60 and + 60\", \"below −60\"), and only this reading gives the six printed group sizes (Methods, Participants, \"40 were right-handed (18 females and 22 males), 31 were mixed-handed (21 females and 10 males), and 27 were left-handed (14 females and 13 males)\"). The other reading, both mixed, is shown as a variant."
def build(c):
    o,main,after=NC[c]; oo=OC[c][0]
    lines=main.split('\n'); i16=[i for i,l in enumerate(lines) if l.startswith('16 readings')][0]
    txt=lines[i16-1].strip(); S=[]; meas=None
    if exp[c].get('expected'):
        rows=lines[1:i16-1]; meas=[]; parts=[]; k=0
        for r,e in zip(rows,exp[c]['expected'],strict=True):
            v,w=r.split()[-2:]; meas.append(float(v)); k+=w=='True'
            parts.append(f"{e['quantity']} {num(v)} (paper {num(e['value'])}{'' if w=='True' else ', outside'})")
        S.append(f"{k} of {len(rows)} values {'is' if len(rows)==1 else 'are'} within tolerance. In percent, "+'; '.join(parts)+'.')
    r=rest(txt)
    if r: S.append(cap(r)+'.')
    cd=conds(txt)
    if cd: S.append(cs_(sum(cd),len(cd)))
    if c in COM: S.append(COM[c])
    rd=lines[i16].split(':',1)[1].strip(); s=read(rd,o)
    S.append(cap(s)+('.' if s.startswith('all') else ', and the main reading decides.'))
    j=[i for i,l in enumerate(lines) if l.startswith('five seeds')][0]
    seeds=ast.literal_eval(lines[j].split(':',1)[1].strip())
    rng=lines[j+1].split(':',1)[1].strip() if j+1<len(lines) and 'range of each value' in lines[j+1] else ''
    rng=f" (ranges {rng.replace('; ',', ')})" if rng else ''
    sens=len(set(seeds))>1
    S.append((f"By seed the outcome is {', '.join(WD[x] for x in seeds)}" if sens else 'All five seeds agree')+rng+'.')
    a=after.split('\n'); v=a[0].split(':',1)[1].strip(); vo,vt=v.split(';',1); vt=vt.strip()
    assert vo==oo,(c,vo,oo)
    vs=''
    if vt.startswith('['): vs=' (values '+', '.join(num(x,1) for x in ast.literal_eval(vt[:vt.index(']')+1]))+')'
    else: vs=', '+pretty(vt)
    vr=read(a[1].split(':',1)[1].strip(),vo)
    S.append(f"With scores of exactly 60 and -60 mixed, the variant, it is {WD[vo]}{vs}, and {vr.replace('all 16 readings of the open details give this outcome','so it is under all 16 readings').replace('of the 16 readings of the open details, it is ','under the 16 readings it is ')}.")
    q=a[2]; m=re.match(r"authors' own amplitudes \(OSF\): (\w+) with the paper's group sizes, (\w+) with the variant",q); assert m[1]=='reproduced'
    S.append(f"On the authors' own amplitudes it is reproduced, and {WD[m[2]]} with the variant."
             if m[2]!='reproduced' else "On the authors' own amplitudes it is reproduced, and so it is with the variant.")
    if o!='reproduced': S.append('So the difference comes from the preprocessing, and not from the later steps.')
    ch=f"The first run put scores of exactly 60 and -60 in the mixed group, as the claims file then asked, and the outcome was {WD[oo]}. The reader's answer changed the claims file to the paper's printed group sizes, and the outcome "
    S.append(ch+(f"is now {WD[o]}." if o!=oo else "stays the same."))
    os_=oldo[c].get('seed_sensitive',False)
    if os_!=sens: S.append('It no longer depends on the seed.' if os_ else 'It now depends on the seed.')
    return o,meas,' '.join(S),sens
if __name__=='__main__':
    res={c:build(c) for c in AFF}
    # record
    for r in OLD['outcomes']:
        c=r['claim']
        if c not in AFF: continue
        o,meas,t,sens=res[c]
        r['outcome']=o; r['notes']=t+' '+TAIL
        if meas: assert 'measured' in r; r['measured']=[round(x,2) for x in meas]
        r['deviations'][-1]=DEV
        if sens and 'seed_sensitive' not in r:
            items=list(r.items()); i=[k for k,_ in items].index('assumed')+1; items.insert(i,('seed_sensitive',True)); r.clear(); r.update(items)
        if not sens: r.pop('seed_sensitive',None)
    f=[x for x in OLD['findings'] if x.get('output')=='finding-ehi-boundary'][0]
    f['kind']='methods_unavailable'
    f['statement']="Question for the paper's authors. Were EHI scores of exactly 60 counted as right-handed and of exactly -60 as left-handed? The Methods class scores above 60 as right-handed, below -60 as left-handed and those between as mixed, and do not say where these scores go. The printed group sizes (females 14, 21, 18 and males 13, 10, 22) come out only when the three participants with such scores (sub-042, sub-061, sub-066) are in the left and right groups, as the authors' label EHI_group has them, and this attempt takes them so. With the three counted as mixed, 10 of the 56 tested claims come out differently on the authors' own amplitudes, the difference among females included (p above 0.05)."
    s=yaml.safe_dump(OLD,sort_keys=False,width=100,allow_unicode=True)
    open('attempts/reinke-2026-01.yaml','w').write(s)
    # notebook
    P='entries/reinke-2026/reproduce_reinke_2026.ipynb'
    n=json.load(open(P)); C=n['cells']
    put=lambda c,s:c.__setitem__('source',s.splitlines(True))
    for i,c in enumerate(C):
        tg=(c['metadata'].get('tags') or [''])[0]
        if tg.startswith('claim:') and tg[6:] in AFF:
            o,_,t,_=res[tg[6:]]
            assert ''.join(C[i+1]['source']).startswith('**Result')
            put(C[i+1],textwrap.fill(f'**Result: {WD[o]}.** {t}',110,break_long_words=False,break_on_hyphens=False))
    def table():
        L=['| Claim | Outcome | With scores of 60 and -60 mixed (first run) | On the authors\' amplitudes |','|---|---|---|---|']
        for r in OLD['outcomes']:
            c=r['claim']
            if c=='task-compliance': L.append(f'| {c} | blocked, data missing | | |')
            elif c=='link-osf-participants': L.append(f'| {c} | reproduced | | |')
            else: L.append(f"| {c} | {WD[r['outcome']]} | {WD[OC[c][0]] if c in AFF else 'same'} | reproduced |")
        return '\n'.join(L)
    T=table()
    from collections import Counter
    cnt=Counter(r['outcome'] for r in OLD['outcomes'] if r['claim'] not in('task-compliance','link-osf-participants')); print(cnt)
    assert (cnt['reproduced'],cnt['partially_reproduced'],cnt['not_reproduced'])==(35,16,5)
    s=''.join(C[202]['source']) if '--src' not in sys.argv else ''
    a=s.index('| Claim | Outcome'); b=s.index('Of the 56 tested findings'); e=s.index('**What this says.**')
    s=s[:a]+T+'''

Of the 56 tested findings of the paper, 35 are reproduced, 16 partially and 5 not. With scores of exactly 60 and -60
mixed, the rule of the first run, these are 31, 19 and 6. On the authors' own amplitudes all 56 are reproduced, and with
those scores mixed 46, 6 and 4. One claim is blocked, and the added link claim is reproduced.

**What the reader's answer changed.** The handedness groups now have the paper's printed sizes, in the 36 claims that use
three groups. Six outcomes changed: fig1-words-no-residual (from not reproduced to reproduced), fig4-rtfs-least-common,
fig6-males-2rfs-most-common and supa-p1-right-handers-right (from partially reproduced to reproduced),
supa-p1-males-all-right (from not to partially reproduced) and table4-right-males-tfs-over-rtfs (from partially to not
reproduced).

'''+s[e:]
    x='''The claims file's handedness rule puts three participants with scores
of exactly 60 or -60 in the mixed group, against the paper's group sizes.'''
    assert x in s
    s=s.replace(x,'''Three participants with scores of exactly 60 or
-60, for whom the paper names no group, are placed so that the groups have its printed sizes.''')
    put(C[202],s)
    raw=json.dumps(n,indent=1,ensure_ascii=False)+'\n'
    open(P,'w').write(raw)
    r=open(W+'old_entry/README.md').read()
    a=r.index('| Claim | Outcome'); b=r.index('**Checks made on the data.**')
    r=r[:a]+T+'\n\n'+r[b:]
    x="Of 56 tested findings, 31 are reproduced, 19 partially and 6 not. All 56 are reproduced from the authors' own\namplitudes with the paper's group sizes."
    assert x in r
    r=r.replace(x,'''Of 56 tested findings, 35 are reproduced, 16 partially and 5 not. All 56 are reproduced from the authors' own
amplitudes. The paper does not say in which handedness group a score of exactly 60 or -60 belongs. The groups here have
its printed sizes (40 right, 31 mixed, 27 left). The first run of this attempt counted those scores as mixed, which gave
31, 19 and 6, and a reader's answer (`questions/reinke-2026.yaml`) changed the rule.''')
    open('entries/reinke-2026/README.md','w').write(r)
    for c in AFF: print('\n##',c,oldo[c]['outcome'] if 0 else OC[c][0],'->',res[c][0]); print(res[c][2])
E
python3 $TMPDIR/w/gen.py > $TMPDIR/w/gen.txt && head -c 27000 $TMPDIR/w/gen.txt
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/w/gen.txt; tail -c1 $TMPDIR/w/old_entry/reproduce_reinke_2026.ipynb | xxd
```

```
Counter({'reproduced': 35, 'partially_reproduced': 16, 'not_reproduced': 5})

## fig1-no-group-difference reproduced -> reproduced
Emotions X2=6.73 p_adj=0.718 V=0.13; faces X2=4.40 p_adj=0.718 V=0.00; words X2=6.82 p_adj=0.718 V=0.13. All 16 readings of the open details give this outcome. All five seeds agree. With scores of exactly 60 and -60 mixed, the variant, it is reproduced, emotions X2=5.68 p_adj=0.648 V=0.08; faces X2=7.13 p_adj=0.648 V=0.15; words X2=7.01 p_adj=0.648 V=0.14, and so it is under all 16 readings. On the authors' own amplitudes it is reproduced, and so it is with the variant. The first run put scores of exactly 60 and -60 in the mixed group, as the claims file then asked, and the outcome was reproduced. The reader's answer changed the claims file to the paper's printed group sizes, and the outcome stays the same.

## fig1-emotional-faces-female-residuals not_reproduced -> not_reproduced
0 of 2 values are within tolerance. In percent, typical, emotional faces, left-handed females 42.86 (paper 28.6, outside); typical, emotional faces, mixed-handed females 66.67 (paper 76.2, outside). Residuals FL -1.08, FM 1.10. 0 of the 2 further conditions of the criterion hold. The two shares go in the direction of the paper (fewer typical in left- than in mixed-handed females) but both are nearer to the overall share. Of the 16 readings of the open details, it is not reproduced under 14, partially reproduced under 2, and the main reading decides. By seed the outcome is not reproduced, partially reproduced, partially reproduced, partially reproduced, partially reproduced (ranges 42.9 to 42.9, 66.7 to 76.2). With scores of exactly 60 and -60 mixed, the variant, it is not reproduced (values 42.9, 63.6), and under the 16 readings it is not reproduced under 14, partially reproduced under 2. On the authors' own amplitudes it is reproduced, and partially reproduced with the variant. So the difference comes from the preprocessing, and not from the later steps. The f
[... 66 more lines not kept]
```

```
e to the paper's printed group sizes, and the outcome stays the same. It now depends on the seed.

## fig7-language-reversal-most-common-1rfs reproduced -> reproduced
6 of 6 values are within tolerance. In percent, language reversed, right-handed males 9.09 (paper 9.1); language reversed, mixed-handed males 20 (paper 20); language reversed, left-handed males 23.08 (paper 23.1); language reversed, right-handed females 22.22 (paper 27); language reversed, mixed-handed females 0 (paper 4.8); language reversed, left-handed females 14.29 (paper 7.1). M language 7, faces 2, emotional 4; F language 6, faces 2, emotional 5. 2 of the 2 further conditions of the criterion hold. Of the 16 readings of the open details, it is reproduced under 9, partially reproduced under 7, and the main reading decides. By seed the outcome is reproduced, reproduced, partially reproduced, partially reproduced, partially reproduced (ranges 4.5 to 9.1, 20.0 to 20.0, 23.1 to 23.1, 16.7 to 22.2, 0.0 to 4.8, 14.3 to 21.4). With scores of exactly 60 and -60 mixed, the variant, it is reproduced (values 9.5, 16.7, 25, 23.5, 0, 14.3), and under the 16 readings it is partially reproduced under 11, reproduced under 5. On the authors' own amplitudes it is reproduced, and so it is with the variant. The first run put scores of exactly 60 and -60 in the mixed group, as the claims file then asked, and the outcome was reproduced. The reader's answer changed the claims file to the paper's printed group sizes, and the outcome stays the same.

## fig7-males-eight-patterns-no-difference reproduced -> reproduced
X2=18.26 p=0.1766 V=0.21; largest absolute residual 2.40; residual of TFS in right-handers 2.40. Of the 16 readings of the open details, it is reproduced under 15, not reproduced under 1, and the main reading decides. All five seeds agree. With scores of exactly 60 and -60 mixed, the variant, it is reproduced, X2=17.98 p=0.1884 V=0.21; largest absolute residual 2.59; residual of TFS in right-handers 2.59, and
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('gen.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("The residual of mixed-handed males is close to the limit of -2, and half of the readings put it or another group on the other side.","The residual of mixed-handed males is close to the limit of -2, and under half of the readings one of the two residual conditions fails.")
r("as the paper says, but less so in left-handed females.","as the paper says, but with a smaller share in left-handed females than the paper gives.")
r("""S.append(f"{k} of {len(rows)} values {'is' if len(rows)==1 else 'are'} within tolerance. In percent, \"""","""S.append((f"{k} of {len(rows)} values are within tolerance." if len(rows)>1 else 'The value is within tolerance.' if k else 'The value is outside its tolerance.')+" In percent, \"""")
r("vs=' (values '+","vs=(' (values ' if ',' in vt[:vt.index(']')] else ' (value ')+")
r("s=''.join(C[202]['source']) if '--src' not in sys.argv else ''","s=''.join(json.load(open(W+'old_entry/reproduce_reinke_2026.ipynb'))['cells'][202]['source'])")
open('gen.py','w').write(s)
E
cd - >/dev/null; python3 $TMPDIR/w/gen.py > $TMPDIR/w/gen.txt && grep -n "The value\|(value " $TMPDIR/w/gen.txt | cut -c1-200
python3 - <<'E'
import json
n=json.load(open('entries/reinke-2026/reproduce_reinke_2026.ipynb'))
s=''.join(n['cells'][202]['source']); print(s[s.index('Of the 56'):])
t='\n'.join(''.join(c['source']) for c in n['cells'])
import re
for w in ("paper's group sizes","claims file's rule","reader is asked"," rather ","—"): print(w,t.count(w), open('attempts/reinke-2026-01.yaml').read().replace('\n    ',' ').count(w), open('entries/reinke-2026/README.md').read().count(w))
E
git diff --stat; sed -n 1,25p entries/reinke-2026/README.md; python tools/entry.py check entries/reinke-2026; date -u
```

```
10:The value is within tolerance. In percent, typical, faces, mixed-handed males 30 (paper 30). Residuals FL 0.34, FM 0.68, FR 0.09, ML 0.11, MM -2.06, MR 0.37. 2 of the 2 further conditions of the cr
91:The value is outside its tolerance. In percent, right-lateralized P1, emotional faces, mixed-handed females 76.19 (paper 85.7, outside). P_adj 0.3991; 0 other tests below 0.05, smallest 0.078 at fa
Of the 56 tested findings of the paper, 35 are reproduced, 16 partially and 5 not. With scores of exactly 60 and -60
mixed, the rule of the first run, these are 31, 19 and 6. On the authors' own amplitudes all 56 are reproduced, and with
those scores mixed 46, 6 and 4. One claim is blocked, and the added link claim is reproduced.

**What the reader's answer changed.** The handedness groups now have the paper's printed sizes, in the 36 claims that use
three groups. Six outcomes changed: fig1-words-no-residual (from not reproduced to reproduced), fig4-rtfs-least-common,
fig6-males-2rfs-most-common and supa-p1-right-handers-right (from partially reproduced to reproduced),
supa-p1-males-all-right (from not to partially reproduced) and table4-right-males-tfs-over-rtfs (from partially to not
reproduced).

**What this says.** The printed results follow exactly from the authors' table of amplitudes. From the raw
recordings the overall picture returns: typical segregation is the most common pattern, crowding in one
hemisphere is second and third, and rTFS is the rarest of the four aggregated patterns in right-handers. The
results on small groups of sex and handedness (10 to 22 people) often do not, because moving one or two
participants changes a share by 5 to 10 points or a p-value across 0.05.

**Differences from the paper's method.** The recordings were preprocessed again. Ocular components were chosen
automatically and peaks taken as extreme samples, where the authors did both semi-automatically. The EHI
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/smoke.py <<'E'
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'entries/reinke-2026')
import criteria as C, numpy as np, pandas as pd
r=np.random.default_rng(0);n=98
D=pd.DataFrame({k:r.random(n)<.6 for k in "Wm Fp Ep Wp Fm Em W1 F1 E1".split()})
D['sex']=r.choice(list('FM'),n);D['g3']=r.choice(list('LMR'),n);D['g2']=r.choice(list('LR'),n)
for k,f in C.CRITERIA.items():
    o=f(D,np.random.default_rng(1)); 
    if 'exact' in o[2]: print(k,o[2][:110])
print(len(C.CRITERIA),'criteria ran')
E
executed/reinke-2026/.venv/bin/python $TMPDIR/w/smoke.py && python tools/entry.py lock entries/reinke-2026 2>&1 | tail -1 && python tools/entry.py all entries/reinke-2026 2>&1 | tail -5; cat executed/reinke-2026/result.json; date -u
```

```
table1-left-no-pattern-difference counts {'TFS': 7, '1rFS': 20, '2rFS': 22, 'rTFS': 3} X2=20.46 p=0.0001 (exact 0.0002)
table2-left-no-pattern-difference counts {'TFS': 4, '1rFS': 12, '2rFS': 13, 'rTFS': 1} X2=14.00 p=0.0023 (exact 0.0028)
table1-right-rtfs-rarer counts {'TFS': 7, '1rFS': 19, '2rFS': 15, 'rTFS': 5} X2=11.39 p=0.0097 (exact 0.0092); p_adj TFS/1rFS 0.149, T
table2-right-rtfs-rarer counts {'TFS': 6, '1rFS': 14, '2rFS': 17, 'rTFS': 2} X2=14.85 p=0.0014 (exact 0.0020); p_adj TFS/1rFS 0.342, T
table2-mixed-tfs-over-rtfs counts {'TFS': 4, '1rFS': 13, '2rFS': 7, 'rTFS': 5} X2=6.72 p=0.0818 (exact 0.0845); p_adj TFS/1rFS 0.297, TFS
table3-females-pattern-difference counts {'TFS': 7, '1rFS': 13, '2rFS': 18, 'rTFS': 4} X2=11.14 p=0.0105 (exact 0.0109); p_adj TFS/1rFS 0.779, T
table3-males-pattern-difference counts {'TFS': 7, '1rFS': 26, '2rFS': 19, 'rTFS': 4} X2=22.71 p=0.0001 (exact 0.0000); p_adj TFS/1rFS 0.010, T
table4-right-males-tfs-over-rtfs counts {'TFS': 2, '1rFS': 8, '2rFS': 9, 'rTFS': 1} X2=10.00 p=0.0199 (exact 0.0211); p_adj TFS/1rFS 0.322, TFS
table4-mixed-females-tfs-over-rtfs counts {'TFS': 1, '1rFS': 3, '2rFS': 3, 'rTFS': 3} X2=1.20 p=0.8570 (exact 0.8558); p_adj TFS/1rFS 1.000, TFS/
table4-other-groups-no-pattern-difference ML [2, 8, 6, 1] X2=7.71 p=0.057 (exact 0.060); MM [3, 10, 4, 2] X2=8.16 p=0.046 (exact 0.045); FR [4, 6, 8, 1]
56 criteria ran
wrote reinke-2026/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-reinke-2026 in executed/reinke-2026/.venv/share/jupyter/kernels/registry-reinke-2026
0 error(s)
pass  reproduce_reinke_2026.ipynb  (1664 s)
{
 "entry": "reinke-2026",
 "python": "3.13",
 "results": [
  {
[... 8 more lines not kept]
```

**Agent**

The final run passed. Next I'm checking that its outputs match what the conclusions and record say, then building the handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/reinke-2026 & python tools/entry.py check entries/reinke-2026 & wait
python3 - <<'E'
import json,os,re,yaml
W=os.environ['TMPDIR']+'/w/'
def outs(f):
    n=json.load(open(f)); return {c['id']:(c['metadata'].get('tags'),''.join(''.join(o.get('text',[])) for o in c['outputs'])) for c in n['cells'] if c['cell_type']=='code'}
A,B=outs(W+'new_exec.ipynb'),outs('executed/reinke-2026/reproduce_reinke_2026.ipynb')
st=lambda s:re.sub(r' \(exact [\d.]+\)','',s)
print('cells differing apart from exact p:',[k for k in A if st(A[k][1])!=st(B[k][1])])
n=json.load(open('executed/reinke-2026/reproduce_reinke_2026.ipynb'))['cells']
rec=yaml.safe_load(open('attempts/reinke-2026-01.yaml')); R={o['claim']:o for o in rec['outcomes']}
ab={'reproduced':'reproduced','partially reproduced':'partially_reproduced','not reproduced':'not_reproduced'}
bad=0
for i,c in enumerate(n):
    t=(c['metadata'].get('tags') or [''])[0]
    if t.startswith('claim:') and 'link' not in t:
        k=t[6:];o=''.join(''.join(x.get('text',[])) for x in c['outputs'])
        out=o.split(':')[1].split('(')[0].strip(); md=''.join(n[i+1]['source'])
        lab=ab[re.match(r'\*\*Result: (.*?)\.\*\*',md)[1]]
        seeds=re.search(r'five seeds.*?: \[(.*)\]',o)[1].split(', ')
        note=' '.join(R[k]['notes'].split()); body=' '.join(md.split('**',2)[2].split())
        ok=out==lab==R[k]['outcome'] and (len(set(seeds))>1)==bool(R[k].get('seed_sensitive')) and note.startswith(body)
        ex=set(re.findall(r'exact ([\d.]+)',md))-set(re.findall(r'exact ([\d.]+)',o))
        if not ok or ex: bad+=1; print('MISMATCH',k,out,lab,R[k]['outcome'],ex, note.startswith(body))
print('mismatches',bad)
from collections import Counter
print(Counter(o['outcome'] for o in rec['outcomes']),len(rec['outcomes']), 'claims in file',len(yaml.safe_load(open('claims/reinke-2026.yaml'))['claims']))
print(sum(bool(o.get('seed_sensitive')) for o in rec['outcomes']),'seed sensitive')
E
git status --short -- entries attempts claims questions papers; ls executed/reinke-2026/handover; date -u
```

```
0 error(s)
wrote executed/reinke-2026/handover
cells differing apart from exact p: ['c016', 'c203']
mismatches 0
Counter({'reproduced': 36, 'partially_reproduced': 16, 'not_reproduced': 5, 'blocked': 1}) 58 claims in file 58
24 seed sensitive
 M attempts/reinke-2026-01.yaml
 M entries/reinke-2026/README.md
 M entries/reinke-2026/criteria.py
 M entries/reinke-2026/reproduce_reinke_2026.ipynb
 M entries/reinke-2026/segregation.py
criteria.py
reinke-2026.yaml
reproduce_reinke_2026.ipynb
segregation.py
Wed Dec 30 18:19:27 UTC 2026
```

**Agent**

The claims file's answered question changed the handedness grouping, and 6 of the 36 claims that use it now have a different outcome. The entry is locked, passes its check and ran cleanly (28 minutes), and the handover package is built. I have not verified my own work, and nothing is committed or pushed.

## The question and its answer
**Question (one, asked on `fig4-tfs-share-three-handedness`):** should Edinburgh Handedness Inventory scores of exactly 60 count as right-handed and exactly -60 as left-handed, not as mixed?

**Answer:** the claims file was changed. The groups are now the ones that match the paper's six printed sizes, and the other reading is shown as a variant.

The notebook now shows the counts the reader asked for, in the cell `finding-ehi-boundary`. The answer moves three participants: sub-042 (-60), sub-061 (60) and sub-066 (60).

| Reading | Left / mixed / right | Matches all six printed sizes |
|---|---|---|
| 60 is right, -60 is left (now used) | 27 / 31 / 40 | yes |
| both mixed (first run) | 26 / 34 / 38 | no |

## Overall counts

| 56 tested findings | Reproduced | Partial | Not |
|---|---|---|---|
| Now | 35 | 16 | 5 |
| First run | 31 | 19 | 6 |

- `task-compliance` is still blocked (`data_missing`), and the added link claim is still reproduced.
- On the authors' own amplitudes, all 56 are reproduced with the new grouping.

## Outcomes that changed

| Claim | Earlier | Now | Why |
|---|---|---|---|
| `fig1-words-no-residual` | not reproduced | reproduced | Largest residual is 1.99 (was 2.10; limit 2). |
| `fig4-rtfs-least-common` | partial | reproduced | Two reversals in left-handers is 37.0% (was 34.6%; paper 40.7%). |
| `fig6-males-2rfs-most-common` | partial | reproduced | Two reversals now leads in left-handed males, 6 to 5; it was tied. |
| `supa-p1-right-handers-right` | partial | reproduced | All six values are within tolerance (was five). |
| `supa-p1-males-all-right` | not reproduced | partial | All three shares are within tolerance (was none), but only one of three residuals passes. |
| `table4-right-males-tfs-over-rtfs` | partial | not reproduced | p = 0.070 (was 0.0497). |

These changes are fragile:
- **Three of the four newly reproduced claims:** `fig1-words-no-residual`, `fig6-males-2rfs-most-common` and `supa-p1-right-handers-right` hold under only 4 to 6 of the 16 preprocessing readings.
- **`fig4-rtfs-least-common`:** it holds under 7 of 16.
- **`table4-right-males-tfs-over-rtfs`:** three of its five seeds give reproduced, so it is marked `seed_sensitive`.

## Affected claims with the same outcome (earlier = now)
- **Reproduced (15):**
  - Figure 1: `fig1-no-group-difference`, `fig1-faces-mixed-male-residual`, `fig1-no-other-group-above-chance`
  - Figure 4 and Table 2: `fig4-three-handedness-no-difference`, `table2-left-no-pattern-difference`, `table2-right-rtfs-rarer`
  - Figure 6 and Table 4: `fig6-males-handedness-no-difference`, `fig6-males-tfs-by-handedness`, `table4-mixed-females-tfs-over-rtfs`, `table4-other-groups-no-pattern-difference`
  - Figure 7: `fig7-language-reversal-most-common-1rfs`, `fig7-males-eight-patterns-no-difference`
  - Supplements: `supa-p1-handedness-no-difference`, `supb-p2p-words-no-lateralization`, `supb-mean-faces-reversal`, `supb-mean-mixed-males-unchanged`
- **Partially reproduced (10):** `fig1-words-typical-two-groups`, `disc-atypical-majority-groups`, `fig4-tfs-share-three-handedness`, `table2-mixed-tfs-over-rtfs`, `disc-right-handers-model-order`, `fig6-mixed-females-tfs`, `fig7-males-2rfs-left-crowding`, `fig7-females-2rfs-left-crowding`, `fig7-females-eight-patterns-residuals`, `supb-tfs-reduced-by-group`
- **Not reproduced (4):** `fig1-emotional-faces-female-residuals`, `fig6-females-handedness-difference`, `fig7-females-eight-patterns-difference`, `supa-p1-mixed-females-emotional-faces`

The 20 tested findings that do not use three handedness groups gave identical results.

## Other changes to the record
- **Notes:** each of the 36 affected claims now says what the answer changed, with its earlier outcome.
- **Exact p-values:** I added these beside the simulated ones in the within-group tests. The claims file asks for them near 0.05, and my first run had left them out. They decide no outcome.
- **Finding on the ±60 scores:** it is now a question for the paper's authors (`methods_unavailable`), not an inconsistency in the paper.

## End of run

37 turns, 60 minutes, $2.92 at API prices, result: success.
