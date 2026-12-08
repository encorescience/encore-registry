# matran-fernandez-2017 · claims-check · run 47013914663

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ | grep -i matran; cat claims/matran-fernandez-2017.yaml; grep -n "Reader" -A40 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper/ | grep -i 0178498; python tools/claims_check.py claims/matran-fernandez-2017.yaml paper/10.1371-journal.pone.0178498.txt | tail -20; wc -l claims/matran-fernandez-2017.yaml paper/10.1371-journal.pone.0178498.txt
```

**Agent calls Bash**

```bash
grep -n "Reader" docs/protocol.md | head
```

Result: not kept, because it reads the paper's text.

```
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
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

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0178498.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0178498.txt",
 "offset": 1625,
 "limit": 430
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the claims file.

**Agent calls Read**

```json
{
 "file_path": "claims/matran-fernandez-2017.yaml",
 "limit": 700
}
```

```
1	# Claims for Matran-Fernandez and Poli (2017), PLOS ONE, doi:10.1371/journal.pone.0178498, on
2	# PhysioNet ltrsvp.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC5451058, JATS
7	# flattened to paper/10.1371-journal.pone.0178498.txt). Introduction, Materials and methods,
8	# Results, Discussion, Conclusions, Tables 1 to 10 and the figure legends. The paper has no
9	# supplement. No PDF was supplied, so Figures 4 to 9 were not seen, only their legends and
10	# the sentences that cite them. The equations of the Group-member selection and Theoretical
11	# analysis sections are missing from the flattened text; their content is restated in the
12	# surrounding prose. Tables 5 and 6 mark significant cells in bold face, and the flattened
13	# text drops the bold, so which cells were significant is known only from the prose (all of
14	# Table 5; "most" of Table 6).
15	#
16	# Code read: the paper links no code. The SVM, LDA and neural network implementations, the
17	# grid of SVM C values and the neural network training settings are not given.
18	#
19	# Data the paper used: 11 volunteers (19 to 33 years, 4 female, 5 left-handed). EEG from 64
20	# ear-referenced channels, BioSemi ActiveTwo at 2048 Hz, band-pass filtered 0.15 to 28 Hz and
[... 680 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^- id:\|^  criterion\|^  statement\|^  source\|^  depends_on\|^  data\|^  inferred\|^  statistics\|^checks" claims/matran-fernandez-2017.yaml | awk -F: '$1>700'
```

```
1039:  criterion: Per the Methods (Collaborative classification; Group-member selection), the
1045:- id: table4-selection-smaller-groups
1046:  statement: With group selection, smaller groups reach a given AUC; the smaller delta, the
1048:  source: Results, Collaborative left vs right classification, paragraph 3; Table 4
1052:  depends_on:
1054:  criterion: From the recomputed Table 4, for each method, the smallest group size whose median
1058:- id: decision-fusion-beats-signal-fusion
1059:  statement: The two decision-level cBCIs (MC-cBCI, LDA-cBCI) outperform the signal-level
1062:  source: Discussion, paragraphs 10 and 11; Tables 4 to 6
1065:  depends_on:
1067:  criterion: The paper reports no test. From the recomputed Tables 4 and 5, over the cells
1073:- id: table5-gain-over-average
1074:  statement: At 6 Hz every cBCI type, at every delta and group size, outperforms the average
1076:  source: Results, Comparison of the cBCI with the average group member, paragraphs 1 and 2;
1083:  statistics:
1089:  depends_on:
1500:  criterion: Per cell, the change of each accepted group's outer-test AUC over the mean of its
1506:- id: table6-gain-over-best
1507:  statement: At 6 Hz the cBCIs outperform the best member of the group in virtually all cells
1509:  source: Results, Comparison of the cBCI with the best member of the group, paragraphs 1 and 2;
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
for c in d['claims']:
    if c['id'] in ('table4-cbci-auc','table5-gain-over-average','table6-gain-over-best','table8-cnn-correlation','table9-cnn-slope','table10-slope-correlation-ratio','table7-snn-localisation','snn-best-participant','fig9-best-group'):
        print('==',c['id'],len(c.get('expected',[])))
        for e in c.get('expected',[]):
            print(f"  {e['quantity']}: {e['value']} ± {e['tolerance']} {e.get('unit')}")
EOF
```

