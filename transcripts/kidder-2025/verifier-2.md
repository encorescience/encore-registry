# kidder-2025 · verifier-2 · run 52694544120

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.*' | head -100 | xargs ls -la; cat round-1-report.md
```

```
-rw-r--r-- 1 runner runner     8868 Dec 30 07:20 ./README.md
-rw-r--r-- 1 runner runner        0 Dec 30 07:42 ./bunfig.toml
-rw-r--r-- 1 runner runner    75827 Dec 30 07:20 ./kidder-2025-01.yaml
-rw-r--r-- 1 runner runner    58621 Dec 30 07:20 ./kidder-2025.yaml
-rw-r--r-- 1 runner runner    35114 Dec 30 07:20 ./objspace.py
-rw-r--r-- 1 runner runner        0 Dec 30 07:42 ./package-lock.json
-rw-r--r-- 1 runner runner        0 Dec 30 07:42 ./package.json
-rw-r--r-- 1 runner runner    64735 Dec 30 07:42 ./paper/10.1162-imag.a.1051.txt
-rw-r--r-- 1 runner runner        0 Dec 30 07:42 ./pnpm-lock.yaml
-rw-r--r-- 1 runner runner  1322102 Dec 30 07:20 ./reproduce_kidder_2025.ipynb
-rw-r--r-- 1 runner runner    12458 Dec 30 07:20 ./round-1-report.md
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 06:32 ./scripts
-rw-r--r-- 1 runner runner        0 Dec 30 07:42 ./yarn.lock
# Verifier report, round 1: doi:10.1162/imag.a.1051 on ds005648 v1.0.3

All 39 claims in the claims file are treated as tested in the notebook, and none is blocked. My outcomes are 27 reproduced, 8 partially reproduced and 4 not reproduced. In two of these (fig5-aspect-first and fig5a-category-best-intact) I depart from the outcome the notebook's code prints.

## A. Outcomes

| Claim | Outcome | Reason |
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cat kidder-2025-01.yaml | head -c 40000
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b8fb6f6b-2769-4102-b361-88005c30567c/tool-results/b86fhfuci.txt

Preview (first 2KB):
schema_version: 3
id: kidder-2025-01
datasets:
- archive: openneuro
  id: ds005648
  version: 1.0.3
  doi: 10.18112/openneuro.ds005648.v1.0.3
  relation: primary
paper: doi:10.1162/imag.a.1051
date: '2026-12-30'
entry: kidder-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat kidder-2025-01.yaml | tail -c +40001
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b8fb6f6b-2769-4102-b361-88005c30567c/tool-results/bmszwdqp7.txt

Preview (first 2KB):
g to the image assigned one value).
  - 'The linear model is judged over the readings that the authors'' deposited files support for all 20 participants
    and both stimulus types: single trials, all 1326 pairs, z-scored values, and the prior with no interval
    left out (g). Median images are a class of their own (a) or have the value 0.5 (m), as in the deposited
    aspect ratio matrix, which the criterion does not list. The files are for models without the pixel predictor,
    so that Figure 5 was made the same way is an assumption. Both Jaccard distances (e and f) and both thresholds
    are run. All readings the criterion lists are shown.'
  - For starts and ends the unbroken run (R2) is adopted, as the paper describes periods and R1 takes isolated
    points for starts and ends. R1 is shown.
- claim: fig5-dominant-model
  outcome: reproduced
  notebook: reproduce_kidder_2025.ipynb
  output: claim:fig5-dominant-model
  assumed: true
  notes: By the mean beta over 0 to 800 ms both parts hold in all 4 supported readings and all 32 listed ones
    (iade, intact 0.0472 for category and 0.0087 for aspect ratio, silhouettes 0.0185 and 0.0247). By the number
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; python3 - <<'E'
import json,re
nb=json.load(open('reproduce_kidder_2025.ipynb'))
out=[]
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    out.append(f'##### CELL {i} {c["cell_type"]} id={c.get("id")}\n{s}')
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if 'traceback' in o: t='ERR '+'\n'.join(o['traceback'])
        out.append(f'--- OUT\n{t}')
import os
p=os.environ['TMPDIR']+'/nb.txt'
open(p,'w').write('\n'.join(out)); print(p,len('\n'.join(out)))
E
```

```
# Kidder, Quek & Grootswagers (2025) from OpenNeuro ds005648

