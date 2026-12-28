# farrokhi-2020 · recorder · run 51175321264

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py farrokhi-2020; ls -la transcripts/farrokhi-2020 summaries | head -60; wc attempts/farrokhi-2020-01.yaml claims/farrokhi-2020.yaml
```

```
<persisted-output>
Output too large (42.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/bvqjmggyu.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/farrokhi-2020.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'mc-1' in v.lower() for v in o.values()): print(json.dumps(o,indent=1)[:4000]);return
        for k,v in o.items():
            if 'mc-1' in k.lower(): print(k,json.dumps(v,indent=1)[:4000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (54.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/bhr3siumo.txt

Preview (first 2KB):
# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
# published description was read only to know which experiments it holds.
#
# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
# the revised manuscript and page numbers below are its own. The paper cites no supplement and links no
# code ("customized algorithms written in MATLAB", Results, paragraph 2). Figures 1 to 15 were
# read from the PDF where the text loses their content.
#
# DATA THE PAPER USED (sections 2.1 to 2.3). One adult male rhesus macaque. A 64-channel subdural ECoG
# array over the RIGHT hemisphere, primary motor to frontal cortex, sampled at 1 kHz. Wrist position
# (X backward-forward, Y right-left, Z down-up) by motion capture at 50 Hz, z-scored within each session.
# Food retrieval from an experimenter at random locations, no cues.
#   ipsilateral     right hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/farrokhi-2020-01.yaml
```

```
<persisted-output>
Output too large (99KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/beqmnqv5z.txt

Preview (first 2KB):
schema_version: 3
id: farrokhi-2020-01
datasets:
- archive: crcns
  id: mc-1
  version: unversioned
  doi: 10.6080/K0FN14DZ
  relation: primary
paper: doi:10.1088/1741-2552/ab848b
date: 2026-12-22
entry: farrokhi-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/farrokhi-2020/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/b1zezw2nu.txt

Preview (first 2KB):
== transcripts/farrokhi-2020/author-report.md
The Farrokhi & Erfanian (2020) attempt is finished: of 36 claims, 18 are reproduced, 15 partially reproduced, 2 not reproduced and 1 blocked. The entry passes its checks, runs from a clean environment, and is handed over for verification. Nothing is committed, and I have not verified my own work.

## 1. Outcomes

"A" marks an outcome that rests on an assumption, meaning the possible readings of the paper disagree.

| Claim | Outcome | A | Key result |
|---|---|---|---|
| fig4-informative-sites-low-bands | Reproduced | A | 10 of 10 regions; gamma1 only just (1.04, 1.05) |
| fig4-high-bands-widespread | Reproduced | | coverage 0.98 / 0.89 against 0.61 / 0.45 |
| fig4-ipsi-contra-maps-differ | Partial | A | gamma1 differs, theta-alpha does not |
| fig5-lda-patterns-differ | Reproduced | A | 7 of 7 bands |
| fig5-idle-weights-opposite-sign | Reproduced | | 7 of 7 bands |
| fig6-lda-separates-states | Reproduced | | 6 of 6 sessions |
| fig7-erd-theta-alpha-beta | Reproduced | | falls of 0.79 to 1.00 SD |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/bvqjmggyu.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 595 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/b1zezw2nu.txt"
}
```

```
1	== transcripts/farrokhi-2020/author-report.md
2	The Farrokhi & Erfanian (2020) attempt is finished: of 36 claims, 18 are reproduced, 15 partially reproduced, 2 not reproduced and 1 blocked. The entry passes its checks, runs from a clean environment, and is handed over for verification. Nothing is committed, and I have not verified my own work.
3	
4	## 1. Outcomes
5	
6	"A" marks an outcome that rests on an assumption, meaning the possible readings of the paper disagree.
7	
8	| Claim | Outcome | A | Key result |
9	|---|---|---|---|
10	| fig4-informative-sites-low-bands | Reproduced | A | 10 of 10 regions; gamma1 only just (1.04, 1.05) |
11	| fig4-high-bands-widespread | Reproduced | | coverage 0.98 / 0.89 against 0.61 / 0.45 |
12	| fig4-ipsi-contra-maps-differ | Partial | A | gamma1 differs, theta-alpha does not |
13	| fig5-lda-patterns-differ | Reproduced | A | 7 of 7 bands |
14	| fig5-idle-weights-opposite-sign | Reproduced | | 7 of 7 bands |
15	| fig6-lda-separates-states | Reproduced | | 6 of 6 sessions |
16	| fig7-erd-theta-alpha-beta | Reproduced | | falls of 0.79 to 1.00 SD |
17	| fig7-weak-ers-delta | Partial | | contralateral only |
18	| fig7-ers-gamma-after-movement | Not reproduced | | 0 of 8 significant rises |
19	| fig8-contra-better-high-bands | Reproduced | A | all 4 bands, but confounded by mains noise |
20	| fig8-ipsi-better-low-bands | Partial | A | theta-alpha only |
[... 403 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/beqmnqv5z.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: farrokhi-2020-01
3	datasets:
4	- archive: crcns
5	  id: mc-1
6	  version: unversioned
7	  doi: 10.6080/K0FN14DZ
8	  relation: primary
9	paper: doi:10.1088/1741-2552/ab848b
10	date: 2026-12-22
11	entry: farrokhi-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1537 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/336dabd7-9d05-4f1e-8190-c3dc1a294b52/tool-results/bhr3siumo.txt",
 "allow_large": true
}
```

```
1	# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
4	# published description was read only to know which experiments it holds.
5	#
6	# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
7	# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
8	# the revised manuscript and page numbers below are its own. The paper cites no supplement and links no
9	# code ("customized algorithms written in MATLAB", Results, paragraph 2). Figures 1 to 15 were
10	# read from the PDF where the text loses their content.
11	#
12	# DATA THE PAPER USED (sections 2.1 to 2.3). One adult male rhesus macaque. A 64-channel subdural ECoG
13	# array over the RIGHT hemisphere, primary motor to frontal cortex, sampled at 1 kHz. Wrist position
14	# (X backward-forward, Y right-left, Z down-up) by motion capture at 50 Hz, z-scored within each session.
15	# Food retrieval from an experimenter at random locations, no cues.
16	#   ipsilateral     right hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
17	#   contralateral   left hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
18	#   bilateral       hands alternate every 2 min, 6 sessions of 12 min; first 8 min training, last 4 testing
19	#
20	# COMMON METHOD, cited in the criteria as D1 to D8. All from the paper.
[... 719 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md summaries/adams-2017-01.md summaries/alonso-2020-01.md; grep -n -i -B12 -A25 'mc-1"' targets/dandisets.json | head -120; python -c "
import yaml
d=yaml.safe_load(open('attempts/farrokhi-2020-01.yaml'))
from collections import Counter
print(Counter((o['outcome'],o.get('assumed')) for o in d['outcomes']))
for v in d['verifications']: print(len(v['results']),[r['claim'] for r in v['results'] if not r['agrees']])
print(Counter((f['kind'],f.get('severity')) for f in d['findings']))"; grep -rn -i 'farrokhi' --include=*.json --include=*.md --include=*.yaml . -l | head; ls questions | grep farr
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to KCa current at burst end, hysteresis on temperature ramps and a model's need for KCa only at high temperature reproduced. The reorganized currentscapes, the high-temperature crash with PD silenced, and quiescence at both temperatures after removing H did not, in tests resting on a spike threshold and burst bounds the paper does not give. Slow time scales in crashed networks could not be tested, as three of their five models are not in the deposit.
Counter({('partially_reproduced', True): 15, ('reproduced', True): 9, ('reproduced', None): 5, ('partially_reproduced', None): 4, ('not_reproduced', None): 1, ('not_reproduced', True): 1, ('blocked', None): 1})
36 []
36 []
Counter({('methods_unavailable', None): 6, ('other', 'minor'): 3, ('metadata_error', 'c
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'mc-1\|K0FN14DZ' targets/* | cut -c1-600 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
s=json.dumps(d)
print(s.count('crcns'), s.count('CRCNS'), s.count('mc-1'))
E
git status --short; cat papers/keys.yaml | grep -n -i -A4 farrokhi; sed -n 1,40p docs/agents/recorder.md
```

```
targets/crcns.json:3043:   "id": "mc-1",
targets/crcns.json:3045:   "url": "https://crcns.org/data-sets/motor-cortex/mc-1",
targets/crcns.json:3046:   "doi": "10.6080/K0FN14DZ",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
0 0 0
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
286:  10.1088/1741-2552/ab848b: farrokhi-2020
287-  10.1088/1741-2552/ac8765: xue-2022
288-  10.1088/1741-2552/ac889f: ramachandran-2022
289-  10.1088/1741-2552/adbb1f: ramachandran-2025
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3035,3075p targets/crcns.json | cut -c1-500
cat > docs/pilot-notes/farrokhi-2020-01.md <<'E'
# farrokhi-2020, Farrokhi et al. 2020

Fourteen claims reproduced on the dataset, 19 partially reproduced, two not
reproduced and one blocked, `fig10-contra-reach-example`, as
`metadata_insufficient`, because the figure names neither session nor reach and
no reach stands out as the one drawn. 24 outcomes rest on an assumption, most
often how movement was labelled, that the ten cross-validation folds are
contiguous blocks, that each session and direction is one value in the tests,
or which hand is which in four bilateral sessions. The first verification round
agreed with all 36 outcomes, then 18 reproduced, 15 partially, two not and one
blocked, but objected that the hand names were treated inconsistently; in reply
the author exchanged the hands of sessions S1 to S4 in the base reading, which
moved `fig14-right-hand-performance`, `fig14-left-hand-performance`,
`left-right-hand-no-difference` and `fig15-right-hand-lda-pls-better` from
reproduced to partially reproduced. The second round agreed with all 36, and
nothing was proposed after it, so there was no third round. The dataset has one
release, recorded as `unversioned`. The paper, Farrokhi and Erfanian (J. Neural
Eng. 17 026042), decodes 3-D wrist position from 64-channel subdural ECoG over
the right hemisphere of one rhesus macaque retrieving food with the right hand
(ipsilateral, 10 sessions), the left hand (contralateral, 10) or both in turn
(bilateral, 6), and reports that a state-based decoder, which weights one linear
model per movement state by the state's probability, outperforms PLSR and a
Kalman filter, that ipsilateral movement is decoded as well as contralateral,
and that LDA+PLS features improve bilateral decoding over PLS or PCA. The claims
were written from the revised author manuscript with its 15 figures; the paper
cites no supplement and links no code, and eight details are left open (O1 to
O8), each varied one at a time from a base reading. The state-based method gives
mean r 0.739 for ipsilateral and 0.767 for contralateral movement, against 0.76
and 0.78, and the two do not differ (p = 0.41). It has the higher r in 118 of
120 comparisons, where the paper has all, and its gains are significant in every
condition but often differ in size: for contralateral movement the gain over
PLSR is 0.046 against 0.16, because PLSR does better here (0.721 against 0.62).
For bilateral movement it is better than both methods on both measures, and
LDA+PLS is better than PLS and PCA for both hands with gains of other sizes than
the paper's. With the files' hand names the four changed claims reproduce. With
random folds the state-based method loses its advantage in r for ipsilateral
movement, and `fig12-ipsi-performance`, `fig12-unilateral-nrms` and
`fig9a-ipsi-example` are among ten outcomes that change; the second verifier
held block folds the better choice, as neighbouring intervals overlap by 900 ms.
The fall in theta-alpha and beta power during movement reproduces, but the
gamma and hfECoG rise after movement is significant in none of eight band and
paradigm pairs against the criterion's idle baseline, which contains the slow
decay of a gamma3 rise seen after isolated movements. The better contralateral
decoding from high bands reproduces but is confounded with mains interference:
against the three cleaner ipsilateral sessions only gamma3 and hfECoG remain
better. The contralateral example of Figure 9(b) has 3 of 15 values within
tolerance. Round 1 also found that the end of a movement was any downward
threshold crossing and that the search for the number of components stopped at
40 under random folds; in reply merged and isolated movements were tested, with
at most two of eight pairs rising, and the limit was removed. Round 2 found four
sentences the outputs did not support, which were corrected, and noted that the
hand classifier might follow movement size; a test on matched movements kept the
split. The author's first full version averaged the spectrum on 40 frequencies
per band, which misjudged the mains peak, and was replaced by an exact band
mean, which changed three outcomes. The author's run took about 2 h 20 min, and
the notebook ran in about 13 minutes at first and 19 minutes at the end.

The names of the two hands in Motion.mat are not consistent between the six
bilateral sessions (critical): a classifier of the moving hand, trained in one
session and tested in another, has a balanced accuracy of 0.65 to 0.81 among S1
to S4 and 0.65 to 0.72 between S5 and S6, but 0.20 to 0.38 across the two
groups. Trained on the unilateral sessions it agrees with the names in S5 and S6
(0.59 and 0.66) and not in S1 to S4 (0.30 to 0.40), and Figure 13, which S1
matches, draws the hands the other way round, so the names in S1 to S4 are the
likely wrong ones; results per hand that pool the six sessions mix the two
hands. The direction of Y differs between sessions (major): in ipsilateral
session 2018-05-03_(S3) Y rises in the reaches that Figure 7(a) draws falling,
in bilateral S2 and S5 it rises for both hands where the other sessions have
opposite signs, and the description does not say which way is positive. The rest
are minor. The ECoG holds 50 Hz mains interference that neither the description
nor the paper mentions, a median 2958 times the power beside it in ipsilateral
sessions against 104 in contralateral and 97 in bilateral ones. In six of the
ten ipsilateral sessions 1.9 to 13.3% of samples have at least one channel at
the limit of the recorder. The recordings last 15.12 to 17.23 min and 12.58 to
17.07 min where the description gives 15 and 12, so the paper's testing data
cannot be placed exactly. Wrist positions are described as sampled at 50 Hz, but
the time steps range from 3 to 249 ms (median 20), and the motion record runs
1.8 to 7.0 s past the end of the ECoG. The files and description give no
electrode positions, channel order or ECoG unit; the channel order is consistent
with the numbering of Figure 1(c). In the paper, the left hand's r in Z is 0.75
on Figure 14 and 0.77 on Figure 15, and the p bounds and the bands whose
information maps differ vary between sections. The questions put to the paper's
authors are how samples were labelled idle or movement, where the 1 s interval
lies, how the folds were formed and the other open details of the decoders, what
the Kalman state was, which test and unit lie behind each p-value, which mutual
information estimator was used, which session and reach Figure 10 shows with the
baseline of Figure 7, and which hand is which in the files of S1 to S4. No
question went to a reader.

The author's points on the protocol: it does not say which reading is the base
when readings disagree, and the first one the claims file lists was used; it
does not cover seeds for a random method that is only an alternative reading,
and all five were run with nothing marked seed-sensitive; it has no rule for the
testing stretch when recordings are longer than described, and the nominal
minutes were used with two alternatives; it gives no guidance on hand labels
that contradict the paper, and the file's names were kept at first with the
exchange as a variant; wrong labels count as critical but unsettled cases are
capped at major, so the hands finding was first rated major, which required no
verifier to review it; finding cells that load only what they need are
impractical with a single 5.5 GB archive; an example that cannot be identified
could be blocked as `metadata_insufficient` or `methods_underspecified`, and the
first was chosen; and numerical choices are treated as harmless where the
frequency grid was not, so a convergence check would be a useful addition.
E
cat > summaries/farrokhi-2020-01.md <<'E'
The paper's main finding held up in direction: the state-based decoder predicted hand position from ECoG better than PLSR and a Kalman filter in ipsilateral, contralateral and bilateral movement, though several gains differed in size from those reported. Ipsilateral and contralateral movements were decoded about equally well (r 0.74 and 0.77), as reported. The ipsilateral advantage depends on how cross-validation folds were formed, which the paper does not describe. LDA+PLS features beat PLS and PCA in bilateral movement, but values for each hand are uncertain because the files' hand names conflict between sessions. The strong gamma rise after movement did not reproduce, probably because the paper does not give its baseline, and one example reach could not be identified.
E
wc -w summaries/farrokhi-2020-01.md; grep -n -i '—\|rather\|\*\*' docs/pilot-notes/farrokhi-2020-01.md summaries/farrokhi-2020-01.md; git status --short docs summaries
```

```
"relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "mc-1",
   "name": "ECoG Recorded from rhesus macaque monkey’s brain (motor cortex, dorsolateral prefrontal cortex, ventrolateral prefrontal cortex) during ipsilateral, contralateral, and bilateral movements.",
   "url": "https://crcns.org/data-sets/motor-cortex/mc-1",
   "doi": "10.6080/K0FN14DZ",
   "published_version": null,
   "asset_count": 3,
   "size_gb": 5.52,
   "data_standards": [
    "compressed archives"
   ],
   "species": [
    "Rhesus monkey"
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/farrokhi-2020-01.md'
s=open(p).read()
a="""release, recorded as `unversioned`. The paper, Farrokhi and Erfanian (J. Neural
Eng. 17 026042), decodes"""
assert a in s
s=s.replace(a,"""release, recorded as `unversioned`. The paper, Farrokhi and Erfanian, "A
state-based probabilistic method for decoding hand position during movement from
ECoG signals in non-human primate" (J. Neural Eng. 17 026042), decodes""")
open(p,'w').write(s)
E
cat docs/pilot-notes/farrokhi-2020-01.md; echo; cat summaries/farrokhi-2020-01.md; git status --short docs summaries attempts claims entries
```

```
# farrokhi-2020, Farrokhi et al. 2020

Fourteen claims reproduced on the dataset, 19 partially reproduced, two not
reproduced and one blocked, `fig10-contra-reach-example`, as
`metadata_insufficient`, because the figure names neither session nor reach and
no reach stands out as the one drawn. 24 outcomes rest on an assumption, most
often how movement was labelled, that the ten cross-validation folds are
contiguous blocks, that each session and direction is one value in the tests,
or which hand is which in four bilateral sessions. The first verification round
agreed with all 36 outcomes, then 18 reproduced, 15 partially, two not and one
blocked, but objected that the hand names were treated inconsistently; in reply
the author exchanged the hands of sessions S1 to S4 in the base reading, which
moved `fig14-right-hand-performance`, `fig14-left-hand-performance`,
`left-right-hand-no-difference` and `fig15-right-hand-lda-pls-better` from
reproduced to partially reproduced. The second round agreed with all 36, and
nothing was proposed after it, so there was no third round. The dataset has one
release, recorded as `unversioned`. The paper, Farrokhi and Erfanian, "A
state-based probabilistic method for decoding hand position during movement from
ECoG signals in non-human primate" (J. Neural Eng. 17 026042), decodes 3-D wrist position from 64-channel subdural ECoG over
the right hemisphere of one rhesus macaque retrieving food with the right hand
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/farrokhi-2020-01.md'
h,*ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([h]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps])+'\n')
p='summaries/farrokhi-2020-01.md'
s=open(p).read()
s=s.replace("The ipsilateral advantage depends","The decoder's ipsilateral advantage depends").replace("differed in size from those","differed from those")
open(p,'w').write(s)
E
wc -w summaries/farrokhi-2020-01.md; awk 'length>80' docs/pilot-notes/farrokhi-2020-01.md; cat summaries/farrokhi-2020-01.md
```

```
118 summaries/farrokhi-2020-01.md
The paper's main finding held up in direction: the state-based decoder predicted hand position from ECoG better than PLSR and a Kalman filter in ipsilateral, contralateral and bilateral movement, though several gains differed from those reported. Ipsilateral and contralateral movements were decoded about equally well (r 0.74 and 0.77), as reported. The decoder's ipsilateral advantage depends on how cross-validation folds were formed, which the paper does not describe. LDA+PLS features beat PLS and PCA in bilateral movement, but values for each hand are uncertain because the files' hand names conflict between sessions. The strong gamma rise after movement did not reproduce, probably because the paper does not give its baseline, and one example reach could not be identified.
```

**Agent**

I wrote the notes to `docs/pilot-notes/farrokhi-2020-01.md` and the summary to `summaries/farrokhi-2020-01.md`. No other file was changed, and nothing is committed.

This dataset has no entry in `targets/dandisets.json`; it is in `targets/crcns.json`. I used that entry for the paper's title and for the `catalystneuro` field, which is empty, so the notes have no conversion sentence.

## Notes

# farrokhi-2020, Farrokhi et al. 2020

Fourteen claims reproduced on the dataset, 19 partially reproduced, two not reproduced and one blocked, `fig10-contra-reach-example`, as `metadata_insufficient`, because the figure names neither session nor reach and no reach stands out as the one drawn. 24 outcomes rest on an assumption, most often how movement was labelled, that the ten cross-validation folds are contiguous blocks, that each session and direction is one value in the tests, or which hand is which in four bilateral sessions. The first verification round agreed with all 36 outcomes, then 18 reproduced, 15 partially, two not and one blocked, but objected that the hand names were treated inconsistently; in reply the author exchanged the hands of sessions S1 to S4 in the base reading, which moved `fig14-right-hand-performance`, `fig14-left-hand-performance`, `left-right-hand-no-difference` and `fig15-right-hand-lda-pls-better` from reproduced to partially reproduced. The second round agreed with all 36, and nothing was proposed after it, so there was no third round. The dataset has one release, recorded as `unversioned`. The paper, Farrokhi and Erfanian, "A state-based probabilistic method for decoding hand position during movement from ECoG signals in non-human primate" (J. Neural Eng. 17 026042), decodes 3-D wrist position from 64-channel subdural ECoG over the right hemisphere of one rhesus macaque retrieving food with the right hand (ipsilateral, 10 sessions), the left hand (contralateral, 10) or both in turn (bilateral, 6), and reports that a state-based decoder, which weights one linear model per movement state by the state's probability, outperforms PLSR and a Kalman filter, that ipsilateral movement is decoded as well as contralateral, and that LDA+PLS features improve bilateral decoding over PLS or PCA. The claims were written from the revised author manuscript with its 15 figures; the paper cites no supplement and links no code, and eight details are left open (O1 to O8), each varied one at a time from a base reading. The state-based method gives mean r 0.739 for ipsilateral and 0.767 for contralateral movement, against 0.76 and 0.78, and the two do not differ (p = 0.41). It has the higher r in 118 of 120 comparisons, where the paper has all, and its gains are significant in every condition but often differ in size: for contralateral movement the gain over PLSR is 0.046 against 0.16, because PLSR does better here (0.721 against 0.62). For bilateral movement it is better than both methods on both measures, and LDA+PLS is better than PLS and PCA for both hands with gains of other sizes than the paper's. With the files' hand names the four changed claims reproduce. With random folds the state-based method loses its advantage in r for ipsilateral movement, and `fig12-ipsi-performance`, `fig12-unilateral-nrms` and `fig9a-ipsi-example` are among ten outcomes that change; the second verifier held block folds the better choice, as neighbouring intervals overlap by 900 ms. The fall in theta-alpha and beta power during movement reproduces, but the gamma and hfECoG rise after movement is significant in none of eight band and paradigm pairs against the criterion's idle baseline, which contains the slow decay of a gamma3 rise seen after isolated movements. The better contralateral decoding from high bands reproduces but is confounded with mains interference: against the three cleaner ipsilateral sessions only gamma3 and hfECoG remain better. The contralateral example of Figure 9(b) has 3 of 15 values within tolerance. Round 1 also found that the end of a movement was any downward threshold crossing and that the search for the number of components stopped at 40 under random folds; in reply merged and isolated movements were tested, with at most two of eight pairs rising, and the limit was removed. Round 2 found four sentences the outputs did not support, which were corrected, and noted that the hand classifier might follow movement size; a test on matched movements kept the split. The author's first full version averaged the spectrum on 40 frequencies per band, which misjudged the mains peak, and was replaced by an exact band mean, which changed three outcomes. The author's run took about 2 h 20 min, and the notebook ran in about 13 minutes at first and 19 minutes at the end.

The names of the two hands in Motion.mat are not consistent between the six bilateral sessions (critical): a classifier of the moving hand, trained in one session and tested in another, has a balanced accuracy of 0.65 to 0.81 among S1 to S4 and 0.65 to 0.72 between S5 and S6, but 0.20 to 0.38 across the two groups. Trained on the unilateral sessions it agrees with the names in S5 and S6 (0.59 and 0.66) and not in S1 to S4 (0.30 to 0.40), and Figure 13, which S1 matches, draws the hands the other way round, so the names in S1 to S4 are the likely wrong ones; results per hand that pool the six sessions mix the two hands. The direction of Y differs between sessions (major): in ipsilateral session 2018-05-03_(S3) Y rises in the reaches that Figure 7(a) draws falling, in bilateral S2 and S5 it rises for both hands where the other sessions have opposite signs, and the description does not say which way is positive. The rest are minor. The ECoG holds 50 Hz mains interference that neither the description nor the paper mentions, a median 2958 times the power beside it in ipsilateral sessions against 104 in contralateral and 97 in bilateral ones. In six of the ten ipsilateral sessions 1.9 to 13.3% of samples have at least one channel at the limit of the recorder. The recordings last 15.12 to 17.23 min and 12.58 to 17.07 min where the description gives 15 and 12, so the paper's testing data cannot be placed exactly. Wrist positions are described as sampled at 50 Hz, but the time steps range from 3 to 249 ms (median 20), and the motion record runs 1.8 to 7.0 s past the end of the ECoG. The files and description give no electrode positions, channel order or ECoG unit; the channel order is consistent with the numbering of Figure 1(c). In the paper, the left hand's r in Z is 0.75 on Figure 14 and 0.77 on Figure 15, and the p bounds and the bands whose information maps differ vary between sections. The questions put to the paper's authors are how samples were labelled idle or movement, where the 1 s interval lies, how the folds were formed and the other open details of the decoders, what the Kalman state was, which test and unit lie behind each p-value, which mutual information estimator was used, which session and reach Figure 10 shows with the baseline of Figure 7, and which hand is which in the files of S1 to S4. No question went to a reader.

The author's points on the protocol: it does not say which reading is the base when readings disagree, and the first one the claims file lists was used; it does not cover seeds for a random method that is only an alternative reading, and all five were run with nothing marked seed-sensitive; it has no rule for the testing stretch when recordings are longer than described, and the nominal minutes were used with two alternatives; it gives no guidance on hand labels that contradict the paper, and the file's names were kept at first with the exchange as a variant; wrong labels count as critical but unsettled cases are capped at major, so the hands finding was first rated major, which required no verifier to review it; finding cells that load only what they need are impractical with a single 5.5 GB archive; an example that cannot be identified could be blocked as `metadata_insufficient` or `methods_underspecified`, and the first was chosen; and numerical choices are treated as harmless where the frequency grid was not, so a convergence check would be a useful addition.

## Summary

The paper's main finding held up in direction: the state-based decoder predicted hand position from ECoG better than PLSR and a Kalman filter in ipsilateral, contralateral and bilateral movement, though several gains differed from those reported. Ipsilateral and contralateral movements were decoded about equally well (r 0.74 and 0.77), as reported. The decoder's ipsilateral advantage depends on how cross-validation folds were formed, which the paper does not describe. LDA+PLS features beat PLS and PCA in bilateral movement, but values for each hand are uncertain because the files' hand names conflict between sessions. The strong gamma rise after movement did not reproduce, probably because the paper does not give its baseline, and one example reach could not be identified.

## End of run

14 turns, 1 minutes, $1.35 at API prices, result: success.