```
== table4-cbci-auc 102
  SC-cBCI, delta 5%, group size 2: 0.84 ± 0.084 AUC
  SC-cBCI, delta 5%, group size 3: 0.9 ± 0.09 AUC
  SC-cBCI, delta 10%, group size 2: 0.87 ± 0.087 AUC
  SC-cBCI, delta 10%, group size 3: 0.91 ± 0.091 AUC
  SC-cBCI, delta 10%, group size 4: 0.94 ± 0.094 AUC
  SC-cBCI, delta 10%, group size 5: 0.97 ± 0.097 AUC
  SC-cBCI, delta 15%, group size 2: 0.87 ± 0.087 AUC
  SC-cBCI, delta 15%, group size 3: 0.9 ± 0.09 AUC
  SC-cBCI, delta 15%, group size 4: 0.93 ± 0.093 AUC
  SC-cBCI, delta 15%, group size 5: 0.95 ± 0.095 AUC
  SC-cBCI, delta 15%, group size 6: 0.96 ± 0.096 AUC
  SC-cBCI, delta 20%, group size 2: 0.86 ± 0.086 AUC
  SC-cBCI, delta 20%, group size 3: 0.89 ± 0.089 AUC
  SC-cBCI, delta 20%, group size 4: 0.91 ± 0.091 AUC
  SC-cBCI, delta 20%, group size 5: 0.93 ± 0.093 AUC
  SC-cBCI, delta 20%, group size 6: 0.95 ± 0.095 AUC
  SC-cBCI, delta 20%, group size 7: 0.95 ± 0.095 AUC
  SC-cBCI, delta 20%, group size 8: 0.95 ± 0.095 AUC
  SC-cBCI, delta 25%, group size 2: 0.85 ± 0.085 AUC
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml,re
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
C={c['id']:c for c in d['claims']}
L=open('paper/10.1371-journal.pone.0178498.txt').read().split('\n')
def nums(a,b):
    out=[]
    for l in L[a-1:b]:
        l=l.strip()
        m=re.fullmatch(r'([+-]?\d+\.?\d*)%?( ± [\d.]+)?',l)
        if m: out.append(l)
    return out
def cmp(cid,a,b,skipfn,conv):
    t=[x for x in nums(a,b) if not skipfn(x)]
    e=[x['value'] for x in C[cid]['expected']]
    t=[conv(x) for x in t]
    print(cid,len(t),len(e),all(abs(x-y)<1e-9 for x,y in zip(t,e)) and len(t)==len(e))
deltas={'5%','10%','15%','20%','25%','100%'}
# table4 lines 475-839; skip delta labels and group sizes header
cmp('table4-cbci-auc',475,839,lambda x:x in deltas,float)
cmp('table5-gain-over-average',877,1241,lambda x:x in deltas,lambda x:float(x.rstrip('%')))
cmp('table6-gain-over-best',1281,1645,lambda x:x in deltas,lambda x:float(x.rstrip('%')))
def tab(a,b): return [x for x in nums(a,b) if '±' in x or '.' in x]
import itertools
t8=[float(x.split(' ±')[0]) for x in nums(1743,1805) if '±' in x]
print('t8',t8==[x['value'] for x in C['table8-cnn-correlation']['expected']])
s8=[float(x.split('± ')[1]) for x in nums(1743,1805) if '±' in x]
print('t8sd',s8==[x['tolerance'] for x in C['table8-cnn-correlation']['expected']])
t9=[float(x.split(' ±')[0]) for x in nums(1819,1881) if '±' in x]
print('t9',t9==[x['value'] for x in C['table9-cnn-slope']['expected']])
s9=[float(x.split('± ')[1]) for x in nums(1819,1881) if '±' in x]
print('t9sd',s9==[x['tolerance'] for x in C['table9-cnn-slope']['expected']])
t10=[float(x) for x in nums(1897,1959) if '.' in x]
print('t10',t10==[x['value'] for x in C['table10-slope-correlation-ratio']['expected']])
t2=[x for x in nums(205,291) if '±' in x]
e2=C['table2-participant-auc']['expected']
print('t2',[ (float(x.split(' ±')[0]),float(x.split('± ')[1])) for x in t2]==[(x['value'],x['tolerance']) for x in e2])
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
for c in d['claims'][13:]:
    c=dict(c); c.pop('expected',None)
    print(yaml.safe_dump(c,sort_keys=False,allow_unicode=True,width=110))
print(d.get('checks'))
EOF
```