Tests the findings of [Kidder et al. (2025)](https://doi.org/10.1162/imag.a.1051) on
[OpenNeuro ds005648](https://openneuro.org/datasets/ds005648/versions/1.0.3), snapshot 1.0.3: raw EEG of
20 participants who saw 52 objects and their silhouettes at five images per second.

| Claim | Outcome |
|---|---|
| Aspect ratio, category and animacy can each be decoded above chance from whole-head EEG, for intact and for silhouette stimuli. | Reproduced |
| Decoding begins at a similar time for aspect ratio, category and animacy, in both stimulus types. | Reproduced |
| Aspect ratio decoding peaks at about 93 ms after stimulus onset, earlier than animacy (about 118 ms) and category (about 125 ms), in both intact and silhouette stimuli. | Reproduced |
| Every dimension has a second decoding peak in both stimulus types. It is lower than the first for aspect ratio, and as high as or higher than the first for animacy and category. | Reproduced |
| Above-chance decoding outlasts the stimulus for every dimension, ending at about 500 ms for aspect ratio, 525 ms for animacy and 550 ms for category, in both stimulus types. | Partially reproduced |
| Aspect ratio is decoded more accurately from silhouettes (peak about 63%) than from intact stimuli (peak about 57%). | Reproduced |
| Strong evidence that aspect ratio decoding differs between intact and silhouette stimuli starts before the first decoding peak, at about 65 ms, and lasts until about 145 ms. | Reproduced |
| Animacy and category are decoded more accurately from intact stimuli (about 61.5% and 35.5%) than from silhouettes (about 56% and 31%). | Reproduced |
| Evidence that animacy and category decoding differ between intact and silhouette stimuli starts later than for aspect ratio, at about 100 ms, and is more sustained, continuing after the stimulus has gone. | Reproduced |
| In the sensor searchlight, information on each dimension sits mainly in posterior occipit
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cat kidder-2025.yaml
```

```
<persisted-output>
Output too large (57.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b8fb6f6b-2769-4102-b361-88005c30567c/tool-results/bntznuqus.txt

Preview (first 2KB):
# Claims for Kidder, Quek & Grootswagers (2025), Imaging Neuroscience, tested on OpenNeuro ds005648.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC12713111, open access JATS), main text, Methods
# and figure legends. The text cites no supplement and none was supplied. No PDF or figure image was
# supplied, so nothing here is read off a plot.
#
# Code read: github.com/alexiskidder/ObjectProcessing_RSVP at commit
# 604c30b8249a13bddffae14139707b0e05aa3057. It holds MATLAB scripts for preprocessing (step01), decoding
# (step02, step03), temporal generalization (step04, step05), Spearman correlation of neural and model
# RDMs (step06, step07) and the Bayes factors of the intact minus silhouette differences (step08 to
# step10), with the R wrapper. It does not hold the sensor searchlight, the cross-decoding, the pairwise
# decoding that makes the neural RDMs, the linear model of Figure 5 (step10 names it, new_linearmodel.m),
# the pixel model, the Bayes factors against chance, or the stimulus list that gives each image its
# category, aspect ratio and animacy (masterlist_YodB.csv). Toolbox defaults were read in CoSMoMVPA
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,os,collections
d=yaml.safe_load(open('kidder-2025-01.yaml'))
c=yaml.safe_load(open('kidder-2025.yaml'))
print(d.keys(),c.keys())
print(len(d['outcomes']),collections.Counter(o['outcome'] for o in d['outcomes']))
T=os.environ['TMPDIR']
f=open(T+'/o.txt','w');seen={}
for o in d['outcomes']:
    print('##',{k:v for k,v in o.items() if k not in('notes','deviations','notebook','output')},file=f)
    print('N:',o.get('notes'),file=f)
    for x in o.get('deviations',[]):
        if x in seen: print('  D: [%d]'%seen[x],file=f)
        else: seen[x]=len(seen)+1; print('  D%d:'%seen[x],x,file=f)
r={k:v for k,v in d.items() if k!='outcomes'}
yaml.safe_dump(r,open(T+'/rest.txt','w'),width=200,sort_keys=False,allow_unicode=True)
os.system('wc -c '+T+'/*.txt')
E
head -c 29000 $TMPDIR/o.txt
```

```
239896 /tmp/claude-1001/nb.txt
 16784 /tmp/claude-1001/o.txt
 27770 /tmp/claude-1001/rest.txt
284450 total
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']) dict_keys(['schema_version', 'paper', 'claims', 'checks'])
39 Counter({'reproduced': 27, 'partially_reproduced': 8, 'not_reproduced': 4})
## {'claim': 'fig2-all-dimensions-decodable', 'outcome': 'reproduced'}
N: Highest means are aspect ratio 57.1% (intact) and 62.3% (silhouettes), category 35.1% and 31.4%, animacy 60.8% and 55.8%. Bayes factors are 9.2e5 or more, and 19 or 20 of 20 participants are above chance.
  D1: LDA, resampling and Bayes factors are written in Python after CoSMoMVPA, FieldTrip and the BayesFactor package. The regularization of 0.01 and the mean reference come from the code (step01, step02), and no filter is applied, as the Methods say.
  D2: The Methods do not mention a re-reference and the code has one. The mean reference is used, as the claims file says. The deposited accuracies are closer to it than to the version without it, or with the filters of the code, in 19 of 20 participants.
## {'claim': 'fig2-onset-similar', 'outcome': 'reproduced', 'assumed': True}
N: The spread of the six onsets is 15 ms under T1 with R2 and under T2 with either R (limit 25). Under T1 with R1 it is 35 ms, from an isolated point at 30 ms for animacy in intact stimuli.
  D: [1]
  D3: Rests on one of the readings the criterion lists, as the readings give different outcomes and the paper does not settle which is meant. R2 or T2 is adopted, as R1 with T1 takes isolated points for onsets.
## {'claim': 'fig2-peak-latency', 'outcome': 'reproduced', 'measured': [95, 122.5, 112.5], 'assumed': True}
N: First peaks (P2) are 95 and 95 ms for aspect ratio, 120 and 125 for animacy, 125 and 100 for category (intact, silhouettes), so the means over types are 95, 122.5 and 112.5, the last exactly on the edge of its tolerance. Aspect rati
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/o.txt|head -c 29000
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/rest.txt
```

```
schema_version: 3
id: kidder-2025-01
datasets:
- archive: openneuro
  id: ds005648
  version: 1.0.3
  doi: 10.18112/openneuro.ds005648.v1.0.3
  relation: primary
paper: doi:10.1162/imag.a.1051
date: '2026-12-30'
entry: kidder-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/rest.txt
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 29500 kidder-2025.yaml
```

**Agent calls Bash**

```bash
tail -c +29501 kidder-2025.yaml
```

```
# Claims for Kidder, Quek & Grootswagers (2025), Imaging Neuroscience, tested on OpenNeuro ds005648.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC12713111, open access JATS), main text, Methods
# and figure legends. The text cites no supplement and none was supplied. No PDF or figure image was
# supplied, so nothing here is read off a plot.
#
# Code read: github.com/alexiskidder/ObjectProcessing_RSVP at commit
# 604c30b8249a13bddffae14139707b0e05aa3057. It holds MATLAB scripts for preprocessing (step01), decoding
# (step02, step03), temporal generalization (step04, step05), Spearman correlation of neural and model
# RDMs (step06, step07) and the Bayes factors of the intact minus silhouette differences (step08 to
# step10), with the R wrapper. It does not hold the sensor searchlight, the cross-decoding, the pairwise
# decoding that makes the neural RDMs, the linear model of Figure 5 (step10 names it, new_linearmodel.m),
# the pixel model, the Bayes factors against chance, or the stimulus list that gives each image its
# category, aspect ratio and animacy (masterlist_YodB.csv). Toolbox defaults were read in CoSMoMVPA
# (master branch, 2026-12-29).
#
# The dataset's data were not opened. Its archive title was read in the registry's target list, whose
# record also shows folder names, among them derivatives folders; nothing here rests on them.
[... 410 more lines not kept]
```

```
e per cell. A claim of absence, judged at T1 (BF > 1, Methods
    and Figure 4 legend) with the mean above chance. The paper has no measure for almost no generalization
    and no correction for the many cells. Off-diagonal cells are those whose training and testing times
    differ, both after 0 ms. Reproduced when (i) intact aspect ratio has a smaller share of off-diagonal
    cells with evidence than intact animacy and intact category, and that share is under 10%, and (ii)
    under 5% of cells with both times after 500 ms have evidence. Not reproduced when (i) fails; partially
    reproduced when only (ii) fails. The 10%, the 5% and the comparison with animacy and category as a
    measure of almost none are the registry's. The text does not say whether one or both times are after
    500 ms; both is used, and the share with either time after 500 ms is reported. The shares without cells
    within 50 ms of the diagonal are a variant.
- id: fig4b-aspect-silhouette-stable
  statement: For silhouettes, aspect ratio generalizes over time from about 86 ms and on past stimulus offset;
    the patterns of 86 to 185 ms generalize to as late as 600 ms after stimulus offset.
  source: Results, Temporal generalization analysis, paragraph 2; Figure 4B
  quote: In silhouette stimuli, above-chance generalization occurred beginning ~86 ms after stimulus onset, and
    remained after stimulus offset. Additionally, there was off-diagonal generalization, in which early time
    points between 86 ms and 185 ms post-stimulus onset generalized through 600 ms after stimulus offset
  expected:
  - quantity: start of above-chance generalization of aspect ratio, silhouette stimuli
    value: 86
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/nb.txt
```

```
##### CELL 0 markdown id=c000
# Reproducing Kidder, Quek & Grootswagers (2025) from OpenNeuro ds005648

**Paper.** Kidder A, Quek GL, Grootswagers T (2025). Mapping object space dimensions: New insights from temporal dynamics. *Imaging Neuroscience*. [doi:10.1162/imag.a.1051](https://doi.org/10.1162/imag.a.1051). The claims file was written from the full text in PubMed Central (PMC12713111), main text, Methods and legends. The paper has no supplement.

**Dataset.** [OpenNeuro ds005648](https://openneuro.org/datasets/ds005648/versions/1.0.3), snapshot 1.0.3, doi:10.18112/openneuro.ds005648.v1.0.3. The paper cites the dataset without a version. 1.0.3 is the newest snapshot (2026-03-30). By the dataset's CHANGES file, 1.0.0 and 1.0.1 were made for one participant each, 1.0.2 has all participants and 1.0.3 updated the derivatives. The checksum (`id`) of each recording read is printed below.

**What it holds.** Raw 64-channel EEG and events of 20 participants, a stub of a recording for sub-03, and derivatives (epochs, decoding, temporal generalization, dissimilarity matrices, model matrices). The results here are computed from the raw EEG. The derivatives are used for the aspect ratio labels, for comparison, in the findings, and to find out which of the open readings of Figure 5 the authors used.

**Outside inputs.** The stimulus images, for the pixel model only, from Yargholi & Op de Beeck (2023), OSF node c9wqt, `OSF_Stimuli_230515.rar` version 1, sha256 e53bc8de. The sensor positions of FieldTrip's biosemi64 layout, github.com/fieldtrip/fieldtrip at f4be729, for the searchlight. The paper's code, github.com/alexiskidder/ObjectProcessing_RSVP at 604c30b.

**Method details taken from the paper or its code** are cited in `objspace.py`. The median aspect ratio images are left out of cross-decoding, single trials are used for the main analyses, and the readings each criterion lists are all run. T1 is a Bayes factor above 1, T2 above 10. R1 takes the first and last time poi
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/nb.txt|head -c 29500
```

```
ge(52)]
for k in sorted({tuple(x) for x in g}, key=len): print(len(k), "stimuli share a class:", ", ".join(stim.name[i] for i in k))
print("pairs of alike stimuli in the matrix", int((C == 0).sum()), "; with four categories of 13 it would be", 4 * 13 ** 2)
--- OUT
13 stimuli share a class: Cheeta1_face, Deer1_face, Deer2_face, Deer3_face, Fox2_face, Goat2_face, Goat4_face, Kangaroo1_face, Kangaroo3_face, Monkey3_face, Rabbit2_face, Raccoon3_face, Sheep2_face
13 stimuli share a class: Beaver1_body, Camel3_body, Cow4_body, Deer2_body, Deer3_body, Giraffe3_body, Goat4_body, Horse3_body, Lynx1_body, Rabbit1_body, Sheep2_body, Wolf1_body, Wolf3_body
26 stimuli share a class: Anchor2, Apple1, Bicycle1, Bottle2, Cactus1, Carrat1, Chandelier1, Corn1, Cucumber1, Flower3, Flower5, Flower6, Flower7, Headphone1, Helmet1, Leaf1, Microscope2, Motorcycle3, Object2, Onion2, Screw1, Seashell1, Spinich1, Table2, Toothpaste1, Wrench1
pairs of alike stimuli in the matrix 1014 ; with four categories of 13 it would be 676

##### CELL 16 markdown id=c016
The matrix named category has three classes, bodies, faces and all inanimate objects. The paper describes four.
##### CELL 17 markdown id=c017
### Truncated files
##### CELL 18 code id=c018
def stored_eof(n):
    b = _get(files[n]["url"], headers={"Range": "bytes=0-1023"}); i = b.find(b"\x89HDF"); return int.from_bytes(b[i + 40:i + 48], "little")
bad = []; epo = sorted(n for n in files if re.search(r"cosmomvpa/sub-\d+_cosmomvpa(_short)?\.mat", n))
with ThreadPoolExecutor(8) as ex:
    for n, e in zip(epo, ex.map(stored_eof, epo)):
        if files[n]["size"] < e: bad.append(n); print(n.split("/")[-1], "holds", files[n]["size"], "of the", e, "bytes its HDF5 header states")
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/nb.txt|head -c 29500
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/nb.txt|head -c 29500
```

```
tronger-in-silhouettes"])
--- OUT
{'intact': np.float64(57.09), 'silhouette': np.float64(62.3)} | silhouettes higher with evidence at [ 65  70  75  80  85  90  95 100 105 110 115 120 125 130 135 140] | participants with a higher silhouette peak 20 of 20
outcome by the criterion: reproduced

##### CELL 50 markdown id=c050
**Result: reproduced.** The peaks are 62.3% for silhouettes and 57.1% for intact stimuli, against 63% and 57%, and all 20 participants have the higher peak for silhouettes.
##### CELL 51 markdown id=c051
### fig2a-aspect-difference-period

> Strong evidence that aspect ratio decoding differs between intact and silhouette stimuli starts before the first decoding peak, at about 65 ms, and lasts until about 145 ms.

Results, Decoding analyses, paragraph 3; Figure 2A. "strong evidence for an above-chance difference in decoding strength began before the initial decoding peak at ~65 ms until ~145 ms after stimulus onset"
##### CELL 52 code id=c052
ap = min(int(TIMES[peak_index(course("aspect", ty)[0])]) for ty in TYPES); res = []
for T, R in COMBOS:
    s, e = span(evidence(dm, db, T, -1), R, period=(65, 145)); hit = near(s, 65, 6.5), near(e, 145, 14.5); res.append((sum(hit), s is not None and s < ap))
    print(T, R, "start", s, "end", e, "within tolerance", hit)
print("runs under T2", [(int(TIMES[a]), int(TIMES[b])) for a, b in runs(evidence(dm, db, "T2", -1) & POST)], "| runs under T1", [(int(TIMES[a]), int(TIMES[b])) for a, b in runs(evidence(dm, db, "T1", -1) & POST)], "| aspect ratio peak", ap)
OUT["fig2a-aspect-difference-period"] = "reproduced" if any(h == 2 for h, _ in res) else "partially_reproduced" if any(h == 1 and b for h, b in res) else "not_reproduced"
[... 314 more lines not kept]
```

```
3, 0] (of 55)
          BF > 10: [42, 53] sensors at 50-150 and 150-250 ms | accuracy above chance outside the posterior set as a share of that inside: 0.22, then 0.44
category intact      top ten at 50-150 ms: Oz Iz O2 O1 P10 PO8 POz PO4 P6 P4 (7 posterior occipital) | other sensors with evidence, bins from -50 ms: [4, 55, 55, 55, 55, 42, 8, 1] (of 55)
          BF > 10: [54, 55] sensors at 50-150 and 150-250 ms | accuracy above chance outside the posterior set as a share of that inside: 0.32, then 0.42
category silhouette  top ten at 50-150 ms: Oz Iz O2 O1 POz PO4 PO8 P10 PO3 P6 (8 posterior occipital) | other sensors with evidence, bins from -50 ms: [0, 55, 55, 55, 50, 26, 8, 0] (of 55)
          BF > 10: [55, 55] sensors at 50-150 and 150-250 ms | accuracy above chance outside the posterior set as a share of that inside: 0.33, then 0.43
animacy  intact      top ten at 50-150 ms: O2 Oz Iz O1 PO8 P6 P10 POz PO4 P8 (7 posterior occipital) | other sensors with evidence, bins from -50 ms: [2, 55, 55, 55, 55, 47, 15, 10] (of 55)
          BF > 10: [49, 55] sensors at 50-150 and 150-250 ms | accuracy above chance outside the posterior set as a share of that inside: 0.32, then 0.41
animacy  silhouette  top ten at 50-150 ms: Oz Iz O1 O2 POz PO3 PO4 PO8 P6 P10 (8 posterior occipital) | other sensors with evidence, bins from -50 ms: [3, 48, 50, 54, 38, 16, 7, 3] (of 55)
          BF > 10: [40, 36] sensors at 50-150 and 150-250 ms | accuracy above chance outside the posterior set as a share of that inside: 0.32, then 0.36
(i) 6 of 6; (ii) 3 of 6, and 4 of 6 with BF > 10; maps in which every other sensor already has evidence at 50-150 ms, so that (ii) cannot hold: 3
aspect    lateral minus midline, over the mean of all sensors: 50-150 ms -1.63, 150-250 ms -0.89; before dividing, it rises in 9 of 20 participants
category  lateral minus midline, over the mean of all sensors: 50-150 ms -1.33, 150-250 ms -0.37; before dividing, it rises in 16 of 20 participants
animacy   lateral
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +118001 $TMPDIR/nb.txt|head -c 29500
```

```
h 2; Figure 4B. "There was almost no evidence for above-chance off-diagonal classification, apart from weak classification between ~480 ms and 600 ms after stimulus offset"
##### CELL 117 code id=c117
exc = ((A >= 680) | (B >= 680))
def little(TG, G, say):
    for T, thr in (("T1", 1), ("T2", 10)):
        s = {d: share((d, "silhouette"), OFF & ~exc, thr, G=G) for d in DIMS}; say(T, "share outside 680-800 ms", s, "| within it", {d: share((d, "silhouette"), OFF & exc, thr, G=G) for d in DIMS}, "| outside it and more than 50 ms off the diagonal", {d: share((d, "silhouette"), OFF & ~exc & ~near50, thr, G=G) for d in DIMS})
        if T == "T1": g_ = {d: s[d] < 10 and s[d] < s["aspect"] for d in ("animacy", "category")}
    return "reproduced" if all(g_.values()) else "partially_reproduced" if g_["category"] else "not_reproduced"
GEN["fig4b-animacy-category-silhouette-little"] = little
OUT["fig4b-animacy-category-silhouette-little"] = little(TG, G, print)
dep = {d: evidence(*bayes(tgd[d, "silhouette"], CHANCE[d]), "T1") for d in DIMS}; print("the authors' deposited accuracies, T1: outside 680-800 ms", {d: pct(e[OFF & ~exc].mean()) for d, e in dep.items()}, "| within it", {d: pct(e[OFF & exc].mean()) for d, e in dep.items()}, "| outside it and more than 50 ms off the diagonal", {d: pct(e[OFF & ~exc & ~near50].mean()) for d, e in dep.items()})
print("outcome by the criterion:", OUT["fig4b-animacy-category-silhouette-little"])
--- OUT
T1 share outside 680-800 ms {'aspect': 30.1, 'category': 20.0, 'animacy': 15.3} | within it {'aspect': 9.4, 'category': 4.6, 'animacy': 4.8} | outside it and more than 50 ms off the diagonal {'aspect': 23.7, 'category': 12.0, 'animacy': 8.5}
T2 share outside 680-800 ms {'aspect': 15.9, 'category': 12.5, 'animacy': 9.4} | within it {'aspect': 3.4, 'category': 1.5, 'animacy': 1.4} | outside it and more than 50 ms off the diagonal {'aspect': 10.0, 'category': 5.3, 'animacy': 3.5}
the authors' deposited accuracies, T1: outside 680-800 ms {'aspect
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147501 $TMPDIR/nb.txt|head -c 29500
```

```
bel="time after onset (ms)" if i else "", ylabel="beta" if j == 0 else "")
ax[0, 0].legend(frameon=False); plt.show()
--- OUT
iade intact aspect mean beta -0.009 to 0.073
iade intact category mean beta -0.005 to 0.191
iade intact pixel mean beta -0.089 to 0.168
iade silhouette aspect mean beta -0.007 to 0.179
iade silhouette category mean beta -0.014 to 0.078
iade silhouette pixel mean beta -0.023 to 0.2
iadf intact aspect mean beta -0.014 to 0.063
iadf intact category mean beta -0.009 to 0.187
iadf intact pixel mean beta -0.018 to 0.231
iadf silhouette aspect mean beta -0.007 to 0.188
iadf silhouette category mean beta -0.01 to 0.085
iadf silhouette pixel mean beta -0.033 to 0.241

--- OUT
<Figure size 1000x540 with 4 Axes>
##### CELL 134 markdown id=c134
### fig5-aspect-first
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +177001 $TMPDIR/nb.txt|head -c 29500
```

```
ce in the neural data until 200 ms after stimulus offset"
##### CELL 153 code id=c153
def aspect_silhouette(M, say):
    rows = []
    for r, h, T in M["full"]:
        s = M["S"][r, h, "silhouette"]; bm = runs(bestm(s, "aspect", T) & POST); e1 = int(TIMES[bm[0][1]]) if bm else None
        for R in M["R"]:
            e2 = span(uniq(s, "aspect", T), R, pk(s, "aspect"))[1]; rows.append((lab(r, h, T, R), (e1, e2), [near(e1, 120, 12), near(e2, 400, 40)]))
    tell("best until 120, unique until 400", rows, say); say("best until", sorted({x[1][0] for x in rows}, key=none0), "unique until", sorted({x[1][1] for x in rows}, key=none0))
    return "reproduced" if any(all(x[2]) for x in rows) else "partially_reproduced" if any(any(x[2]) for x in rows) else "not_reproduced"
settle("fig5b-aspect-silhouette", aspect_silhouette)
--- OUT
EVERY READING THE CRITERION LISTS
best until 120, unique until 400: 128 readings; each part holds in [0, 10]; all in 0; closest ibceg T2 R1 (None, 375)
   readings that meet every part: []
best until [None, 15, 20, 50, 55, 65, 90, 100, 105, 305, 425, 430, 435, 510, 525, 740] unique until [215, 220, 225, 230, 235, 245, 250, 255, 260, 265, 275, 320, 355, 365, 375, 400, 415, 475, 515, 525, 550, 560, 565, 595, 660, 695, 740, 750, 760, 770, 775]

READINGS THE DEPOSITED FILES SUPPORT (single trials, all pairs, z-scored, prior g)
best until 120, unique until 400: 16 readings; each part holds in [0, 2]; all in 0; closest imdeg T2 R1 (65, 400)
      iadeg T1 R1 (50, 750) [False, False]
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +206501 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b8fb6f6b-2769-4102-b361-88005c30567c/tool-results/bh73yt1wo.txt

Preview (first 2KB):
 525), (560, 565)] | best [(425, 435), (500, 505), (515, 525), (560, 565)]
   silhouette category  peak 210 ms | unique [(55, 420), (430, 440)] | best []
   silhouette pixel     peak 80 ms | unique [(60, 300), (310, 380), (410, 415), (465, 470)] | best [(60, 285), (295, 300), (310, 350), (360, 380), (410, 415), (465, 470)]
