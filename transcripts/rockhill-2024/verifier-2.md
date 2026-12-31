# rockhill-2024 · verifier-2 · run 52734127830

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | xargs ls -la; cat round-1-report.md; cat *.yaml *.yml 2>/dev/null; cat README.md
```

```
<persisted-output>
Output too large (130.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d29744d5-9556-44c5-bf20-18c01b914773/tool-results/brrhargnp.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 ./.github
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 ./.npmrc
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
find . -type f -size +0 -not -path './.claude/*' | xargs ls -la; cat round-1-report.md README.md
```

```
-rw-r--r-- 1 runner runner    4275 Dec 30 11:37 ./README.md
-rw-r--r-- 1 runner runner   31011 Dec 30 11:37 ./claim_tests.py
-rw-r--r-- 1 runner runner   37307 Dec 30 11:37 ./numbers_seeg.py
-rw-r--r-- 1 runner runner  777383 Dec 30 11:44 ./paper/10.1371-journal.pone.0313155.supp-pone.0313155.s001.docx
-rw-r--r-- 1 runner runner   39952 Dec 30 11:44 ./paper/10.1371-journal.pone.0313155.txt
-rw-r--r-- 1 runner runner 2265825 Dec 30 11:37 ./reproduce_rockhill_2024.ipynb
-rw-r--r-- 1 runner runner   72448 Dec 30 11:37 ./rockhill-2024-01.yaml
-rw-r--r-- 1 runner runner   43320 Dec 30 11:37 ./rockhill-2024.yaml
-rw-r--r-- 1 runner runner   11300 Dec 30 11:37 ./round-1-report.md
## A. Outcomes

Everything below uses the claims file's best-supported readings and seed 0. No claim is blocked. The claims file lists 28 claims. My outcomes are 14 reproduced, 6 partially reproduced and 8 not reproduced.

| Claim | Outcome | Reason |
|---|---|---|
| fig3-significant-contact-counts | not_reproduced | Cell 19 gives 345 / 212 / 792 / 272 (Arabic, dots, spoken, beeps). Only Arabic is within 10%, as a count or a fraction. Beeps (272) are below Arabic (345), so the fallback fails too. All seeds and M5 (b) agree. |
| fig3-accuracy-above-chance | reproduced | Cell 22: means 0.547 to 0.643, all p < 1e-90. |
| results-all-four-formats-74 | not_reproduced | Cell 24: 21 contacts (0.9%); 21 to 28 over seeds. M5 (b) gives 69, which matches, but (a) is the adopted reading. |
| fig4a-left-parietal-lingual-highest | not_reproduced | Cell 27: left lingual has 0 of 6 significant contacts, so it has no value. No reading gives "reproduced". |
| fig4a-parietal-bilateral-left-inferior | not_reproduced | Cell 28: right parietal 0 of 75, left inferiorparietal has no value. Fragile: two of five seeds give partial, and M5 (b) gives reproduced. |
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c *.yaml *.yml *.json *.ipynb docs/* 2>/dev/null; ls -la | head -80
```

```
0 pnpm-lock.yaml
  72448 rockhill-2024-01.yaml
  43320 rockhill-2024.yaml
      0 package-lock.json
      0 package.json
2265825 reproduce_rockhill_2024.ipynb
2381593 total
total 2448
drwxr-xr-x 6 runner runner     4096 Dec 30 11:44 .
drwxr-xr-x 8 runner runner     4096 Dec 30 11:44 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 10:51 .bashrc
drwxr-xr-x 5 runner runner     4096 Dec 30 11:44 .claude
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 .env
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 .env.development
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 .env.development.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 .env.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 .env.production
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 .env.production.local
-rw-r--r-- 1 runner runner        0 Dec 30 11:44 .env.test
[... 30 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "rockhill-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: rockhill-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005415
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds005415.v1.0.0
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0313155
10	date: 2026-12-30
11	entry: rockhill-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1032 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "rockhill-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
2	# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The version of record from PubMed Central (PMC11614211), in
7	# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
8	# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
9	# reviewers, with small copies of earlier figures; it was read for method details only and no
10	# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
11	# they show (the names and accuracies of the best contacts, the per-region colours) is not known
12	# here, and every claim rests on the text and the legends.
13	#
14	# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
15	# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
16	# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
17	# (contact labels), 08_PCA_SVM_classifier.py (classification), 09_plot_classifier.py (Figure 3
18	# counts, region maps, feature maps, best contacts). The history before the commit cf10e1d
19	# ("publication version") was read where the final code and the text disagree.
20	#
[... 573 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cat > $TMPDIR/s/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
o=open(sys.argv[2],'w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n#### CELL {i} {c['cell_type']}\n"+''.join(c['source'])+"\n")
    if c['cell_type']=='code':
        o.write('--- OUT\n')
        for x in c['outputs']:
            if 'text' in x: o.write(''.join(x['text']))
            elif 'data' in x:
                o.write(''.join(x['data'].get('text/plain',''))+ (' [image]' if 'image/png' in x['data'] else '')+'\n')
            else: o.write(str(x)[:1000])
E
python3 -I $TMPDIR/s/d.py reproduce_rockhill_2024.ipynb $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR
```

```
2430  24907 201507 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 900,
 "allow_large": true
}
```

```
1	
2	#### CELL 0 markdown
3	# Reproducing Rockhill et al. (2024) from OpenNeuro ds005415
4	
5	Paper: Rockhill AP, et al. (2024). Investigating the Triple Code Model in numerical cognition using stereotactic electroencephalography. *PLOS ONE*.
6	[doi:10.1371/journal.pone.0313155](https://doi.org/10.1371/journal.pone.0313155). The claims file was written from the version of record (PMC11614211), the response to reviewers and the code the
7	paper links ([alexrockhill/numbers](https://github.com/alexrockhill/numbers), commit ccbf710).
8	
9	Dataset: [OPENNEURO:ds005415](https://openneuro.org/datasets/ds005415/versions/1.0.0), snapshot 1.0.0,
10	[doi:10.18112/openneuro.ds005415.v1.0.0](https://doi.org/10.18112/openneuro.ds005415.v1.0.0). It is the only published snapshot, so there was no choice to make. Files are read at their pinned
11	addresses, in memory; their checksums are printed in section 1.
12	
13	What it holds: depth electrode (sEEG) recordings of the paper's 13 participants during its number task, with event and behaviour tables, contact positions and FreeSurfer
14	reconstructions. All 28 claims can be tested on it, on 12 participants, since one recording is cut off.
15	
16	The event times in the files do not match the recordings, in three ways shown in section 1. The analysis corrects them, using the photodiode channel and the photodiode samples in the behaviour tables. With the
17	times as they are filed almost nothing can be classified.
18	
19	| Claim | Status |
20	|---|---|
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 901,
 "limit": 1530,
 "allow_large": true
}
```

```
901	    right 3: 7 to 7
902	    left_inferiorparietal: [nan, nan, nan, nan, nan]
903	    median: 0.69 to 0.704
904	  left, right: significant contacts, contacts, participants
905	  lobes ranked, M5 (a), M9 (a): left parietal 0.759 (n 7); left temporal 0.725 (n 4); right frontal 0.707 (n 3); left frontal 0.705 (n 4); right temporal 0.702 (n 3)
906	  lobes ranked, M5 (a), M9 (b): left parietal 0.741 (n 22); left frontal 0.721 (n 31); left temporal 0.720 (n 92); right temporal 0.719 (n 46); right frontal 0.715 (n 12); right parietal 0.710 (n 11)
907	  lobes ranked, M5 (b), M9 (a): left parietal 0.801 (n 8); right parietal 0.738 (n 2); right temporal 0.731 (n 9); left frontal 0.729 (n 6); right frontal 0.718 (n 13); left temporal 0.711 (n 15)
908	  lobes ranked, M5 (b), M9 (b): left parietal 0.753 (n 31); left frontal 0.737 (n 39); right frontal 0.733 (n 27); left temporal 0.731 (n 121); right parietal 0.722 (n 19); right temporal 0.720 (n 98)
909	
910	  sounds from onset, M9 (a), (b): [['partially_reproduced', {'left': [8, 143, 10], 'right': [2, 75, 7], 'left_inferiorparietal': nan, 'median': 0.721}], ['reproduced', {'left': [53, 143, 10], 'right': [32, 75, 7], 'left_inferiorparietal': 0.779, 'median': 0.735}]]
911	
912	#### CELL 38 markdown
913	**Result: Not reproduced.** Seven left and no right parietal contacts are significant for all four formats, and no left inferior parietal contact is, so neither part holds under the adopted readings.
914	The outcome is fragile. Classifying all trials together gives one of the two parts, and the unrepeated inter-trial window gives both. Two of the five seeds give a partial result, as one or two right parietal contacts then pass. With sounds taken from their onset two do, and the result
915	would be partial, or reproduced with all trials classified together. The left parietal lobe has the highest mean of the lobes under all four readings shown; the right one ranks between second and last or has no significant contact. All seven l
[... 1515 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/c.py <<'E'
import json,re,yaml,collections
nb=json.load(open('reproduce_rockhill_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    m=c['metadata']
    if m or 'id' in c: print(i,c.get('id'),json.dumps(m)[:160])
a=yaml.safe_load(open('rockhill-2024-01.yaml')); cl=yaml.safe_load(open('rockhill-2024.yaml'))
print(len(cl['claims']),len(a['outcomes']),collections.Counter(o['outcome'] for o in a['outcomes']))
print([c['id'] for c in cl['claims']]==[o['claim'] for o in a['outcomes']])
r=a['verifications'][0]['results'];print(len(r),collections.Counter(x['outcome'] for x in r))
last=''.join(nb['cells'][110]['outputs'][0]['text'])
for o in a['outcomes']:
    row=[l for l in last.split('\n') if l.startswith(o['claim']+' ')][0].split()
    ok=(row[1]==o['outcome'], (row[2]=='True')==bool(o.get('assumed')), (row[3]=='True')==bool(o.get('seed_sensitive')))
    if not all(ok): print('MISMATCH',o['claim'],ok)
print('assumed',sum(bool(o.get('assumed')) for o in a['outcomes']),'seed',sum(bool(o.get('seed_sensitive')) for o in a['outcomes']))
rep=open('round-1-report.md').read()
r1=dict(re.findall(r'^\| ((?:fig|res)[\w-]+) \| (reproduced|partially_reproduced|not_reproduced) \|',rep,re.M))
print(len(r1),collections.Counter(r1.values()),[x['claim'] for x in r if r1[x['claim']]!=x['outcome']])
paper=open('paper/10.1371-journal.pone.0313155.txt').read()
n=lambda s:re.sub(r'\W+','',s).lower()
for c in cl['claims']:
    for q in c['quote'].split(' ... '):
        if n(q) not in n(paper): print('QUOTE?',c['id'],q[:100])
for i,f in enumerate(a['findings'],1): print(i,f['kind'],f.get('severity'),f.get('output'),f.get('versions'),f.get('fixed_in'))
E
python3 $TMPDIR/s/c.py; grep -n -i -E "intraparietal|postcentral|onset|photodiode|trials were (excl|rej)|0 s|epilepto" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claim_tests.py; grep -n "def " numbers_seeg.py; ls docs questions transcripts 2>&1
```

```
Exit code 2
"""The criteria of claims/rockhill-2024.yaml, applied to the results of numbers_seeg.participant.

A run of the tests is described by `View`: a seed (0 to 4), a reading of M5 (inter-trial window, "a" or "b"), of M8 (value
of an area, "a" each label by itself, "b" cortex and white matter pooled), of M9 (all formats, "a" lowest accuracy, "b"
all trials together), of M11 (significant points, "a" one-sample cluster test, "b" two-sample cluster test, "b05" the
same at alpha 0.05, "c" image above 0.025) and of the parietal lobe (with or without postcentral). The defaults are the
readings the claims file calls best supported. Lobes, bands and rules are those of M8, M11 and the criteria.
Band edges are taken as 4 <= theta < 8 <= alpha < 13 <= beta <= 30 < gamma (standard choice).
"""
from dataclasses import dataclass, replace
from itertools import combinations, permutations

import numpy as np
import pandas as pd

from numbers_seeg import FORMATS, FREQS, IGNORE, THRESH, TIMES

FRONTAL = ("superiorfrontal rostralmiddlefrontal caudalmiddlefrontal parsopercularis parstriangularis parsorbitalis "
           "lateralorbitofrontal medialorbitofrontal precentral paracentral frontalpole").split()
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A75 "def clock_offset" numbers_seeg.py; grep -n -B3 -A45 "def trials" numbers_seeg.py; grep -n -A45 "def reject\|def threshold" numbers_seeg.py; sed -n 1,75p numbers_seeg.py
```

```
277:def clock_offset(sub, t, aux, fs):
278-    """Seconds to add to the times of the events file to put them on the recording's clock, with its evidence.
279-    From the photodiode sample of the behaviour table where it exists (it is in samples of the original recording),
280-    else from the photodiode channel: the offset at which the fixation times meet its steps, less EDGE, the median lag
281-    of that measure behind the photodiode sample in the participants that have both (printed in the notebook)."""
282-    fix = t["events"].query("trial_type == 'FixationOnset'").onset.values
283-    offs, sc = photodiode_scores(aux, fix)
284-    ch = max(sc, key=lambda c: np.abs(sc[c]).max())
285-    k = np.abs(sc[ch]).argmax()
286-    away = np.abs(offs - offs[k]) > 1
287-    r = dict(sub=sub, channel=ch, photodiode=offs[k], score=abs(sc[ch][k]), next_best=np.abs(sc[ch][away]).max(), as_filed=abs(sc[ch][0]))
288-    if "pd_parser_sample" in t["beh"]:
289-        p = t["beh"].pd_parser_sample.dropna().values / fs
290-        r["sample"] = float(np.median(p - fix)) if sub != "84" else float(np.median(p[1:] - fix[:-1]))
291-        r["offset"] = r["sample"]
292-        # the channel at the known offset, for participants where another step scores higher
293-        near = np.abs(offs - r["sample"]) < 0.1
294-        ch2 = max(sc, key=lambda c: np.abs(sc[c][near]).max())
295-        r.update(channel=ch2, photodiode=offs[near][np.abs(sc[ch2][near]).argmax()], score=np.abs(sc[ch2][near]).max(),
296-                 next_best=np.abs(sc[ch2][np.abs(offs - r["sample"]) > 1]).max(), as_filed=abs(sc[ch2][0]))
[... 224 more lines not kept]
```

**Agent**

Nearly everything matches the printed outputs. I'm checking the cell labels, the remaining criteria code and a few figures before I write the report.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/t.py <<'E'
import json,base64,os,yaml
from math import comb
nb=json.load(open('reproduce_rockhill_2024.ipynb'))
a=yaml.safe_load(open('rockhill-2024-01.yaml'))
lab={}
for i,c in enumerate(nb['cells']):
    m={k:v for k,v in c['metadata'].items() if k!='execution'}
    if m: print(i,m)
    s=json.dumps(c)
    for o in set([x['output'] for x in a['outcomes']]+[x.get('output') or 'zzzz' for x in a['findings']]):
        if o in s: lab.setdefault(o,[]).append(i)
print('labels found literally:',lab)
for i,c in enumerate(nb['cells']):
    for x in c.get('outputs',[]):
        if 'image/png' in x.get('data',{}):
            open(f"{os.environ['TMPDIR']}/f{i}.png",'wb').write(base64.b64decode(x['data']['image/png']))
        for k in x.get('metadata',{}): print('outmeta',i,k)
print(comb(42,3),comb(37,3),comb(55,3))
E
python3 $TMPDIR/s/t.py; ls $TMPDIR/*.png
grep -n "wm-lh-superiortemporal\|3,\?710\|855\|0\.932\|0\.957" README.md rockhill-2024-01.yaml | head; grep -n "3710\|3,710\| 855 \|first fixation" $TMPDIR/nb.txt | head
```

```
5 {'tags': ['finding-truncated-recording']}
7 {'tags': ['finding-event-clock']}
9 {'tags': ['finding-fixation-mark']}
11 {'tags': ['finding-sub84-trial-order']}
13 {'tags': ['finding-metadata-and-timing']}
16 {'tags': ['sanity']}
24 {'tags': ['claim:fig3-significant-contact-counts']}
28 {'tags': ['claim:fig3-accuracy-above-chance']}
31 {'tags': ['claim:results-all-four-formats-74']}
35 {'tags': ['claim:fig4a-left-parietal-lingual-highest']}
37 {'tags': ['claim:fig4a-parietal-bilateral-left-inferior']}
40 {'tags': ['claim:fig4b-top-three-contacts']}
43 {'tags': ['claim:fig4-frontoparietotemporal-network']}
48 {'tags': ['claim:fig5a-beeps-temporal-parietal']}
51 {'tags': ['claim:fig5a-6a-left-putamen-best-subcortical']}
53 {'tags': ['claim:fig6a-putamen-similar-to-superior-temporal']}
56 {'tags': ['claim:fig5b-beeps-top-three-contacts']}
58 {'tags': ['claim:fig5b-beeps-spectral-features']}
61 {'tags': ['claim:fig6a-spoken-superior-temporal-best']}
64 {'tags': ['claim:fig6b-spoken-top-three-contacts']}
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 95,420p claim_tests.py
```

```
# --- M10
    def best(self, score, n=3, ordered=True):
        """Every ordered set of the n contacts with the highest accuracy, ties giving more than one."""
        cut = np.sort(score)[::-1][n - 1]
        top = np.flatnonzero(score > cut)
        tie = np.flatnonzero(np.isclose(score, cut))
        out = []
        for extra in combinations(tie, n - len(top)):
            s = np.concatenate([top, extra]).astype(int)
            for p in permutations(s) if ordered else [tuple(s[np.argsort(-score[s], kind="stable")])]:
                if all(score[p[i]] >= score[p[i + 1]] - 1e-9 for i in range(n - 1)):
                    out.append(p)
        return out

    def show(self, i, score):
        return f"sub-{self.sub[i]} {self.name[i]} ({self.label[i]}) {score[i]:.3f}"

    # --- M11
    def points(self, i, fmt, v):
        """(significant, positive) masks, 51 x 501, of one contact."""
[... 306 more lines not kept]
```

**Agent**

# Verifier report, round 2: rockhill-2024-01

Cell numbers are those of the present notebook. The claims file and the attempt record both list 28 claims. The recorded outcomes are 14 reproduced, 5 partially reproduced and 9 not reproduced. They match cell 110, as do all the `assumed` flags (17) and `seed_sensitive` flags (6).

**Correction to round 1.** My opening sentence gave 14 / 6 / 8. My own table gave 13 / 5 / 10, and the record carries the table's outcomes correctly.

## 1. Outcomes and assumptions

I agree with all 28 outcomes. Two differ from my round-1 outcomes:

- **fig7b-arabic-top-three-contacts, now partially reproduced: agree.** Lateral occipital, fusiform and superior parietal contacts cover two of the three areas (cell 73). It is weak: seeds 1 and 2, M5 (b), and leaving out sub-72 all give not reproduced.
- **fig7b-arabic-spectral-features, reproduced: agree, given the rule that the claim's own seed decides.** I gave partial in round 1. Seeds 0 and 3 now meet the full criterion; the other three seeds, M5 (b) and M11 (c) give partial (cell 75). `docs/protocol.md` was not supplied, so I take the seed rule from the author's response.

All 17 `assumed: true` outcomes state their assumption, and each assumption is reasonable:

| Assumption | Assessment |
|---|---|
| M5 (a), mirrored inter-trial window | Reasonable. The claims file prefers it, and (b) overlaps the previous stimulus window after 602 of 707 sounds (cell 19). It changes six outcomes. |
| M11 (a), one-sample cluster test | Reasonable from the Methods. The record says that the only script is an older one and that the final code uses (c). It changes six outcomes. |
| M8 (a), best label of an area | Reasonable, as the maps colour single parcels. Its bias towards large areas is stated. |
| M9 (a), lowest of four accuracies | Reasonable. |
| Parietal lobe without postcentral cortex | Reasonable, but it alone decides fig8a-dots-right-parietal-lower. The record says so. |

**Claims file.** Every quote is in the paper's text. I found no misreading that changes a criterion.

## 2. Sentences against the printed outputs

The Summary's and README's outcome tables are correct. These statements are not supported, or only partly:

**Wrong**

1. **Cell 89 and the note of fig8b-dots-spectral-features:** "No single contact shows all three."
   - Cell 88 prints LOLES2 with alpha 465/0.00, beta 24/0.38 and high-frequency 950/1.00.
   - By the claims file's rule (more than half negative is a decrease), LOLES2 shows all three. Its beta part rests on 24 points.
2. **Note of fig6b-spoken-spectral-features:** "It is reproduced too, by 855 of 3,710 choices."
   - Cell 66 prints 4,902 of 11,480.
   - 3,710 is printed nowhere. It looks like a leftover from the incomplete list of tied choices, which was corrected for fig6b-spoken-top-three-contacts only.
3. **Note of fig8b-dots-top-three-contacts:** "The third is 0.934 to 0.957 over the five seeds."
   - Cell 86 gives 0.971 for seed 1, so the range is 0.934 to 0.971.
4. **Note of fig6a-putamen-similar-to-superior-temporal:** "0.763 against 0.922 and 0.932."
   - Cell 53 prints 0.93145, which is 0.931.

**Incomplete or overstated**

5. **Cell 80, the note of fig8a-dots-left-parietal-best and finding 14:** with postcentral cortex "the right parietal lobe is first (0.762)".
   - This holds for the claim's own seed. In seeds 2 and 4 the left lobe stays first and the form gives reproduced (cell 79).
6. **Finding 6:** "The stimulus follows the fixation by 1.09 to 1.12 s in every trial."
   - Cell 13 leaves out sub-84 and all catch trials.
7. **Finding 1 and cell 6:** the first fixation is at about 5.0 s in every file but that of sub-84.
   - No output prints this.
8. **Cell 108:** the onset fractions for beeps and spoken numbers are "much closer" to the paper's.
   - True for beeps (28.3% against 11.2%; paper 30.4%). For spoken numbers the gain is modest (40.4% against 33.0%; paper 37.5%).
9. **Notes of fig7a-arabic-regions, fig7b-arabic-top-three-contacts and fig7b-arabic-spectral-features:** these omit single-participant effects that other notes give (cell 106).
   - Without sub-91, fig7a becomes partial.
   - Without sub-72, the best contacts become not reproduced.
   - Without sub-72 or sub-91, the spectral features become partial.

None of these changes an outcome. I found no other unsupported sentence in the "Result" conclusions, the Summary, the README or the notes.

**Not checkable here.** Statements about what the reader answered, because `questions/rockhill-2024.yaml` was not supplied.

**My round-1 reasons.** The record states them faithfully, with the table text nearly verbatim and the numbered problems condensed under the right claims. All 28 round-1 outcomes and the one disagreement are correct.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Lobe form for dots | Resolved. Every lobe is pooled in the same way (cell 79). |
| 2. M11 | Resolved as disclosure. It is stated as an assumption and tabulated (cells 105, 106). It now changes six outcomes, not seven. |
| 3. Seed dependence | Resolved. Six claims are flagged. |
| 4. Postcentral cortex | Resolved as disclosure (cell 84, finding 14). |
| 5. Sound onset variant | Resolved. It is shown for the Figure 4 claims too, and would change five outcomes. |
| 6. M8 (a) favours large areas | Resolved as disclosure, with chance probabilities (cells 70, 81). |
| 7. Contacts listed as epileptogenic | Resolved. No outcome changes without them (cell 105). |
| 8. Few high-frequency contacts | Resolved. Stated in cells 96 and 101. |
| 9. Lenient threshold | Resolved (cell 20). |
| 10. M5 (b) overlap | Resolved (cell 19). |
| 11. "Fewer contacts" remark | Resolved (cell 80). |
| Could not check: sub-83, trial rejection, photodiode spread | Resolved (cells 16, 105 to 107). |
| Could not check: protocol, questions file, published figures | Still open; not supplied. |

**What remains that bears on a conclusion**

- The false sentence in cell 89 is the only error inside a "Result" conclusion. It should be corrected there and in the note.
- Notes 2 to 4 in section 2 need their numbers corrected.
- The lobe comparison with postcentral cortex should say that it depends on the seed.
- M5, M11 and the time zero of sounds can be settled only by the paper's authors. The record asks them.

## 4. Findings rated `critical`

Findings 1, 2 and 3 are rated `critical`. Each names a cell that exists. None gives `versions` or `fixed_in`, so there is no version to compare.

**Finding 1, event times not on the recording's clock (`finding-event-clock`, cell 7): shown, `critical` is right.**
- Cell 7 shows sub-73 (10.24 s) and sub-92 (68.03 s). At the filed times the photodiode step and the auditory response are absent; after the shift both appear.
- Cell 16 gives the other participants: shifts of 10.2 to 487.6 s in 11 of 12, and agreement with the behaviour table's samples in sub-85, 86, 90, 91 and 92.
- Cell 24 gives the 1.2% to 4.4% against 8.9% to 33.0%.
- The 5.0 s first fixation is not printed. The cropped-copy origin is an inference, and is worded as one.

**Finding 2, the fixation event is the stimulus in seven participants (`finding-fixation-mark`, cell 9): shown, `critical` is right.**
- Cell 9 shows one participant of each kind. In sub-84 the opposite step comes 1.1 s before the mark (0.86); in sub-79 it comes 1.1 s after (1.04).
- For sub-79 the printed trace is saturated on both sides of the mark, so only the step ratio shows it.
- Cell 16 supports all seven. Their auditory response peaks at -0.84 to -0.91 s with the clock correction only, and at +0.15 to +0.26 s after both corrections. It also supports sub-72 and 73.

**Finding 3, sub-84 one trial out of step (`finding-sub84-trial-order`, cell 11): shown, `critical` is acceptable.**
- Cell 11 prints 0 of 175 events matching the row of the same rank, 174 matching the next row, and 137 of 174 rows changing format.
- That sounds and responses are misassigned too follows from the pairing; it is not printed.
- This is the least clear of the three ratings, because the behaviour table's `pd_parser_sample` column reveals the error and allows the repair. I would keep `critical`: the two tables have equal counts (175 and 175), nothing flags the shift, and pairing them in order silently gives most trials the wrong format.

## End of run

14 turns, 3 minutes, $2.15 at API prices, result: success.