```
id: table4-selection-smaller-groups
statement: With group selection, smaller groups reach a given AUC; the smaller delta, the smaller the group needed
  to reach, say, an AUC of 0.95.
source: Results, Collaborative left vs right classification, paragraph 3; Table 4
quote: For any particular level of performance one may want to achieve, say an AUC of 0.95, one can see in the table
  the benefit of our group selection strategy, that is, the smaller δ the smaller the group required to achieve
  the target level of performance.
depends_on:
- table4-cbci-auc
criterion: From the recomputed Table 4, for each method, the smallest group size whose median AUC is at least 0.95,
  per delta. Reproduced when, for each method, that size at delta 10% is smaller than at delta 100% (in Table 4,
  5 against 7 for SC-cBCI, 4 against 6 for MC and LDA), and the size never grows as delta falls among deltas where
  it exists.

id: decision-fusion-beats-signal-fusion
statement: The two decision-level cBCIs (MC-cBCI, LDA-cBCI) outperform the signal-level SC-cBCI, which still outperforms
  single-user BCIs; LDA weighting further raises average group performance over MC-cBCI.
source: Discussion, paragraphs 10 and 11; Tables 4 to 6
quote: As expected from previous literature [ 5 , 48 , 49 ], the latter outperformed the signal fusion level. However,
  even the SC-cBCI method was capable of outperforming single-user BCIs.
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
from itertools import combinations
a=[0.85,0.91,0.85,0.82,0.56,0.76,0.68,0.73,0.66,0.76]
for rel in (False,True):
  for op in ('<','<='):
    print('rel' if rel else 'abs',op)
    for d in (5,10,15,20,25):
        row=[]
        for r in range(2,10):
            cs=list(combinations(a,r)); n=0
            for c in cs:
                x=max(c)-min(c)
                if rel: x=x/max(c)
                x=round(x*100,6)
                n+= (x<d) if op=='<' else (x<=d)
            row.append(f"{100*n/len(cs):.1f}")
        print(d,row)
# decision fusion check
EOF
```

```
abs <
5 ['15.6', '1.7', '0.0', '0.0', '0.0', '0.0', '0.0', '0.0']
10 ['46.7', '16.7', '3.8', '0.4', '0.0', '0.0', '0.0', '0.0']
15 ['62.2', '30.0', '11.4', '3.2', '0.5', '0.0', '0.0', '0.0']
20 ['82.2', '61.7', '43.3', '28.2', '16.2', '7.5', '2.2', '0.0']
25 ['88.9', '72.5', '54.8', '38.1', '23.8', '12.5', '4.4', '0.0']
abs <=
5 ['17.8', '1.7', '0.0', '0.0', '0.0', '0.0', '0.0', '0.0']
10 ['53.3', '20.8', '5.7', '0.8', '0.0', '0.0', '0.0', '0.0']
15 ['66.7', '35.8', '15.7', '5.2', '1.0', '0.0', '0.0', '0.0']
20 ['86.7', '67.5', '47.6', '30.2', '16.7', '7.5', '2.2', '0.0']
25 ['91.1', '78.3', '64.8', '52.0', '40.5', '30.0', '20.0', '10.0']
rel <
5 ['15.6', '1.7', '0.0', '0.0', '0.0', '0.0', '0.0', '0.0']
10 ['31.1', '5.8', '0.5', '0.0', '0.0', '0.0', '0.0', '0.0']
15 ['55.6', '26.7', '10.0', '2.8', '0.5', '0.0', '0.0', '0.0']
20 ['71.1', '43.3', '23.3', '10.7', '3.8', '0.8', '0.0', '0.0']
25 ['82.2', '61.7', '43.3', '28.2', '16.2', '7.5', '2.2', '0.0']
rel <=
5 ['15.6', '1.7', '0.0', '0.0', '0.0', '0.0', '0.0', '0.0']
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
C={c['id']:c for c in d['claims']}
e={x['quantity']:x['value'] for x in C['table4-cbci-auc']['expected']}
for m in ('MC','LDA'):
    ge=gt=n=0
    for k,v in e.items():
        if k.startswith('SC'):
            o=e[k.replace('SC',m,1)]; n+=1; ge+=o>=v; gt+=o>v
    print(m,n,ge,gt)
EOF
```

```
MC 34 33 29
LDA 34 33 27
```

**Agent calls Grep**