three classes; reading imdeg, BF > 1; periods of two or more time points
   intact     aspect    peak 95 ms | unique [(60, 255), (265, 290), (300, 335), (370, 375), (455, 460)] | best [(60, 100)]
   intact     category  peak 190 ms | unique [(85, 415), (425, 535), (560, 565), (690, 695), (730, 740)] | best [(105, 145), (165, 415), (425, 430), (440, 530), (560, 565), (690, 695), (730, 740)]
   intact     pixel     peak 180 ms | unique [(105, 240), (255, 260), (285, 295)] | best [(150, 160)]
   silhouette aspect    peak 95 ms | unique [(60, 265), (275, 285), (340, 405), (470, 475), (515, 525)] | best [(100, 105)]
   silhouette category  peak 215 ms | unique [(65, 70), (150, 175), (200, 240), (250, 265)] | best []
   silhouette pixel     peak 205 ms | unique [(65, 455)] | best [(70, 95), (110, 455)]
three classes; reading imdfg, BF > 1; periods of two or more time points
   intact     aspect    peak 95 ms | unique [(65, 120), (140, 210), (220, 230), (300, 305), (315, 335)] | best []
   intact     category  peak 190 ms | unique [(85, 535), (560, 565), (660, 665), (690, 695), (730, 740)] | best [(150, 230), (325, 360), (485, 500), (510, 525), (560, 565), (660, 665), (690, 695), (735, 740)]
   intact     pixel     peak 80 ms | unique [(55, 155), (190, 335), (345, 430), (440, 470)] | best [(55, 145), (235, 290), (300, 310), (375, 400), (410, 430), (440, 470)]
   silhouette aspect    peak 95 ms | unique [(60, 325), (335, 415), (430, 435), (465, 4
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +206501 $TMPDIR/nb.txt| head -c 17500
```

```
525), (560, 565)] | best [(425, 435), (500, 505), (515, 525), (560, 565)]
   silhouette category  peak 210 ms | unique [(55, 420), (430, 440)] | best []
   silhouette pixel     peak 80 ms | unique [(60, 300), (310, 380), (410, 415), (465, 470)] | best [(60, 285), (295, 300), (310, 350), (360, 380), (410, 415), (465, 470)]
