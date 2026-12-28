# perrenoud-2022 · author-answers · run 52246309017

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat questions/perrenoud-2022.yaml; git log --oneline | head -3; ls -la entries/perrenoud-2022 entries/perrenoud-2022/* paper | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa31d1c1-e1ee-4ced-9c9c-afe33318cccb/tool-results/bf1e9xmij.txt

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

```
Mon Dec 28 07:30:20 UTC 2026
schema_version: 1
paper: doi:10.1371/journal.pone.0270981
questions:
- claim: fig2abc-three-clusters
  question: The header of the claims file says 'Silhouettes with Euclidean distance'. Should it be squared
    Euclidean distance, as Script1 and Script2 run it?
  passage: Script1 calls silhouette(db2ZData_Pop, in1CluKM) and Script2 silhouette(db2ZData_PSel_1, in1CluKM),
    with no distance. MathWorks documents the default of silhouette as 'sqEuclidean' (https://www.mathworks.com/help/stats/silhouette.html).
    The Methods say only 'the average distance between i and the neurons of the same cluster'.
  why: With Euclidean distance the mean silhouette is 0.172 and one value is negative; with squared Euclidean
    distance it is 0.294 with none negative, as in the paper. It also decides the silhouettes of fig2f-parameter-subsets
    (0.137 and 0.067 against 0.234 and 0.104) and the significant markers of fig2e-scrambling.
  answer: Changed. The Methods define a(i) as "the average distance between i and the neurons of the
    same cluster" and name no metric, so the code settles it. Script1 calls silhouette(db2ZData_Pop,
    in1CluKM), and Script2 and the scrambling loop of Script1 also pass no distance; the MathWorks
    page gives 'sqEuclidean' as the default. The header's "Euclidean distance" was a misreading of
    the code. The header and the criterion of fig2abc-three-clusters now say squared Euclidean
    distance, with Euclidean as a variant. The header applies to fig2e-scrambling and
    fig2f-parameter-subsets too. Statements, quotes, expected values and tolerances are unchanged.
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*Author/{p=1} p' docs/protocol.md | head -c 29000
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
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/perrenoud-2022/README.md entries/perrenoud-2022/entry.yaml entries/perrenoud-2022/hilus.py; git ls-files | grep perrenoud-2022
```

```
# Interneurons of the dentate gyrus and cortex (Perrenoud et al. 2022)

Tests 28 findings of Perrenoud et al. (2022), [doi:10.1371/journal.pone.0270981](https://doi.org/10.1371/journal.pone.0270981),
on Dryad [37pvmcvp1](https://doi.org/10.5061/dryad.37pvmcvp1), version id 184668. 19 are reproduced and 9 partially reproduced.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Outcome |
|---|---|
| histo-gad-fraction-hilus | reproduced |
| histo-neun-even-gad-subgranular | reproduced |
| histo-pv-fraction | partially reproduced |
| histo-som-deep-hilus | reproduced |
| histo-nos1-npy-fraction | reproduced |
| histo-rostrocaudal | partially reproduced |
| histo-vip-rare | reproduced |
| hilus-sample-composition | reproduced |
| hilus-51-gabaergic | reproduced |
| fig2abc-three-clusters | partially reproduced |
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/perrenoud-2022.yaml | head -c 29000
```

```
# Claims for Perrenoud, Leclerc, Geoffroy, Vitalis, Lambolez, Gallopin & Cauly (2022), PLoS ONE,
# "Molecular and electrophysiological features of GABAergic neurons in the dentate gyrus reveal
# limited homology with cortical interneurons", doi:10.1371/journal.pone.0270981, on Dryad
# dataset 37pvmcvp1 (doi:10.5061/dryad.37pvmcvp1).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, open access JATS text from Europe PMC (PMC9269967): main text,
# Materials and methods, Results, figure legends, and the legends of the supplementary figures S1
# to S9 (the S figures are images; no number below is read from them). S1 Table
# (pone.0270981.s010.docx) was read from its embedded worksheet: binomial p-values for every
# directed pair of the markers VGluT1, NOS1, PV, CR, NPY, SOM and CCK in hilar cluster 3. The
# extracted text lacks the Data Availability statement; the dataset record names this paper. No
# PDF page was opened.
#
# Code read. Zenodo record 10.5281/zenodo.6723946 (revision 2, published 2022-06-27), linked from
# the Dryad record and marked there as the source of these data: Matlab scripts
# Script1__Clustering_Fig2abcde_Fig3a.m, Script2__ParameterSets_Fig2f.m, Script3__AllvsGAD_FigS5.m,
# Script4__PCALoadingTest_Fig3e.m, Script5__ClusteringCortex_Fig4ab.m,
# Script6__CortexVsGyrus_Fig4cd_Fig5.m, JunctionPotentialCalculator.m, and Utilities.zip
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/perrenoud-2022.yaml | head -c 29000
```

```
e: 3
    unit: cells
  - quantity: CCK detection
    value: 53.3
    tolerance: 5.33
    unit: percent
  - quantity: NPY detection
    value: 33.3
    tolerance: 3.33
    unit: percent
  - quantity: PV detection
    value: 30.0
    tolerance: 3.0
    unit: percent
  - quantity: NOS1 detection
    value: 30.0
    tolerance: 3.0
    unit: percent
  depends_on:
  - fig2abc-three-clusters
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 attempts/perrenoud-2022-01.yaml
```

```
schema_version: 3
id: perrenoud-2022-01
datasets:
- archive: dryad
  id: 37pvmcvp1
  version: '184668'
  doi: 10.5061/dryad.37pvmcvp1
  relation: primary
paper: doi:10.1371/journal.pone.0270981
date: 2026-12-28
entry: perrenoud-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 attempts/perrenoud-2022-01.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/perrenoud-2022/reproduce_perrenoud_2022.ipynb'))
s=''
for i,c in enumerate(nb['cells']): s+=f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}\n"+''.join(c['source'])
import os
open(os.environ['TMPDIR']+'/nb.txt','w').write(s); print(len(s), os.environ['TMPDIR'])
print(s[:29000])
E
```

```
65605 /tmp/claude-1001

##### 0 markdown c000 None
# Reproducing Perrenoud et al. (2022) from Dryad 37pvmcvp1

Paper. Perrenoud Q, Leclerc C, Geoffroy H, Vitalis T, Richetin K, Rampon C, Gallopin T (2022). Molecular and
electrophysiological features of GABAergic neurons in the dentate gyrus reveal limited homology with cortical interneurons.
*PLoS ONE*. [doi:10.1371/journal.pone.0270981](https://doi.org/10.1371/journal.pone.0270981). The claims were written from
the version of record (open access text, PMC9269967).

Dataset. Dryad [doi:10.5061/dryad.37pvmcvp1](https://doi.org/10.5061/dryad.37pvmcvp1), version id 184668. It is the only
version Dryad lists; the paper's text cites none. Dryad files are staged before a run and read in place. SHA-256 of each file:

- `CellCounts_Histology.xlsx` 5b56efbfd16b913de30d359a2b469a2b26eba995856b7dbe55ad334c067f0b48
- `Input_Matrix_Cortex300.xlsx` be2ccf6e9a5c235d5803720bfd427742e734688317b08c39e033667eb2b7686b
- `Input_Matrix_Hilus.xlsx` 8ced726d7049e0bf4f7ecaa4f4855883007b0f9805110a1328e13596278c5852
- `README.txt` 8721c87a432fb44e31aafb177aa780e59bfae38f46b1bc88eeda3345fdf051af

What it holds. Cell counts and densities per depth bin for NeuN, CR, PV, SOM, NPY, NOS1 and VIP in GAD67-GFP mice, and
two matrices of 16 electrophysiological parameters and marker detection for 147 hilar and 300 cortical neurons. There are no
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
", True))})
print("VIP over GFP cells, all 32 bins, percent (claim below 4):\n", f.round(2).to_string())
x = h.slices(histology, "VIP", "count")
print("cells:", x.groupby("kind").value.sum().to_dict(), "; by mouse:", (100 * h.ratio(x, "mouse")).round(2).to_dict(),
      "; by position:", (100 * h.ratio(x, "position")).round(2).to_dict())
##### 37 markdown c037 None
**Result: reproduced.** VIP cells are 2.6% of GFP cells in pooled counts (22 of 835) and 3.4% as the mean over mice, below 4%; by densities 4.4%. The sample is three mice, one of which reaches 6.3%, and one of its nine slices is a copy.
##### 38 markdown c038 None
# Patch-clamp claims
##### 39 markdown c039 None
### hilus-sample-composition

> Of 147 harvested hilar neurons, 96 expressed VGluT1 together with CR (60.4%) and CCK (56.3%), as mossy cells do, and VIP
> was found in only 2 of 147.
##### 40 code c040 ['claim:hilus-sample-composition']
print("hilar neurons:", len(hilus), "; with VIP:", int(hilus.VIP.sum()))
for name, s in (("(a) without GAD", hilus.GAD == 0), ("(b) VGluT1 = 1", hilus.VGluT1 == 1)):
    print(f"{name}: {s.sum()} cells, CR {100 * hilus[s].CR.mean():.2f}%, CCK {100 * hilus[s].CCK.mean():.2f}%, VGluT1 {100 * hilus[s].VGluT1.mean():.1f}%")
##### 41 markdown c041 None
**Result: reproduced.** The matrix has 147 cells, 2 with VIP. The 96 cells without GAD (reading a) all have VGluT1, 60.4% have CR and 56.25% CCK. Counting every cell with VGluT1 (b) gives 119.
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt; ls executed/perrenoud-2022; ls /tmp/dryad/37pvmcvp1/184668; cat docs/archives/dryad.md | head -60
```

```
ile {np.quantile(null, 0.001):.3f}, "
          f"minimum {null.min():.3f}; p {p:.4f} (five seeds {min(q[2] for q in r):.4f} to {max(q[2] for q in r):.4f}; 1000 draws {p1000:.3f})")
##### 93 markdown c093 None
**Result: reproduced.** The cosine is 0.176 (80 degrees), against a null median of 0.945; p = 0.0001, and at most 0.0002 over five seeds. With all parameters it is 0.193, p below 0.0001.
##### 94 markdown c094 None
### pc1-variance-explained

> The first principal components explain 23.8% of the variance of hilar and 22.1% of cortical interneurons.
##### 95 code c095 ['claim:pc1-variance-explained']
for name, drop in READ.items():
    a, b = groups("GAD", drop)
    za, zb = h.to_reference(a, b)
    c = 100 * h.pca(za)[1][0]
    for scale, x in (("(i) cortical mean and SD", zb), ("(ii) own z-scores", h.zscore(b))):
        v = 100 * h.pca(x)[1][0]
        print(f"{name}, {scale}: hilar {v:.2f}, cortical {c:.2f}; within tolerance {within([v, c], [23.8, 22.1], [2.38, 2.21])}")
##### 96 markdown c096 None
**Result: reproduced.** Without RMP and Csat and with the hilar cells scaled to the cortex, as in the code, PC1 explains 23.4% of the hilar and 22.1% of the cortical variance. The other three combinations miss at least one value.
##### 97 markdown c097 None
### fig5-mahalanobis
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
nb=json.load(open('executed/perrenoud-2022/reproduce_perrenoud_2022.ipynb'))
for c in nb['cells']:
    t=c['metadata'].get('tags') or []
    if any(x.startswith('claim:fig2') or x.startswith('claim:fig3') or x in('claim:figs6-cluster1-with-glutamatergic','claim:s1table-no-marker-association','claim:fig4ab-cortex-four-clusters','claim:fig4c-projection','finding-cluster-means') for x in t):
        print('=====',t)
        for o in c.get('outputs',[]): print(''.join(o.get('text',[]))[:9000])
E
```

```
Mon Dec 28 07:30:46 UTC 2026
===== ['claim:fig2abc-three-clusters']
Shorter branch below each cut, k = 2 to 10: {2: 2.2, 3: 4.3, 4: 1.68, 5: 2.34, 6: 1.12, 7: 2.8, 8: 2.16, 9: 2.19, 10: 1.05} -> k = 3
Ward cluster sizes: [ 7 13 31]

K(a) batch and online: sizes [ 7 15 29], cells reassigned from Ward 2
   silhouette, Euclidean (claims file): mean 0.1711, negative 0, minimum 0.0056
   silhouette, squared Euclidean (Matlab default, variant): mean 0.2912, negative 1, minimum -0.0039

K(b) batch only: sizes [ 7 14 30], cells reassigned from Ward 1
   silhouette, Euclidean (claims file): mean 0.1724, negative 1, minimum -0.0056
   silhouette, squared Euclidean (Matlab default, variant): mean 0.2936, negative 0, minimum 0.0039

Ward (rows) against k-means K(b):
 col_0  1   2   3
row_0           
1      7   0   0
2      0  13   0
3      0   1  30

[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 1500 paper/*.txt; grep -n -i "silhouette\|k-means\|matlab" paper/*.txt | cut -c1-900; env | grep GITHUB_RUN_ID; cat transcripts/perrenoud-2022/answer-report.md; git log -5 --format='%h %ad %s' -- attempts | cat; grep -ln "author-answers\|reader's answer\|reader answered" attempts/*.yaml | head; cat docs/writing*.md 2>/dev/null | head -40; git status --short | head -20; tail -40 claims/perrenoud-2022.yaml | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rn "runner" .github/workflows/attempt.yml | grep -i "url\|provenance" | head; grep -rn "author-answers" .github tools docs --include=* | head -20; grep -h -i "amended\|a reader answered\|reader's answer" attempts/*.yaml | head -12; grep -rn -i "richetin" targets/dryad.json papers claims/perrenoud-2022.yaml | cut -c1-300 | head -4; grep -n "K(a)\|K(b)\|Euclid\|assum\|question\|online" $TMPDIR/nb.txt | cut -c1-220; sed -n '/^fits\|scrambl/p' $TMPDIR/nb.txt | head -3; echo $GITHUB_SERVER_URL $GITHUB_REPOSITORY
```

```
.github/workflows/attempt.yml:28:        options: [author, author-answers, verifier-1, author-revise-1, verifier-2, author-revise-2, verifier-3, author-revise-3, reconcile, recorder]
tools/intake.py:85:LATER = re.compile(r"author-answers|author-revise-[1-3]|verifier-[1-3]|reconcile|recorder")
tools/agent_run.py:50:             "author": "author", "author-answers": "author-answers",
tools/runner/chain.sh:212:      # recorder, prakash-2022's author-answers) were not listed in the 5 minutes the chain then looked for, and it
tools/runner/chain.sh:444:# author-answers roles for nothing, and a replicate, whose answer run the workflow refused, retried for ever.
tools/runner/chain.sh:449:# those questions and began the answer and author-answers runs, which would have changed the entry after its
tools/runner/chain.sh:454:  step author-answers
docs/protocol.md:32:`author`, `author-answers` when a reader answered a question on the claims
docs/protocol.md:354:     claims file (reader, step 6), and a later run, `author-answers`,
docs/protocol.md:684:- **Blind.** The author's runs (author, author-answers and each
docs/outside-runs.md:31:A paper whose claims are already on the registry's main can start with the author. `sequence.yml` does not yet run the reader's answers to questions the author raises (`answer`, `author-answers`); they can be run one at a time.
docs/pilot-notes/wong-campos-2023-01.md:54:asked no questions of a reader, so the answer and author-answers runs changed
docs/pilot-notes/wong-campos-2023-01.md:76:author-answers run, 42 s after round 1 and 59 s at the end. The untracked files
docs/pilot-notes/wright-2019-01.md:49:as a reading; the author-answers run changed no outcome, moved the measured
docs/pilot-notes/wright-2019-01.md:66:the author-answers run, 150 s after round 1 and 122 s after round 2, and nothing
docs/pilot-notes/kussovska-2025-01.md:58:author asked no questions of a reader, so the answer and author-answers runs
docs/pilot-notes/kussovska-2025-01.m
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
E='entries/perrenoud-2022/'
p=E+'hilus.py'; s=open(p).read()
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a); return s.replace(a,b)
s=sub(s,"""`cluster_cells`): criterion (Script1, ClusterDist, SortClusterBySize). `kmeans` follows Matlab's documented two
  phases, batch and then online updates; `online=False` is the batch phase alone (open detail K).
- Silhouettes (`silhouette`): Euclidean distance is the criterion. `squared=True` is the default of Matlab's
  `silhouette`, which Script1 and Script2 call without naming a distance; it is shown as a variant.
""","""`cluster_cells`): criterion (Script1, ClusterDist, SortClusterBySize). `kmeans` runs the batch phase only, Matlab's
  default and the claims file's detail K; `online=True` adds the online phase, a variant.
- Silhouettes (`silhouette`): criterion, squared Euclidean distance, the default of Matlab's `silhouette`, which
  Script1 and Script2 call without naming a distance. `squared=False` is Euclidean distance, a variant.
""")
s=sub(s,"def kmeans(z, start, online=True, batches=100):\n    \"\"\"Matlab's kmeans on squared Euclidean distance from given centroids: a batch phase, then (`online`) single moves\n    that each lower the summed distance, taken in turn. Labels from 1.\"\"\"",
"def kmeans(z, start, online=False, batches=100):\n    \"\"\"Matlab's kmeans on squared Euclidean distance from given centroids: a batch phase, then (with `online`) single\n    moves that each lower the summed distance, taken in turn. Labels from 1.\"\"\"")
s=sub(s,"def silhouette(z, labels, squared=False):","def silhouette(z, labels, squared=True):")
s=sub(s,"def cluster_cells(z, k=None, online=True, by_size=True):","def cluster_cells(z, k=None, online=False, by_size=True):")
s=sub(s,"def scramble(z, start, observed, seed, online, draws=1000):","def scramble(z, start, observed, seed, online=False, draws=1000):")
s=sub(s,"less the observed one (negative is significant), for Euclidean and squared distances.","less the observed one (negative is significant), for squared Euclidean and Euclidean distances.")
s=sub(s,"for sq in (False, True)]","for sq in (True, False)]")
open(p,'w').write(s)

p=E+'reproduce_perrenoud_2022.ipynb'; raw=open(p).read(); nb=json.loads(raw); C=nb['cells']
def ed(i,*prs):
    t=''.join(C[i]['source'])
    for a,b in prs: t=sub(t,a,b)
    C[i]['source']=t.splitlines(True)
def end(i,new):
    C[i]['source']=new.splitlines(True)
ed(0,("""Two k-means readings run through the clustering claims (open detail K of the claims file): K(a), a batch and an online
phase, and K(b), the batch phase only. Where they give different outcomes, K(b) is assumed: MathWorks documents
`OnlinePhase` as off by default, and Script1 does not set it.""",
"""A reader answered two questions of this attempt on 2026-12-28 (`questions/perrenoud-2022.yaml`) and amended the claims file.
Silhouettes use squared Euclidean distance, and k-means runs its batch phase only (detail K), the defaults of the Matlab
calls in the paper's scripts. The claims are judged on these. Euclidean silhouettes and k-means with an online phase after
the batch phase are shown as variants."""))
ed(45,("""Two details of the claims file do not match what Script1 does in Matlab. It says silhouettes use Euclidean distance;
Script1 calls `silhouette(X, idx)`, whose default is squared Euclidean distance. It says `kmeans` runs its online phase by
default; MathWorks' documentation gives `OnlinePhase` as off by default. The claim is tested as the file has it, with both readings of open detail K, and squared Euclidean
distance is a variant. The silhouette is a question for a reader (`questions/perrenoud-2022.yaml`).""",
"""Judged with squared Euclidean silhouettes and the batch phase of k-means, as the claims file has it since a reader's answer.
It first said Euclidean distance and left the phases open. Euclidean distance and the online phase are variants."""))
ed(46,('fits = {"K(a) batch and online": h.cluster_cells(z, online=True), "K(b) batch only": h.cluster_cells(z, online=False)}\nbatch, online = fits["K(b) batch only"], fits["K(a) batch and online"]',
 'BATCH, ONLINE = "batch phase", "batch and online (variant)"\nfits = {BATCH: h.cluster_cells(z), ONLINE: h.cluster_cells(z, online=True)}\nbatch = fits[BATCH]'),
 ('(("Euclidean (claims file)", False), ("squared Euclidean (Matlab default, variant)", True))','(("squared Euclidean", True), ("Euclidean (variant)", False))'),
 ('k-means K(b)','k-means, batch phase'))
ed(49,('k-means clusters K(b)','k-means clusters'))
ed(52,('for sq in (False, True)]','for sq in (True, False)]'),('online=name.startswith("K(a)")','online=name == ONLINE'),
 ('enumerate(("Euclidean", "squared"))','enumerate(("squared", "Euclidean (variant)"))'),('rows.append((name[:4], metric','rows.append((name, metric'),
 ('columns=["K", "distance"','columns=["k-means", "distance"'),
 ('print(t.sort_values(["K", "distance"], ascending=[False, True], kind="stable").to_string(index=False))','print(t.sort_values(["k-means", "distance"], ascending=[True, False], kind="stable").to_string(index=False))'),
 ('mean silhouette, Euclidean, own seed','mean silhouette, squared Euclidean, own seed'),
 ('pd.DataFrame({n[:4]: margins[n, own][:, 0] for n in fits}, index=P).round(4)','pd.DataFrame({n: margins[n, own][:, 0] for n in fits}, index=P).round(4)'))
ed(55,('(("K(b) batch only", False), ("K(a) batch and online", True))','((BATCH, False), (ONLINE, True))'),
 ('(("Eucl", False), ("sq", True))','(("sq", True), ("Eucl", False))'))
ed(74,('{name[:4]} {s}','{name}, {s}'))
ed(80,('(("K(b) batch only", False), ("K(a) batch and online", True))','((BATCH, False), (ONLINE, True))'))
ed(89,('{k[:4]} {name}','{k}, {name}'),('ctx_labels["K(b) batch only"]','ctx_labels[BATCH]'))
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False)
open(p,'a').write('\n' if raw.endswith('\n') else '')
E
python3 $TMPDIR/edit.py && git diff --stat -- entries && (time python tools/entry.py all entries/perrenoud-2022) 2>&1 | tail -25; date -u
python3 - <<'E'
import json
nb=json.load(open('executed/perrenoud-2022/reproduce_perrenoud_2022.ipynb'))
for c in nb['cells']:
    t=c['metadata'].get('tags') or []
    if any(x[6:] in('fig2abc-three-clusters','fig2d-pca','fig2e-scrambling','fig2f-parameter-subsets','fig4c-projection','fig3e-correlational-structure') for x in t):
        print('=====',t)
        for o in c.get('outputs',[]): print(''.join(o.get('text',[]))[:5500])
E
```

```
entries/perrenoud-2022/hilus.py                    | 24 +++++-----
 .../perrenoud-2022/reproduce_perrenoud_2022.ipynb  | 52 +++++++++++-----------
 2 files changed, 38 insertions(+), 38 deletions(-)
Installed kernelspec registry-perrenoud-2022 in executed/perrenoud-2022/.venv/share/jupyter/kernels/registry-perrenoud-2022
0 error(s)
pass  reproduce_perrenoud_2022.ipynb  (94 s)

real	1m48.282s
user	1m41.774s
sys	0m4.200s
Mon Dec 28 07:33:08 UTC 2026
===== ['claim:fig2abc-three-clusters']
Shorter branch below each cut, k = 2 to 10: {2: 2.2, 3: 4.3, 4: 1.68, 5: 2.34, 6: 1.12, 7: 2.8, 8: 2.16, 9: 2.19, 10: 1.05} -> k = 3
Ward cluster sizes: [ 7 13 31]

batch phase: sizes [ 7 14 30], cells reassigned from Ward 1
   silhouette, squared Euclidean: mean 0.2936, negative 0, minimum 0.0039
   silhouette, Euclidean (variant): mean 0.1724, negative 1, minimum -0.0056

batch and online (variant): sizes [ 7 15 29], cells reassigned from Ward 2
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,re,textwrap
E='entries/perrenoud-2022/'
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a); return s.replace(a,b)
p=E+'reproduce_perrenoud_2022.ipynb'; raw=open(p).read(); nb=json.loads(raw); C=nb['cells']
def ed(i,*prs):
    t=''.join(C[i]['source'])
    for a,b in prs: t=sub(t,a,b)
    C[i]['source']=t.splitlines(True)
def end(i,new): C[i]['source']=new.splitlines(True)
ed(52,('ascending=[True, False]','ascending=[False, False]'))
end(47,"**Result: reproduced.** The largest step gives 3 clusters, k-means reassigns one cell, the mean silhouette is 0.2936 (paper 0.294) and no silhouette is negative (minimum 0.0039). The variants do not give all of this: with the online phase two cells are reassigned and one silhouette is negative (mean 0.291), and with Euclidean distance the mean silhouette is 0.172, with one negative value.")
ed(50,("(K(b)); 4.85, 4.26 and 2.78 under K(a)","apart"),("2.87 apart apart","2.87 apart")) if False else ed(50,("which are 2.87 apart (K(b)); 4.85, 4.26 and 2.78 under K(a).","which are 2.87 apart. With the online phase (variant) the three distances are 4.85, 4.26 and 2.78."))
end(53,"**Result: reproduced.** Under the claim's seed, ten electrophysiological parameters are significant, the same ten as in the paper's code, and the significant molecular ones are exactly VGluT1, CR, NPY and SOM. The molecular set depends on the random draws, because VGluT1 and CCK lie at the threshold (95th percentiles 0.0008 below and 0.0003 above the observed mean silhouette). Two of the five seeds give the paper's set, two add CCK, and one adds CCK and loses VGluT1. The ten electrophysiological parameters are the same under all five. With Euclidean distance (variant) CCK is added under the claim's seed. With the online phase (variant) VGluT1 is missing, and eight electrophysiological parameters are significant, or ten with Euclidean distance.")
end(56,"**Result: reproduced.** The reassignments are the paper's exactly, 0, 14, 12, 15 and 5 cells, and the silhouettes on the full data at each subset's own cluster count are 0.234 and 0.104, also the paper's. The other three silhouette readings miss at least one of the two values. With Euclidean distance (variant) they are 0.137 and 0.067 on the same reading, and no Euclidean reading matches both. With the online phase (variant) the reassignments are 1, 14, 7, 14 and 4.")
ed(59,("K(a) gives the same outcome.","The online phase (variant) gives the same outcome."))
ed(63,("under both k-means readings","with or without the online phase of k-means"))
ed(66,("(15 under K(a))","(15 with the online phase, a variant)"))
ed(69,(" under K(b), the paper's values; under K(a) 29 cells",", the paper's values; with the online phase (variant) 29 cells"))
ed(72,("under K(a) the smallest is 0.12","with the online phase (variant) the smallest is 0.12"))
ed(75,("0.35 in cluster 3 (K(b));","0.35 in cluster 3;"),("K(a) agrees.","The online phase (variant) agrees."))
ed(81,("within tolerance under both readings, and with the batch phase the sizes are the paper's exactly (18, 68, 69, 113).","within tolerance and the sizes are the paper's exactly (18, 68, 69, 113). With the online phase (variant) all 16 are within tolerance too, with sizes 18, 69, 67 and 114."))
ed(90,("Without RMP and Csat (P(a)) and with the batch phase (K(b), assumed), all","Without RMP and Csat (P(a)), all"),("with the online phase it is p = 0.0504","with the online phase (variant) it is p = 0.0504"))
S=("fig2abc-three-clusters","fig2e-scrambling")
def table(t):
    for c in S: t=sub(t,f"| {c} | partially reproduced |",f"| {c} | reproduced |")
    t=sub(t,"| fig2f-parameter-subsets | partially reproduced (rests on an assumption) |","| fig2f-parameter-subsets | reproduced |")
    return sub(t,"| fig4c-projection | partially reproduced (rests on an assumption) |","| fig4c-projection | partially reproduced |")
t=table(''.join(C[103]['source']))
t=sub(t,"""Silhouettes
use Euclidean distance, as the claims file says; the paper's code uses Matlab's default, squared Euclidean distance, which is
shown as a variant and matches the paper's values. Cluster means""","""Silhouettes
(squared Euclidean distance) and k-means (batch phase only) follow Matlab's defaults, as the amended claims file says; the paper's
text states neither. Cluster means""")
end(103,t)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False)
if raw.endswith('\n'): open(p,'a').write('\n')
left=[(i,m) for i,c in enumerate(C) for m in re.findall(r".*K\([ab]\).*",''.join(c['source']))]
print('left:',left)

p=E+'README.md'; s=table(open(p).read())
s=sub(s,"19 are reproduced and 9 partially reproduced","22 are reproduced and 6 partially reproduced")
open(p,'w').write(s)

p='attempts/perrenoud-2022-01.yaml'; s=open(p).read()
def wrap(key,text,ind='  '):
    assert ': ' not in text and ' #' not in text,text
    return textwrap.fill(f"{key} {text}",104,initial_indent=ind,subsequent_indent=ind+'  ',break_long_words=False,break_on_hyphens=False)+'\n'
KM="  - Two k-means readings were run (batch phase alone, and batch then online phase), as the claims file\n    asks.\n"
def claim(cid,f):
    global s
    m=re.search(rf"- claim: {cid}\n.*?(?=^- claim: |^findings:)",s,re.S|re.M); b=m.group(0)
    s=s[:m.start()]+f(b)+s[m.end():]
def setnotes(b,text): return re.sub(r"^  notes: .*?(?=^  \w|\Z)",lambda _:wrap("notes:",text),b,count=1,flags=re.S|re.M)
def getnotes(b):
    return re.sub(r"\s+"," ",re.search(r"^  notes: (.*?)(?=^  \w|\Z)",b,re.S|re.M).group(1)).strip()
def setdev(b,items):
    b=re.sub(r"^  deviations:\n(?:  - .*\n|    .*\n)*","",b,flags=re.M)
    return b+("  deviations:\n"+''.join(wrap("-",i) for i in items) if items else '')
def dropkm(b):
    b=sub(b,KM,"")
    return b[:-len("  deviations:\n")] if b.endswith("  deviations:\n") else b
Q="(questions/perrenoud-2022.yaml, 2026-12-28)"
def full(outcome,notes,devs,measured=None):
    def f(b):
        b=re.sub(r"  outcome: \w+",f"  outcome: {outcome}",b,count=1)
        b=b.replace("  assumed: true\n","")
        if measured: b=re.sub(r"^  measured:.*\n(?:  - .*\n)*",measured,b,count=1,flags=re.M)
        return setdev(setnotes(b,notes),devs)
    return f
def m(*v): return "  measured:\n"+''.join(f"  - {x}\n" for x in v)
claim("fig2abc-three-clusters",full("reproduced",
 "Three clusters, one cell reassigned, mean silhouette 0.2936 and no negative value (minimum 0.0039). With the online phase (variant) two cells are reassigned and one silhouette is negative (mean 0.291). With Euclidean distance (variant) the mean is 0.172, with one negative value. "
 f"What the reader's answers changed {Q}. The claims file first said Euclidean distance and left the k-means phases open, and the outcome was partially reproduced with a mean silhouette of 0.172. It now says squared Euclidean distance and the batch phase only, the defaults of the Matlab calls in Script1, and every part of the criterion holds.",[],m(3,1,0.2936)))
claim("fig2e-scrambling",full("reproduced",
 "Under the claim's seed ten electrophysiological parameters, the same as in the paper's code, and exactly VGluT1, CR, NPY and SOM. Over the five seeds the count of electrophysiological parameters is 10 each time and the molecular set differs from the paper's by 0, 0, 1, 2 and 1 markers, so two seeds meet the criterion in full, two in part (CCK added), and one, which adds CCK and loses VGluT1, in neither way. VGluT1 and CCK lie at the threshold (95th percentiles 0.0008 below and 0.0003 above the observed mean silhouette). With Euclidean distance (variant) CCK is added under the claim's seed. With the online phase (variant) VGluT1 is missing and 8 electrophysiological parameters are significant. "
 f"What the reader's answers changed {Q}. Silhouettes are now squared Euclidean, not Euclidean, and k-means is the batch phase only. The outcome was partially reproduced, with CCK added to the molecular set.",
 ["Permutations are drawn with NumPy under the claim's seed, not with Matlab's generator and seed 1984."]))
claim("fig2f-parameter-subsets",full("reproduced",
 "Reassignments 0, 14, 12, 15 and 5 and silhouettes 0.234 and 0.104, all the paper's. The silhouettes are those on the full data at each subset's own cluster count; the other three readings miss at least one value. With Euclidean distance (variant) they are 0.137 and 0.067. With the online phase (variant) the reassignments are 1, 14, 7, 14 and 4. "
 f"What the reader's answers changed {Q}. The outcome was partially reproduced, as the Euclidean silhouettes missed, and rested on an assumption that k-means ran its batch phase only. The claims file now gives squared Euclidean distance and the batch phase, so both silhouettes match and nothing is assumed.",[],m(0,14,12,15,5,0.234,0.104)))
def f4c(b):
    b=b.replace("  assumed: true\n","")
    return setdev(setnotes(b,"All 14 cells of hilar cluster 2 are nearest to cortical cluster 1 or 2, and cluster 3 spreads over cortical clusters 2, 3 and 4 (17, 37 and 20%). The part on markers fails by a thin margin, as PV cells differ on PC1 (p = 0.0465, uncorrected, 9 of 30 cells). With the online phase (variant) p = 0.0504 and every part holds. With all parameters PV and NOS1 both separate cells, with or without the online phase. SOM is in one cell of cluster 3. "
 f"What the reader's answer changed {Q}. The claims file now judges on the batch phase only, which was assumed before, so the outcome no longer rests on an assumption. The outcome and the numbers are the same. Question for the authors, which Matlab version was used, as its default for the online phase decides the part on markers."),
 ["The measures are the claims file's; the paper judges by eye."])
claim("fig4c-projection",f4c)
SAME=f" The reader's answer {Q} made the batch phase of k-means the only reading the claim is judged on, with the online phase a variant. The outcome and the measured values are unchanged."
SAME2=SAME.replace("the measured values are","the numbers are")
def same(tail,*prs):
    def f(b):
        n=getnotes(b)
        for x,y in prs: n=sub(n,x,y)
        return dropkm(setnotes(b,n+tail))
    return f
claim("fig2d-pca",same(SAME,("with the online phase","with the online phase (variant)")))
claim("fig3a-cluster1-mossy-like",same(SAME,("Both k-means readings give this outcome.","The online phase (variant) gives the same outcome.")))
claim("figs6-cluster1-with-glutamatergic",same(SAME,("under both k-means readings","with or without the online phase of k-means")))
claim("fig3a-cluster2-som-npy",same(SAME,("With the online phase 15","With the online phase (variant) 15")))
claim("fig3a-cluster3-heterogeneous",same(SAME,("The paper's values with the batch phase; 29","The paper's values; 29"),("with the online phase","with the online phase (variant)")))
claim("s1table-no-marker-association",same(SAME2,("with the online phase","with the online phase (variant)")))
claim("fig3e-correlational-structure",same(SAME2,("The same with the online phase.","The same with the online phase (variant).")))
claim("fig4ab-cortex-four-clusters",same(SAME,("within tolerance under both k-means readings, and the sizes are exact with the batch phase.","within tolerance and the sizes are exact; with the online phase (variant) all 16 are within tolerance too.")))
i=s.index("  statement: The Methods do not give the distance of the silhouettes"); j=s.index("- kind: code_mismatch",i)
s=s[:i]+wrap("statement:","The Methods do not give the distance of the silhouettes or the phases of k-means, and the paper does not name its Matlab version. The scripts leave both to Matlab's defaults, which are documented today as squared Euclidean distance and no online phase, and these give the paper's 0.294, 0.234, 0.104 and all cluster sizes. Did the version used have the same defaults? With an online phase the outcomes of fig2abc-three-clusters, fig2e-scrambling, fig2f-parameter-subsets and fig4c-projection would differ.")+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/edit2.py
git diff attempts entries/perrenoud-2022/README.md
grep -n "both k-means\|two k-means\|Two k-means\|both readings" attempts/perrenoud-2022-01.yaml entries/perrenoud-2022/*.ipynb | cut -c1-200
```

```
left: []
diff --git a/attempts/perrenoud-2022-01.yaml b/attempts/perrenoud-2022-01.yaml
index f2748370..c11ba089 100644
--- a/attempts/perrenoud-2022-01.yaml
+++ b/attempts/perrenoud-2022-01.yaml
@@ -147,56 +147,52 @@ outcomes:
   measured: 51
   notes: GAD = 1 in 51 rows. GAD65 and GAD67 are not in the file, so the check on them could not be made.
 - claim: fig2abc-three-clusters
-  outcome: partially_reproduced
+  outcome: reproduced
   notebook: reproduce_perrenoud_2022.ipynb
   output: claim:fig2abc-three-clusters
   measured:
   - 3
   - 1
-  - 0.1724
-  notes: The largest step gives 3 clusters and, with the batch phase alone, one cell is reassigned (two
-    with the online phase). The mean Euclidean silhouette is 0.172 (batch) or 0.171 (online), not 0.294,
-    with one negative value under batch. With squared Euclidean distance, Matlab's default, the batch
[... 308 more lines not kept]
```

**Agent**

The record and notebook text now agree with each other. Next is lock, then the final full run, with the registry's record validation running alongside it since the two are independent.

**Agent calls Bash**

```bash
sed -i 's/loses VGluT1, in neither way\./loses VGluT1, meets neither rule./' attempts/perrenoud-2022-01.yaml; python3 - <<'E'
import re
p='attempts/perrenoud-2022-01.yaml'; s=open(p).read()
s,n=re.subn(r"and loses VGluT1, in neither way\.","and loses VGluT1, meets neither rule.",s); print(n, 'meets neither rule' in s)
E
ls tools | tr '\n' ' '; grep -rhn "validate\|check_attempt\|check_claims" .github/workflows/*.yml docs/*.md | head -15; grep -n "add_parser\|^Usage\|^    python tools" tools/entry.py | head -30
```

```
0 True
__pycache__ agent_run.py api_schemas archive_transcripts.sh archives author_notes.py authors.py backfill_summaries.py blind.sh build_dryad_targets.py build_ebrains_targets.py build_figshare_targets.py build_openneuro_targets.py build_osf_targets.py build_physionet_targets.py build_reuse_targets.py build_site.py build_sparc_targets.py build_targets.py build_zenodo_targets.py bump_protocol.sh changed_entries.py claims_check.py colab.py contributors.py conversion_issue.py datasets.py entry.py flagged.py get_papers.sh institutions.py intake.py journals.py migrate_paper_first.py notify.py paper_keys.py paper_match.py paper_records.py papers_manifest.py progress.py protocol.sh publish_site.py readme_row.py replicates.py roots.py runner site_assets site_worker social_card.html stage_files.py submission.py targets_diff.py transcript.py use_protocol.py 112:- Metadata validates against the schema; every notebook is listed.
89:file straight to `main`, with no pull request, once it validates against its
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
```

**Agent calls Bash**

```bash
time python tools/entry.py lock entries/perrenoud-2022 2>&1 | tail -5; git status --short entries attempts questions claims
```

```
wrote perrenoud-2022/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.166s
user	0m0.132s
sys	0m0.043s
 M attempts/perrenoud-2022-01.yaml
 M entries/perrenoud-2022/README.md
 M entries/perrenoud-2022/entry.yaml
 M entries/perrenoud-2022/hilus.py
 M entries/perrenoud-2022/reproduce_perrenoud_2022.ipynb
```

**Agent calls Bash**

```bash
git diff entries/perrenoud-2022/entry.yaml; ls registry* pyproject.toml schemas 2>/dev/null; grep -rn "def .*attempt" tools/build_site.py src 2>/dev/null | head; grep -n "attempt" .github/workflows/check.yml | head -8
(python tools/entry.py check entries/perrenoud-2022 > $TMPDIR/check.log 2>&1; python tools/claims_check.py --help > $TMPDIR/cc.log 2>&1) &
(time python tools/entry.py all entries/perrenoud-2022) > $TMPDIR/all.log 2>&1 &
wait; tail -8 $TMPDIR/all.log; cat $TMPDIR/check.log; head -12 $TMPDIR/cc.log
grep -q '^pass' $TMPDIR/all.log && python tools/entry.py handover entries/perrenoud-2022
date -u
```

```
diff --git a/entries/perrenoud-2022/entry.yaml b/entries/perrenoud-2022/entry.yaml
index 564988d2..fc1204ed 100644
--- a/entries/perrenoud-2022/entry.yaml
+++ b/entries/perrenoud-2022/entry.yaml
@@ -7,6 +7,7 @@ description: Tests 28 findings of Perrenoud et al. (2022) on Dryad 37pvmcvp1, wh
   hilar and 300 cortical neurons. It repeats the marker fractions and depth profiles, the clustering of
   hilar and cortical interneurons, and the tests that compare the two regions.
 license: Apache-2.0
+python: "3.13"
 notebooks:
 - path: reproduce_perrenoud_2022.ipynb
   title: Reproducing Perrenoud et al. (2022) from Dryad 37pvmcvp1
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
tools/build_site.py:219:def tier_of(attempt: dict) -> str:
tools/build_site.py:317:def attempt_rows() -> list[tuple[Path, dict, dict]]:
[... 34 more lines not kept]
```

**Agent**

The run passed and the handover is built. Last, I'm checking the final outputs against the conclusions, plus the schema, prose rules and handover contents.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml,re,os
nb=json.load(open('executed/perrenoud-2022/reproduce_perrenoud_2022.ipynb'))
out={}
for c in nb['cells']:
    for t in c['metadata'].get('tags') or []: out[t]=''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
    assert not any(o['output_type']=='error' for o in c.get('outputs',[]))
print(out['claim:fig2e-scrambling'][:1500])
for t,ks in {'fig2abc-three-clusters':['mean 0.2936, negative 0','mean 0.2912, negative 1','mean 0.1724, negative 1'],
 'fig3a-cluster1-mossy-like':['-53.000','0.0099','-51.143','0.0353','1.155','0.0402'],'fig3a-cluster2-som-npy':['874.801','133.450','0.0452','480.634'],
 'fig3a-cluster3-heterogeneous':["'n': 30.0","'CCK': 53.3"],'figs6-cluster1-with-glutamatergic':["{'sum': 6, 'size': 7}"],
 's1table-no-marker-association':['0.0910','0.1198','0.0098'],'fig3e-correlational-structure':['p 0.0640','p 0.3460'],
 'fig4ab-cortex-four-clusters':['[ 18  68  69 113]','[ 18  69  67 114]'],'fig4c-projection':['0.0465','0.0504'],'fig2d-pca':['36.65','4.97','2.87']}.items():
    print(t,all(k in out['claim:'+t] for k in ks), out['claim:'+t].count('16 of 16'))
a=yaml.safe_load(open('attempts/perrenoud-2022-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')])
try:
    import jsonschema; s=json.load(open('schemas/attempt.schema.json'))
    print('schema errors',[e.message for e in jsonschema.Draft202012Validator(s).iter_errors(json.loads(json.dumps(a,default=str)))][:5])
except Exception as e: print(repr(e)[:300])
for f in ['attempts/perrenoud-2022-01.yaml','entries/perrenoud-2022/README.md','entries/perrenoud-2022/hilus.py','entries/perrenoud-2022/reproduce_perrenoud_2022.ipynb']:
    x=open(f).read(); print(f,'\u2014' in x or '\\u2014' in x,bool(re.search(r'\brather\b',x)))
src=json.load(open('entries/perrenoud-2022/reproduce_perrenoud_2022.ipynb'))
print('outputs in source:',sum(bool(c.get('outputs')) for c in src['cells']))
for r,_,fs in os.walk('executed/perrenoud-2022/handover'):
    for f in fs:
        x=open(os.path.join(r,f)).read(); print(os.path.join(r,f),len(x),'Result:' in x,'## Summary' in x)
E
git status --short | grep -v '^??'; date -u
```

```
k-means            distance      seed  ephys             molecular  markers off  ephys set as Script2
               batch phase             squared 825895838     10     CR NPY SOM VGluT1            0                  True
               batch phase             squared 825896838     10     CR NPY SOM VGluT1            0                  True
               batch phase             squared 825897838     10 CCK CR NPY SOM VGluT1            1                  True
               batch phase             squared 825898838     10        CCK CR NPY SOM            2                  True
               batch phase             squared 825899838     10 CCK CR NPY SOM VGluT1            1                  True
               batch phase Euclidean (variant) 825895838     10 CCK CR NPY SOM VGluT1            1                  True
               batch phase Euclidean (variant) 825896838     10 CCK CR NPY SOM VGluT1            1                  True
               batch phase Euclidean (variant) 825897838     10 CCK CR NPY SOM VGluT1            1                  True
               batch phase Euclidean (variant) 825898838     10        CCK CR NPY SOM            2                  True
               batch phase Euclidean (variant) 825899838     10 CCK CR NPY SOM VGluT1            1                  True
batch and online (variant)             squared 825895838      8            CR NPY SOM            1                 False
batch and online (variant)             squared 8
fig2abc-three-clusters True 0
fig3a-cluster1-mossy-like True 0
fig3a-cluster2-som-npy True 0
fig3a-cluster3-heterogeneous True 0
figs6-cluster1-with-glutamatergic True 0
s1table-no-marker-association True 0
fig3e-correlational-structure True 0
[... 24 more lines not kept]
```

**Agent**

Both answers amended the claims file, and three claims moved from partially reproduced to reproduced. The attempt now has 22 claims reproduced and 6 partially reproduced (it was 19 and 9), and no outcome rests on an assumption any more.

The entry is locked, its check gives 0 errors, and the notebook ran clean in 94 s. The handover package is in `executed/perrenoud-2022/handover/`. I did not verify my own work, and nothing is committed or pushed.

## Question 1: silhouette distance (`fig2abc-three-clusters`)
**Answer:** changed. Silhouettes use squared Euclidean distance, the default of the Matlab call in the paper's scripts. Euclidean distance is now a variant.

| Claim | Earlier outcome | Outcome now | What changed |
|---|---|---|---|
| `fig2abc-three-clusters` | partially reproduced | **reproduced** | The mean silhouette is 0.2936, not 0.172 (paper 0.294). None is negative, and one cell is reassigned. |
| `fig2e-scrambling` | partially reproduced | **reproduced**, seed sensitive | CCK is no longer an extra significant marker. The 10 electrophysiological parameters are the same as before. |
| `fig2f-parameter-subsets` | partially reproduced, on an assumption | **reproduced** | The silhouettes are 0.234 and 0.104, not 0.137 and 0.067, and match the paper. |

`fig2e-scrambling` is fragile. The claim's own seed gives the paper's exact marker set, but only two of the five seeds do. Two others add CCK, and one adds CCK and loses VGluT1.

## Question 2: k-means online phase (`fig2f-parameter-subsets`)
**Answer:** changed. Claims are judged on the batch phase only, Matlab's documented default. The online phase is now a variant.

This also applies to the three claims above; the reassignments in `fig2f-parameter-subsets` stay at 0, 14, 12, 15 and 5, as in the paper. The other nine claims that use the clusters keep their outcomes and measured values:

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `fig4c-projection` | partially reproduced, on an assumption | partially reproduced, no assumption |
| `fig2d-pca` | reproduced | reproduced |
| `fig3a-cluster1-mossy-like` | partially reproduced | partially reproduced |
| `fig3a-cluster2-som-npy` | partially reproduced | partially reproduced |
| `fig3a-cluster3-heterogeneous` | reproduced | reproduced |
| `figs6-cluster1-with-glutamatergic` | reproduced | reproduced |
| `s1table-no-marker-association` | reproduced | reproduced |
| `fig3e-correlational-structure` | reproduced | reproduced |
| `fig4ab-cortex-four-clusters` | partially reproduced | partially reproduced |

`fig4c-projection` still misses by a thin margin: PV cells differ on PC1 at p = 0.0465. With the online phase it would be p = 0.0504 and every part would hold.

## Still open for the paper's authors
The paper does not name its Matlab version, and the defaults were read from today's documentation. I reworded the existing finding on this to ask whether their version had the same defaults. With an online phase, the outcomes of `fig2abc-three-clusters`, `fig2e-scrambling`, `fig2f-parameter-subsets` and `fig4c-projection` would differ.

The notes of all 12 affected claims say what the answers changed. The helper module, notebook, README and attempt record are updated to match.

## End of run

21 turns, 6 minutes, $1.74 at API prices, result: success.