```json
{
 "pattern": "10 participants|of 10|sets of 10|C\\(10|10 per-participant|17 and 18|Previous targets are read|hidden size|5% from the rounded",
 "path": "claims/matran-fernandez-2017.yaml",
 "output_mode": "content"
}
```

```
23:# London (640 by 640 px, 11.5 by 11.8 degrees) in RSVP bursts of 100 images at 5, 6 and 10 Hz,
29:# participant 11 no usable 10 Hz data (Table 2), so each rate has 10 participants. The
36:# Single-user BCI: linear SVM; outer loop of 10 random 75/25 train/test splits; inside each,
60:#     a Wilcoxon signed-rank test on the 10 per-participant pairs; (b) a Mann-Whitney U test
61:#     of the two sets of 10 values. The outer-loop value per participant is (i) the mean or
69:#     5% from the rounded 6 Hz means of Table 2, so it is the main reading. "Below" is read as
242:    epochs at 10 Hz. Previous targets are read as any target, lateral or central. Reproduced
255:    PO7/PO8 of 10 Hz lateral-target epochs, the "2-3" group against all other groups of Fig
459:    the 10 per-participant pairs, (b) Mann-Whitney U on the two sets of 10, with the outer
612:  criterion: Over all C(10, r) groups of the 10 participants with 6 Hz data, the percentage
1947:  criterion: Tables 5 and 6 recomputed at 5 and 10 Hz (10 participants each). Group selection
2021:    on the 56 features, lateral targets for training, hidden size and activation chosen on
2054:    and then decrease for the higher presentation rate of 10 Hz
2271:    Discussion, paragraphs 17 and 18
```

**Agent**

Making the edits now. Header first.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "# participant 11 no usable 10 Hz data (Table 2), so each rate has 10 participants. The",
 "new_string": "# participant 11 no usable 10 Hz data (Table 2), so 5 Hz has 11 participants and 6 and 10 Hz\n# have 10 each. The"
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "#     a Wilcoxon signed-rank test on the 10 per-participant pairs; (b) a Mann-Whitney U test\n#     of the two sets of 10 values.",
 "new_string": "#     a Wilcoxon signed-rank test on the per-participant pairs (11 at 5 Hz, 10 at 6 and 10\n#     Hz); (b) a Mann-Whitney U test of the two sets of per-participant values."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Read**

```json
{
 "file_path": "claims/matran-fernandez-2017.yaml",
 "offset": 66,
 "limit": 30
}
```