three classes; reading imdeg, BF > 1; periods of two or more time points
   intact     aspect    peak 95 ms | unique [(60, 255), (265, 290), (300, 335), (370, 375), (455, 460)] | best [(60, 100)]
   intact     category  peak 190 ms | unique [(85, 415), (425, 535), (560, 565), (690, 695), (730, 740)] | best [(105, 145), (165, 415), (425, 430), (440, 530), (560, 565), (690, 695), (730, 740)]
   intact     pixel     peak 180 ms | unique [(105, 240), (255, 260), (285, 295)] | best [(150, 160)]
   silhouette aspect    peak 95 ms | unique [(60, 265), (275, 285), (340, 405), (470, 475), (515, 525)] | best [(100, 105)]
   silhouette category  peak 215 ms | unique [(65, 70), (150, 175), (200, 240), (250, 265)] | best []
   silhouette pixel     peak 205 ms | unique [(65, 455)] | best [(70, 95), (110, 455)]
three classes; reading imdfg, BF > 1; periods of two or more time points
   intact     aspect    peak 95 ms | unique [(65, 120), (140, 210), (220, 230), (300, 305), (315, 335)] | best []
   intact     category  peak 190 ms | unique [(85, 535), (560, 565), (660, 665), (690, 695), (730, 740)] | best [(150, 230), (325, 360), (485, 500), (510, 525), (560, 565), (660, 665), (690, 695), (735, 740)]
   intact     pixel     peak 80 ms | unique [(55, 155), (190, 335), (345, 430), (440, 470)] | best [(55, 145), (235, 290), (300, 310), (375, 400), (410, 430), (440, 470)]
   silhouette aspect    peak 95 ms | unique [(60, 325), (335, 415), (430, 435), (465, 475), (500, 525), (560, 565)] | best [(430, 435), (515, 525), (560, 565)]
   silhouette category  peak 215 ms | unique [(65, 80), (120, 265), (290, 300), (345, 350)] | best []
   silhouette pixel     peak 80 ms | un
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +224001 $TMPDIR/nb.txt
```

```
0 end 540 values within tolerance 1
P2 T1 R1 peak 115 end 665 values within tolerance 1
P2 T1 R2 peak 115 end 550 values within tolerance 2
P2 T2 R1 peak 115 end 575 values within tolerance 2
P2 T2 R2 peak 115 end 540 values within tolerance 2
T1 R1 start 70 peak 215 evidence at every point from the start to 200 ms True | points without it [60 65]
T1 R2 start 70 peak 215 evidence at every point from the start to 200 ms True | points without it [60 65]
T2 R1 start 70 peak 215 evidence at every point from the start to 200 ms False | points without it [ 60  65  80  90  95 105 115]
T2 R2 start 120 peak 215 evidence at every point from the start to 200 ms True | points without it [ 60  65  80  90  95 105 115]
highest between 50 and 150 ms 51.7 % at 150 ; at the peak 54.1 %
T1 a (150-250 ms) aspect   intact      below chance 0.9% inside, 3.4% outside; lowest 48.3% at training 295, testing 85 ms False
T1 a (150-250 ms) aspect   silhouette  below chance 1.5% inside, 3.3% outside; lowest 46.1% at training 300, testing 95 ms False
T1 a (150-250 ms) category intact      below chance 14.2% inside, 5.1% outside; lowest 21.5% at training 380, testing 210 ms True
T1 a (150-250 ms) category silhouette  below chance 7.0% inside, 4.5% outside; lowest 23.5% at training 70, testing 145 ms False
T1 a (150-250 ms) animacy  intact      below chance 16.0% inside, 3.6% outside; lowest 44.3% at training 380, testing 215 ms True
T1 a (150-250 ms) animacy  silhouette  below chance 9.3% inside, 9.0% outside; lowest 48.1% at training 355, testing 210 ms True
T1 b (200-300 ms) aspect   intact      below chance 1.3% inside, 3.2% outside; lowest 48.3% at training 295, testing 85 ms False
T1 b (200-300 ms) aspect   silhouette  below chance 9.3% inside, 0.8% outside; lowest 46.1% at training 300, testing 95 ms True
T1 b (200-300 ms) category intact      below chance 13.2% inside, 5.5% outside; lowest 21.5% at training 380, testing 210 ms True
T1 b (200-300 ms) category silhouette  below chance 6.7% i
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cat objspace.py | head -c 29000
```

```
"""Loading and analysis for Kidder, Quek & Grootswagers (2025) on OpenNeuro ds005648, snapshot 1.0.3.

Where the parameters come from
- 200 Hz, epochs of -100 to 800 ms, baseline -100 to 0 ms, no filter: paper, "EEG acquisition and
  preprocessing". Mean reference over the 64 channels: step01_preprocess.m of the paper's code
  (github.com/alexiskidder/ObjectProcessing_RSVP at 604c30b), as the claims file says to follow.
- LDA with leave-one-run-out folds: paper, "Classification analysis". The classifier repeats
  cosmo_classify_lda of CoSMoMVPA (pooled within-class covariance plus 0.01 of its mean diagonal, equal
  priors), the regularization being the toolbox default that step02_decode.m leaves in place.
- Neighborhoods of four sensors: paper, "Sensor searchlight classification analysis"; the four are the
  sensor and its three nearest in the biosemi64 layout that step01 loads (claims file). The layout is
  FieldTrip's biosemi64.lay, read at a pinned commit that is the last change to the file before the
  FieldTrip version of the paper (20231015). At 14 sensors two others tie for the last place. The claims
  file does not say which is taken: the first in channel order is an assumption, and the other one is run
  too, as are distances on the cap in three dimensions.
- Bayes factors: paper, "Statistical analysis", and step08 to step10 (rscale "medium",
  nullInterval c(-0.5, 0.5), second Bayes factor).
- The filters of the variant "filt" are those of step01, which gives FieldTrip the trials and no padding, so
  that each epoch of 0.9 s is filtered by itself. A 0.1 Hz high pass is poorly defined on so short an epoch.
  The variant repeats the code and is not a recommendation; the main analysis has no filter.
[... 544 more lines not kept]
```

**Agent calls Bash**

```bash
cat objspace.py | tail -c +29001; python3 - <<'E'
import json,yaml
nb=json.load(open('reproduce_kidder_2025.ipynb'))
import re
tags={}
for i,c in enumerate(nb['cells']):
    m=c.get('metadata',{})
    if m: print(i,c['cell_type'],m)
d=yaml.safe_load(open('kidder-2025-01.yaml'))
for n,f in enumerate(d['findings'],1): print(n,f.get('severity'),f.get('output'),f['kind'])
E
```

```
rr[p], test=(Xt[:, q], y[q], rr[q]))[0])
                    out["cross"][v, d, ty] = np.mean(aa, 0)
            if v == "noref":
                t2 = np.flatnonzero((TIMES >= 50) & (TIMES <= 450) & (TIMES % np.where(TIMES <= 250, 10, 20) == (TIMES > 250) * 10))
                out["rdm"]["noref", ty] = pairwise(X[s], si[s], run[s], False, times=t2)
    tick["decode"] = time.time() - t0
    for b, ty in enumerate(TYPES):
        s = sil == b
        for avg in (False, True):
            out["rdm"]["averaged" if avg else "single", ty] = pairwise(X[s], si[s], run[s], avg)
    tick["rdm"] = time.time() - t0
    out["time"] = tick
    return out


# ---------------------------------------------------------------- reading time courses
POST = TIMES > 0
THR = {"T1": 1., "T2": 10.}


[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "200 ms|100 ms|offset|jaccard|two-tailed|null prior|five|5 ?hz|female|preprocess" paper/10.1162-imag.a.1051.txt | cut -c1-700 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '43p;73,79p;113p;129,133p' paper/10.1162-imag.a.1051.txt; python3 - <<'E'
import yaml,re,json,os
d=yaml.safe_load(open('kidder-2025-01.yaml'));c=yaml.safe_load(open('kidder-2025.yaml'))
nb=open(os.environ['TMPDIR']+'/nb.txt').read()
s=nb[nb.index('##### CELL 180'):nb.index('##### CELL 181')]
out=dict(re.findall(r'^(fig\S+)\s+(\S+)$',s,re.M))
st={x['id']:x['statement'] for x in c['claims']}
rd=dict(re.findall(r'^\| (.+?) \| (.+?) \|$',open('README.md').read(),re.M))
res=dict(re.findall(r'### (fig\S+)\n[\s\S]*?\*\*Result: ([a-z ]+)\.\*\*',nb))
rec={o['claim']:o for o in d['outcomes']}
print(len(st),len(rec),len(out),len(res))
for k in st:
    a=rec[k]['outcome']; r=rd.get(' '.join(st[k].split()),'?').lower().replace(' ','_')
    if not(a==out[k]==r==res[k].replace(' ','_')): print('MISMATCH',k,a,out[k],r,res.get(k))
print('no assumed:',[k for k in rec if not rec[k].get('assumed')])
r1=open('round-1-report.md').read()
rows={m[0]:m[1:] for m in re.findall(r'^\| (fig\S+) \| (.+?) \| (.+?) \|$',r1,re.M)}
for v in d['verifications'][0]['results']:
    a=rows[v['claim']]; 
    if not v['reason'].startswith(a[1].replace('–',' to ')): print('REASON',v['claim'],'\n  R1:',a[1],'\n  REC:',v['reason'][:260])
E
grep -n "28\b" /dev/null; python3 - <<'E'
import numpy as np
P={'iade':[(10,10),(65,70),(140,140),(150,175),(190,190),(200,240),(250,265),(765,765)],
'iadf':[(10,10),(65,80),(120,265),(275,275),(290,300),(345,350)],
'imde':[(10,10),(65,70),(140,140),(150,175),(190,190),(200,240),(250,265)]}
for k,v in P.items():
    t=np.concatenate([np.arange(a,b+1,5) for a,b in v]); print(k,len(t),'after200',(t>200).sum(),'share all',len(t)/161)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
P={'iade3':[(10,10),(65,70),(140,140),(150,175),(190,190),(200,240),(250,265),(765,765)],
'iadf3':[(10,10),(65,80),(120,265),(275,275),(290,300),(345,350)],
'imde3':[(10,10),(65,70),(140,140),(150,175),(190,190),(200,240),(250,265)]}
for k,v in P.items():
    t=[x for a,b in v for x in range(a,b+1,5)]; print(k,len(t),'after 200:',sum(x>200 for x in t))
S=[837474816,836276736,763593216,771580416,793145856,799535616,779966976,837474816,844663296,764391936,747618816,797938176,896979456,924535296,933321216,949295616,785158656,837474816,906564096,836276736]
print(sum(S)/1e9)
print([24/31,23/31,21/31,17/31])
E
grep -n -i "first best\|stimdur\|without a gap\|100 ms" README.md kidder-2025.yaml | head
```

```
iade3 25 after 200: 13
iadf3 41 after 200: 19
imde3 24 after 200: 12
16.64326656
[0.7741935483870968, 0.7419354838709677, 0.6774193548387096, 0.5483870967741935]
README.md:17:| Evidence that animacy and category decoding differ between intact and silhouette stimuli starts later than for aspect ratio, at about 100 ms, and is more sustained, continuing after the stimulus has gone. | Reproduced |
kidder-2025.yaml:26:# code), so 104 stimuli. 200 ms per image without a gap (5 Hz), 208 images per run (4 repeats of each of
kidder-2025.yaml:247:    later than for aspect ratio, at about 100 ms, and is more sustained, continuing after the stimulus has
kidder-2025.yaml:280:    100 ms bins from -50 ms. The text does not say how the four are chosen; they are taken as the sensor and its three nearest
kidder-2025.yaml:294:    searchlight in 100 ms bins and whole-head accuracy per time point and does not say which it compares.
kidder-2025.yaml:295:    Readings (a) both per time point; (b) both in the 100 ms bins. Reproduced when the searchlight is lower
kidder-2025.yaml:306:    Readings of stronger are (a) the higher peak, over sensors and 100 ms bins, of the group mean; (b) the
kidder-2025.yaml:692:    value, the end of the unbroken run of time points, from the one at which the model is first best, at
```

**Agent**

# Verifier report, round 2: doi:10.1162/imag.a.1051 on ds005648 v1.0.3

I checked the record against the printed outputs and read the changed code, but did not re-run anything. The claims file, attempt record, notebook (cells 180 and 181), "**Result:" lines and README agree on all 39 outcomes: 27 reproduced, 8 partially reproduced, 4 not reproduced.

## 1. Outcomes and assumptions

**I agree with all 39 stated outcomes.** That includes the two changed since round 1, fig5-aspect-first and fig5a-category-best-intact. Four need a qualification:

- **fig5-aspect-first (partially reproduced): weak agreement.**
  - The partial result holds in 2 of 8 adopted readings (cell 135). Both are one model, imde, at two thresholds.
  - It uses median coding m, which the criterion does not list. With listed coding a, the supported readings give not_reproduced.
  - It also needs "first" to mean the run at each model's own peak. In imde silhouettes, category is best at 55 ms and pixel at 70 to 75 ms, before aspect ratio's run from 90 ms (cells 135, 174).
  - It is lost with the three-class matrix (cell 174).
  - I accept it because m is the authors' own coding (cell 29) and the notes disclose the dependence on m.
- **fig5b-aspect-silhouette (partially reproduced): fragile.** It rests on 1 of 8 adopted readings and is lost with the deposited dissimilarities. The notes say so.
- **fig5a-pixel-intact (reproduced): conditional.** It holds in 2 of 8 adopted readings, with pixel distance e and T2 only. The notes say so.
- **fig4-below-chance-at-offset (partially reproduced): depends on the mean reference.** Without it the outcome is reproduced (cell 177). The claims file prescribes the reference, 19 of 20 participants support it (cell 8), and the notes disclose the change.

**Assumptions (`assumed: true`).** All 25 are stated and reasonable.
- The main one is judging Figure 5 on the readings the deposited files support, with R2. Cell 29 supports it for all 20 participants and both stimulus types. Extending it to the model with the pixel predictor is an inference, and the record says so.
- The flag is applied unevenly. fig4a-category-intact-generalizes, fig4-stability-reverses and fig4c-generalization-differs rest on the registry's measures but are not flagged. fig2-topography-similar rests on one and is flagged. No outcome is affected.

**Claims file against the paper.** The header says "200 ms per image without a gap". The paper says "5 Hz (200 ms/image) in a continuous stream", so "without a gap" is the reader's addition. The data contradict it: images were on for 100 ms (cell 12). I found no other misreading that changes an outcome.

## 2. Statements the numbers do not support

**Bearing on a conclusion**

1. **Finding 11:** "category has evidence in silhouettes at 12 to 23% of the time points, mainly after 200 ms".
   - The percentages are right, but "mainly after 200 ms" is not supported.
   - From the periods in cell 174, points after 200 ms are 13 of 25 (iade), 12 of 24 (imde) and 19 of 41 (iadf and imdf).
   - This matters because the phrase supports the suggestion that Figure 5 used three classes.
2. **Cell 175:** "With the three-class matrix some of the paper's Figure 5 times come closer."
   - Of the three examples given, only category in silhouettes comes closer.
   - For intact category, imde gives 105–155 and 165–430 ms with four classes, and 105–145 and 165–415 ms with three.
   - Aspect ratio's start moves from 70 to 60 ms, away from the paper's 70.
   - Finding 11 says "Other times of the figure do not improve", which contradicts this cell and is the better statement.
3. **Cell 142 and the fig5a-aspect-unique-intact notes:** "In iade and iadf there is no evidence between 120 and 150 ms."
   - No output prints this, and no threshold is given.
   - Cell 132 shows no evidence at 125 ms, but BF 2.2 (iade) and 1.9 (iadf) at 150 ms with positive betas, which is evidence under T1.
   - The outcome is unaffected.

**Minor**

4. **fig4b-animacy-category-silhouette-little notes:** "under T2 all off-diagonal cells give 9.4 and 12.5%". Those are the shares outside 680 to 800 ms (cell 117). All off-diagonal cells give 7.1 and 9.3% (cell 120).
5. **README:** "takes about 50 minutes". Cell 180 prints 41.8 minutes. The 12 GB memory figure is not printed anywhere.
6. **Response to fig5b-category-absent-silhouette:** it says the summary and README "now say that the difference probably comes in large part from the model matrix". They say only that the result "comes closer" with three classes. The conclusion (cell 151) and the notes do say it.
7. **Response to fig4-below-chance-at-offset:** "all three qualify under one reading". Cell 177 shows two, T1 and T2, both with the 200 to 300 ms window and either stimulus type.
8. **fig5-aspect-first, measured values [70, 95]:** these are for intact stimuli only, and both are within tolerance. Read alone, they hide why the outcome is partial. The silhouette start is 90 ms.

I found no other unsupported sentence in the "**Result:" conclusions, Summary, README or notes. A few statements about what is not deposited, such as the missing images and searchlight results, are not printed by any cell.

**My round-1 reasons.** They are in my own words, nearly verbatim, with the lettered problems added correctly. Two omissions:
- Problem 9 leaves out my sentence that the claims file's "without a gap" is wrong for these data.
- Problems 11 and 12 appear only in responses, not as reasons.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 aspect-first | Resolved. The outcome changed and both facts are stated. |
| B2 averaged trials | Resolved. Single trials are confirmed for 20 of 20 participants and both types (cell 29). |
| B3 image format | Resolved. The outcome survives JPG quality 50 to 95 and differences up to 5, and is lost at 10 (cell 146). |
| B4 neighborhoods | Resolved. The biosemi64 layout is used, and tie and cap variants change no outcome (cell 82). |
| B5 ceiling | Resolved. It is stated, and a graded measure is added (cells 67, 68). |
| B6 10% cut-offs | Resolved in the conclusions, notes, Summary and README. |
| B7 three-class matrix | Resolved in the conclusion and notes. See items 1, 2 and 6 above. |
| B8 overstated match | Mostly resolved. The gap and the short best period are given, but item 2 remains. |
| B9 image duration | Resolved in the notebook, with windows near 100 ms added (cell 126). The claims file header is still wrong. |
| B10 one-sided factors | Resolved (cell 129). |
| B11 high-pass filter | Resolved (cell 62). |
| B12 mixed readings | Resolved (cells 132, 133). |
| Section C checks | Done for layout, first best model, trial averaging, image format, labels (cell 4) and no reference (cell 177). Figure 5 without the reference was compared on 31 time points but not judged. No comparison with the paper's plots was possible. |

**What remains that bears on a conclusion**
- Correct items 1 to 3.
- State in the README or Summary that the partial result for fig5-aspect-first rests on a median coding the criterion does not list.
- State in the README that images were on for 100 ms. Several rows of its table give times "after stimulus offset", counted from 200 ms.

## 4. Critical findings

**No finding is rated `critical`**, and I would not raise any to it. The two nearest cases:

- **Finding 1 (100 ms images), major:** cell 12 shows it. The events files hold `stimdur` and `time_stimoff`, so the files themselves reveal it. Major is right.
- **Finding 3 (three-class category matrix), major:** cell 15 shows it. The matrix differs from the paper's description, and using it changes the silhouette category result. It is a derivative whose classes are evident from its values (1014 alike pairs against 676). Major is right, though this is the closest to critical.

No finding gives `versions` or `fixed_in`.

**Cell references to fix**
- Finding 7 (images, pixel model and other results not deposited; major) names `finding-linear-model`, which is cell 26. That cell prints the script line, the beta comparison and the trial check, and does not show what is missing.
- Findings 9, 10 and 16 name no cell, though cells 23, 26 and 8 show their main points.

## End of run

27 turns, 3 minutes, $2.35 at API prices, result: success.
