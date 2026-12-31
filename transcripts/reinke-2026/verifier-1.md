# reinke-2026 · verifier-1 · run 52812020937

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '/dev/null' | head -80; wc -c paper/* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in $(find . -name '*claims*' -type f; find . -name '*.py' -type f); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (45.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a13dd3cc-e9c9-4a8f-b745-ed80b8571cc3/tool-results/b3nu3g802.txt

Preview (first 2KB):
=== ./segregation.py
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
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "segregation.py"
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
[... 358 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "criteria.py"
}
```

```
1	"""The criteria of claims/reinke-2026.yaml as code, one function per tested claim.
2	
3	Each function takes the participants' classes (segregation.classes) and a generator, and returns the
4	outcome the criterion gives, the values in the order of `expected`, and a line of details. Keeping them
5	as functions lets the notebook apply the same criterion under every reading of the open details.
6	EXPECTED holds the paper's values and tolerances, copied from the claims file. They are only compared
7	with what is measured.
8	"""
9	import numpy as np
10	import pandas as pd
11	
12	from segregation import (AGG, PAT4, PAT8, binom18, chi_gof, chi_ind, count_table, exact_gof, holm, patterns,
13	                         six_label, stdres, typical, within)
14	
15	EXPECTED = {
16	    "task-compliance": [
17	        ('median errors, words task', 2, 0.2),
18	        ('median errors, faces and emotional faces tasks', 1, 0.1),
19	    ],
20	    "fig1-typical-most-common": [
[... 688 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 45000 reinke-2026.yaml
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a13dd3cc-e9c9-4a8f-b745-ed80b8571cc3/tool-results/bw3smfcps.txt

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
tail -c +45001 reinke-2026.yaml
```

```
<persisted-output>
Output too large (41.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a13dd3cc-e9c9-4a8f-b745-ed80b8571cc3/tool-results/b74motfnu.txt

Preview (first 2KB):
Hemispheric segregation by sex, paragraph 2; Table 3
  quote: A similar pattern was also observed in males ( X 2 = 8.78, p = 0.032), however, only the comparison
    between 2rFS and rTFS survived correction for multiple comparisons ( p adj = 0.027)
  statistics:
  - about: all four patterns
    test: chi-square test between patterns within the group, Monte Carlo p
    statistic: X2 = 8.78
    p: 0.032
    n: 45 males
  - about: 2rFS against rTFS
    test: pairwise chi-square test
    p: 0.027
    corrected: Holm
  criterion: Patterns from [M] and [P]. Tests [W] in males. Reproduced when the omnibus p is below 0.05,
    2rFS is more frequent than rTFS at corrected p below 0.05, and no other pair has corrected p below
    0.05. Partially reproduced when the omnibus test holds and the pairs come out otherwise.
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "reinke-2026.yaml",
 "limit": 560
}
```

```
1	# Claims for the Reinke 2026 paper "Hemispheric segregation is evident in early perception, not
2	# just higher cognition", Frontiers in Psychology (2026), 1879495, on OPENNEURO:ds007172.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-30, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by PubMed Central (PMC13627375, JATS
7	# flattened to paper/10.3389-fpsyg.2026.1879495.txt), with Methods, Results, Tables 1 to 5 and
8	# legends, and both supplements: Supplement A (Data_Sheet_1.docx, the P1 analysis) and Supplement B
9	# (Data_Sheet_2.docx, other amplitude measures), text and figures. No PDF was supplied, so main
10	# Figures 1 to 7 were not seen. Nothing rests on them alone. Figures 2 to 7 are printed as numbers in
11	# the text and Tables 1 to 5; the emotional faces and faces rows of Figure 1 are repeated in
12	# Supplementary Figure 1 of Supplement B, and its words row in Supplementary Figure 4 there.
13	# Quotes from the supplements are in the two .docx files, not in the .txt. To check them, extract the
14	# text of each .docx and give it to tools/claims_check.py after the paper's text.
15	# The dataset's page on OpenNeuro could not be reached from this run; what it holds is taken from
16	# the paper's own Dataset section.
17	#
18	# Code read: the paper links no code for its own analysis. The OSF project it links for the
19	# preprocessed data (osf.io/g74vq) has a folder 00_Code with one file,
20	# Statistical_Analyses_EEG_Asymmetries.R (version 1, 2025-02-27, md5
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l reinke-2026.yaml; python3 - <<'E'
import json,os
nb=json.load(open('reproduce_reinke_2026.ipynb'))
o=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']} {c.get('id','')} {c.get('metadata')}\n"+''.join(c['source'])+"\n")
    for u in c.get('outputs',[]):
        if u['output_type']=='stream': o.write('--OUT--\n'+''.join(u['text']))
        elif u['output_type']=='error': o.write('ERR '+str(u))
        else:
            d=u['data']; o.write('--OUT-- '+str(list(d))+'\n'+''.join(d.get('text/plain','')) )
o.close()
E
wc $TMPDIR/nb.txt; echo $TMPDIR
```

```
1663 reinke-2026.yaml
  2249  22125 186540 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Bash**

```bash
sed -n 560,1000p reinke-2026.yaml
```

```
statement: Among right-handers (EHI above zero) the patterns differ in frequency, because rTFS is
    rarer than 1rFS, 2rFS and TFS, which do not differ from each other.
  source: Results, Hemispheric segregation by handedness (left and right), paragraph 2; Table 1
  quote: Right-handers, on the other hand, showed significant differences between the patterns ( X 2
    = 18.74, p < 0.001). Post-hoc tests showed that this difference was most likely driven by the difference
    between rTFS and 1rFS ( p adj = 0.004), 2rFS ( p adj = 0.002), and typical ( p adj < 0.001). No
    differences between typical, 1rFS, and 2rFS were found
  statistics:
  - about: all four patterns
    test: chi-square test between patterns within the group, Monte Carlo p
    statistic: X2 = 18.74
    p: 0.001
    p_relation: <
    n: 54 right-handers
  - about: rTFS against 1rFS
    test: pairwise chi-square test
    p: 0.004
    corrected: Holm
  - about: rTFS against 2rFS
    test: pairwise chi-square test
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1340p reinke-2026.yaml
```

```
females or left-handed females. No left-handed male shows rTFS.
  source: Results, Hemispheric segregation by sex and handedness, paragraph 2; Table 4
  quote: For left-handed males ( X 2 = 7.00, p = 0.068) and mixed-handed males ( X 2 = 3.60, p =0.434)
    no significant differences were found, even though it is noticeable that no left-handed male showed
    the rTFS pattern. For the females, no differences in segregation patterns were found for right-handers
    ( X 2 = 6.44, p = 0.108) and left-handers ( X 2 = 1.43, p = 0.819)
  statistics:
  - about: left-handed males
    test: chi-square test between patterns within the group, Monte Carlo p
    statistic: X2 = 7.00
    p: 0.068
    n: 13 participants
  - about: mixed-handed males
    test: chi-square test between patterns within the group, Monte Carlo p
    statistic: X2 = 3.60
    p: 0.434
    n: 10 participants
  - about: right-handed females
    test: chi-square test between patterns within the group, Monte Carlo p
    statistic: X2 = 6.44
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1340,1663p reinke-2026.yaml
```

```
- id: supa-p1-males-all-right
  statement: Among males, the P1 is larger on the right in all three tasks more often than expected
    in right-handers (50%) and less often in left-handers (7.7%), and mixed-handers show the all-left
    pattern more often than expected (40.0%).
  source: Supplement A, Hemispheric Segregation by Sex and Handedness, paragraph 1; Supplementary Figure
    3
  quote: residual analysis for the male participants suggest a higher than expected proportion of “all
    left” P1 patterns (40.0%; RSM=2.42) for mixed-handed males, a higher than expected proportion of
    “all right” patterns (50%, RSM=2.68) for right-handed males, and a lower than expected “all right”
    pattern (7.7%, RSM=-2.16) in left-handed males
  expected:
  - quantity: P1 all left, mixed-handed males
    value: 40.0
    tolerance: 10.0
    unit: '%'
  - quantity: P1 all right, right-handed males
    value: 50
    tolerance: 5.0
    unit: '%'
  - quantity: P1 all right, left-handed males
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
##### [0] markdown c000 {}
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

[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#####' $TMPDIR/nb.txt; awk '{ if (length($0)>3000) print NR, length($0)}' $TMPDIR/nb.txt
```

```
2:##### [0] markdown c000 {}
86:##### [1] markdown c001 {}
110:##### [2] code c002 {'execution': {'iopub.execute_input': '2026-12-30T18:22:55.634434Z', 'iopub.status.busy': '2026-12-30T18:22:55.634334Z', 'iopub.status.idle': '2026-12-30T18:23:12.886790Z', 'shell.execute_reply': '2026-12-30T18:23:12.886357Z'}}
147:##### [3] markdown c003 {}
150:##### [4] code c004 {'execution': {'iopub.execute_input': '2026-12-30T18:23:12.888391Z', 'iopub.status.busy': '2026-12-30T18:23:12.888253Z', 'iopub.status.idle': '2026-12-30T18:23:12.948287Z', 'shell.execute_reply': '2026-12-30T18:23:12.947805Z'}, 'tags': ['sanity']}
180:##### [5] code c005 {'execution': {'iopub.execute_input': '2026-12-30T18:23:12.949426Z', 'iopub.status.busy': '2026-12-30T18:23:12.949313Z', 'iopub.status.idle': '2026-12-30T18:23:12.956716Z', 'shell.execute_reply': '2026-12-30T18:23:12.956217Z'}, 'tags': ['sanity']}
198:##### [6] markdown c006 {}
201:##### [7] code c007 {'execution': {'iopub.execute_input': '2026-12-30T18:23:12.957726Z', 'iopub.status.busy': '2026-12-30T18:23:12.957613Z', 'iopub.status.idle': '2026-12-30T18:23:12.974376Z', 'shell.execute_reply': '2026-12-30T18:23:12.973887Z'}, 'tags': ['finding-ehi-boundary']}
228:##### [8] code c008 {'execution': {'iopub.execute_input': '2026-12-30T18:23:12.975349Z', 'iopub.status.busy': '2026-12-30T18:23:12.975253Z', 'iopub.status.idle': '2026-12-30T18:23:12.979064Z', 'shell.execute_reply': '2026-12-30T18:23:12.978604Z'}, 'tags': ['finding-no-ehi']}
239:##### [9] code c009 {'execution': {'iopub.execute_input': '2026-12-30T18:23:12.980182Z', 'iopub.status.busy': '2026-12-30T18:23:12.980069Z', 'iopub.status.idle': '2026-12-30T18:23:17.627020Z', 'shell.execute_reply': '2026-12-30T18:23:17.626487Z'}, 'tags': ['finding-no-responses']}
260:##### [10] code c010 {'execution': {'iopub.execute_input': '2026-12-30T18:23:17.628034Z', 'iopub.status.busy': '2026-12-30T18:23:17.627931Z', 'iopub.status.idle': '2026-12-30T18:23:30.853496Z', 'shell.execute_reply': '2026-12-3
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 374,900p $TMPDIR/nb.txt | grep -v "^##### .*code"
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a13dd3cc-e9c9-4a8f-b745-ed80b8571cc3/tool-results/b3duwgosm.txt

Preview (first 2KB):
RULES, PEAKS, TRIALS, AVGS = ("pipeline", "literal"), ("extreme", "local"), ("all", "nontarget"), ("pooled", "by_expression")
MAIN = ("pipeline", "extreme", "all", "pooled")
amp_t = amp[amp.avg != "count"]
wide = {k: g.pivot(index="sub", columns="channel", values="value")
        for k, g in amp_t.groupby(["seed", "rule", "task", "measure", "trials", "avg"])}


def classes_for(reading=MAIN, k=0, people=people):
    rule, peak, trials, avg = reading
    return S.classes(people, lambda t, m, tr, a: wide[(k, rule, t, m, tr, a)], peak, trials, avg)


CLASSES = {(r, 0): classes_for(r) for r in itertools.product(RULES, PEAKS, TRIALS, AVGS)}
CLASSES |= {(MAIN, k): classes_for(MAIN, k) for k in range(1, 5)}
# The variant of the handedness groups, reading (b) of [H]: scores of exactly 60 and -60 are mixed.
as_mixed = lambda D: D.assign(g3=people.g3_mixed.reindex(D.index))
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 885,1400p $TMPDIR/nb.txt | grep -v "^##### .*code" | cut -c1-1200
```

```
<persisted-output>
Output too large (36.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a13dd3cc-e9c9-4a8f-b745-ed80b8571cc3/tool-results/b7ndyhfux.txt

Preview (first 2KB):
##### [49] markdown c058 {}
### fig2-tfs-most-common

> Typical functional segregation (language left, faces and emotional faces right) is the most common of the eight patterns, in 36.7% of participants.

Results, Patterns of hemispheric segregation, paragraph 1; Figure 2. Criterion: see `criteria.py` and claims/reinke-2026.yaml.

show("fig2-tfs-most-common")
--OUT--
fig2-tfs-most-common: reproduced  (raw recordings, main reading, groups of the paper's sizes)
             quantity  paper  tolerance  measured  within
participants with TFS   36.7       3.67     34.69    True
   values within tolerance 1/1; conditions [True]
16 readings of the open details: {'reproduced': 10, 'partially_reproduced': 6}
   only rejection changed to literal: partially_reproduced; [32.7]
   only peak changed to local: partially_reproduced; [31.6]
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1400,1830p $TMPDIR/nb.txt | grep -v "^##### .*code"| cut -c1-1200
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a13dd3cc-e9c9-4a8f-b745-ed80b8571cc3/tool-results/baquwbvid.txt

Preview (first 2KB):
variant, scores of 60 and -60 mixed: partially_reproduced; [39.5, 28.9, 28.9, 2.6] values within tolerance 4/4; conditions [False, True]; whole sample TFS 34.7%, 1rFS 26.5%, 2rFS 32.7%, rTFS 6.1%
   16 readings with the variant: {'partially_reproduced': 12, 'reproduced': 4}
authors' own amplitudes (OSF): reproduced with the paper's group sizes, partially_reproduced with the variant; [40.0, 30.0, 27.5, 2.5] values within tolerance 4/4; conditions [True, True]; whole sample TFS 36.7%, 1rFS 25.5%, 2rFS 31.6%, rTFS 6.1%

##### [87] markdown c115 {}
### fig5-sex-no-difference

> Females and males do not differ in their segregation patterns.

Results, Hemispheric segregation by sex, paragraph 1; Figure 5; Table 3. Criterion: see `criteria.py` and claims/reinke-2026.yaml.

show("fig5-sex-no-difference")
--OUT--
fig5-sex-no-difference: reproduced  (raw recordings, main reading, groups of the paper's sizes)
   X2=1.24 p=0.7631 V=0.00; largest |residual| 1.11
16 readings of the open details: {'reproduced': 16}
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1830,2249p $TMPDIR/nb.txt | grep -v "^##### .*code"| cut -c1-1200
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a13dd3cc-e9c9-4a8f-b745-ed80b8571cc3/tool-results/bx3l1atuf.txt

Preview (first 2KB):
authors' own amplitudes (OSF): reproduced with the paper's group sizes, reproduced with the variant; [9.1, 20.0, 23.1, 27.8, 4.8, 7.1] values within tolerance 6/6; conditions [True, True]; M {'language': 7, 'faces': 1, 'emotional': 4}; F {'language': 7, 'faces': 1, 'emotional': 5}

##### [117] markdown c160 {}
### fig7-males-eight-patterns-no-difference

> Across all eight patterns, left-, mixed- and right-handed males do not differ.

Results, Hemispheric segregation by handedness and sex across all patterns, paragraph 2; Figure 7; Table 5. Criterion: see `criteria.py` and claims/reinke-2026.yaml.

show("fig7-males-eight-patterns-no-difference")
--OUT--
fig7-males-eight-patterns-no-difference: reproduced  (raw recordings, main reading, groups of the paper's sizes)
   X2=18.26 p=0.1766 V=0.21; largest |residual| 2.40; residual of TFS in right-handers 2.40
--OUT--
16 readings of the open details: {'reproduced': 15, 'not_reproduced': 1}
   only rejection changed to literal: reproduced; X2=17.07 p=0.1247 V=0.24; largest |residual| 2.48; residual of TFS in right-handers 2.40
[... 11 more lines not kept]
```

**Agent**

The code, claims file and data checks are read. The authors' own OSF amplitudes reproduce the paper's values for the claims I've seen so far. Next I'm going through each claim's output.

**Agent calls Bash**

```bash
sed -n 405,668p $TMPDIR/nb.txt | grep -v "^##### .*code" | cut -c1-900 | head -c 29000
```

```
other reading of the handedness groups, and the authors' own amplitudes."""
    o, v, txt = test(cid, CLASSES[(MAIN, 0)])
    print(f"{cid}: {o}  (raw recordings, main reading, groups of the paper's sizes)")
    if v:
        t = pd.DataFrame([(q, e, tol, m, abs(m - e) <= tol + 1e-9) for (q, e, tol), m in zip(C.EXPECTED[cid], v)],
                         columns=["quantity", "paper", "tolerance", "measured", "within"])
        print(t.round(2).to_string(index=False))
    print("  ", txt)
    r = {rd: test(cid, CLASSES[(rd, 0)]) for rd in itertools.product(RULES, PEAKS, TRIALS, AVGS)}
    print("16 readings of the open details:", dict(Counter(x[0] for x in r.values())))
    names = ("rejection", "peak", "trials", "emotional ERP")
    for i, n in enumerate(names):
        alt = tuple(x if j != i else [y for y in (RULES, PEAKS, TRIALS, AVGS)[i] if y != x][0] for j, x in enumerate(MAIN))
        print(f"   only {n} changed to {alt[i]}: {r[alt][0]}; {np.round(r[alt][1], 1).tolist() or r[alt][2]}")
    s = [test(cid, CLASSES[(MAIN, k)], k) for k in range(5)]
    print("five seeds (preprocessing and simulated p):", [x[0] for x in s])
    if v:
        a = np.array([x[1] for x in s])
        print("   range of each value:", "; ".join(f"{lo:.1f} to {hi:.1f}" for lo, hi in zip(a.min(0), a.max(0))))
    else:
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
import re,sys,os
t=open(os.environ['TMPDIR']+'/nb.txt').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
for l in t[a:b]:
    if re.match(r'(##### .*code|>|--OUT|show\(|$|Results, |Discussion, |Supplement [AB], |variant,|   16 readings with)',l): continue
    print(l[:700])
E
python3 $TMPDIR/f.py 652 1100 | head -c 29500
```

```
### task-compliance
Methods, EEG tasks.
Not tested. Blocked, `data_missing`: errors need the presses of the space bar, and no event or marker file holds a response (cell `finding-no-responses`). The authors' OSF table has no error counts either.
##### [33] markdown c034 {}
### fig1-typical-most-common
fig1-typical-most-common: reproduced  (raw recordings, main reading, groups of the paper's sizes)
                                    quantity  paper  tolerance  measured  within
typical lateralization, emotional faces task   55.1       5.51     56.12    True
          typical lateralization, faces task   63.3       6.33     60.20    True
          typical lateralization, words task   74.5       7.45     73.47    True
   values within tolerance 3/3; conditions [True]
16 readings of the open details: {'reproduced': 16}
   only rejection changed to literal: reproduced; [57.1, 58.2, 74.5]
   only peak changed to local: reproduced; [53.1, 60.2, 73.5]
   only trials changed to nontarget: reproduced; [58.2, 61.2, 78.6]
   only emotional ERP changed to by_expression: reproduced; [57.1, 60.2, 73.5]
five seeds (preprocessing and simulated p): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
   range of each value: 56.1 to 59.2; 59.2 to 60.2; 73.5 to 75.5
authors' own amplitudes (OSF): reproduced with the paper's group sizes, reproduced with the variant; [55.1, 63.3, 74.5] values within tolerance 3/3; conditions [True]
##### [35] markdown c037 {}
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/f.py 1100 1500 | head -c 29500
```

```
fig3-two-handedness-no-difference: reproduced  (raw recordings, main reading, groups of the paper's sizes)
   X2=4.31 p=0.2379 V=0.12; largest |residual| 1.95
16 readings of the open details: {'reproduced': 15, 'partially_reproduced': 1}
   only rejection changed to literal: reproduced; X2=2.36 p=0.5258 V=0.00; largest |residual| 1.46
   only peak changed to local: partially_reproduced; X2=6.79 p=0.0794 V=0.20; largest |residual| 2.25
   only trials changed to nontarget: reproduced; X2=2.38 p=0.5184 V=0.00; largest |residual| 1.46
   only emotional ERP changed to by_expression: reproduced; X2=4.20 p=0.2569 V=0.11; largest |residual| 1.95
five seeds (preprocessing and simulated p): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'partially_reproduced']
   X2=2.61 p=0.4733 V=0.00; largest |residual| 1.33
   X2=3.76 p=0.3048 V=0.09; largest |residual| 1.62
   X2=4.92 p=0.1868 V=0.14; largest |residual| 1.95
   X2=7.26 p=0.0636 V=0.21; largest |residual| 2.25
authors' own amplitudes (OSF): reproduced with the paper's group sizes, reproduced with the variant;  X2=4.87 p=0.1907 V=0.14; largest |residual| 1.95
##### [67] markdown c085 {}
### fig3-tfs-share-two-handedness
fig3-tfs-share-two-handedness: reproduced  (raw recordings, main reading, groups of the paper's sizes)
                          quantity  paper  tolerance  measured  within
  TFS, right-handers (EHI above 0)   42.6       4.26     38.89    True
TFS, left-handers (EHI 0 or below)   29.5       2.95     29.55    True
   values within tolerance 2/2; conditions [True]
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/f.py 1500 1920 | head -c 29800
```

```
16 readings of the open details: {'reproduced': 4, 'partially_reproduced': 10, 'not_reproduced': 2}
   only rejection changed to literal: reproduced; counts {'TFS': 13, '1rFS': 14, '2rFS': 15, 'rTFS': 3} X2=8.24 p=0.0392 (exact 0.0418); p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.087, 1rFS/2rFS 1.000, 1rFS/rTFS 0.053, 2rFS/rTFS 0.046
   only peak changed to local: not_reproduced; counts {'TFS': 12, '1rFS': 15, '2rFS': 14, 'rTFS': 4} X2=6.64 p=0.0838 (exact 0.0892); p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.317, 1rFS/2rFS 1.000, 1rFS/rTFS 0.101, 2rFS/rTFS 0.148
   only trials changed to nontarget: partially_reproduced; counts {'TFS': 16, '1rFS': 13, '2rFS': 14, 'rTFS': 2} X2=10.56 p=0.0134 (exact 0.0137); p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.007, 1rFS/2rFS 1.000, 1rFS/rTFS 0.022, 2rFS/rTFS 0.019
   only emotional ERP changed to by_expression: reproduced; counts {'TFS': 13, '1rFS': 13, '2rFS': 16, 'rTFS': 3} X2=8.60 p=0.0327 (exact 0.0353); p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.094, 1rFS/2rFS 1.000, 1rFS/rTFS 0.094, 2rFS/rTFS 0.026
five seeds (preprocessing and simulated p): ['reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
   counts {'TFS': 16, '1rFS': 10, '2rFS': 16, 'rTFS': 3} X2=10.20 p=0.0143 (exact 0.0165); p_adj TFS/1rFS 0.972, TFS/2rFS 1.000, TFS/rTFS 0.028, 1rFS/2rFS 0.972, 1rFS/rTFS 0.368, 2rFS/rTFS 0.028
   counts {'TFS': 15, '1rFS': 10, '2rFS': 18, 'rTFS': 2} X2=13.04 p=0.0051 (exact 0.0042); p_adj TFS/1rFS 0.849, TFS/2rFS 0.849, TFS/rTFS 0.012, 1rFS/2rFS 0.569, 1rFS/rTFS 0.132, 2rFS/rTFS 0.003
   counts {'TFS': 15, '1rFS': 10, '2rFS': 17, 'rTFS': 3} X2=10.38 p=0.0124 (exact 0.0146); p_adj TFS/1rFS 0.861, TFS/2rFS 0.862, TFS/rTFS 0.033, 1rFS/2rFS 0.736, 1rFS/rTFS 0.380, 2rFS/rTFS 0.010
   counts {'TFS': 16, '1rFS': 9, '2rFS': 17, 'rTFS': 3} X2=11.44 p=0.0110 (exact 0.0097); p_adj TFS/1rFS 0.577, TFS/2rFS 1.000, TFS/rTFS 0.024, 1rFS/2rFS 0.577, 1rFS/rTFS 0.577, 2
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/f.py 1920 2249 | head -c 29800
```

```
### supa-p1-right-handers-right
supa-p1-right-handers-right: reproduced  (raw recordings, main reading, groups of the paper's sizes)
                                                   quantity  paper  tolerance  measured  within
right-lateralized P1, emotional faces, right-handed females   83.3       8.33     83.33    True
          right-lateralized P1, faces, right-handed females   83.3       8.33     83.33    True
          right-lateralized P1, words, right-handed females   66.7       6.67     61.11    True
  right-lateralized P1, emotional faces, right-handed males   77.3       7.73     72.73    True
            right-lateralized P1, faces, right-handed males   81.8       8.18     81.82    True
            right-lateralized P1, words, right-handed males   59.1       5.91     59.09    True
   values within tolerance 6/6; conditions [True, True, True]
16 readings of the open details: {'reproduced': 4, 'partially_reproduced': 12}
   only rejection changed to literal: partially_reproduced; [83.3, 88.9, 66.7, 68.2, 77.3, 59.1]
   only peak changed to local: reproduced; [83.3, 83.3, 61.1, 72.7, 81.8, 59.1]
   only trials changed to nontarget: partially_reproduced; [83.3, 88.9, 55.6, 72.7, 86.4, 54.5]
   only emotional ERP changed to by_expression: reproduced; [83.3, 83.3, 61.1, 72.7, 81.8, 59.1]
five seeds (preprocessing and simulated p): ['reproduced', 'reproduced', 'reproduced', 'partially_reproduced', 'reproduced']
   range of each value: 83.3 to 88.9; 83.3 to 83.3; 61.1 to 66.7; 68.2 to 72.7; 77.3 to 81.8; 59.1 to 59.1
authors' own amplitudes (OSF): reproduced with the paper's group sizes, reproduced with the variant; [83.3, 83.3, 66.7, 77.3, 81.8, 59.1] values within tolerance 6/6; conditions [True, True, True]
##### [125] markdown c172 {}
### supa-p1-mixed-females-emotional-faces
[... 172 more lines not kept]
```

**Agent**

The per-claim outputs are read. Now I'm testing the statistics functions against the paper's printed tables, checking the quotes against the paper, and querying the archive.

**Agent calls Bash**

```bash
cd  sed -n 1,400p paper/*.txt | grep -n -i -E "exclud|valid epochs|peak|OSF|preprocess|EHI|Holm|Monte|binomial|Residual|200|median of|semi|target|trial" | cut -c1-900 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -I - <<'E'
import re,zipfile,html,importlib.util as u
print({m:bool(u.find_spec(m)) for m in("mne","scipy","numpy","pandas","yaml","autoreject","requests")})
norm=lambda s:re.sub(r'[\W_]+','',s.lower())
T=open('paper/10.3389-fpsyg.2026.1879495.txt').read()
for i in(1,2):
    x=zipfile.ZipFile(f'paper/10.3389-fpsyg.2026.1879495.supp-Data_Sheet_{i}.docx').read('word/document.xml').decode()
    s=html.unescape(re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',x))); T+=s
    open(f'/tmp/claude-1001/supp{i}.txt','w').write(s)
N=norm(T)
import yaml
y=yaml.safe_load(open('reinke-2026.yaml'))
print(len(y['claims']))
for c in y['claims']:
    for q in re.split(r'\.\.\.',c.get('quote','')):
        if norm(q) and norm(q) not in N: print(c['id'],'MISSING:',q[:200])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  curl -sS -m 200 -X POST https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ dataset(id:\"ds007172\"){ snapshots{tag} } snapshot(datasetId: \"ds007172\", tag: \"1.0.0\") { files(recursive: true) { filename size id directory urls } } }"}' -o $TMPDIR/files.json; ls -la $TMPDIR/files.json; head -c 300 $TMPDIR/files.json
python3 -I - <<'E'
import json,re
from collections import Counter
d=json.load(open('/tmp/claude-1001/files.json'))['data'];print(d['dataset'])
f=[x for x in d['snapshot']['files'] if not x['directory']];print(len(f))
print(Counter(re.sub(r'sub-\d+','sub',x['filename']) for x in f).most_common(80))
json.dump({x['filename']:x['urls'][0] for x in f},open('/tmp/claude-1001/urls.json','w'))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ev.py <<'E'
import json,urllib.request,re
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
U=json.load(open('/tmp/claude-1001/urls.json'))
def g(f):
    for i in range(4):
        try: return urllib.request.urlopen(U[f],timeout=60).read().decode('utf-8-sig','replace')
        except Exception as e: err=e
    raise err
print(g('README')[:9000]); print(g('CHANGES')); print(g('participants.json')[:1500])
print(g('sub-001/eeg/sub-001_task-words_events.json')[:2500])
print(g('sub-001/eeg/sub-001_task-words_events.tsv')[:900])
print(g('sub-001/eeg/sub-001_task-words_eeg.vmrk')[:1500])
fs=[f for f in U if re.search(r'task-(words|faces|emotions)_events.tsv',f)]
with ThreadPoolExecutor(12) as e: T=dict(zip(fs,e.map(g,fs)))
c=Counter();tt=Counter();per=Counter()
for f,t in T.items():
    L=[x.split('\t') for x in t.strip().splitlines()]; h=L[0]; v=h.index('value'); k=h.index('trial_type')
    n=0
    for r in L[1:]:
        c[r[v]]+=1; tt[r[k]]+=1
        if float(r[v])>=9999: n+=1
    per[n]+=1
print(c);print(tt.most_common(40));print('per-file >=9999',per)
E
python3 -I $TMPDIR/ev.py
```

**Agent calls Bash**

```bash
cd  sed -n 57,79p paper/*.txt | cut -c1-4500; grep -n -i "table 5\|Table 5" paper/*.txt | head; sed -n 280,420p paper/*.txt | cut -c1-300
```

**Agent calls Bash**

```bash
cat $TMPDIR/supp1.txt $TMPDIR/supp2.txt | grep -v '^$' | cut -c1-2500; pip --version; pip download numpy 2>&1 | tail -1; ls /usr/lib/python3/dist-packages | head -40; which R uv conda
```

```
References BIDS
---------------
Appelhoff, S., Sanderson, M., Brooks, T., Vliet, M., Quentin, R., Holdgraf, C., Chaumon, M., Mikulan, E., Tavabi, K., Höchenberger, R., Welke, D., Brunner, C., Rockhill, A., Larson, E., Gramfort, A. and Jas, M. (2019). MNE-BIDS: Organizing electrophysiological data into the BIDS format and facilitating their analysis. Journal of Open Source Software 4: (1896).https://doi.org/10.21105/joss.01896

Pernet, C. R., Appelhoff, S., Gorgolewski, K. J., Flandin, G., Phillips, C., Delorme, A., Oostenveld, R. (2019). EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. Scientific Data, 6, 103.https://doi.org/10.1038/s41597-019-0104-8



References Dataset
------------------
Reinke, P., Deneke, L., & Ocklenburg, S. (2025). Hemispheric asymmetries in the EEG: Is there an association between N1 lateralization and alpha asymmetry?. Laterality, 1–50. Advance online publication. https://doi.org/10.1080/1357650X.2025.2591660


Dataset description 
-----------------------------
The dataset comprises 100 participants (53 females, 46 males, 1 diverse individual). 27 of the females were right-handed, the rest was non-right-hand dominant. Of the males 24 were right-handed, while the rest was non-right-hand dominant. The mean age of the participants was 25.6 [4.91SD] years. All participants reported normal or 2 corrected-to-normal vision, had no unilateral sensory or motor deficits, no history of mental illnesses 3 or neurologic disorders, and were currently not taking any medication.

All participants started with a resting state (RS) of approximately eight minutes, where periods of open and closed eyes were included (each period was 63seconds, leading to 4.2 minutes of open eyes and 4.2 minutes of closed eyes resting state). After the RS each participant completed four tasks in a randomized order. Each task was constructed in the same way: The participants were instructed verbally as well as in written form directly before
[... 183 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
Exit code 1

Supplement A: Calculations for P1
Patterns of Hemispheric Asymmetry across Tasks 
As the P1 is one of the earliest components associated with early cognition, we investigated lateralization and segregation patterns of the mean P1 amplitude exploratorily. 
To assess if most participants show the either left- or rightward P1 lateralization, we investigated each of the tasks separately (see Supplementary Figure 1). It can be observed that across all tasks, right-handers show an overall right-lateralized P1, especially during the faces and emotions task. The binomial test however suggests, that only mixed-handed females during the emotions task (85.7% right-lateralized; p.adj=.027) show significantly more right- than leftward lateralization. No other group showed such a pattern during any of the tasks, suggesting that leftward and rightward lateralization do not differ within each task and group.
Supplementary Figure  SEQ Figure \* ARABIC 1. Hemispheric functional lateralization of the mean P1 amplitude for left-, mixed-, and right-handed females (left) and males (right).
Patterns of Hemispheric Segregation 
Across all participants different patterns of hemispheric segregation emerged. Supplementary Figure 2 shows the distribution across all participants. A pattern where all P1 amplitudes are larger over the right hemisphere is the most common pattern (39.8%), followed by a pattern where the P1 amplitude is larger over the right for faces and emotions, but larger over the left for words (23.5%). Importantly: this pattern of left-hemispheric lanuage and right-hemispheric emotions and faces is the expected typical pattern for the N1/N170 amplitudes, which was shown in 36.7% of participants. A pattern of all left P1 amplitudes is shown by 12.2% of participants, and 10.2% show a pattern where the P1 amplitude is larger over the left for faces and emotions, but larger over the right for words. All other patters occure with decreasing frequency (5.1% of words and
[... 71 more lines not kept]
```

**Agent**

No response markers exist, so the block holds. Next I'm running the helper statistics on Table 5's printed counts, and trying the cited preprint for the preprocessing quotes.

**Agent calls Bash**

```bash
cd  ls -la *.whl 2>/dev/null; rm -f numpy-*.whl; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy pandas scipy 2>&1 | tail -1
sed -n '/fine-grained segregation pattern/,$p' paper/*.txt | grep -v '^$' | sed -n 1,75p | tr '\n' '|'
mkdir -p $TMPDIR/pp; cd $TMPDIR/pp; curl -sSL -m 60 "https://api.osf.io/v2/preprints/mvpwj_v4/?embed=primary_file" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)['data'];print(d['attributes']['title'],d['attributes']['date_published']);print(d['embeds']['primary_file']['data']['links'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/pp; for u in "https://osf.io/download/mvpwj_v4/" "https://osf.io/preprints/psyarxiv/mvpwj_v4/download" "https://api.osf.io/v2/preprints/mvpwj_v4/"; do curl -sSL -m 60 -o p.bin -w "%{http_code} %{content_type} %{size_download}\n" "$u"; file p.bin; head -c 200 p.bin | strings | head -3; [ "$(head -c4 p.bin)" = "%PDF" ] && break; done; which pdftotext
```

```
Exit code 1
200 application/octet-stream 1976109
p.bin: PDF document, version 1.7, 57 page(s)
%PDF-1.7
1 0 obj
<</Type/Catalog/Pages 2 0 R/Lang(en) /StructTreeRoot 199 0 R/MarkInfo<</Marked true>>/Metadata 1362 0 R/ViewerPreferences 1363 0 R>>
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'E'
import sys,types,json
for m in("mne","requests"):
    x=types.ModuleType(m); x.set_log_level=lambda *a:None; sys.modules[m]=x
sys.path.insert(0,'
import numpy as np,pandas as pd, segregation as S, criteria as C
from scipy import stats
# columns: TFS, language, faces, emotional, faces+emotional, faces+language, emotional+language, rTFS
T={('F','L'):[3,1,0,3,3,0,2,2],('M','L'):[2,3,0,2,4,1,1,0],('F','M'):[14,1,1,0,4,0,0,1],('M','M'):[1,2,0,0,5,0,0,2],('F','R'):[5,5,0,2,5,1,0,0],('M','R'):[11,2,1,2,5,0,0,1]}
inv={v:k for k,v in S.PATS.items()}
cols=['TFS','language','faces','emotional','faces+emotional','faces+language','emotional+language','rTFS']
r=[]
for (s,g),k in T.items():
    for c,n in zip(cols,k):
        w,f,e=[x=='R' for x in inv[c]]
        r+=[dict(sex=s,g3=g,Wm=w,Fp=f,Ep=e)]*n
D=pd.DataFrame(r); print(len(D))
rng=lambda:np.random.default_rng(1)
need=lambda n:C.CRITERIA[n](D,rng())
for n in C.CRITERIA:
    if n.startswith(('sup',)) or 'two-hand' in n or n.startswith('table1'): continue
    o,v,t=need(n); print(o,n,np.round(v,1).tolist() if v else '',t[:230])
# independent checks
a=np.array([[14,2,4,1],[3,4,5,2],[5,7,6,0]]);x=S.chi_ind(a,rng(),100000);c=stats.chi2_contingency(a,correction=False)
print('chi_ind',x,c.statistic)
print('holm',S.holm([.01,.04,.03,.5]))
print('size of sim test under null', np.mean([S.chi_ind(np.random.default_rng(i).multinomial(1,np.ones(4)/4,(3,20)).sum(1),np.random.default_rng(i+9999),500)['p']<.05 for i in range(1000)]))
t=np.arange(-150,401)/500; y=np.zeros((1,551)); y[0,np.isclose(t,.11)]=5; y[0,np.isclose(t,.17)]=-3
print('p2p',{k:np.round(v,3) for k,v in S.measures(y,t).items()})
am=pd.DataFrame({'O1':[0,-2],'P3':[0,-2],'P7':[0,-2],'O2':[-1,0],'P4':[-1,0],'P8':[-1,0]});print('right neg',S.right_side(am).tolist(),S.right_side(am,True).tolist())
import yaml
y=yaml.safe_load(open('reinke-2026.yaml')) if True else 0
bad=0
for c in y['claims']:
    e=[(q['quantity'],float(q['value']),float(q['tolerance'])) for q in c.get('expected',[])]
    m=[(a,float(b),float(t)) for a,b,t in C.EXPECTED.get(c['id'],[])]
    if e!=m: bad+=1; print('EXPECTED differs',c['id'],e,m)
print('expected mismatches',bad,'claims',len(y['claims']),'criteria',len(C.CRITERIA), {c['id'] for c in y['claims']}-set(C.CRITERIA))
E
$TMPDIR/v/bin/pip -q install pyyaml 2>&1 | grep -v notice; $TMPDIR/v/bin/python $TMPDIR/t.py
python3 -I - <<'E'
# outcome table & stability
import re
t=open('/tmp/claude-1001/nb.txt').read()
m=re.findall(r'\n([\w-]+): (\w+)  \(raw recordings.*?16 readings of the open details: (\{.*?\})\n.*?five seeds .*?: (\[.*?\])',t,re.S)
from collections import Counter
print(len(m),Counter(x[1] for x in m))
ab=lambda s:s.replace('partially_reproduced','P').replace('not_reproduced','N').replace('reproduced','R')
for a,b,c,d in m: print(a,ab(b),ab(c),ab(d))
E
```

```
98
reproduced fig1-typical-most-common [55.1, 63.3, 74.5] values within tolerance 3/3; conditions [True]
reproduced fig1-no-group-difference  emotions X2=11.64 p_adj=0.119 V=0.26; faces X2=5.70 p_adj=0.349 V=0.08; words X2=8.06 p_adj=0.299 V=0.18
reproduced fig1-emotional-faces-female-residuals [28.6, 76.2] values within tolerance 2/2; conditions [True, True]; residuals FL -2.16, FM 2.19
reproduced fig1-faces-mixed-male-residual [30.0] values within tolerance 1/1; conditions [True, True]; residuals FL 0.09, FM 0.88, FR 0.33, ML -0.14, MM -2.30, MR 0.54
reproduced fig1-words-no-residual  residuals FL -0.95, FM 1.90, FR -0.84, ML -1.15, MM -1.11, MR 1.45
reproduced fig1-words-typical-two-groups [90.5, 86.4] values within tolerance 2/2; conditions [True, True]; p_adj FM 0.0040, MR 0.0145
reproduced fig1-no-other-group-above-chance  smallest p_adj 0.426 at ('emotions', 'FM'); shares 28.6 to 76.2%
reproduced disc-atypical-majority-groups [70.0, 70.0, 71.4, 53.8] values within tolerance 4/4; conditions [True, True, True, True]
reproduced fig2-tfs-most-common [36.7] values within tolerance 1/1; conditions [True]
reproduced fig2-pattern-distribution [26.5, 14.3, 9.2, 6.1, 3.1, 2.0, 2.0] 7 of 7 values within tolerance; 8 patterns occur
reproduced fig2-crowding-common  all left 26.5% rank 2, all right 14.3% rank 3 (ties to 2, 3)
reproduced fig2-rtfs-not-rarest [6.1] values within tolerance 1/1; conditions [True, True]; faces+language 2.0%, emotional+language 3.1%
reproduced fig2-two-reversals-not-rarer [25.5, 31.6] values within tolerance 2/2; conditions [True, True]
reproduced disc-language-faces-same-hemisphere [45.9] 
reproduced disc-faces-emotional-faces-same-hemisphere [83.7, 16.3] values within tolerance 2/2; conditions []
reproduced disc-emotional-faces-left [44.9] 
reproduced table2-left-no-pattern-difference  counts {'TFS': 5, '1rFS': 9, '2rFS': 11, 'rTFS': 2} X2=7.22 p=0.0648 (exact 0.0666)
reproduced table2-right-rtfs-rarer  counts {'TFS': 16, '1rFS': 12, '2rFS': 1
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/pip -q install pypdf 2>&1 | grep -v notice; cd $TMPDIR/pp; $TMPDIR/v/bin/python -I - <<'E'
import pypdf,re
t='\n'.join(p.extract_text() for p in pypdf.PdfReader('p.bin').pages)
t=re.sub(r'\s+',' ',t);print(t[:200])
i=[m.start() for m in re.finditer('EEG [Pp]rocessing',t)];print(i)
print(t[i[0]-200:i[0]+6500])
for k in ('error','misses','semi-auto','bad data','excluded','P1 amplitude','FCz','non-target','target'):
    for m in list(re.finditer(k,t))[:6]: print('##',k,':',t[max(0,m.start()-200):m.start()+250])
E
```

```
1 Hemispheric asymmetries in the EEG: Is 1 there an association between N1 2 lateralization and alpha asymmetry? 3 4 Petunia Reinke 1,2, Lisa Deneke1, Sebastian Ocklenburg 1,2,3 5 6 1Department of Ps
[25888]
ed 18 to an electrode positioned between Fz and Cz (FCz). The ground electrode was located between FP1 19 and FP2 on the forehead of the participants. The data was stored offline for analysis. 20 2.5 EEG Processing 21 EEG preprocessing was done using the MNE BIDS Pipeline and MNE Python (Larson et al., 2024). Data 22 was re-referenced to the common average across all electrodes. A high-pass filter of 1Hz, a low-pass 23 filter of 40Hz, and a Notch filter of 50Hz (data was collected in Germany, where a 50Hz filter is 24 recommended) were applied to the data to reduce noise. The data was segmented into epochs starting 25 at -300ms before to 800ms after stimulus onset. The interval from -300ms to stimulus onset (0ms) was 26 used as a baseline. To reduce ocular artifacts, FP1 and FP2 were chosen as EOG channels, and 27 independent component analysis (ICA) was used to remove ocular and other artefacts 28 semiautomatically. Following the removal of ocular artefacts, bad epochs were identified using peak-29 to-peak rejection. This procedure was done automatically using Python's autorejct_local (which finds 30 an individual peak-to-peak threshold per EEG channel). Channels were interpolated if fewer than five 31 (maximally four) channels were marked as bad with the automatic artifact rejection. If more than four 32 channels were marked as bad, the epoch was rejected from analysis. Only participants with more than 33 12 100 epochs were included in the final analysis. Final N1/VPP peak-detection was done semi-1 automatically using custom Python scripts. 2 To confirm the topographic distribution of the N1/N170 component, topographic plots were 3 investigated for each task (see S1 (words); S2 (faces), S3 (emotions), and S4 (words) of Supplement A) 4 Visual inspection of the 
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re,ast
from collections import Counter
t=open('/tmp/claude-1001/nb.txt').read()
m=re.findall(r'\n([\w-]+): (\w+)  \(raw recordings.*?16 readings of the open details: (\{.*?\})\n.*?five seeds .*?: (\[.*?\])',t,re.S)
u=[];s=[];mi=[];mr=[]
for a,b,c,d in m:
    c=ast.literal_eval(c);d=ast.literal_eval(d)
    if len(c)>1:u.append(a)
    if len(set(d))>1:s.append(a)
    if d.count(b)<3:mi.append((a,d.count(b)))
    if c[b]<8:mr.append((a,c[b]))
print(len(u),len(s));print(mi);print(mr)
E
cd  ls *.whl 2>/dev/null; ls -d __pycache__ 2>/dev/null && rm -r __pycache__
```

```
38 24
[('fig1-emotional-faces-female-residuals', 1), ('table2-right-rtfs-rarer', 2), ('table2-mixed-tfs-over-rtfs', 1), ('fig5-shares-by-sex', 2), ('table3-males-pattern-difference', 1), ('table4-right-males-tfs-over-rtfs', 1), ('fig7-females-2rfs-left-crowding', 2), ('fig7-language-reversal-most-common-1rfs', 2)]
[('fig1-words-no-residual', 4), ('table1-left-no-pattern-difference', 5), ('fig4-rtfs-least-common', 7), ('table2-right-rtfs-rarer', 7), ('fig5-shares-by-sex', 4), ('table3-males-pattern-difference', 4), ('fig6-males-2rfs-most-common', 6), ('table4-right-males-tfs-over-rtfs', 6), ('supa-p1-right-handers-right', 4), ('supb-mean-faces-reversal', 7), ('supb-mean-mixed-males-unchanged', 3)]
__pycache__
```

**Agent**

# Verifier report, round 1: Reinke et al. (2026) on ds007172 1.0.0

I counted from the claims file: 58 claims, made up of 57 paper claims and 1 link claim.

| My outcome | Claims |
|---|---|
| reproduced | 36 (link claim included) |
| partially_reproduced | 16 |
| not_reproduced | 5 |
| blocked | 1 |

I apply each criterion under the first reading of every open detail, as the claims file [O] directs, and with the notebook's first seed. "Readings" and "seeds" below give how many of the 16 readings and 5 seeds share the stated outcome. **†** marks claims where at least three of the five seeds give a different outcome.

## A. Outcomes

| Claim | Outcome | Reason (values are measured / paper) |
|---|---|---|
| task-compliance | blocked, data_missing | No response markers exist in the archive (see the end of this section). |
| fig1-typical-most-common | reproduced | 56.1, 60.2 and 73.5% against 55.1, 63.3 and 74.5%, all above 50%. Readings 16/16. |
| fig1-no-group-difference | reproduced | All three p_adj are 0.718. Readings 16/16. |
| fig1-emotional-faces-female-residuals † | not_reproduced | 42.9/28.6% and 66.7/76.2%, residuals -1.08 and 1.10, so no part holds. The four other seeds give partial. |
| fig1-faces-mixed-male-residual | reproduced | 30.0%, residual -2.06, no other group beyond 2. Marginal: readings 8/16, seeds 3/5. |
| fig1-words-no-residual | reproduced | Largest residual is 1.99 against a limit of 2. Readings only 4/16. |
| fig1-words-typical-two-groups | partially_reproduced | Both shares are within tolerance, but right-handed males have p_adj 0.074. Readings 16/16, seeds 3/5. |
| fig1-no-other-group-above-chance | reproduced | Smallest p_adj is 1.000, against the paper's 50% chance level. Readings 16/16. |
| disc-atypical-majority-groups | partially_reproduced | All shares exceed 50%, but left-handed females are 57.1/71.4%. |
| fig2-tfs-most-common | reproduced | 34.7/36.7%, the most common pattern. Readings 10/16. |
| fig2-pattern-distribution | partially_reproduced | 5 of 7 values are within tolerance. |
| fig2-crowding-common | reproduced | Ranks 2 and 3. Readings 16/16. |
| fig2-rtfs-not-rarest | reproduced | 6.1%, and both split patterns are rarer (4.1 and 3.1%). |
| fig2-two-reversals-not-rarer | reproduced | 26.5 and 32.7%, and the second pattern has two reversals. Readings 9/16. |
| disc-language-faces-same-hemisphere | reproduced | 45.9%. |
| disc-faces-emotional-faces-same-hemisphere | partially_reproduced | 79.6% is within tolerance; 20.4/16.3% is outside. |
| disc-emotional-faces-left | reproduced | 43.9/44.9%. Readings 16/16. |
| fig3-two-handedness-no-difference | reproduced | p 0.238, largest residual 1.95. |
| fig3-tfs-share-two-handedness | reproduced | 38.9/42.6% and 29.5/29.5%. |
| table1-left-no-pattern-difference | reproduced | p 0.164. Readings only 5/16; 11 give p below 0.05. |
| table1-right-rtfs-rarer | reproduced | Omnibus p 0.0008; only the three rTFS pairs are significant. |
| fig4-three-handedness-no-difference | reproduced | p 0.503. Readings 16/16. |
| fig4-tfs-share-three-handedness | partially_reproduced | 2 of 3 values are within tolerance, and the left-hander residual is -1.60. |
| fig4-rtfs-least-common | reproduced | 2.5% and 37.0/40.7%, rarest in all three groups. Readings 7/16. |
| table2-left-no-pattern-difference | reproduced | p 0.133. |
| table2-right-rtfs-rarer † | reproduced | Omnibus p 0.011; the three rTFS pairs are at 0.004 to 0.018. Readings 7/16, seeds 2/5. |
| table2-mixed-tfs-over-rtfs † | partially_reproduced | Omnibus p 0.0497 (exact 0.044), TFS/rTFS p_adj 0.136. Seeds give P, N, R, N, N. |
| disc-right-handers-model-order | partially_reproduced | Values are within tolerance, but 1rFS equals 2rFS (30% each), so the order fails. |
| fig5-sex-no-difference | reproduced | p 0.763. Readings 16/16. |
| fig5-shares-by-sex † | reproduced | 4 of 4 values and all conditions hold. Readings 4/16, seeds 2/5. |
| table3-females-pattern-difference | reproduced | p 0.004, pairs 0.004 and 0.031. Readings 16/16, seeds 3/5. |
| table3-males-pattern-difference † | reproduced | p 0.033, only 2rFS/rTFS survives (0.026). Readings 4/16, seeds 1/5. |
| fig6-males-handedness-no-difference | reproduced | p 0.101. |
| fig6-females-handedness-difference | not_reproduced | p 0.254 against 0.036. All readings and seeds agree. |
| fig6-mixed-females-tfs | partially_reproduced | TFS is 57.1/66.7% with residual 2.11; 1rFS is within tolerance with residual -1.40. |
| fig6-males-tfs-by-handedness | reproduced | 3 of 3 values, residual 2.40. Readings 16/16. |
| fig6-males-2rfs-most-common | reproduced | 46.2 and 50.0%. Readings 6/16. |
| table4-right-males-tfs-over-rtfs † | not_reproduced | Omnibus p 0.070. The other seeds give P, R, R, R. |
| table4-mixed-females-tfs-over-rtfs | reproduced | p 0.0035, TFS/rTFS 0.016. |
| table4-other-groups-no-pattern-difference | reproduced | Smallest p is 0.065; no left-handed male shows rTFS. |
| fig7-males-2rfs-left-crowding | partially_reproduced | Values match, but one right- or mixed-handed male shows another 2rFS pattern. |
| fig7-females-2rfs-left-crowding † | partially_reproduced | One mixed-handed female shows emotional faces and language reversed. Three of five seeds reproduce. |
| fig7-language-reversal-most-common-1rfs † | reproduced | 6 of 6 values and both ranks hold. Seeds 2/5. |
| fig7-males-eight-patterns-no-difference | reproduced | p 0.177. |
| fig7-females-eight-patterns-difference | not_reproduced | p 0.139 against 0.007. Seeds 5/5, but 7 of 16 readings reproduce. |
| fig7-females-eight-patterns-residuals | partially_reproduced | 2 of 3 values; only the TFS residual exceeds 2 (2.11). |
| supa-p1-right-handers-right | reproduced | 6 of 6 values and all conditions hold. Readings 4/16. |
| supa-p1-mixed-females-emotional-faces | not_reproduced | 76.2/85.7%, p_adj 0.399 against 0.027. Seeds 5/5. |
| supa-p1-pattern-distribution | partially_reproduced | All-right is the most common; 6 of 8 values. |
| supa-p1-handedness-no-difference | reproduced | p 0.545 and 0.794. |
| supa-p1-males-all-right | partially_reproduced | Shares are within tolerance; only one of three residuals passes. |
| supb-p2p-words-no-lateralization | reproduced | 50.0 and 64.3/71.4%, nothing significant. Readings 8/16. |
| supb-p2p-pattern-distribution | partially_reproduced | 6 of 7 values; language reversed leads and TFS falls. |
| supb-mean-faces-reversal | reproduced | 4 of 4 values; the reversal holds in all three groups. Readings 7/16. |
| supb-mean-mixed-males-unchanged | reproduced | 8 of 8 values. Readings 3/16. |
| supb-mean-pattern-distribution | partially_reproduced | 5 of 7 values; all-left leads at 50.0%. |
| supb-tfs-reduced-by-group | partially_reproduced | TFS falls overall by both measures, but rises in one group by peak-to-peak. |
| link-osf-participants | reproduced | Sex and hand match for 98 of 98; own row is the best match for 94 of 98 (95.9%, limit 95%). |

**Blocked claim, checked on the archive.** I read all unfiltered `events.tsv` files for the three tasks.
- Besides the README's stimulus codes, they hold only 99999 (new segment) and 10001 to 10003 (amplifier comments).
- The file list has no behavioural file, and the README lists no response code.
- No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] Many outcomes depend on the random seed.** (cells 16 and 19, `show`)
   - The outcome changes across the five seeds in 24 of 56 criteria. In the eight claims marked †, most seeds disagree with the reported seed.
   - The clearest cases are table4-right-males (N, against P, R, R, R), table3-males (R, against four P), fig1-emotional-faces-female-residuals (N, against four P) and table2-mixed (P, N, R, N, N).
   - These should be reported as undetermined at this precision, not as firm successes or failures.

2. **[affects a conclusion] Many outcomes rest on the assumed main reading.** (cell 19)
   - The 16 readings disagree for 38 of 56 criteria.
   - Fewer than half of them support the reported outcome for these 11 claims:
     - fig1-words-no-residual
     - table1-left-no-pattern-difference
     - fig4-rtfs-least-common
     - table2-right-rtfs-rarer
     - fig5-shares-by-sex
     - table3-males-pattern-difference
     - fig6-males-2rfs-most-common
     - table4-right-males-tfs-over-rtfs
     - supa-p1-right-handers-right
     - supb-mean-faces-reversal
     - supb-mean-mixed-males-unchanged
   - The claims file allows this, but each conclusion must say so.

3. **[affects a conclusion] The main rejection rule departs from the cited wording.** (`process`)
   - I read the cited preprint, section 2.5. It says that an epoch with more than four bad channels was rejected, which is the "literal" reading.
   - The notebook takes `AutoReject(n_interpolate=[4])` as main and states this as an assumption.
   - I find it reasonable. The literal rule leaves 21 people at or below 100 epochs, and the main reading is the closest to the authors' amplitudes (cell 23).
   - It still matters: fig7-females-eight-patterns-difference reproduces under the literal rule (p 0.024).

4. **[affects a conclusion] A "not reproduced" here is not evidence against the paper's analysis.**
   - On the authors' own OSF amplitudes, all 56 criteria reproduce.
   - Only 85 of 98 participants keep their pattern in the raw reprocessing. Those who switch have almost no asymmetry (cell 21).
   - The failures therefore show that a threshold-free classification is sensitive to preprocessing. The conclusions should say this.

5. **[does not affect a conclusion] sub-084 is kept with 87 epochs in the words task.** (cells 17 and 18) The paper requires more than 100. Keeping this participant is stated and gives the paper's sample of 98, but no result without them is shown.

6. **[does not affect a conclusion] sub-099 is excluded because it is missing from the OSF table.** (cells 5 and 6) The claims file (O5) asks for the participant who fails the epoch rule. sub-099 was never processed, so its epoch count is not reported. Its 29 channels at 1000 Hz and missing Fp1 support the choice.

7. **[does not affect a conclusion] The response check looks at filtered events.** (cell 9, `read_events`) Values of 9999 and above are dropped before the codes are counted, so a high response code would have been hidden. I checked the unfiltered files and there is none.

8. **[does not affect a conclusion] The link claim passes narrowly.** (cell 28) With 93 matches instead of 94 it would be partial. The author wrote the 95% limit, and I cannot tell whether it was set before the result. sub-015 correlates 0.37 with its own row and is not explained. The match on sex and hand is complete.

9. **[does not affect a conclusion] The text on the grand average is too strong for the words task.** (cells 25 and 26) The P1 maximum lies at the window's edge (130 ms) on both sides, and the right N1 minimum at 220 ms. Peak-to-peak values for words may partly be edge values, which concerns the Supplement B peak-to-peak claims. The local-peak reading covers this.

10. **[does not affect a conclusion] The one-participant tolerance is loose for rare patterns.** (claims file) In fig7-language-reversal, 0.0% of mixed-handed females counts as matching a printed 4.8%.

11. **[does not affect a conclusion] The claims file leaves out one open detail.** The preprint says that peaks were detected "semi-automatically". O2 covers only automatic definitions. The notebook states this as an assumption.

**Checks that passed**
- **Quotes:** every quote in the claims file is in the paper or its supplements. I found no misreading of the paper, and the disagreements listed in its header are fair.
- **Expected values:** `EXPECTED` equals the claims file for every claim.
- **Statistics:** I ran `criteria.py` on the counts of Table 5. It returned the printed chi-square values, V, residuals and binomial p-values for the main-text claims it covers. The exception is table2-mixed, where the simulated pairwise p was 0.056 with my seed against the printed 0.040. That is simulation noise around a borderline value.
- **Helper functions:** `measures`, `right_side`, `holm` and `chi_ind` behave correctly on synthetic input.
- **Swapped face labels:** the correction is well supported by the 35% against 20% share of female faces and by the target response (cell 10).
- **Handedness groups:** reading (a) gives all six printed sizes (cell 7).
- **Leakage and units:** nothing is trained and tested, so leakage does not arise. Units are consistent with the authors' table.

## C. What I could not check

1. **The raw preprocessing itself.** I did not download recordings or run `process`. A saved table of amplitudes per participant, task and electrode for each seed and reading would let me recompute every class.
2. **How close each participant is to switching sides.** A list of right-minus-left values with their spread over seeds would show which participants decide each fragile claim.
3. **Preprocessing seed against simulation seed.** `show` changes both together. Running the five simulation seeds on fixed classes would separate them.
4. **The effect of sub-084.** All criteria with 97 participants would settle it.
5. **sub-099 as the "bad data quality" case.** Its epoch count under the same pipeline would settle it.
6. **The OSF table.** I did not open it. The EHI scores, the match with the authors' labels and the comparison amplitudes are taken from the notebook's outputs.
7. **The supplementary figures.** I checked the supplements' text but not the values that the claims file reads from their figures.
8. **`docs/protocol.md`.** It was not among my files, so I could not check the seed rule or how disagreement between seeds should be handled.

## End of run

34 turns, 3 minutes, $2.33 at API prices, result: success.