```
66	#     Bonferroni over three pairs; (c) pairwise Wilcoxon signed-rank tests on participants
67	#     with data at both rates, Bonferroni over three pairs.
68	#   - Delta units. Readings: (a) an absolute AUC difference (5% = 0.05); (b) a difference
69	#     relative to the group's best AUC. Reading (a) reproduces Table 3's 15% and 1% for delta
70	#     5% from the rounded 6 Hz means of Table 2, so it is the main reading. "Below" is read as
71	#     strictly less than.
72	#   - The data the LDA of the LDA-cBCI and the LDA regressor of the cNN-BCI are fitted on.
73	#     Readings: (a) the members' classifier outputs on the training set of the outer split;
74	#     (b) cross-validated outputs from the inner loop.
75	#   - The trial split for groups. All members of a group share the outer split of trials;
76	#     how that is drawn is not stated. Readings: (a) one split of the trials common to all
77	#     members; (b) each member's own split, keeping trials in the test set of all members.
78	#   - The SVM C grid and the neural network training (folds, optimiser, seeds). Not given; a
79	#     standard choice is made and the outcome rests on it.
80	#   - "Median" in Tables 4 to 6. Readings: (a) over all accepted groups and the 10 outer
81	#     splits pooled; (b) over groups of each group's mean over splits.
82	#   - Percent changes in Tables 5 and 6. Readings: (a) the absolute AUC difference times 100;
83	#     (b) the difference relative to the reference AUC, times 100.
84	#   - The Bonferroni family for the Kolmogorov-Smirnov tests of Tables 5 and 6. Readings: (a)
85	#     all non-empty cells of the table (102); (b) the cells of one method (34); (c) the cells of
[... 10 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "#     relative to the group's best AUC. Reading (a) reproduces Table 3's 15% and 1% for delta\n#     5% from the rounded 6 Hz means of Table 2, so it is the main reading. \"Below\" is read as\n#     strictly less than.",
 "new_string": "#     relative to the group's best AUC. From the rounded 6 Hz means of Table 2, reading (a)\n#     with \"below\" as strictly less than gives every cell of Table 3 to within 2 percentage\n#     points (46.7% against 48% at delta 10% for pairs; 82.2, 61.7, 43.3, 28.2, 16.2, 7.5, 2.2\n#     and 0% against the printed row at delta 20%); reading (b) gives 31% of pairs at delta\n#     10%, and \"at most\" gives 53%. So (a) with strict inequality is the main reading."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "#   - Which groups are formed for Tables 8 to 10. Read as all C(N, r) groups (as in the\n#     Collaborative left vs right classification section).",
 "new_string": "#   - Which groups are formed for Tables 8 to 10. Read as all C(N, r) groups (as in the\n#     Collaborative left vs right classification section). The tables stop at size 9 at every\n#     rate although 5 Hz has 11 participants; the paper does not say why.\n#   - How the localisation networks are cross-validated (\"train (through cross-validation)\",\n#     \"the training set of each fold\"). Readings: (a) the outer 75/25 splits of the\n#     classification, predictions on the outer test sets; (b) a k-fold cross-validation with\n#     out-of-fold predictions, k not given."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "    the 10 per-participant pairs, (b) Mann-Whitney U on the two sets of 10, with the outer",
 "new_string": "    the per-participant pairs (11 at 5 Hz, 10 at 6 and 10 Hz), (b) Mann-Whitney U on the two\n    sets of per-participant values, with the outer"
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "  criterion: Tables 5 and 6 recomputed at 5 and 10 Hz (10 participants each). Group selection",
 "new_string": "  criterion: Tables 5 and 6 recomputed at 5 Hz (11 participants) and 10 Hz (10 participants). Group selection"
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "    Discussion, paragraphs 17 and 18",
 "new_string": "    Discussion, the paragraphs beginning \"Considering this\" and \"In the collaborative case\""
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "  criterion: Per participant and rate, the sum of the reported counts over the 24 bursts; the\n    mean over participants; sensitivity is that mean over 240 (Table 1 footnote).",
 "new_string": "  criterion: Per participant and rate, the sum of the reported counts over the 24 bursts; the\n    mean over participants; sensitivity is that mean over 240 (Table 1 footnote). The paper's\n    6 Hz values disagree (186.7 of 240 is 77.8%, not 78.8%); each lies within the other's\n    tolerance, so both are kept as printed."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "    spanning 11.5 degrees (Methods, Experimental design), so about 66.8 px.",
 "new_string": "    spanning 11.5 degrees (Methods, Experimental design), so about 66.8 px. The paper gives\n    \"11.5 by 11.8\" without saying which is horizontal; with 11.8 degrees the cut is 65.1 px,\n    shown as a variant."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "    and more than half of the values are above 0.6. The paper does not say",
 "new_string": "    and more than half of the values are above 0.6 (the paper gives no threshold for \"well\n    above\"; 0.6 is a choice made here). The paper does not say"
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Grep**

```json
{
 "pattern": "Predictions on the outer test sets|the ratio falls from size 2 to size 9 at each",
 "path": "claims/matran-fernandez-2017.yaml",
 "output_mode": "content",
 "-B": 3,
 "-A": 3
}
```

```
2389-    unit: ratio
2390-  criterion: The ratio of the recomputed Table 9 mean to the Table 8 mean, and for single users
2391-    of the Table 7 means. Reproduced when at least 20 of the 24 values are within tolerance,
2392:    the ratio falls from size 2 to size 9 at each rate, and the single-user ratios lie between
2393-    0.4 and 0.65 (about 0.5, as the Discussion says; Table 7 gives 0.53 to 0.58).
2394-- id: fig9-best-group
2395-  statement: The best localising group, of size 7 at 6 Hz, reaches a correlation of 0.72, the
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "    the ratio falls from size 2 to size 9 at each rate, and the single-user ratios lie between\n    0.4 and 0.65 (about 0.5, as the Discussion says; Table 7 gives 0.53 to 0.58).",
 "new_string": "    the ratio falls from size 2 to size 9 at each rate, the 6 Hz ratio is the highest at each\n    size (Table 10 and the sentence citing it), and the single-user ratios lie between 0.4 and\n    0.65 (about 0.5, as the Discussion says; Table 7 gives 0.53 to 0.58; the band is a choice\n    made here)."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Grep**

```json
{
 "pattern": "id: table7-snn-localisation",
 "path": "claims/matran-fernandez-2017.yaml",
 "output_mode": "content"
}
```

