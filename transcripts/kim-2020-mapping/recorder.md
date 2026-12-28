# kim-2020-mapping · recorder · run 52032017160

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py kim-2020-mapping; ls transcripts/kim-2020-mapping summaries | head -50; wc attempts/kim-2020-mapping-01.yaml claims/kim-2020-mapping.yaml transcripts/kim-2020-mapping/*.md
```

```
<persisted-output>
Output too large (38.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c193aa87-68b3-44fb-8926-fc020ce2059c/tool-results/bb46yy3mx.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/kim-2020-mapping.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and ('SPARC:381'==v or v=='kim-2020-mapping' or v=='381') for v in x.values()): print(json.dumps(x,indent=1)); return
        for k,v in x.items():
            if k in('SPARC:381','381'): print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (74.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c193aa87-68b3-44fb-8926-fc020ce2059c/tool-results/bl577j3l6.txt

Preview (first 2KB):
# Claims for Kim, Hadley, Maddison, Patil, Cha, Kollarik & Taylor-Clark (2020), eNeuro,
# doi:10.1523/eneuro.0494-19.2020, whose data are in SPARC:381.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC7294455, JATS flattened, in
# paper/10.1523-eneuro.0494-19.2020.txt): main text, Methods, all legends and the published review
# synthesis. The text mentions no supplement. No PDF and no figure images were supplied, so values
# printed or drawn only in a figure (the bars of Figs. 2 and 6, the mean diameters of Fig. 3, the
# curves of Figs. 14 and 15) were not read and no number is expected for them. The paper links no
# analysis code, so none was read.
#
# The dataset, by its archive title and description only: "Mapping of vagal sensory nerve
# populations and their brainstem projections in mice", confocal images of vagal ganglia and
# brainstem from TRPV1, Tac1, Pirt and 5HT3 Cre mice crossed with a reporter strain. The archive
# page also names two protocols.io protocols. The paper does not cite them, so they were not read
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/kim-2020-mapping-01.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/kim-2020-mapping/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (146.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c193aa87-68b3-44fb-8926-fc020ce2059c/tool-results/bp4op839f.txt

Preview (first 2KB):
schema_version: 3
id: kim-2020-mapping-01
datasets:
- archive: sparc
  id: '381'
  version: '1'
  doi: 10.26275/zphj-6qnb
  relation: primary
paper: doi:10.1523/eneuro.0494-19.2020
date: 2026-12-26
entry: kim-2020-mapping
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (40.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c193aa87-68b3-44fb-8926-fc020ce2059c/tool-results/bg6qz0p36.txt

Preview (first 2KB):
=== transcripts/kim-2020-mapping/author-report.md
The attempt on Kim et al. (2020) with SPARC:381 version 1 is finished. Of 65 claims, 32 were tested: 11 reproduced, 8 partially reproduced and 13 not reproduced. The other 33 are blocked because their images are not in the dataset.

The entry passes its checks, runs from a clean environment and has been handed over. Nothing is committed. The record is `attempts/kim-2020-mapping-01.yaml`, and the entry is `entries/kim-2020-mapping/`.

## 1. Outcome per claim

All 32 tested outcomes are marked as resting on assumptions.

| Claim | Outcome | Main numbers (paper's value in brackets) |
|---|---|---|
| fig1a-pirt-widespread | Reproduced | all four groups filled in 3 of 3 mice |
| fig2b-pirt-trpv1-fraction | Not reproduced | nodose 76%, jugular 72% (35 to 40%) |
| fig2c-pirt-covers-trpv1-neurons | Not reproduced | 49%, 23% (>95%) |
| fig2b-trpv1-tdt-immunoreactive-fraction | Reproduced | 74.3%, 50.8% (71%, 50%) |
| fig2a-nodose-jugular-ratios | Partial | 5.9, 4.7, 2.0 (5, 2.3, 1) |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c193aa87-68b3-44fb-8926-fc020ce2059c/tool-results/bb46yy3mx.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	== docs/pilot-notes/adams-2017-01.md
7	# adams-2017, Adams et al. 2017
8	
9	Three claims reproduced on the dataset and seven not reproduced; the four
10	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
11	`with_inputs`) are counted apart, with one reproduced and three not
12	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
13	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
14	`table3-analysis-subset`, that a PD participant with an empty Impact field
15	counts as Mild, and `individual-features-unreliable` and
16	`under-400-words-sufficient`, on the readings and cleaning used where the
17	criterion fixes only the evaluation scheme. The first verification round
18	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
19	the record had not reproduced; the author took it. The second round agreed
20	with all 15, and nothing was proposed after it, so there was no third round.
[... 563 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c193aa87-68b3-44fb-8926-fc020ce2059c/tool-results/bg6qz0p36.txt"
}
```

```
1	=== transcripts/kim-2020-mapping/author-report.md
2	The attempt on Kim et al. (2020) with SPARC:381 version 1 is finished. Of 65 claims, 32 were tested: 11 reproduced, 8 partially reproduced and 13 not reproduced. The other 33 are blocked because their images are not in the dataset.
3	
4	The entry passes its checks, runs from a clean environment and has been handed over. Nothing is committed. The record is `attempts/kim-2020-mapping-01.yaml`, and the entry is `entries/kim-2020-mapping/`.
5	
6	## 1. Outcome per claim
7	
8	All 32 tested outcomes are marked as resting on assumptions.
9	
10	| Claim | Outcome | Main numbers (paper's value in brackets) |
11	|---|---|---|
12	| fig1a-pirt-widespread | Reproduced | all four groups filled in 3 of 3 mice |
13	| fig2b-pirt-trpv1-fraction | Not reproduced | nodose 76%, jugular 72% (35 to 40%) |
14	| fig2c-pirt-covers-trpv1-neurons | Not reproduced | 49%, 23% (>95%) |
15	| fig2b-trpv1-tdt-immunoreactive-fraction | Reproduced | 74.3%, 50.8% (71%, 50%) |
16	| fig2a-nodose-jugular-ratios | Partial | 5.9, 4.7, 2.0 (5, 2.3, 1) |
17	| fig2b-5ht3-trpv1-fraction | Not reproduced | 55.7% (40%); 43.6% at a stricter threshold |
18	| fig2a-tac1-mostly-jugular | Reproduced | 62.5% jugular |
19	| fig2-tac1-trpv1-overlap-jugular | Partial | ratio 0.154 (0.18) |
20	| fig3a-diameter-overlap | Partial | 6 to 45 um (7 to 30) |
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/kim-2020-mapping.yaml
```

```
# Claims for Kim, Hadley, Maddison, Patil, Cha, Kollarik & Taylor-Clark (2020), eNeuro,
# doi:10.1523/eneuro.0494-19.2020, whose data are in SPARC:381.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC7294455, JATS flattened, in
# paper/10.1523-eneuro.0494-19.2020.txt): main text, Methods, all legends and the published review
# synthesis. The text mentions no supplement. No PDF and no figure images were supplied, so values
# printed or drawn only in a figure (the bars of Figs. 2 and 6, the mean diameters of Fig. 3, the
# curves of Figs. 14 and 15) were not read and no number is expected for them. The paper links no
# analysis code, so none was read.
#
# The dataset, by its archive title and description only: "Mapping of vagal sensory nerve
# populations and their brainstem projections in mice", confocal images of vagal ganglia and
# brainstem from TRPV1, Tac1, Pirt and 5HT3 Cre mice crossed with a reporter strain. The archive
# page also names two protocols.io protocols. The paper does not cite them, so they were not read
# and no method below comes from them. The archive's summary counts (36 animal subjects, 38 samples)
# were seen with the description. No file was opened.
#
# Data the paper used, as it reports them. Male and female mice, 6 to 8 weeks old.
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "SPARC:381\|\"381\"" targets/dandisets.json; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(x,p=''):
    if isinstance(x,dict):
        if any(v in('SPARC:381','381',381,'kim-2020-mapping') for v in x.values() if not isinstance(v,(dict,list))): print(p,json.dumps(x,indent=1)[:4000]); return
        for k,v in x.items():w(v,p+'/'+k)
    elif isinstance(x,list):
        for v in x: w(v,p)
w(d)
E
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(d['source'],d['counts'],type(d['targets']),len(d['targets']))
t=d['targets']
t=t if isinstance(t,list) else list(t.values())
print(t[0])
for x in t:
    s=json.dumps(x)
    if 'zphj' in s or '0494-19' in s or 'vagal sensory' in s: print(json.dumps(x,indent=1))
E
grep -ln "0494-19" targets/* ; head -c 24000 attempts/kim-2020-mapping-01.yaml
```

```
https://api.dandiarchive.org/api {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52} <class 'list'> 425
{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}
targets/sparc.json
schema_version: 3
id: kim-2020-mapping-01
datasets:
- archive: sparc
  id: '381'
  version: '1'
  doi: 10.26275/zphj-6qnb
  relation: primary
paper: doi:10.1523/eneuro.0494-19.2020
date: 2026-12-26
entry: kim-2020-mapping
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^[a-z]" attempts/kim-2020-mapping-01.yaml; grep -n "^- claim\|^  outcome:\|round:" attempts/kim-2020-mapping-01.yaml | head -150
```

```
1:schema_version: 3
2:id: kim-2020-mapping-01
3:datasets:
9:paper: doi:10.1523/eneuro.0494-19.2020
10:date: 2026-12-26
11:entry: kim-2020-mapping
12:provenance:
23:outcomes:
1201:findings:
1314:verifications:
24:- claim: fig1a-pirt-widespread
25:  outcome: reproduced
49:- claim: fig2b-pirt-trpv1-fraction
50:  outcome: not_reproduced
76:- claim: fig2c-pirt-covers-trpv1-neurons
77:  outcome: not_reproduced
102:- claim: fig2b-trpv1-tdt-immunoreactive-fraction
103:  outcome: reproduced
133:- claim: fig2a-nodose-jugular-ratios
134:  outcome: partially_reproduced
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md summaries/a[dil]*.md; grep -l -i sparc docs/pilot-notes/*.md | head; tail -c 48000 claims/kim-2020-mapping.yaml | grep -A4 "^- id\|statement" | grep -v criterion | head -c 22000
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions an
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1201,1420p' attempts/kim-2020-mapping-01.yaml; grep -n -B12 -A12 "0494-19" targets/sparc.json; grep -c catalystneuro targets/sparc.json
```

```
findings:
- kind: metadata_error
  about: data
  severity: major
  statement: subjects.xlsx and samples.xlsx give different strains for four of the 19 medulla mice. In
    the order subjects then samples they are F38OCT0501 TRPV1 and Tac1, M4JUN1203 Tac1 and 5HT3, M25 5HT3
    and Pirt, M4MAR0601 Pirt and 5HT3. In samples.xlsx both the genotype and the group of these mice differ.
    Each is in the last row of its strain and carries the label of the next row, so the labels look shifted
    by one row. Three ganglion samples (sam-28, sam-31, sam-34) are shifted in the same way in their group
    only, while their genotype agrees with their subject. The images fit subjects.xlsx for F38OCT0501
    and M25 and mostly for M4JUN1203, whose area postrema is brighter than in the other Tac1 mice. They
    do not settle M4MAR0601, whose brightness lies between the two strains, though it has bright somata
    throughout the area postrema as the Pirt mice do. Anyone who takes the strain from samples.xlsx alone
    analyses these mice as the strain that subjects.xlsx contradicts.
  notebook: reproduce_kim_2020.ipynb
  output: finding-strain-conflict
- kind: data_missing
  about: data
  severity: major
  statement: The dataset holds the images behind Figures 1 to 6 and 8 to 12 only, with 2x sections that
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/kim-2020-mapping-01.yaml'))
i=0
for o in d['outcomes']:
    i+=1
    if i<11: continue
    print('##',o['claim'],o['outcome'],o.get('measured'),o.get('assumed'),{k:v for k,v in o.items() if k not in('claim','outcome','notebook','output','measured','assumed','deviations','notes')});print(o.get('notes'))
E
```

```
## fig3c-nodose-larger reproduced None True {}
Nodose somata are larger by 2.5 um (Pirt), 1.4 um (5-HT3) and 2.0 um (TRPV1), adjusted p of 0.0001 or less under every reading, and below 0.05 under every setting. The difference is there in every quarter of brightness. On the means of three animals only Pirt is below 0.05. What the paper leaves open is the counting rule, how diameters were drawn, and the ANOVA's factors and family (Methods; Fig. 3 legend); asked of its authors in the findings.
## fig3c-tac1-no-ganglion-difference reproduced None True {}
Nodose Tac1-tdT somata are not larger; they are smaller by 1.0 um (15.9 against 16.9), with adjusted p from 0.21 to 0.008 by reading, and smaller under every setting. What the paper leaves open is the counting rule, how diameters were drawn, and the ANOVA's factors and family (Methods; Fig. 3 legend); asked of its authors in the findings.
## fig3de-trpv1-positive-smaller not_reproduced None True {}
The difference is in the other direction: TRPV1+ somata are larger, by 0.8 um in Pirt-tdT (adjusted p 0.19, 0.029 and 0.007 by reading) and 4.3 um in TRPV1-tdT (p below 0.0001), and larger under every setting of the 10x images. In the 20x fields TRPV1-tdT gives the same direction, 0.5 um, without significance (p = 0.31). Part of it goes with brightness. Among somata of like tdT brightness the Pirt-tdT difference is 0 to -1.4 um, the paper's direction, and the TRPV1-tdT one 0.2 to 2.0 um. So the TRPV1-tdT result does not turn round, while the Pirt-tdT one depends on how brightness is treated. What the paper leaves open is the counting rule, how diameters were drawn, and the ANOVA's factors and family (Methods; Fig. 3 legend); asked of its authors in the findings.
## fig3e-tac1-no-size-difference reproduced None True {}
TRPV1+ somata are larger by 0.7 um. Adjusted p is 0.74 with Sidak over all 28 pairs (a), 0.17 over the four pairs within strains (b) and 0.047 within the strain (c). Reading b was adopted before the diameters we
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1420,2223p' attempts/kim-2020-mapping-01.yaml | grep -v "^ *outcome: \|agree: true" | head -c 6000; cat docs/pilot-notes/pelot-2020-01.md docs/pilot-notes/xia-2021-01.md; cat docs/pilot-notes/bayles-2019-01.md
```

```
agrees: true
    reason: 'Nodose is smaller than jugular by 1.3 um, so it is not larger (cell 45). Problem 1: measured
      diameter depends on brightness, as the outline is cut at one threshold per image, so brighter somata
      come out larger; the bias is about the size of the Pirt, 5-HT3 and Tac1 differences.'
    response: Outcome kept on the new diameters (1.0 um smaller). Diameters are now taken at half of each
      soma's own peak, tested on discs of known size, and the check within quarters of brightness covers
      all four strains.
  - claim: fig3de-trpv1-positive-smaller
    agrees: true
    reason: 'TRPV1+ somata are larger in both strains (+1.4 and +4.8 um), the opposite sign (cell 47).
      See B1. Problem 1: measured diameter depends on brightness, as the outline is cut at one threshold
      per image, so brighter somata come out larger; the bias is about the size of the Pirt, 5-HT3 and
      Tac1 differences. Problem 7: the 20x TRPV1 images of samples 2, 3, 5 and 6, closer to the paper''s
      method, were not used for Figs. 2 and 3.'
    response: Outcome kept on the new diameters (0.8 and 4.3 um larger). The text says that the Pirt-tdT
      difference is zero or reversed within quarters of brightness. Diameters are now taken at half of
      each soma's own peak, tested on discs of known size, and the check within quarters of brightness
      covers all four strains. The 20x fields were added.
  - claim: fig3e-tac1-no-size-difference
    agrees: true
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/kim-2020-mapping-01.yaml'))
for v in d['verifications']:
    print(v['reviewed'], len(v['results']), [r['claim'] for r in v['results'] if not r['agrees']]);
for r in d['verifications'][-1]['results']:
    if r['claim'] in('fig13a-pirt-nts-subnuclei','fig10-trpv1-medulla-distribution','fig13b-5ht3-nts-subnuclei'): print(r)
E
ls questions | grep -i kim; ls docs/pilot-notes | grep kim; grep -n "abstract\|Abstract" claims/kim-2020-mapping.yaml | head; python tools/readme_row.py kim-2020-mapping
```

```
Round 1. The first executed notebook with its outputs and figures, the helper module, the claims file and the paper text. The verifier queried the SPARC API, read the file manifest and the metadata sheets, ran the helpers on synthetic inputs only and downloaded no images. Its outcome was that of the record for all 65 claims, 12 reproduced, 8 partially reproduced, 12 not reproduced and 33 blocked. It found no misreading of the paper in the claims file, but two criteria ambiguous, fig3e-tac1-no-size-difference (how to combine the ANOVA readings) and fig12ab-pirt-5ht3-throughout-nts (each subnucleus or group means). In reply four outcomes changed, fig3e-tac1-no-size-difference, fig13a-pirt-nts-subnuclei, fig13b-5ht3-nts-subnuclei and fig13c-trpv1-nts-subnuclei. Cell numbers in the reasons refer to the notebook of that round. 65 []
Round 2. The revised executed notebook with its conclusions and main figures, the helper module, the README, the claims file, the paper text and this record. The verifier did not download data or re-run the notebook. It agreed with all 65 outcomes, 14 reproduced, 10 partially reproduced, 11 not reproduced and 30 blocked, and found no misreading of the paper in the claims file. Cell numbers in the reasons refer to the notebook of that round. No outcome changed in reply and none is proposed. Sentences that were too strong or incomplete were corrected, and tests of the soma count in bright tissue, of regions off the tissue and of the dependence of the regions on the other mice were added. 65 []
{'claim': 'fig10-trpv1-medulla-distribution', 'agrees': True, 'outcome': 'reproduced', 'reason': "Agree on brightness. 12N passes in only 4 of 6 mice, and the evidence for neurons is weak. In M36JUL1403 at -720 um, the DMX outline lies in a hole and the 12N outline is partly in it (figure, cell 116). This affects that mouse's fig10 values.", 'response': 'Outcome kept. The share of each region that is off the tissue is now measured (89% for DMX and 33% for
[... 19 more lines not kept]
```

**Agent**

The sources are read and the counts agree across the record, the reports and `readme_row.py`, so I'm writing both files now.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/kim-2020-mapping-01.md <<'E'
# kim-2020-mapping, Kim et al. 2020

Fourteen claims reproduced on the dataset, ten partially, 11 not reproduced and
30 blocked, all 30 for missing data. All 35 tested outcomes rest on assumptions:
that a neuron counts as labelled above Fiji's default IsoData threshold, that a
straight line placed by eye at the waist of the fused ganglion separates nodose
from jugular, and that a medulla structure is labelled when it is brighter than
the reticular formation of the same section, in regions placed by eye. The first
verification round agreed with all 65 outcomes but raised problems that bore on
them; in reply four outcomes changed, and the second round agreed with all 65.
Nothing was proposed after it, so there was no third round. It pins version 1.
The paper, Kim, Hadley, Maddison, Patil, Cha, Kollarik and Taylor-Clark,
"Mapping of Sensory Nerve Subsets within the Vagal Ganglia and the Brainstem
Using Reporter Mice for Pirt, TRPV1, 5-HT3, and Tac1 Expression" (eNeuro,
doi:10.1523/eneuro.0494-19.2020), crosses four Cre strains with a tdTomato
reporter, describes the labelled neurons of the nodose and jugular ganglia by
TRPV1, TRKA and TRKB staining and by size, maps the labelled fibres in the
medulla, and traces vagal and lung afferents to the nucleus of the solitary
tract (nTS) with AAV. The claims were written from the Europe PMC full text
without its figures; the paper links no code, and eight details are left open
(O1 to O8). The ganglion claims and the medulla maps of the reporter mice could
be tested; the cleared medulla, the TRPV1-stained medulla, the intrinsic neurons
of Pirt-tdT and Tac1-tdT, and all the AAV and lung tracing could not. In the
ganglia, Pirt-tdT labels all four groups of neurons, 74.3% of nodose and 50.8%
of jugular TRPV1-tdT neurons are TRPV1+ (paper 71 and 50%), Tac1-tdT neurons are
mostly jugular (62.5%), nodose neurons are larger than jugular ones in the three
other strains, and TRKA is mostly jugular (66.0%) and TRKB mostly nodose
(89.0%). In Pirt-tdT, 75.8% of nodose and 71.5% of jugular neurons are TRPV1+
against 35 to 40%, and tdTomato covers 48.9 and 23.0% of the TRPV1+ neurons
against more than 95%; a limit for TRPV1 of 1.7 times the threshold brings the
first pair into range as means of animals, and no setting takes the second above
72.7%. TRPV1+ neurons are larger, not smaller, in Pirt-tdT (0.8 um) and TRPV1-tdT
(4.3 um), and most of the TRKA and TRKB percentages are outside tolerance, with
TRKB from one mouse per strain. In the medulla, the maps of Pirt-tdT, 5-HT3-tdT
and TRPV1-tdT reproduce, as do the low 5-HT3-tdT label in the area postrema and
dorsal column nuclei and the medial and caudal TRPV1-tdT label in the nTS; the
Tac1-tdT map is partial, as Sp5 exceeds the mean of the section in none of five
mice, and the overlap of Tac1-tdT and TRPV1-tdT is not lowest in the nTS at any
of five thresholds, a measure the record says tells little against the paper.
`fig13a-pirt-nts-subnuclei` is reproduced but fragile: in three of four moves of
the regions it would be not reproduced. Round 1 found that one threshold per
image makes bright neurons measure larger, that "labelled" was set against too
weak a background, that the 20x TRPV1 fields and the whole-ganglion TRK images
had been left out, and that the brightness parts of three Figure 13 claims could
be tested; in reply neurons were outlined at half their own peak, which moved
`fig3e-tac1-no-size-difference` from not reproduced to reproduced (adjusted
p = 0.17, 0.74 or 0.047 by ANOVA reading), the background was changed, the images
were added, and the three claims moved from blocked to reproduced
(`fig13a-pirt-nts-subnuclei`) and partially reproduced
(`fig13b-5ht3-nts-subnuclei` and `fig13c-trpv1-nts-subnuclei`). A full count by
eye was not done; on six crops, counted by the agent knowing the paper's
percentages, 56% of the paired neurons were TRPV1+ by eye against 85% by the
rule. Round 2 found sentences that were too strong or incomplete, which were
corrected, and that the count of soma-like bodies misses them in bright tissue;
a test with added discs confirmed this, and the neuron part of
`fig13c-trpv1-nts-subnuclei` is now called untestable. The author asked a reader
no questions. The author's work took about 45 minutes, and the notebook ran in
99 s at first, 223 s after the first revision and just under 6 minutes at the
end. The first entry check failed on its rule against reading image files and
passed after a change.

`subjects.xlsx` and `samples.xlsx` give different strains for four of the 19
medulla mice (F38OCT0501, M4JUN1203, M25 and M4MAR0601), with the labels in
`samples.xlsx` apparently shifted by one row; the images fit `subjects.xlsx`,
which was used, for F38OCT0501 and M25 and mostly for M4JUN1203, and do not
settle M4MAR0601. The finding was rated critical and lowered to major in round 2,
as comparing the two sheets shows the conflict. The dataset holds the images
behind Figures 1 to 6 and 8 to 12 only, with 2x sections that allow part of
Figures 13 and 14: the cleared medulla, the Nissl and TRPV1 stained medulla, the
AAV-injected mice and the lung-instilled mice are missing, as are the counts,
diameters and neuron labels behind Figures 2, 3 and 6 (major). It holds fewer
mice than the paper reports, 4 of 8 Pirt-tdT and 4 of 6 5-HT3-tdT medulla series,
2 of 3 mice per strain with TRKA staining and 1 of 3 with TRKB (major). The Obex
column of `subjects.xlsx` has no definition and the direction of the sections is
not stated, so no section can be placed relative to obex without an assumption
(major); it was read as a slide position, counted from the first section in two
Pirt-tdT mice, and without that `fig12ab-pirt-5ht3-throughout-nts` and
`fig13a-pirt-nts-subnuclei` would be not reproduced. 24 of the 88 nd2 files of
F38OCT0501 state a pixel size of 0.645 um where the others state 3.225, wrong by
a factor of five (major). The ganglion images are single-plane 8-bit RGB pictures
with clipped pixels and no scale in the file, and the anti-TRPV1 set was taken
with a Keyence BZ-X700 at 10x where the paper describes 20x confocal z-stacks, so
dim neurons may have been lost (major). Exposure (400 to 1000 ms) and gain differ
between the medulla series with no note, and the number of imaged sections in
`subjects.xlsx` differs from the files for three mice (both minor). Five questions
are put to the paper's authors: what made a neuron count as labelled, where the
boundary between the ganglia was drawn, what the factors and comparisons of the
Figure 3 ANOVAs were and how the outlines were drawn, how medulla intensity was
processed and when a structure was called labelled or overlapping, and how obex
was fixed and what the deposited number counts.

The author's points on the protocol: the entry check refuses any `imread(` call
as reading an image file even when the images are the data, and needs an exception
for streamed data; "no embedded numbers" does not say whether lines and landmarks
placed by hand are allowed, and they were kept in the helper as coordinates;
listing the SHA-256 of over 300 files in the header is not practical, and a header
written beforehand cannot hold computed values, so it points to a list printed at
the end; it does not say how to pick a primary setting when "under one reading"
applies to some open details and others are assumptions, and one setting was fixed
for all ganglion claims after first results had been seen; blinding the handover
removes only cells that open with "**Result:", so conclusions in other text stay;
and the severity guide's "nothing in the files shows it" does not quite fit two
sheets that contradict each other.
E
cat > summaries/kim-2020-mapping-01.md <<'E'
The paper's maps of reporter label in the medulla of Pirt, 5-HT3 and TRPV1 mice largely held up in this data, while its account of the vagal ganglia held only in part. Tac1 neurons were mostly jugular and TRPV1 staining of TRPV1 reporter neurons matched, but Pirt did not mark almost all TRPV1 neurons (49% of nodose ones, against over 95%), and TRPV1 neurons were not smaller. The likely reason is that the paper gives no counting rule and the deposited images are contrast-stretched. The Tac1 map held in part, and its limited overlap with TRPV1 in the solitary nucleus was not confirmed, as sections align poorly. The tracing of vagal and lung afferents to the brainstem could not be tested because those mice are not in the dataset.
E
wc -w summaries/kim-2020-mapping-01.md; grep -nE "—|rather|\*\*" docs/pilot-notes/kim-2020-mapping-01.md summaries/kim-2020-mapping-01.md; awk 'length>82' docs/pilot-notes/kim-2020-mapping-01.md; git status --short
```

```
129 summaries/kim-2020-mapping-01.md
docs/pilot-notes/kim-2020-mapping-01.md:101:removes only cells that open with "**Result:", so conclusions in other text stay;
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
?? docs/pilot-notes/kim-2020-mapping-01.md
?? scripts
?? summaries/kim-2020-mapping-01.md
```

**Agent calls Bash**

```bash
sed -i 's/removes only cells that open with "\*\*Result:", so/removes only cells that open with "Result:", so/' docs/pilot-notes/kim-2020-mapping-01.md
cat > summaries/kim-2020-mapping-01.md <<'E'
The paper's maps of reporter label in the medulla of Pirt, 5-HT3 and TRPV1 mice largely held up in this data, but its account of the vagal ganglia held only in part. Tac1 neurons were mostly jugular, but Pirt did not mark almost all TRPV1 neurons (49% of nodose ones, against over 95%), and TRPV1 neurons were not smaller. The likely reason is that the paper gives no counting rule and the deposited images are contrast-stretched. The Tac1 map held in part, and its limited overlap with TRPV1 in the solitary nucleus was not confirmed, as sections are hard to align. The tracing of vagal and lung afferents to the brainstem could not be tested, as those mice are not in the dataset.
E
wc -w summaries/kim-2020-mapping-01.md; grep -nE "—|rather|\*\*" docs/pilot-notes/kim-2020-mapping-01.md summaries/kim-2020-mapping-01.md; cat docs/pilot-notes/kim-2020-mapping-01.md
```

```
123 summaries/kim-2020-mapping-01.md
# kim-2020-mapping, Kim et al. 2020

Fourteen claims reproduced on the dataset, ten partially, 11 not reproduced and
30 blocked, all 30 for missing data. All 35 tested outcomes rest on assumptions:
that a neuron counts as labelled above Fiji's default IsoData threshold, that a
straight line placed by eye at the waist of the fused ganglion separates nodose
from jugular, and that a medulla structure is labelled when it is brighter than
the reticular formation of the same section, in regions placed by eye. The first
verification round agreed with all 65 outcomes but raised problems that bore on
them; in reply four outcomes changed, and the second round agreed with all 65.
Nothing was proposed after it, so there was no third round. It pins version 1.
The paper, Kim, Hadley, Maddison, Patil, Cha, Kollarik and Taylor-Clark,
"Mapping of Sensory Nerve Subsets within the Vagal Ganglia and the Brainstem
Using Reporter Mice for Pirt, TRPV1, 5-HT3, and Tac1 Expression" (eNeuro,
doi:10.1523/eneuro.0494-19.2020), crosses four Cre strains with a tdTomato
reporter, describes the labelled neurons of the nodose and jugular ganglia by
TRPV1, TRKA and TRKB staining and by size, maps the labelled fibres in the
medulla, and traces vagal and lung afferents to the nucleus of the solitary
tract (nTS) with AAV. The claims were written from the Europe PMC full text
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/largely held up in this data, but its account of the vagal ganglia held only in part\. Tac1/largely held up in this data, but its account of the vagal ganglia only in part. Tac1/; s/The likely reason is that the paper gives no counting rule/Likely reasons: the paper gives no counting rule/; s/as those mice are not in the dataset/as those mice are not deposited/' summaries/kim-2020-mapping-01.md
python - <<'E'
p='docs/pilot-notes/kim-2020-mapping-01.md'
s=open(p).read()
a="any\nof five thresholds, a measure"
assert a in s
s=s.replace(a,"any\nof five thresholds in section pairs of similar size, a measure")
open(p,'w').write(s)
E
wc -w summaries/kim-2020-mapping-01.md; cat summaries/kim-2020-mapping-01.md; git status --short docs summaries
```

```
117 summaries/kim-2020-mapping-01.md
The paper's maps of reporter label in the medulla of Pirt, 5-HT3 and TRPV1 mice largely held up in this data, but its account of the vagal ganglia only in part. Tac1 neurons were mostly jugular, but Pirt did not mark almost all TRPV1 neurons (49% of nodose ones, against over 95%), and TRPV1 neurons were not smaller. Likely reasons: the paper gives no counting rule and the deposited images are contrast-stretched. The Tac1 map held in part, and its limited overlap with TRPV1 in the solitary nucleus was not confirmed, as sections are hard to align. The tracing of vagal and lung afferents to the brainstem could not be tested, as those mice are not deposited.
?? docs/pilot-notes/kim-2020-mapping-01.md
?? summaries/kim-2020-mapping-01.md
```

**Agent**

# kim-2020-mapping, Kim et al. 2020

Fourteen claims reproduced on the dataset, ten partially, 11 not reproduced and 30 blocked, all 30 for missing data. All 35 tested outcomes rest on assumptions: that a neuron counts as labelled above Fiji's default IsoData threshold, that a straight line placed by eye at the waist of the fused ganglion separates nodose from jugular, and that a medulla structure is labelled when it is brighter than the reticular formation of the same section, in regions placed by eye. The first verification round agreed with all 65 outcomes but raised problems that bore on them; in reply four outcomes changed, and the second round agreed with all 65. Nothing was proposed after it, so there was no third round. It pins version 1. The paper, Kim, Hadley, Maddison, Patil, Cha, Kollarik and Taylor-Clark, "Mapping of Sensory Nerve Subsets within the Vagal Ganglia and the Brainstem Using Reporter Mice for Pirt, TRPV1, 5-HT3, and Tac1 Expression" (eNeuro, doi:10.1523/eneuro.0494-19.2020), crosses four Cre strains with a tdTomato reporter, describes the labelled neurons of the nodose and jugular ganglia by TRPV1, TRKA and TRKB staining and by size, maps the labelled fibres in the medulla, and traces vagal and lung afferents to the nucleus of the solitary tract (nTS) with AAV. The claims were written from the Europe PMC full text without its figures; the paper links no code, and eight details are left open (O1 to O8). The ganglion claims and the medulla maps of the reporter mice could be tested; the cleared medulla, the TRPV1-stained medulla, the intrinsic neurons of Pirt-tdT and Tac1-tdT, and all the AAV and lung tracing could not. In the ganglia, Pirt-tdT labels all four groups of neurons, 74.3% of nodose and 50.8% of jugular TRPV1-tdT neurons are TRPV1+ (paper 71 and 50%), Tac1-tdT neurons are mostly jugular (62.5%), nodose neurons are larger than jugular ones in the three other strains, and TRKA is mostly jugular (66.0%) and TRKB mostly nodose (89.0%). In Pirt-tdT, 75.8% of nodose and 71.5% of jugular neurons are TRPV1+ against 35 to 40%, and tdTomato covers 48.9 and 23.0% of the TRPV1+ neurons against more than 95%; a limit for TRPV1 of 1.7 times the threshold brings the first pair into range as means of animals, and no setting takes the second above 72.7%. TRPV1+ neurons are larger, not smaller, in Pirt-tdT (0.8 um) and TRPV1-tdT (4.3 um), and most of the TRKA and TRKB percentages are outside tolerance, with TRKB from one mouse per strain. In the medulla, the maps of Pirt-tdT, 5-HT3-tdT and TRPV1-tdT reproduce, as do the low 5-HT3-tdT label in the area postrema and dorsal column nuclei and the medial and caudal TRPV1-tdT label in the nTS; the Tac1-tdT map is partial, as Sp5 exceeds the mean of the section in none of five mice, and the overlap of Tac1-tdT and TRPV1-tdT is not lowest in the nTS at any of five thresholds in section pairs of similar size, a measure the record says tells little against the paper. `fig13a-pirt-nts-subnuclei` is reproduced but fragile: in three of four moves of the regions it would be not reproduced. Round 1 found that one threshold per image makes bright neurons measure larger, that "labelled" was set against too weak a background, that the 20x TRPV1 fields and the whole-ganglion TRK images had been left out, and that the brightness parts of three Figure 13 claims could be tested; in reply neurons were outlined at half their own peak, which moved `fig3e-tac1-no-size-difference` from not reproduced to reproduced (adjusted p = 0.17, 0.74 or 0.047 by ANOVA reading), the background was changed, the images were added, and the three claims moved from blocked to reproduced (`fig13a-pirt-nts-subnuclei`) and partially reproduced (`fig13b-5ht3-nts-subnuclei` and `fig13c-trpv1-nts-subnuclei`). A full count by eye was not done; on six crops, counted by the agent knowing the paper's percentages, 56% of the paired neurons were TRPV1+ by eye against 85% by the rule. Round 2 found sentences that were too strong or incomplete, which were corrected, and that the count of soma-like bodies misses them in bright tissue; a test with added discs confirmed this, and the neuron part of `fig13c-trpv1-nts-subnuclei` is now called untestable. The author asked a reader no questions. The author's work took about 45 minutes, and the notebook ran in 99 s at first, 223 s after the first revision and just under 6 minutes at the end. The first entry check failed on its rule against reading image files and passed after a change.

`subjects.xlsx` and `samples.xlsx` give different strains for four of the 19 medulla mice (F38OCT0501, M4JUN1203, M25 and M4MAR0601), with the labels in `samples.xlsx` apparently shifted by one row; the images fit `subjects.xlsx`, which was used, for F38OCT0501 and M25 and mostly for M4JUN1203, and do not settle M4MAR0601. The finding was rated critical and lowered to major in round 2, as comparing the two sheets shows the conflict. The dataset holds the images behind Figures 1 to 6 and 8 to 12 only, with 2x sections that allow part of Figures 13 and 14: the cleared medulla, the Nissl and TRPV1 stained medulla, the AAV-injected mice and the lung-instilled mice are missing, as are the counts, diameters and neuron labels behind Figures 2, 3 and 6 (major). It holds fewer mice than the paper reports, 4 of 8 Pirt-tdT and 4 of 6 5-HT3-tdT medulla series, 2 of 3 mice per strain with TRKA staining and 1 of 3 with TRKB (major). The Obex column of `subjects.xlsx` has no definition and the direction of the sections is not stated, so no section can be placed relative to obex without an assumption (major); it was read as a slide position, counted from the first section in two Pirt-tdT mice, and without that `fig12ab-pirt-5ht3-throughout-nts` and `fig13a-pirt-nts-subnuclei` would be not reproduced. 24 of the 88 nd2 files of F38OCT0501 state a pixel size of 0.645 um where the others state 3.225, wrong by a factor of five (major). The ganglion images are single-plane 8-bit RGB pictures with clipped pixels and no scale in the file, and the anti-TRPV1 set was taken with a Keyence BZ-X700 at 10x where the paper describes 20x confocal z-stacks, so dim neurons may have been lost (major). Exposure (400 to 1000 ms) and gain differ between the medulla series with no note, and the number of imaged sections in `subjects.xlsx` differs from the files for three mice (both minor). Five questions are put to the paper's authors: what made a neuron count as labelled, where the boundary between the ganglia was drawn, what the factors and comparisons of the Figure 3 ANOVAs were and how the outlines were drawn, how medulla intensity was processed and when a structure was called labelled or overlapping, and how obex was fixed and what the deposited number counts.

The author's points on the protocol: the entry check refuses any `imread(` call as reading an image file even when the images are the data, and needs an exception for streamed data; "no embedded numbers" does not say whether lines and landmarks placed by hand are allowed, and they were kept in the helper as coordinates; listing the SHA-256 of over 300 files in the header is not practical, and a header written beforehand cannot hold computed values, so it points to a list printed at the end; it does not say how to pick a primary setting when "under one reading" applies to some open details and others are assumptions, and one setting was fixed for all ganglion claims after first results had been seen; blinding the handover removes only cells that open with "Result:", so conclusions in other text stay; and the severity guide's "nothing in the files shows it" does not quite fit two sheets that contradict each other.

---

The paper's maps of reporter label in the medulla of Pirt, 5-HT3 and TRPV1 mice largely held up in this data, but its account of the vagal ganglia only in part. Tac1 neurons were mostly jugular, but Pirt did not mark almost all TRPV1 neurons (49% of nodose ones, against over 95%), and TRPV1 neurons were not smaller. Likely reasons: the paper gives no counting rule and the deposited images are contrast-stretched. The Tac1 map held in part, and its limited overlap with TRPV1 in the solitary nucleus was not confirmed, as sections are hard to align. The tracing of vagal and lung afferents to the brainstem could not be tested, as those mice are not deposited.

---

`targets/dandisets.json` has no entry for SPARC:381. The dataset is listed in `targets/sparc.json`, where `catalystneuro` is empty, so the notes carry no conversion sentence. I also took the paper's title from that entry.

## End of run

19 turns, 2 minutes, $1.36 at API prices, result: success.