```
2002:- id: table7-snn-localisation
```

**Agent calls Read**

```json
{
 "file_path": "claims/matran-fernandez-2017.yaml",
 "offset": 2030,
 "limit": 12
}
```

```
2030	  - quantity: mean slope, 10 Hz
2031	    value: 0.11
2032	    tolerance: 0.07
2033	    unit: slope
2034	  criterion: Per the Methods (Collaborative target localisation), one network per participant
2035	    on the 56 features, lateral targets for training, hidden size and activation chosen on
2036	    the training set; the target is the centroid x coordinate. Predictions on the outer test
2037	    sets of the 10 splits pooled per participant; the slope is that of predicted on real x.
2038	    The targets entering the measures are read as in the header. Reproduced when, under one
2039	    reading, all six values are within tolerance and 6 Hz has the highest mean correlation.
2040	- id: snn-best-participant
2041	  statement: The best single-user localisation is participant 3 at 6 Hz, with correlation 0.43
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "    the training set; the target is the centroid x coordinate. Predictions on the outer test\n    sets of the 10 splits pooled per participant; the slope is that of predicted on real x.\n    The targets entering the measures are read as in the header.",
 "new_string": "    the training set; the target is the centroid x coordinate. The cross-validation scheme is\n    not given; readings (header) (a) predictions on the outer test sets of the 10 splits\n    pooled per participant, (b) out-of-fold predictions of a k-fold cross-validation. The\n    slope is that of predicted on real x (Discussion, beta = rho times sigma_output over\n    sigma_input). The targets entering the measures are read as in the header."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "Previous targets are read as any target, lateral or central. Reproduced",
 "new_string": "The paper does not say whether the previous\n    target may be central; readings (i) any target, (ii) lateral targets only. Reproduced"
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
tail -5 claims/matran-fernandez-2017.yaml
```

```
unit: slope
  criterion: The maximum correlation over all groups, sizes and rates of table8-cnn-correlation,
    and that group's slope. Reproduced when both are within tolerance and the best group is
    of size 7 at 6 Hz; partially reproduced when the values are within tolerance but the best
    group is of another size or rate.
```

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -20'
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
  - Open. Eq 1 and Eq 2 were lost in extracti
[... 20 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "21%|up to 21",
 "path": "paper/10.1371-journal.pone.0178498.txt",
 "output_mode": "content"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> claims/matran-fernandez-2017.yaml <<'EOF'
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header, data. Said each rate has 10 participants; Table 2 has values for all 11 participants at 5 Hz (only 6 and 10 Hz miss one). Corrected.
  - Header, Table 2 last row, and table2-inner-outer-agree. The readings named 10 per-participant pairs; there are 11 at 5 Hz. Corrected.
  - other-rates-similar. The criterion said 10 participants at 5 and 10 Hz; 5 Hz has 11. Corrected.
  - Header, delta units. The main reading was justified by the delta 5% cells, where the relative reading gives the same counts. Recomputed from the rounded 6 Hz means of Table 2, the absolute reading with strict inequality gives all of Table 3 within 2 points while the relative reading (31% against 48% of pairs at delta 10%) and "at most" (53%) do not; the justification now says so.
  - Header, open details. Added the localisation networks' cross-validation scheme, which the Methods leave open ("train (through cross-validation)", "the training set of each fold"); table7-snn-localisation fixed the outer 75/25 splits without saying the paper does not; it now names both readings.
  - Header, open details. Noted that Tables 8 to 10 stop at size 9 at every rate although 5 Hz has 11 participants.
  - table7-snn-localisation. Cited the Discussion equation (beta = rho sigma_output / sigma_input) for regressing predicted on real x.
  - table10-slope-correlation-ratio. Source cited Discussion paragraphs 17 and 18, which hold the equation of rho and beta; the quoted sentences are in the paragraphs beginning "Considering this" and "In the collaborative case". The statement says the ratio is highest at 6 Hz but the criterion did not test it; added. Said the 0.4 to 0.65 band is a choice made here.
  - table1-plane-counts. Noted the paper's inconsistency at 6 Hz (186.7 of 240 is 77.8%, printed 78.8%); both values kept, each within the other's tolerance.
  - lateral-target-counts. The paper gives 11.5 by 11.8 degrees without saying which is horizontal; added the 11.8 degree cut (65.1 px) as a variant.
  - fig5-epoch-counts-by-distance. Counting central targets as previous targets was fixed without saying the paper is silent; it now names both readings.
  - table2-top-quartile. Said that the 0.6 threshold for "well above" chance is a choice made here, not the paper's.
  - Open. The abstract reports median improvements of up to 21% for groups of size 3; no table or sentence of the Results gives this number (Table 5 gives at most 14.2% for size 3), so no claim is written from it.
  - Open. The pass rules that accept a share of cells within tolerance (26 of 31 in table2-participant-auc, 24 of 28 in table3-accepted-groups, 90% in tables 5 and 6, 20 of 24 in tables 8 to 10) and the Spearman tests of fig6 and fig7 are this file's operational choices; the paper gives no such rule.
  - Open. The second p-value of the peak-amplitude test is printed for 5 vs 6 Hz and contradicts the next sentence; the misprint reading (6 vs 10 Hz) cannot be confirmed from the paper.
  - Open. No PDF was supplied, so Figures 4 to 9 and the bold marks of Tables 5 and 6 could not be read; which Table 6 cells are significant is unknown.
EOF
python tools/claims_check.py claims/matran-fernandez-2017.yaml paper/10.1371-journal.pone.0178498.txt | tail -5
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes: `claims/matran-fernandez-2017.yaml: 26 claims, 26 quotes, 8 statistical values, 0 problems`. It ran again after my edits with the same result.

The claims file's expected values match the paper. I compared Tables 2, 3, 4, 5, 6, 8, 9 and 10 cell by cell, and the values in the text. The statistics recorded are all results, not thresholds used to count units. No claim draws on anything outside this paper.

**Changes, by claim**
- **Opening comment (data):** it said each rate has 10 participants. Table 2 has all 11 at 5 Hz. Corrected here, in the readings for Table 2's last row and in `table2-inner-outer-agree` (11 pairs at 5 Hz), and in `other-rates-similar`.
- **Opening comment (delta units):** the main reading was justified only by the delta 5% cells, and the other reading gives the same counts there. I recomputed Table 3 from the rounded 6 Hz values in Table 2:
  - An absolute AUC difference, strictly below delta, gives every cell within 2 points.
  - A difference relative to the best AUC gives 31% of pairs at delta 10%, against the printed 48%. Counting "at most" delta gives 53%.
  - The justification now says this.
- **Opening comment (open details):** added how the localisation networks are cross-validated, which the Methods leave open. Also noted that Tables 8 to 10 stop at group size 9 even though 5 Hz has 11 participants.
- **`table7-snn-localisation`:** the criterion fixed the outer 75/25 splits as if the paper said so. It now names two readings. It also cites the Discussion equation for regressing predicted x on real x.
- **`table10-slope-correlation-ratio`:** the source pointed at the wrong Discussion paragraphs; it now names the ones holding the quoted sentences. The criterion now tests "highest at 6 Hz", which the statement claims. It says the 0.4 to 0.65 band is a choice made here.
- **`table1-plane-counts`:** noted that the paper's 6 Hz numbers disagree (186.7 of 240 is 77.8%, printed as 78.8%). Each is within the other's tolerance, so both stay as printed.
- **`lateral-target-counts`:** the paper does not say which of 11.5 or 11.8 degrees is horizontal. Added the 11.8 degree cut-off (65.1 px) as a variant.
- **`fig5-epoch-counts-by-distance`:** whether the previous target can be a central one is now named as open, with both readings.
- **`table2-top-quartile`:** the criterion now says the 0.6 threshold for "well above chance" is a choice made here, not the paper's.

**What remains open**
- The abstract's "up to 21% for groups of size 3" appears nowhere in the Results; Table 5 gives at most 14.2% for size 3. I wrote no claim from it.
- Several pass rules are the file's own, not the paper's: accepting a share of cells within tolerance (26 of 31, 24 of 28, 90%, 20 of 24), and the Spearman tests in the Fig 6 and Fig 7 claims.
- The second peak-amplitude p-value is printed as "5 vs 6 Hz", which contradicts the next sentence. Reading it as a misprint for 6 vs 10 Hz cannot be confirmed from the paper.
- There is no PDF, so Figures 4 to 9 and the bold marks in Tables 5 and 6 are unseen. Which Table 6 cells are significant is unknown.

The file is ready for an attempt: the `checks` entry has `ready: true`. Nothing was committed or pushed.

## End of run

36 turns, 3 minutes, $1.63 at API prices, result: success.
