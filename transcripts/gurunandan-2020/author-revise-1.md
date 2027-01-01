# gurunandan-2020 · author-revise-1 · run 52973491542

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/gurunandan-2020/verifier-1-report.md; ls -la entries/gurunandan-2020 entries/gurunandan-2020/* transcripts/gurunandan-2020 paper questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (36.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1f951654-fc16-4628-ba05-646942a08fd7/tool-results/beap2j72r.txt

Preview (first 2KB):
Thu Dec 31 13:46:12 UTC 2026
**Round 1 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**

I count 32 claims in the claims file. My outcomes are 18 reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. They use the notebook's main selection of laterality indices (LIs), `marked`, meaning the authors' yellow values are left out.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| exp1-ln-proficiency | reproduced | Cell 19: 52.67 v 88.13, t(19.5) = -6.98, p = 1e-6. Both means are within tolerance. |
| exp1-groups-matched | reproduced | Cell 21: age p = 0.57, L1 p = 0.65, sex p = 0.59. IQ is not in the archive and was not tested; the outcome must say so. |
| exp2-ln-proficiency | not_reproduced | Cell 23: p = 0.32 (n = 19) and p = 0.68 (n = 24). The after-training column looks defective (B1), so this is not evidence against the paper. |
| exp1-accuracy-interaction | reproduced | Cell 26: F(1,27) = 29.92; Ln one-sided p = 0.0013; L1 p = 0.71. All sample variants agree. |
| exp1-fluency-interaction | blocked (data_missing) | There are no fluency scores or recordings. |
| exp1-rt-language | blocked (data_missing) | There are no response times. |
| exp2-accuracy-language-modality | reproduced | Cell 28: Language F(1,18) = 475, Modality F = 35.3, both in the stated direction. |
[... 6 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1f951654-fc16-4628-ba05-646942a08fd7/tool-results/b9ue8jec8.txt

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

**Agent calls Read**

```json
{
 "file_path": "transcripts/gurunandan-2020/verifier-1-report.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	**Round 1 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**
2	
3	I count 32 claims in the claims file. My outcomes are 18 reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. They use the notebook's main selection of laterality indices (LIs), `marked`, meaning the authors' yellow values are left out.
4	
5	## A. Outcomes
6	
7	| Claim | My outcome | Reason |
8	|---|---|---|
9	| exp1-ln-proficiency | reproduced | Cell 19: 52.67 v 88.13, t(19.5) = -6.98, p = 1e-6. Both means are within tolerance. |
10	| exp1-groups-matched | reproduced | Cell 21: age p = 0.57, L1 p = 0.65, sex p = 0.59. IQ is not in the archive and was not tested; the outcome must say so. |
11	| exp2-ln-proficiency | not_reproduced | Cell 23: p = 0.32 (n = 19) and p = 0.68 (n = 24). The after-training column looks defective (B1), so this is not evidence against the paper. |
12	| exp1-accuracy-interaction | reproduced | Cell 26: F(1,27) = 29.92; Ln one-sided p = 0.0013; L1 p = 0.71. All sample variants agree. |
13	| exp1-fluency-interaction | blocked (data_missing) | There are no fluency scores or recordings. |
14	| exp1-rt-language | blocked (data_missing) | There are no response times. |
15	| exp2-accuracy-language-modality | reproduced | Cell 28: Language F(1,18) = 475, Modality F = 35.3, both in the stated direction. |
16	| exp2-fluency-language | blocked (data_missing) | As for Experiment I fluency. |
17	| exp2-rt-training | blocked (data_missing) | As for Experiment I response times. |
18	| fig2a-modality-differences | partially_reproduced | Cell 31: both comparisons with production hold. Reading v speech has p = 0.096 (signed rank) and 0.077 (rank sum). |
19	| fig2b-modality-differences | reproduced | Cell 33: all three tests are significant under both readings. Rank-sum W = 1099, 729.5 and 3840 equal the printed values. |
20	| fig2a-comprehension-variable-production-left | not_reproduced | Cell 35: the ranges are -0.69 to 0.75 (reading) and -0.47 to 0.61 (speech)
[... 68 more lines not kept]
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
ls -la entries/gurunandan-2020 entries/gurunandan-2020/* transcripts/gurunandan-2020 paper questions; ls; ls registry* attempts* 2>/dev/null | head -50; git ls-files | grep -i gurunandan
```

```
-rw-r--r-- 1 runner runner  3159 Dec 31 13:31 entries/gurunandan-2020/README.md
-rw-r--r-- 1 runner runner   938 Dec 31 13:31 entries/gurunandan-2020/entry.yaml
-rw-r--r-- 1 runner runner 10800 Dec 31 13:31 entries/gurunandan-2020/laterality.py
-rw-r--r-- 1 runner runner 79759 Dec 31 13:31 entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb
-rw-r--r-- 1 runner runner    39 Dec 31 13:31 entries/gurunandan-2020/requirements.in
-rw-r--r-- 1 runner runner 53482 Dec 31 13:31 entries/gurunandan-2020/requirements.lock.txt

entries/gurunandan-2020:
total 200
drwxr-xr-x   2 runner runner  4096 Dec 31 13:31 .
drwxr-xr-x 762 runner runner 32768 Dec 31 13:31 ..
-rw-r--r--   1 runner runner  3159 Dec 31 13:31 README.md
-rw-r--r--   1 runner runner   938 Dec 31 13:31 entry.yaml
-rw-r--r--   1 runner runner 10800 Dec 31 13:31 laterality.py
-rw-r--r--   1 runner runner 79759 Dec 31 13:31 reproduce_gurunandan_2020.ipynb
-rw-r--r--   1 runner runner    39 Dec 31 13:31 requirements.in
-rw-r--r--   1 runner runner 53482 Dec 31 13:31 requirements.lock.txt

paper:
total 60
[... 509 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/gurunandan-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: gurunandan-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds003545
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds003545.v1.0.0
8	  relation: primary
9	- archive: openneuro
10	  id: ds003542
11	  version: 1.0.0
12	  doi: 10.18112/openneuro.ds003542.v1.0.0
13	  relation: primary
14	paper: doi:10.1523/jneurosci.0851-20.2020
15	date: '2026-12-31'
16	entry: gurunandan-2020
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 517 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/gurunandan-2020; cat laterality.py README.md entry.yaml; ls -laR ../../executed | head -30
```

```
"""Loading and measures for OPENNEURO:ds003542 and OPENNEURO:ds003545 (Gurunandan et al. 2020).

Files are read into memory from the pinned snapshots; nothing is written to disk.

Where each choice comes from:

- The laterality indices (LIs) are the authors' own, in derivatives/JNeuro_LI_data_experiment*.xlsx
  (claims file, block LI: deposited LIs are the paper's own measure).
- Which LIs are left out: derivatives/README of both datasets, "Outlier values (>2SD) are marked in
  yellow. These were excluded from analyses and figures." The paper does not mention this. The
  selections of `select` are the ways it can be read.
- `mann_whitney`, `signed_rank`, `cohen_q`, `ldi`, `jdd`, `distances`, `manova`: the claims file's
  blocks MODTEST, CORR, LDI, JDD, SEPARATION and MANOVA, which cite the paper's Methods and Results.
- `ats`: reading (b) of block MANOVA, an ANOVA-type statistic with approximated degrees of freedom.
  The formula is the two-sample statistic of Brunner, Dette and Munk with estimated degrees of
  freedom, on the values or on their ranks. The paper names no such test; this is an assumption
  about what its fractional degrees of freedom mean.
- `robust_scatter`: reading (b) of block JDD, a multivariate t fit with 5 degrees of freedom, the
  value ggplot2's stat_ellipse uses. The iteration is the usual one for that fit.
"""
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n#### {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--> '+''.join(t))
E
f=$(find executed -name "reproduce_gurunandan*.ipynb" | grep -v handover | head -1); echo $f; [ -z "$f" ] && f=entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb; python3 $TMPDIR/dump.py $f 0 200 > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 24000 $TMPDIR/nb.txt
```

```
find: ‘executed’: No such file or directory

Traceback (most recent call last):
  File "/tmp/claude-1001/dump.py", line 2, in <module>
    nb=json.load(open(sys.argv[1]))
                 ~~~~^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb'
0 0 0 /tmp/claude-1001/nb.txt
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/dump.py executed/gurunandan-2020/reproduce_gurunandan_2020.ipynb 0 200 > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; grep -n '^####' $TMPDIR/nb.txt | tail -5
```

**Agent calls Bash**

```bash
cd  cat claims/gurunandan-2020.yaml; cat questions/README.md
```

```
1521  12954 100688 /tmp/claude-1001/nb.txt
1415:#### 105 markdown id=c105 
1420:#### 106 code id=c106 ['claim:fig5iib-reading-speech-converge']
1435:#### 107 markdown id=c107 
1438:#### 108 code id=c108 
1460:#### 109 markdown id=c109
```

```
<persisted-output>
Output too large (55.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1f951654-fc16-4628-ba05-646942a08fd7/tool-results/bj4tuh9rt.txt

Preview (first 2KB):
# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
# OPENNEURO:ds003545 (Experiment II).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
#
# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,520p $TMPDIR/nb.txt | cut -c1-1200 | head -c 29000
```

```
#### 0 markdown id=c000 
# Reproducing Gurunandan et al. (2020) from OPENNEURO:ds003542 and OPENNEURO:ds003545

**Paper.** Gurunandan K, Arnaez-Telleria J, Carreiras M, Paz-Alonso PM (2020). Converging Evidence for
Differential Specialization and Plasticity of Language Systems. *Journal of Neuroscience*.
[doi:10.1523/jneurosci.0851-20.2020](https://doi.org/10.1523/jneurosci.0851-20.2020). The claims file was
written from the text served by PubMed Central (PMC7726546), without the figures.

**Datasets.** Experiment I is OPENNEURO:ds003542, snapshot 1.0.0 (doi 10.18112/openneuro.ds003542.v1.0.0),
34 adults learning Basque. Experiment II is OPENNEURO:ds003545, snapshot 1.0.0 (doi
10.18112/openneuro.ds003545.v1.0.0), 24 adolescents learning English, scanned before and after training.
The paper cites no version. 1.0.0 is the only published snapshot of each. The ids of the files read are printed by the first cell.

**What is analysed.** The laterality indices (LIs) that the authors deposited in `derivatives/` as the data
of the paper's results, `participants.tsv`, and the comprehension events files. The LIs are not recomputed
from the images.

No random numbers are drawn in this notebook.

| Claims | Status |
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,520p $TMPDIR/nb.txt | cut -c1-1200 | tail -c +29001 | head -c 29000
```

```
s significant (p = 1e-06). Two basic subjects have no score.

#### 21 markdown id=c021 
## exp1-groups-matched

> In Experiment I the basic and advanced groups are matched on age, gender, IQ and Spanish (L1) proficiency.

#### 22 code id=c022 ['claim:exp1-groups-matched']
for name, who in {"final sample": final["I"], "all scanned": list(people["I"].index)}.items():
    q = people["I"].loc[who]
    ps = []
    for c in ("age", "L1"):
        b, a = q[q.group == "basic"][c].dropna(), q[q.group == "advanced"][c].dropna()
        t = stats.ttest_ind(b, a, equal_var=False)
        ps.append(t.pvalue)
        print(f"{name}, {c}: basic {b.mean():.2f} (SD {b.std():.2f}, n {len(b)}), advanced {a.mean():.2f} (SD {a.std():.2f}, n {len(a)}); "
              f"t({t.df:.1f}) = {t.statistic:.2f}, p = {t.pvalue:.2f}")
    counts = pd.crosstab(q.group, q.sex)
    chi = stats.chi2_contingency(counts)
    ps.append(chi[1])
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 521,960p $TMPDIR/nb.txt | cut -c1-1200 | head -c 29500
```

```
q = accuracy("I", blank)
        q = q[q.index.isin(who)]
        language = q.T.groupby(level="language").mean().T
        basic = (people["I"].group.loc[q.index] == "basic").to_numpy()
        # With two levels per factor the Group x Language F is the squared t of the Ln - L1 differences.
        d = language.Ln - language.L1
        i = stats.ttest_ind(d[~basic], d[basic])
        ln = stats.ttest_ind(language.Ln[~basic], language.Ln[basic], equal_var=False, alternative="greater")
        l1 = stats.ttest_ind(language.L1[~basic], language.L1[basic], equal_var=False)
        post = ln.pvalue < 0.05 and l1.pvalue >= 0.05
        print(f"{name}, blank runs {'kept' if blank else 'out'} (n {basic.sum()} + {(~basic).sum()}): F(1,{len(q) - 2}) = {i.statistic ** 2:.2f}, "
              f"p = {i.pvalue:.2g}; Ln {language.Ln[basic].mean():.1f} v {language.Ln[~basic].mean():.1f}, t({ln.df:.1f}) = {ln.statistic:.2f}, "
              f"p1 = {ln.pvalue:.2g}; L1 {language.L1[basic].mean():.1f} v {language.L1[~basic].mean():.1f}, t({l1.df:.1f}) = {l1.statistic:.2f}, "
              f"p = {l1.pvalue:.2g}; " + verdict(i.pvalue < 0.05 and post, i.pvalue < 0.05 or post))
print("(basic v advanced, percent correct; the first row is the main one)")
--> final sample, blank runs kept (n 14 + 15): F(1,27) = 29.92, p = 8.6e-06; Ln 70.9 v 84.3, t(21.5) = 3.40, p1 = 0.0013; L1 86.5 v 84.8, t(24.8) = -0.37, p = 0.71; reproduced
final sample with comprehension LIs, blank runs kept (n 14 + 14): F(1,26) = 27.31, p = 1.9e-05; Ln 70.9 v 83.8, t(21.8) = 3.24, p1 = 0.0019; L1 86.5 v 84.4, t(25.0) = -0.44, p = 0.67; reproduced
final sample without sub-26, blank runs kept (n 13 + 15): F(1,26) = 29.75, p = 1e-05; Ln 73.9 v 84.3, t(25.8) = 3.92, p1 = 0.00029; L1 89.8 v 84.8, t(19.7) = -1.67, p = 0.11; reproduced
all with events, blank runs kept (n 15 + 15): F(1,28) = 24.19, p = 3.5e-05; Ln 66.2 v 84.3, t(17.5) = 3.01, p1 = 0.0039; L1 80.7 v 84.8, t(18.6) = 0.57, p = 0.58; reproduced
final sample, blank 
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 961,1521p $TMPDIR/nb.txt | cut -c1-1200 | head -c 29500
```

```
print("\nVariant, modalities averaged within subject:", {v: round(lat.mann_whitney(mean[mean.level == "Basic"][v], mean[mean.level == "Advanced"][v])[1], 4) for v in ("ldi", "absolute")})
--> Printed: across W = 584.5, p = 0.013; reading 41, 0.007; speech 88, 0.579; production 53.5, 0.022
(a) signed index
           W or V        p p one-sided (rise)      n median 1 median 2 higher second
All           811   0.7915             0.3957  42/40   -0.075   -0.074          True
Reading        60  0.08488            0.04244  14/14    -0.06    0.635          True
Speech         61   0.2382             0.1191  13/13    -0.19    0.257          True
Production  167.5 0.001361             0.9994  15/13    -0.07    -0.22         False
(b) absolute value
           W or V       p p one-sided (rise)      n median 1 median 2 higher second
All         613.5 0.03602            0.01801  42/40   0.2165     0.34          True
Reading        47 0.02032            0.01016  14/14    0.245    0.635          True
Speech         88  0.8777             0.5813  13/13     0.31     0.33         False
Production   53.5   0.045             0.0225  15/13      0.1     0.22          True

Outcome by selection: {'marked': 'reproduced', 'marked+rule': 'reproduced', 'rule': 'reproduced', 'all': 'not_reproduced', 'final': 'reproduced'}

(b) with sub-25's unmarked value also out (marked+rule):
           W or V       p p one-sided (rise)      n median 1 median 2 higher second
All         584.5 0.02642            0.01321  41/40    0.213     0.34          True
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 961,1521p $TMPDIR/nb.txt | cut -c1-1200 | tail -c +29501 | head -c 29500
```

```
0.05137      0.2277       0.348    45.88    13.28       55.75                    7.323
(b) robust t     0.1657  0.04283      0.2277       0.348    65.47    11.08       74.15                    14.72
--> 
                             W or V        p    n median 1 median 2 larger second
(a) all pairs             1.284e+04 0.003134  255   0.6277   0.7118          True
(b) not within a subject  1.155e+04 0.006934  240   0.6353   0.7134          True
variant: within a subject        38   0.2293   15   0.4494   0.6325          True

--> 
Outcome by selection: {'marked': 'not_reproduced', 'marked+rule': 'not_reproduced', 'rule': 'not_reproduced', 'all': 'not_reproduced', 'final': 'not_reproduced'}


#### 107 markdown id=c107 
**Result: not reproduced.** The index falls by 55.75% or 74.15%, not 27.13%, because the angle between the ellipses shrinks. Distances between reading and speech points grow after training (median 0.628 to 0.712, p = 0.0031), the reverse of the claim, and the centroids also move apart (0.228 to 0.348).

#### 108 code id=c108 
fig, axes = plt.subplots(1, 4, figsize=(13, 3.5), sharex=True, sharey=True)
colors = dict(zip(lat.MODALITIES, ("#3b6ea5", "#5a9e6f", "#c46a2b")))
turn = np.linspace(0, 2 * np.pi, 200)
for ax, (e, level) in zip(axes, [(e, l) for e in files for l in lat.LEVELS[e]]):
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 claims/gurunandan-2020.yaml | tail -c +3500
```

**Agent calls Bash**

```bash
cd  tail -c +29001 claims/gurunandan-2020.yaml; cat questions/README.md questions/kay-2008.yaml
```

```
#   what the criteria start from. If LIs have to be computed from the images, the preprocessing is that of
#   Methods, Preprocessing and Subject-level analyses, and two details are open. (1) The contrast of the
#   t-maps. The Methods say only that the estimates per condition "were used in pairwise contrasts"
#   (Subject-level analyses). The readings are (a) condition against the implicit baseline (fixation) for all three
#   modalities, (b) the same for reading and speech, and fluency against the word repetition control for
#   production. (2) Which mean of the toolbox is meant by "robust mean laterality index". The readings are
#   the plain, the trimmed and the weighted mean the toolbox gives.
#
# MODTEST. Comparison of LIs between two modalities (Results, Lateralization in comprehension and
#   production, "Wilcoxon signed-rank tests of paired samples"). All groups or time points and both
#   languages are pooled, since one test is given per experiment. The text and the printed W disagree.
#   A signed-rank statistic cannot exceed 1711 with 58 pairs (29 x 2) or 2926 with 76 pairs (19 x 2 x 2),
#   but W = 1998.5 (I) and W = 3840 (II) are printed for reading against speech. The readings are (a) the
#   signed-rank test as written, pairs matched on subject, language and time, (b) the two-sample Wilcoxon
#   rank-sum test on the same values, whose range (up to 3364 and 5776) holds the printed W. The printed p
#   of reading against speech follows from neither. With 58 values per modality a rank-sum W of 1998.5 has
#   p of about 0.08, not 0.021, and with 76 a W of 3840 has p of about 0.0005, not 0.012 (normal
#   approximation). So an exact match of W in I would not be significant under (b); report W beside p.
#
# CORR. (Methods, Laterality analyses; Results, Learning-dependent changes, paragraph 1.) Pearson's r of
[... 384 more lines not kept]
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1f951654-fc16-4628-ba05-646942a08fd7/tool-results/bvrf49m5p.txt

Preview (first 2KB):
the two experiments, with similar Ln lateralization but
    differing central tendencies for L1 laterality.
  criterion: The paper gives no test, does not say which modalities or times are meant, and gives no
    direction in words beyond citing work in which early bilinguals are more bilateral and monolinguals more
    left lateralized. LIs as in block LI. Compare the mean and the median LI of the experiments per language
    for reading, speech and the two pooled, with Experiment II (a) before training or (b) both times pooled.
    The claim is descriptive. Reproduced when, under one reading of the times and with comprehension pooled,
    the absolute difference between experiments is larger for L1 than for Ln in both mean and median, with
    L1 more left lateralized in Experiment I. Partially reproduced when it is larger for L1 in one of the
    two or in the other direction.
  datasets:
  - openneuro-ds003542
  - openneuro-ds003545
- id: fig3a-l1-ln-correlation-reverses
  statement: In Experiment I L1 and Ln laterality are positively associated in the basic group, and in the
    advanced group the association reverses for reading and speech comprehension but not for verbal
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,75p claims/gurunandan-2020.yaml | tail -n +25; grep -n "fig3b-l1-ln" claims/gurunandan-2020.yaml; awk '/^- id: fig3b-l1-ln-corr/{f=1} f' claims/gurunandan-2020.yaml | head -c 14000
```

```
#   (A2, n = 14) or advanced (C1, n = 15). Five others were discarded for head motion (29 + 5 = 34).
# - Experiment II, longitudinal. 19 right-handed native Spanish adolescents, early Basque bilinguals,
#   learning English (Ln), scanned before and after a 3 month program. Five others were discarded for head
#   motion (19 + 5 = 24). The final sample is the one to analyse. If the discarded cannot be told apart
#   by a label, the Methods' rule is more than 20% of volumes needing repair (Methods, Preprocessing).
# - Comprehension task, animacy judgment on written and spoken single words, event-related, 3 runs (I) or 2
#   runs (II) per language, 48 stimuli per run, TR 2 s, 186 volumes. Production task, paced overt semantic
#   fluency against a word repetition control, blocks, 2 runs per language, TR 3 s, 240 volumes.
# - Measured variables. Picture-naming proficiency per language, comprehension accuracy and reaction time,
#   production fluency (percentage of valid answers of eight per category), and one laterality index (LI)
#   per subject x language (L1 Spanish, Ln) x modality (reading, speech, production), and x time in II.
#
# Method blocks used by the criteria, with their source.
#
# LI. (Methods, Laterality analyses.) Each subject's whole-brain t-map per task and language, masked with
#   six bilateral AAL regions (IFG orbitalis, triangularis and opercularis, superior temporal gyrus, middle
#   temporal gyrus, inferior parietal lobule), LI-toolbox bootstrapping with 10,000 indices at different
#   thresholds, giving a mean index from +1 (left) to -1 (right). The claims on laterality are about these
#   LIs, so LIs deposited by the authors as the data of these results are the paper's own measure and are
#   what the criteria start from. If LIs have to be computed from the images, the preprocessing is that of
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^- id: fig3b-l1-ln-corr/{f=1} f' claims/gurunandan-2020.yaml | tail -c +14001; cat questions/README.md questions/kay-2008.yaml
```

```
(advanced - basic) / basic (Methods, Laterality
    analyses, "percentage difference in the difference index"), test as in block SEPARATION. Reproduced when,
    under one combination of ellipse and distance readings, the change is within tolerance and
    the test has p < 0.05 with larger distances in the advanced group. Partially reproduced when the index is higher in the advanced group and the test
    holds but the percentage is outside tolerance. The two factors of the index are reported, since a small
    basic value makes the percentage unstable.
  datasets:
  - openneuro-ds003542
- id: fig5ib-comprehension-production-dissociate
  statement: In Experiment II the dissociation of comprehension and production increases after training, by
    47.38% in the joint distribution difference index.
  source: Results, Learning-dependent changes in lateralization, paragraph 3; Figure 5IB
  quote: participants displayed 47.38% increase in comprehension–production dissociation after training,
    Wilcoxon signed-rank test of post-training change in cluster separation
  statistics:
  - about: cluster separation, before against after
    test: Wilcoxon signed-rank test
    statistic: V = 101769
    p: 2.0e-16
  expected:
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "converge|separation|ellips|final sample|head motion|excluded|discarded|Prisma|Trio" paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    d=json.load(open(f)); 
    def find(o,p=''):
        if isinstance(o,dict):
            for k,v in o.items():
                if k in('verifications','response','proposed'): print(f,p+'/'+k,json.dumps(v)[:3500])
                find(v,p+'/'+k)
        elif isinstance(o,list):
            for i,v in enumerate(o): find(v,p+f'/{i}')
    find(d)
E
grep -l "round: 1" attempts/*.yaml | head -3; awk '/^verifications/{f=1} f' $(grep -l "^verifications" attempts/*.yaml | tail -1) | head -60
cd $TMPDIR && curl -sS -m 30 https://raw.githubusercontent.com/cran/MASS/master/R/cov.trob.R | head -80
```

Result: the fetched text is not kept.

**Agent**

I have the source of R's `cov.trob`, the routine `stat_ellipse` uses, so its stopping rule can be followed exactly. I'll check whether it moves fig5ib and fig5iia.

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,'entries/gurunandan-2020')
import numpy as np, pandas as pd, laterality as lat
def trob(x, df=5, tolerance=0.01, iterations=25):
    n,p=x.shape; loc=x.mean(0); w=np.full(n,1+p/df)
    for it in range(iterations):
        w0=w; X=x-loc
        S=(X*(w/w.sum())[:,None]).T@X
        Q=np.einsum("ij,jk,ik->i",X,np.linalg.inv(S),X)
        w=(df+p)/(df+Q); loc=w@x/w.sum()
        if np.all(abs(w-w0)<tolerance): break
    return (X*w[:,None]).T@X/n, it+1
files={e:lat.list_files(d) for e,d in lat.EXPERIMENTS.items()}
dep={e:lat.read_li(files[e],e) for e in files}
prod=sorted(set(dep['II'][dep['II'].modality=='Production'].subject)); fin={'I':sorted(set(dep['I'][dep['I'].modality=='Reading'].subject)),'II':prod}
for e in files:
  for comp in("comprehension-production","reading-speech"):
    for how in lat.SELECTIONS:
      pts=lat.wide(lat.select(dep[e],how,fin[e]))
      out=[]
      for fit in ("cov","1e-8",1e-2,1e-3,1e-4,1e-6):
        v=[]
        for lev in lat.LEVELS[e]:
          a,b=(q[["L1","Ln"]].to_numpy() for q in lat.clouds(pts,lev,comp))
          f={"cov":lambda q:np.cov(q.T),"1e-8":lat.robust_scatter}.get(fit) or (lambda q:trob(q,tolerance=fit,iterations=25)[0])
          d=np.linalg.norm(a.mean(0)-b.mean(0)); g=abs(lat.axis_angle(f(a))-lat.axis_angle(f(b))); g=min(g,180-g); v.append(d*g/90)
        out.append(f"{fit}: {100*(v[1]/v[0]-1):.2f}")
      print(e,comp,how,out)
E
executed/gurunandan-2020/.venv/bin/python $TMPDIR/x.py; cat executed/gurunandan-2020/.clean-run.json; date -u
```

```
I comprehension-production marked ['cov: 5702.07', '1e-8: 2007.74', '0.01: 2038.27', '0.001: 2010.50', '0.0001: 2008.46', '1e-06: 2007.75']
I comprehension-production marked+rule ['cov: 1346.04', '1e-8: 847.53', '0.01: 852.85', '0.001: 847.99', '0.0001: 847.65', '1e-06: 847.53']
I comprehension-production rule ['cov: 1346.04', '1e-8: 847.53', '0.01: 852.85', '0.001: 847.99', '0.0001: 847.65', '1e-06: 847.53']
I comprehension-production all ['cov: 605.71', '1e-8: 2840.29', '0.01: 2760.41', '0.001: 2834.53', '0.0001: 2839.88', '1e-06: 2840.29']
I comprehension-production final ['cov: 7279.71', '1e-8: 1714.65', '0.01: 1738.91', '0.001: 1716.70', '0.0001: 1715.20', '1e-06: 1714.65']
I reading-speech marked ['cov: -76.06', '1e-8: -89.60', '0.01: -89.56', '0.001: -89.60', '0.0001: -89.60', '1e-06: -89.60']
I reading-speech marked+rule ['cov: -80.82', '1e-8: -91.20', '0.01: -91.17', '0.001: -91.19', '0.0001: -91.20', '1e-06: -91.20']
I reading-speech rule ['cov: -80.82', '1e-8: -91.20', '0.01: -91.17', '0.001: -91.19', '0.0001: -91.20', '1e-06: -91.20']
I reading-speech all ['cov: -97.01', '1e-8: -98.19', '0.01: -98.21', '0.001: -98.19', '0.0001: -98.19', '1e-06: -98.19']
I reading-speech final ['cov: -76.06', '1e-8: -89.60', '0.01: -89.56', '0.001: -89.60', '0.0001: -89.60', '1e-06: -89.60']
II comprehension-production marked ['cov: -58.07', '1e-8: 43.62', '0.01: 39.34', '0.001: 43.29', '0.0001: 43.56', '1e-06: 43.62']
II comprehension-production marked+rule ['cov: -58.07', '1e-8: 43.62', '0.01: 39.34', '0.001: 43.29', '0.0001: 43.56', '1e-06: 43.62']
II comprehension-production rule ['cov: -58.07', '1e-8: 43.62', '0.01: 39.34', '0.001: 43.29', '0.0001: 43.56', '1e-06: 43.62']
II comprehension-production all ['cov: 297.16', '1e-8: 325.60', '0.01: 325.73', '0.001: 325.63', '0.0001: 325.60', '1e-06: 325.60']
II comprehension-production final ['cov: -46.80', '1e-8: 17.86', '0.01: 14.97', '0.001: 17.64', '0.0001: 17.82', '1e-06: 17.86']
II reading-speech marked ['cov: -55.75'
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "agrees\|verification\|question" tools/entry.py | head -40; grep -rn -l "questions/" tools/*.py | head; grep -n -i -E "ggplot|\bR \(|R Core|R package|statistic.*software" paper/*.txt | cut -c1-400; grep -n "12 500\|V = 39" paper/*.txt | grep -o "There were no significant differences in L1.*" | cut -c1-1500
python3 - <<'E'
import yaml,glob,itertools
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.load(open(f),Loader=getattr(yaml,'CSafeLoader',yaml.SafeLoader)); vs=d.get('verifications') or []
    if len(vs)<1: continue
    fin={o['claim']:o['outcome'] for o in d['outcomes']}
    for r in vs[0]['results']:
        if r.get('outcome') and r['outcome']!=fin.get(r['claim']) and 'hang' in r.get('response',''):
            print(f,r['claim'],r['agrees'],r['outcome'],'final',fin.get(r['claim']),r['response'][:250]); n+=1
            break
    if n>7: break
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "def check\|agreed\|latest" -A14 tools/entry.py | sed -n 1,120p; git log --oneline -3; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['findings'])[:3000])"
```

```
182:def check(entry_dir: Path) -> Report:
183-    report = Report()
184-    rel = entry_dir.relative_to(ROOT)
185-    entry = validate(report, entry_dir / "entry.yaml", "entry")
186-    if entry is None:
187-        return report
188-    if entry.get("name") != entry_dir.name:
189-        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
190-
191-    listed = [n["path"] for n in entry.get("notebooks", [])]
192-    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
193-    for name in sorted(set(present) - set(listed)):
194-        report.error(rel / name, "notebook is not listed in entry.yaml")
195-    for name in sorted(set(listed) - set(present)):
196-        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
--
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
279-        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
280-            pinned = versions.get(str(used.get("id")))
281-            version = used.get("version")
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,re
P='entries/gurunandan-2020/laterality.py'; s=open(P).read()
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:80]); return s.replace(a,b)
s=rep(s,'''- `robust_scatter`: reading (b) of block JDD, a multivariate t fit with 5 degrees of freedom, the
  value ggplot2's stat_ellipse uses. The iteration is the usual one for that fit.
''','''- `robust_scatter`: reading (b) of block JDD, "a robust multivariate t fit, the default of common
  plotting software". That software is ggplot2's stat_ellipse, which calls cov.trob of the R package
  MASS with its defaults (5 degrees of freedom, at most 25 iterations, stop when no weight changes by
  0.01). The function follows the source of cov.trob (github.com/cran/MASS, R/cov.trob.R), including
  that the scatter is taken about the centre of the last iteration but one. A smaller `tolerance` and
  more `iterations` give the fully converged fit, which is shown as a variant.
''')
i=s.index('def robust_scatter'); j=s.index('def axis_angle')
s=s[:i]+'''def robust_scatter(x, df=5, tolerance=0.01, iterations=25):
    n, p = x.shape
    centre, weight = x.mean(0), np.full(n, 1 + p / df)
    for _ in range(iterations):
        before, d = weight, x - centre
        scatter = (d * weight[:, None]).T @ d / weight.sum()
        distance = np.einsum("ij,jk,ik->i", d, np.linalg.inv(scatter), d)
        weight = (df + p) / (df + distance)
        centre = weight @ x / weight.sum()
        if np.all(np.abs(weight - before) < tolerance):
            break
    return (d * weight[:, None]).T @ d / n


def sample_covariance(x):
    return np.cov(x.T)


def converged_scatter(x):
    return robust_scatter(x, tolerance=1e-8, iterations=500)


'''+s[j:]
s=rep(s,'def jdd(x, y, robust):','def jdd(x, y, fit):')
s=rep(s,'    fit = robust_scatter if robust else (lambda q: np.cov(q.T))\n','')
s=rep(s,'angle between the major axes."""','angle between the major axes that `fit` gives."""')
open(P,'w').write(s)

N='entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb'; raw=open(N).read(); nb=json.loads(raw)
C={c['id']:c for c in nb['cells']}
def get(i): return ''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(keepends=True)
def r(i,*pairs):
    t=get(i)
    for a,b in pairs: t=rep(t,a,b)
    put(i,t)

r('c011',('\\\\.wav','\\.wav'))
r('c016',('''def by_selection(function, *arguments):
    """Outcome of a claim's criterion under every selection of the LIs; the first is the main one."""
    print("\\nOutcome by selection:", {how: function(how, *arguments, show=how == "marked") for how in lat.SELECTIONS})''',
'''def by_selection(function, *arguments):
    """Outcome of a claim's criterion, and the values it rests on, under every selection; the first is the main one."""
    rows = {}
    for how in lat.SELECTIONS:
        outcome, values = function(how, *arguments, show=how == "marked")
        rows[how] = {"outcome": outcome, **values}
    print("\\nBy selection:")
    print(pd.DataFrame(rows).T.to_string())'''))
r('c036',('''    return verdict(max(grades) == 2, max(grades) == 1)
''','''    values = {f"{test} p, {a[0]} v {b[0]}": p[i] for test, p in (("signed", rows.p_signed), ("rank-sum", rows.p_ranksum))
              for i, (a, b) in enumerate((("Reading", "Production"), ("Speech", "Production"), ("Reading", "Speech")))}
    return verdict(max(grades) == 2, max(grades) == 1), values
'''))
put('c036',get('c036')+'''
# Which numbers of values the printed W and p of reading v speech fit (normal approximation of the rank-sum test).
def p_of(w, n, m):
    return 2 * stats.norm.sf(abs(w - n * m / 2) / np.sqrt(n * m * (n + m + 1) / 12))


print("\\np of the printed W = 1998.5 by numbers of values (printed p = 0.021):",
      {f"{n}/{m}": round(p_of(1998.5, n, m), 4) for n, m in ((56, 52), (56, 56), (56, 57), (57, 57), (58, 58))})
print("Values deposited, reading and speech:", deposited["I"].groupby("modality").li.count()[["Reading", "Speech"]].to_dict(),
      "; without a value:", deposited["I"][deposited["I"].li.isna()].subject.unique().tolist())
r_main, s_main = (lat.modality_tests(chosen["marked"]["I"], m, "Production") for m in ("Reading", "Speech"))
print(f"Printed, reading v production W = 421, p = 6e-12; found {r_main['W']}, p = {r_main['p_ranksum']:.2g}")
print(f"Printed, speech v production W = 824, p = 2e-06; found {s_main['W']}, p = {s_main['p_ranksum']:.2g}")''')
r('c042',('''    return verdict(full, any(left.values()) and tighter)
''','''    pooled = table.groupby("modality").li.std()
    low, high = comprehension["mean"].idxmin(), comprehension["mean"].idxmax()
    values = {"reading min": limits["min"]["Reading"], "reading max": limits["max"]["Reading"], "speech min": limits["min"]["Speech"],
              "speech max": limits["max"]["Speech"], "bilateral a/b": f"{bilateral['a']}/{bilateral['b']}", "production left a/b": f"{left['a']}/{left['b']}",
              "SD lower, each language": tighter, "SD lower, languages together": bool(pooled["Production"] < pooled[["Reading", "Speech"]].min())}
    return verdict(full, any(left.values()) and tighter), values
'''),('    low, high = comprehension["mean"].idxmin(), comprehension["mean"].idxmax()\n','') if False else ('by_selection(spread_claim, "I")','by_selection(spread_claim, "I")'))
t=get('c042'); t=t.replace('    low, high = comprehension["mean"].idxmin(), comprehension["mean"].idxmax()\n',''); put('c042',t)
r('c042',('print("SD with both languages together, by selection:")','print("SD per language of production and speech, and with both languages together, by selection:")'),
 ('''    print(f"    {how:12s}", chosen[how]["I"].groupby("modality").li.std().round(4).to_dict())''',
  '''    each = chosen[how]["I"].groupby(["modality", "language"]).li.std().round(4)
    print(f"    {how:12s}", {f"{m} {l}": each[m, l] for m in ("Production", "Speech") for l in ("L1", "Ln")},
          "; together", chosen[how]["I"].groupby("modality").li.std().round(4).to_dict())'''))
r('c049',('    grades = []\n','    grades, values = [], {}\n'),('        more_left =','''        values.update({f"{reading[:3]} {l} {k}": round(gap[l, k], 3) for l in ("L1", "Ln") for k in ("mean", "median")})
        more_left ='''),('    return verdict(max(grades) == 2, max(grades) == 1)','    return verdict(max(grades) == 2, max(grades) == 1), values'))
r('c053',('''(turned["Reading"] or turned["Speech"]) and not turned["Production"])''','''(turned["Reading"] or turned["Speech"]) and not turned["Production"]), {
        f"r {m}, {level}": round(table.r[m, level], 3) for m in lat.MODALITIES for level in lat.LEVELS[e]}'''))
r('c056',('print("r of production after training by selection:", {how: round(correlations(how, "II").r["Production", "After"], 3) for how in lat.SELECTIONS})',
 'print("p of r of production after training by selection:", {how: round(correlations(how, "II").p["Production", "After"], 2) for how in lat.SELECTIONS})'))
r('c059',('in sizes.values(), order)','in sizes.values(), order), {**{f"q {m}": round(v, 3) for m, v in q.items()}, "sizes (a)": "/".join(sizes["a"]), "sizes (b)": "/".join(sizes["b"])}'))
r('c066',('''def ldi_claim(how, e, show):
    grades = []''','''def ldi_claim(how, e, show):
    grades, values = [], {}'''),('''        if show:
            print(name)''','''        values.update({f"{name[:3]} p {m}": round(float(t.p[m]), 4) for m in t.index})
        if show:
            print(name)'''),('    return verdict(max(grades) == 2, max(grades) == 1)','    return verdict(max(grades) == 2, max(grades) == 1), values'))
r('c072',('    return verdict(max(grades) == 2, max(grades) == 1)','''    return verdict(max(grades) == 2, max(grades) == 1), {f"{name[:3]} d {m}": round(v, 3) for name, r in table.iterrows() for m, v in r.items()}'''))
r('c078',('(r > s and s == 0 and p == 0))','(r > s and s == 0 and p == 0)), {"reading": r, "speech": s, "production": p}'))
r('c081',('kept.mean() > 0.5 and rises)','''kept.mean() > 0.5 and rises), {
        "still opposite": f"{int(kept.sum())} of {len(kept)}", **{f"median change {k}": round(c.median(), 3) for k, c in change.items()}}'''))
r('c085',('max(counts) == 2, max(counts) == 1)','max(counts) == 2, max(counts) == 1), {f"p {level}, {name}": v for (level, name), v in t.p.items()}'))
r('c097',('for level in lat.LEVELS[e]) else "not_reproduced"','for level in lat.LEVELS[e]) else "not_reproduced", {\n        f"p {level}, {name}": round(v, 3) for (level, name), v in t.p.items()}'))
r('c091',('''    for name, robust in {"(a) covariance": False, "(b) robust t": True}.items():''','''    for name, fit in {"(a) covariance": lat.sample_covariance, "(b) robust t": lat.robust_scatter, "variant: robust t, converged": lat.converged_scatter}.items():'''),
 ('for s in sets[level]), robust)','for s in sets[level]), fit)'),
 ('''    near = (abs(index["change %"] - target) <= tolerance).any()
    return verdict(near and holds, (index["change %"] > 0).any() and holds)''','''    change = index["change %"]
    grade = lambda rows: verdict((abs(change[rows] - target) <= tolerance).any() and holds, (change[rows] > 0).any() and holds)
    values = {f"change % {k}": round(v, 2) for k, v in change.items()}
    return grade(READINGS), {**values, "p of distances": tests.p.iloc[0], "outcome with the converged fit": grade(CONVERGED)}'''),
 ('def separation(how','''READINGS = ["(a) covariance", "(b) robust t"]                       # block JDD
CONVERGED = ["(a) covariance", "variant: robust t, converged"]     # (b) iterated beyond the software's default


def separation(how'''))
r('c094',('by_selection(dissociate_claim, "II", 47.38, 4.74)','''by_selection(dissociate_claim, "II", 47.38, 4.74)
print("\\nChange of the index (%) by the tolerance at which the robust fit stops (cov.trob stops at 0.01); the claim needs 42.64 to 52.12:")
for tolerance in (0.01, 1e-3, 1e-4, 1e-6, 1e-8):
    fit = lambda x: lat.robust_scatter(x, tolerance=tolerance, iterations=500)
    (i1, _, a1), (i2, _, a2) = (lat.jdd(*(s[["L1", "Ln"]].to_numpy() for s in lat.clouds(points["marked"]["II"], level, "comprehension-production")), fit)
                                for level in lat.LEVELS["II"])
    print(f"    {tolerance:g}: {100 * (i2 / i1 - 1):.2f} (angles {a1:.2f} and {a2:.2f} degrees)")'''))
r('c103',('''    near = (abs(index[["(a) fall %", "(b) rise of 1 - index %"]] - target) <= tolerance).to_numpy().any()
    falls = (index["(a) fall %"] > 0).any()
    if e == "I":
        return verdict(near and any(tests.p[n] >= 0.05 for n in tests.index[:2]), falls)
    holds = any(tests.p[n] < 0.05 and not tests["larger second"][n] for n in tests.index[:2])
    return verdict(near and holds, falls and holds)''','''    overlap = index[["(a) fall %", "(b) rise of 1 - index %"]]
    if e == "I":
        holds = any(tests.p[n] >= 0.05 for n in tests.index[:2])
    else:
        holds = any(tests.p[n] < 0.05 and not tests["larger second"][n] for n in tests.index[:2])

    def grade(rows, holds):
        near = (abs(overlap.loc[rows] - target) <= tolerance).to_numpy().any()
        falls = (overlap.loc[rows, "(a) fall %"] > 0).any()
        return verdict(near and holds, falls and (holds or e == "I"))

    values = {f"fall % {k}": round(v, 2) for k, v in overlap["(a) fall %"].items()}
    values.update({f"p of distances {n[:3]}": tests.p[n] for n in tests.index[:2]})
    values["larger second"] = tests["larger second"].iloc[0]
    values["outcome with the converged fit"] = grade(CONVERGED, holds)
    if e == "II":   # the paper prints a significant "change", without its direction
        values["outcome if only significance is asked"] = grade(READINGS, any(tests.p[n] < 0.05 for n in tests.index[:2]))
    return grade(READINGS, holds), values'''))
# new cell: LI table
new={"cell_type":"code","execution_count":None,"id":"c016a","metadata":{"tags":["sanity"]},"outputs":[],"source":[]}
nb['cells'].insert([c['id'] for c in nb['cells']].index('c004'),new); C['c016a']=new
put('c016a','''# Every row of the LI workbooks. An asterisk is a value marked yellow; NA is a row without a value; blank is no row.
for e in files:
    li = deposited[e]
    shown = li.assign(text=[("NA" if np.isnan(v) else f"{v:.4g}") + ("*" if m else "") for v, m in zip(li.li, li.marked)])
    print(f"\\nExperiment {e}")
    print(shown.pivot(index=["subject", "level"], columns=["modality", "language"], values="text").fillna("").to_string())
    print("Sheets of the workbook:", {f"{a} {b}": int(n) for (a, b), n in li.groupby(["modality", "language"]).size().items()},
          "; rows marked:", int(li.marked.sum()))''')
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n' if raw.endswith('\n') else '')
E
python3 -c "
import json;t=open('entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb').read();n=json.loads(t);print(t==json.dumps(n,indent=1,ensure_ascii=False)+chr(10), all('id' in c for c in n['cells']))"
python3 $TMPDIR/edit.py && git diff --stat && python tools/entry.py all entries/gurunandan-2020 2>&1 | tail -20; date -u
```

```
True True
 entries/gurunandan-2020/laterality.py              |  26 ++--
 .../reproduce_gurunandan_2020.ipynb                | 135 ++++++++++++++++-----
 2 files changed, 123 insertions(+), 38 deletions(-)
Installed kernelspec registry-gurunandan-2020 in executed/gurunandan-2020/.venv/share/jupyter/kernels/registry-gurunandan-2020
0 error(s)
pass  reproduce_gurunandan_2020.ipynb  (25 s)
Thu Dec 31 13:49:19 UTC 2026
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/gurunandan-2020/reproduce_gurunandan_2020.ipynb 0 200 > $TMPDIR/nb2.txt; python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/nb2.txt').read()
for c in re.split(r'\n(?=#### )',t):
    h=c.split('\n')[0]
    if ' code ' not in h: continue
    if not re.search(r'id=c(016a|011|036|039|042|045|049|053|056|059|062|066|069)\b',h): continue
    print(h); print(c[c.find('--> '):])
E
```

```
#### 4 code id=c016a ['sanity']
--> 
Experiment I
modality         Reading   Speech Reading  Speech Production        
language              L1       L1      Ln      Ln         L1      Ln
subject level                                                       
sub-01  Advanced    0.62     0.26   -0.64    0.59       0.73    0.35
sub-02  Advanced  -0.072    -0.19   -0.15     0.2     -0.34*   -0.41
sub-03  Advanced    0.62    -0.19    0.22    0.34       0.77    0.84
sub-04  Advanced    0.61  -0.0029   -0.19    0.37     -0.46*  -0.53*
sub-05  Advanced    0.39    -0.13   -0.18  -0.013       0.58    0.68
sub-06  Advanced    0.58    -0.18   -0.63   0.077        0.6    0.42
sub-07  Advanced      NA       NA      NA      NA       0.61    0.02
sub-09  Advanced     0.4      0.3    0.34    0.11       0.86    0.51
sub-10  Advanced   -0.69    0.59*    0.19   0.15*       0.17    0.54
sub-11  Advanced   -0.19    0.076   0.044   -0.34       0.43    0.72
sub-12  Advanced    0.47     0.23   0.032   0.049       0.68    0.81
sub-13  Advanced    0.13     0.37    0.46   -0.27       0.84    0.57
sub-14  Advanced   -0.43    -0.19    0.27    0.24       0.35    0.13
sub-15  Advanced   -0.43    0.099    0.64    0.15       0.52    0.63
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/nb2.txt').read()
for c in re.split(r'\n(?=#### )',t):
    h=c.split('\n')[0]
    if ' code ' not in h: continue
    if not re.search(r'id=c(072|075|078|081|085|088|091|094|097|100|103|106)\b',h): continue
    print(h); print(c[c.find('--> '):])
E
```

```
#### 73 code id=c072 ['claim:fig4a-d-reading-speech-production']
--> (a) medians / pooled SD {'Reading': 1.391, 'Speech': 1.14, 'Production': -0.569} ordered by absolute size: True ; sizes {'a': ['large', 'large', 'medium'], 'b': ['large', 'large', 'medium']}
(b) means / pooled SD {'Reading': 0.764, 'Speech': 0.382, 'Production': -1.001} ordered by absolute size: False ; sizes {'a': ['medium', 'small', 'large'], 'b': ['large', 'medium', 'large']}

--> 
By selection:
                          outcome (a) d Reading (a) d Speech (a) d Production (b) d Reading (b) d Speech (b) d Production
marked       partially_reproduced         1.391         1.14           -0.569         0.764        0.382           -1.001
marked+rule  partially_reproduced         1.422         1.14           -0.569          0.82        0.382           -1.001
rule         partially_reproduced         1.422         1.14           -0.569          0.82        0.382           -1.001
all          partially_reproduced         1.391        1.091           -0.466         0.764        0.302           -1.066
final        partially_reproduced         1.391         1.14             -0.6         0.764        0.382           -1.094
Beside them, the tests of the same index (two-sided p): {'All': 0.7915, 'Reading': 0.0849, 'Speech': 0.2382, 'Production': 0.0014}


#### 76 code id=c075 ['claim:fig4b-d-reading-speech-production']
--> (a) SD of changes {'Reading': 0.746, 'Speech': 0.145, 'Production': 0.025} ordered by absolute size: True ; sizes {'a': ['medium', 'small', 'small'], 'b': ['large', 'small', 'small']}
(b) pooled SD {'Reading': 1.093, 'Speech': 0.209, 'Production': 0.026} ordered by absolute size: True ; sizes {'a': ['large', 'small', 'small'], 'b': ['large', 'small', 'small']}
(c) SD before {'Reading': 1.14, 'Speech': 0.238, 'Production': 0.026} ordered by absolute size: True ; sizes {'a': ['large', 'small', 'small'], 'b': ['large', 'small', 'small']}

[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import json,yaml,re
N='entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb'; nb=json.load(open(N)); C={c['id']:c for c in nb['cells']}
def r(i,a,b):
    t=''.join(C[i]['source']); assert t.count(a)==1,(i,a,t.count(a)); C[i]['source']=t.replace(a,b).splitlines(keepends=True)
def add(i,b): t=''.join(C[i]['source']); C[i]['source']=(t.rstrip()+' '+b).splitlines(keepends=True)
r('c006','''The files do not label the paper's final samples (29 and 19). The 29 subjects of Experiment I with
comprehension LI rows are 14 basic and 15 advanced, as in the paper. The 19''','''The files do not label the paper's final samples (29 and 19). The 29 subjects of Experiment I with
comprehension LI rows are 14 basic and 15 advanced, as in the paper. That these are the paper's 29 is an
unconfirmed assumption: only the group sizes match, while the advanced group is 10 F and 5 M (paper 8 and 7)
and the mean ages differ by about half a year to a year (the cell on participants below). Proficiency, matching and accuracy are therefore
also tested on all scanned subjects. The 19''')
r('c006','exactly. These are taken as the final samples.','exactly, so that sample is well supported. These two sets are taken as the final samples.')
r('c015','''criterion gives under each selection.''','''criterion gives under each selection, with the values it rests on.

In Experiment I, `marked+rule` is probably what the authors used: only with sub-25's unmarked value also out
do the tests of Figure 4A and the basic group's F of Figure 5 equal the printed ones. Every claim has the same
outcome under it as under `marked`. In Experiment II the two are the same.''')
r('c026','The deposited column is suspect: the last eight subjects all have 46 after training. Without them the increase is significant (58.00 to 66.14, p = 0.00046). The failure is therefore likely one of the deposited scores, not of the paper.',
 "The failure is attributed to the deposited column, not to the paper: the last eight subjects, five of them in the final sample, all have 46 after training. Without them the increase is significant (58.00 to 66.14, p = 0.00046). That subset was chosen after seeing the data, so it does not change the outcome.")
add('c023','Over all scanned subjects the three tests give the same result.')
add('c037',"The other selections give 0.053 to 0.091. The printed W and p for reading against production (421, 6e-12) are close to those found here for speech (413.5, 3.6e-11), and the printed ones for speech (824, 2e-06) to those found for reading (787, 1.3e-06), so the two labels may be exchanged in the paper. The printed W and p of reading against speech (1998.5, 0.021) fit 56 and 57 values, and the workbook has 56 of each, without sub-07, so the test may fail here because the deposited values are not complete.")
r('c043','and production is not more tightly distributed than speech (SD 0.2698 against 0.2693 over both languages), so the criterion for a partial result is missed too, by very little.',
 "and production is not more tightly distributed than speech, so the criterion for a partial result is missed too, by little: in L1 the SD of production is 0.237 and that of speech 0.222, and with both languages together they are 0.2698 and 0.2693. No selection makes production the tighter in each language. With the languages together it is under `rule` (0.2698 against 0.2778), which would then be a partial result.")
r('c046','With all values kept, or with the final sample only, the claim is not fully met.',"The smallest reading LI is exactly the bound of -0.8. The outcome depends on the selection: with all values kept it is not reproduced, as production in both languages is no longer left under (a) and speech in L1 is not bilateral under (b), and with the final sample only it is partially reproduced (smallest reading LI -0.73).")
r('c057','The criterion is judged on signs, and that last r is indistinguishable from 0 (p = 0.81). With every deposited value kept it is 0.12 and the claim is reproduced.','The turn in production fails the rule for a partial result too. The criterion is judged on signs, and that last r is indistinguishable from 0 (p = 0.81). The outcome depends on the selection: with every deposited value kept that r is 0.12 and the claim is reproduced.')
r('c060','With every value kept the order fails.','The outcome depends on the selection: with every value kept the order fails (1.139, 0.539, -0.797).')
add('c063','The outcome depends on the selection: with only the final sample the order fails (0.757, 0.161, 0.290).')
add('c067','The outcome depends on the selection: with every value kept, the tests across modalities (p = 0.10) and in production (p = 0.36) are not significant.')
add('c070','The outcome depends on the selection: with only the final sample the test across modalities gives p = 0.078.')
r('c092','5702% or 2008%','5702% or 2038%')
C['c095']['source']=['''**Result: partially reproduced.** Distances are larger after training (p = 9.3e-14), and with the robust ellipse, reading (b), the index rises, but by 39.34%, outside the tolerance (42.64 to 52.12). With the sample covariance, reading (a), the index falls by 58.07%, so even the direction rests on how the ellipse is fitted. The robust fit is run as R's `cov.trob`, which common plotting software calls, stops by default. Iterated to convergence it gives 43.62%, inside the tolerance, and the claim would be reproduced. The default is used for the outcome because the criterion names the default of that software. The outcome is the same under every selection.''']
r('c104','by 89.60%','by 89.56%')
r('c104','just outside.','just outside, so the claim passes only with the robust fit, and only as a fall of the index: the rise of 1 minus the index is 20.87%.')
add('c104','The outcome depends on the selection: with every value kept the fall is 97% or 98% and the claim is partially reproduced.')
r('c107','55.75% or 74.15%','55.75% or 73.96%')
add('c107','The paper prints a "post-training change" in separation without its direction. If only a significant change were asked, the test would hold and the claim would be partially reproduced, since 27.13% is still missed.')
r('c109','| fig5ib-comprehension-production-dissociate | reproduced |','| fig5ib-comprehension-production-dissociate | partially reproduced |')
r('c109','''- The paper names signed-rank''','''- The ellipses of Figure 5 are fitted in two ways, since the paper does not say how it fitted them. The rise in
  comprehension against production in Experiment II and the size of the fall in reading against speech in
  Experiment I are found only with the robust fit.
- The final sample of Experiment I is assumed to be the 29 subjects with comprehension LI rows.
- The paper names signed-rank''')
r('c109','`Ln_ses-02` in ds003545 is 46 for each of the last eight subjects.','`Ln_ses-02` in ds003545 is 46 for each of the last eight subjects, which accounts for the failure of exp2-ln-proficiency.')
r('c109','''Outcomes that change under another selection are marked in the record as resting on it.''','''Eight outcomes change under another selection: fig2a-modality-differences,
  fig2b-comprehension-variable-production-left, fig3b-l1-ln-correlation-reverses, both fig3 q claims, both
  fig4 ldi claims and fig5iia-reading-speech-converge. They are marked in the record as resting on it.''')
open(N,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')

P='entries/gurunandan-2020/README.md'; s=open(P).read()
for a,b in [('| fig5ib-comprehension-production-dissociate | Reproduced |','| fig5ib-comprehension-production-dissociate | Partially reproduced |'),
 ('not recomputed from the images. Ten outcomes depend on which outlying values are left out or which\nsubjects are used; the notebook gives every claim\'s outcome under five selections.',
  "not recomputed from the images. Eight outcomes depend on which outlying values are left out or which\nsubjects are used; the notebook gives every claim's outcome and values under five selections. Two results\non Figure 5 (fig5ib-comprehension-production-dissociate and fig5iia-reading-speech-converge) also depend on\nhow the data ellipses are fitted, which the paper does not say.\n\nThe failure of exp2-ln-proficiency is attributed to the deposited scores: `Ln_ses-02` is 46 for each of the\nlast eight subjects of ds003545.")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(P,'w').write(s)

A='attempts/gurunandan-2020-01.yaml'; d=yaml.safe_load(open(A)); O={o['claim']:o for o in d['outcomes']}
def nr(c,a,b): n=O[c]['notes']; assert n.count(a)==1,(c,a); O[c]['notes']=n.replace(a,b)
for c in ('exp1-ln-proficiency','exp1-groups-matched','exp1-accuracy-interaction'):
    dv=O[c]['deviations']; k=[i for i,x in enumerate(dv) if x.startswith('The final sample is not labelled')][0]
    dv[k]=dv[k].replace('whose counts match the paper.','whose group sizes match the paper. This is an unconfirmed assumption, since the sexes of the advanced group (10 F, 5 M against 8 F, 7 M) and the mean ages do not match. All scanned subjects give the same outcome.')
nr('exp2-ln-proficiency',"The deposited column is suspect: the last eight subjects all have 46 after training. Without them the increase is significant (58.00 to 66.14, p = 0.00046). The failure is therefore likely one of the deposited scores, not of the paper.",
 "The failure is attributed to the deposited column, not to the paper: the last eight subjects, five of them in the final sample, all have 46 after training. Without them the increase is significant (58.00 to 66.14, p = 0.00046), a subset chosen after seeing the data, which does not change the outcome.")
nr('fig2a-modality-differences','The printed W (421 for reading and 824 for speech against production) are close to the rank-sum values found here with the two labels exchanged (786 to 787 for reading, 413.5 to 419 for speech).',
 'The printed W (421 for reading and 824 for speech against production) are close to the rank-sum values found here with the two labels exchanged (787 for reading, 413.5 for speech), and so are the printed p-values.')
nr('fig2a-modality-differences','is not matched by any selection (1741.5 to 1895.5).','is not matched by any selection (1741.5 to 1895.5). With its p of 0.021 it fits 56 and 57 values; the workbook has 56 of each, without sub-07, so the deposited values may be incomplete.')
nr('fig2a-comprehension-variable-production-left','(SD 0.2698 against 0.2693 over both languages), so the criterion for a partial result is missed too, by very little. With the 2 SD rule applied strictly, production is less spread than speech over both languages (SD 0.2698 against 0.2778), which would make the claim partially reproduced.',
 '(SD in L1 0.237 against 0.222, and 0.2698 against 0.2693 over both languages), so the criterion for a partial result is missed too, by little. No selection makes production the tighter in each language. With the 2 SD rule applied strictly it is over both languages together (0.2698 against 0.2778), which would make the claim partially reproduced if the SDs are compared that way.')
nr('fig2b-comprehension-variable-production-left',' With all values kept, or with the final sample only, the claim is not fully met.',' The smallest reading LI is exactly the bound of -0.8, so the outcome sits on the threshold.')
nr('fig3b-l1-ln-correlation-reverses',' With every deposited value kept it is 0.12 and the claim is reproduced.','')
nr('fig3a-q-reading-speech-production',' With every value kept the order fails.','')
nr('fig4a-ldi-increase','With every value kept the outcome is not reproduced.','With every value kept the outcome is not reproduced (across modalities p = 0.10, production p = 0.36).')
nr('fig4b-ldi-increase','the outcome is not reproduced;','the outcome is not reproduced (across modalities p = 0.078);')
nr('fig3b-q-reading-speech-production','the outcome is not reproduced.','the outcome is not reproduced (q 0.757, 0.161 and 0.290).')
nr('fig5ia-comprehension-production-dissociate','5702% or 2008%','5702% or 2038%')
o=O['fig5ib-comprehension-production-dissociate']; o['outcome']='partially_reproduced'; o['measured']=39.34
o['notes']=("With the robust ellipse, reading (b), the index rises by 39.34%, outside the tolerance of 47.38% (42.64 to 52.12), and distances are larger after training (p = 9.3e-14). With the sample covariance, reading (a), the index falls by 58.07%, so even the direction rests on how the ellipse is fitted. The robust fit is that of cov.trob, the R routine behind common plotting software, as it stops by default. Iterated to convergence it gives 43.62%, inside the tolerance, and the claim would be reproduced. The outcome is the same under every selection of the LIs. Question for the authors: how were the 85% ellipses fitted, with which software and settings?")
o['deviations'][1]=o['deviations'][1].replace(' This is an assumption about the paper\'s analysis; every selection is shown in the notebook.','')
nr('fig5iia-reading-speech-converge','89.60%','89.56%')
nr('fig5iia-reading-speech-converge','just outside.','just outside, so the outcome rests on the robust fit, and on reading the overlap as the fall of the index (the rise of 1 minus the index is 20.87%).')
nr('fig5iia-reading-speech-converge','Question for the authors: which LIs were left out of the tests, and by what rule?','Questions for the authors: which LIs were left out of the tests, and by what rule, and how were the 85% ellipses fitted?')
nr('fig5iib-reading-speech-converge','55.75% or 74.15%','55.75% or 73.96%')
O['fig5iib-reading-speech-converge']['notes']+=' The paper prints a significant "post-training change" in separation without its direction, which is asked of a reader (questions/gurunandan-2020.yaml). If only significance were required the outcome would be partially reproduced.'
O['fig4b-ldi-increase']['notes']+=' Which subjects the claims file should name for the LIs is asked of a reader (questions/gurunandan-2020.yaml).'
E0='How the ellipse is estimated is open. The robust fit is a multivariate t with 5 degrees of freedom, the default of common plotting software; the sample covariance is shown beside it.'
E1="How the ellipse is estimated is open. The robust fit is a multivariate t with 5 degrees of freedom, computed as MASS cov.trob does by default (stop at a weight change below 0.01), the routine behind ggplot2's stat_ellipse. The sample covariance and the fully converged fit are shown beside it."
k=0
for o in d['outcomes']:
    dv=o.get('deviations') or []
    for i,x in enumerate(dv):
        if x==E0: dv[i]=E1+(' Adopting the robust fit is an assumption.' if o.get('assumed') else ''); k+=1
assert k==4,k
F=d['findings']; f=F[7]; assert f['kind']=='methods_unavailable'
a='The sign of the change in Experiment II depends on it.'; assert a in f['statement']
f['statement']=f['statement'].replace(a,'The sign of the change in Experiment II depends on the estimator, and whether its size matches depends on when the robust fit stops.')+' (5) Which subjects and values gave W = 1998.5 for reading against speech in Experiment I?'
F.append({'kind':'paper_inconsistency','statement':"The Figure 2 statistics of Experiment I may have two labels exchanged. The paper prints W = 421, p = 6e-12 for reading against production and W = 824, p = 2e-06 for speech against production. On the deposited LIs the rank-sum test gives 787, p = 1.3e-06 for reading and 413.5, p = 3.6e-11 for speech."})

S='No change of outcome.'
sel=' The values behind the criterion are now printed for every selection.'
V=[
('exp1-ln-proficiency','reproduced','Cell 19: 52.67 v 88.13, t(19.5) = -6.98, p = 1e-6. Both means are within tolerance. (Problem 7) The 29 subjects match the paper on group sizes only; cell 6 should call this an unconfirmed assumption. Results for all scanned subjects agree.','The data check, the summary and the deviation now call the sample of Experiment I an unconfirmed assumption and give the mismatches. '+S),
('exp1-groups-matched','reproduced','Cell 21: age p = 0.57, L1 p = 0.65, sex p = 0.59. IQ is not in the archive and was not tested; the outcome must say so.','The conclusion and the notes say that IQ was not tested. The sample is now called an unconfirmed assumption. '+S),
('exp2-ln-proficiency','not_reproduced','Cell 23: p = 0.32 (n = 19) and p = 0.68 (n = 24). The after-training column looks defective (B1), so this is not evidence against the paper. The conclusion must attribute the failure to this column. The subset without these subjects (p = 0.0005) is a post hoc variant and cannot upgrade the outcome.','The conclusion, summary and README attribute the failure to the column, and the conclusion says that the subset was chosen after seeing the data and does not change the outcome. '+S),
('exp1-accuracy-interaction','reproduced','Cell 26: F(1,27) = 29.92; Ln one-sided p = 0.0013; L1 p = 0.71. All sample variants agree. (Problem 9) Wrong and missing responses share the code 0, so one BEHAVIOR reading cannot be run. The notebook states this correctly.','The sample is now called an unconfirmed assumption. '+S),
('exp1-fluency-interaction','blocked','There are no fluency scores or recordings. Neither file list contains audio, behavioural, log or source-data files. (Problem 8) The raw-string pattern in cell 11 can never find a .wav file; my own search found none.','The search pattern is corrected and still finds no file. '+S),
('exp1-rt-language','blocked','There are no response times. All 364 comprehension events files have only onset, duration, trial_type and correct. Every word trial has a duration of 2 s, so it does not encode response time.',S),
('exp2-accuracy-language-modality','reproduced','Cell 28: Language F(1,18) = 475, Modality F = 35.3, both in the stated direction.',S),
('exp2-fluency-language','blocked','As for Experiment I fluency.','The search pattern for audio files is corrected and still finds none. '+S),
('exp2-rt-training','blocked','As for Experiment I response times.',S),
('fig2a-modality-differences','partially_reproduced','Cell 31: both comparisons with production hold. Reading v speech has p = 0.096 (signed rank) and 0.077 (rank sum). (Problem 3) It is reproduced only under `rule`. (Problem 5) No selection returns the printed W. The printed 421 is close to the speech v production value, so the two labels may be swapped in the paper. W = 1998.5 with p = 0.021 fits about 56 and 57 values, and the workbook has at most 56 per modality, so the failed test may reflect incomplete deposited data.','The cell now prints the p of the printed W for several numbers of values (0.0208 for 56 and 57) and the printed statistics beside those found. The conclusion gives both points, and the possible exchange of labels is added as a finding on the paper.'+sel+' '+S),
('fig2b-modality-differences','reproduced','Cell 33: all three tests are significant under both readings. Rank-sum W = 1099, 729.5 and 3840 equal the printed values.',S+sel),
('fig2a-comprehension-variable-production-left','not_reproduced','Cell 35: the ranges are -0.69 to 0.75 (reading) and -0.47 to 0.61 (speech), short of +-0.8. The partial rule also fails, because production SD in L1 (0.237) exceeds speech SD (0.222).','The conclusion now gives the SDs in L1, on which the partial rule fails, beside those over both languages, and says when the second comparison would pass. The SDs are printed for every selection. '+S),
('fig2b-comprehension-variable-production-left','reproduced',"Cell 37: both ranges pass and reading (a) holds. Reading's minimum is exactly -0.80, so this sits on the threshold. (Problem 3) The outcome changes under `all` and `final`.",'The conclusion says that the minimum is exactly the bound and how the outcome changes under the two selections.'+sel+' '+S),
('l1-laterality-differs-between-experiments','reproduced','Cell 40, pooled: L1 gaps are 0.28 (mean) and 0.35 (median), against 0.11 and 0.00 for Ln. L1 is more left lateralized in Experiment I.',S+sel),
('fig3a-l1-ln-correlation-reverses','reproduced','Cell 43: basic r = 0.43, 0.05, 0.24; advanced r = -0.59, -0.22, 0.21. Only the reading r in the advanced group is significant.',S+sel),
('fig3b-l1-ln-correlation-reverses','not_reproduced','Cell 45: reading and speech reverse, but production also goes from 0.22 to -0.066. That fails both the full and the partial rule, on an r with p = 0.81. (Problem 3) The outcome changes under `all`.','The conclusion now says that the partial rule fails too and that the outcome depends on the selection.'+sel+' '+S),
('fig3a-q-reading-speech-production','reproduced','Cell 47: q = 1.14, 0.28, 0.03. The sizes match only under reading (b). (Problem 3) The outcome changes under `all`.','The conclusion says that the outcome depends on the selection and gives the q with every value kept.'+sel+' '+S),
('fig3b-q-reading-speech-production','reproduced','Cell 49: q = 0.59, 0.46, 0.29. The sizes match only under reading (a). (Problem 3) The outcome changes under `final`.','The conclusion says that the outcome depends on the selection and gives the q of the final sample.'+sel+' '+S),
('fig4a-ldi-increase','reproduced','Cell 52, absolute value: p = 0.036, 0.020, 0.88, 0.045. The signed index does not support the claim. (Problem 3) The outcome changes under `all`. (Problem 4) `marked+rule`, not `marked`, returns the printed values (584.5, 41, 88, 53.5) and appears to be what the authors used. All main outcomes are the same under it.','The conclusion says that the outcome depends on the selection. The section on selections now says that `marked+rule` is probably what the authors used in Experiment I and that no outcome differs under it.'+sel+' '+S),
('fig4b-ldi-increase','reproduced','Cell 54, absolute value: V = 374.5, 15, 53, 78, equal to the printed values; p = 0.045, 0.008, 0.28, 0.33. (Problem 3) The outcome changes under `final`. (Problem 10) The claims file says the final sample of 19 is the one to analyse. The printed Figure 2 and 4 statistics come from the workbook with 21 comprehension subjects, so `final` is not what the paper did for the LIs.','The conclusion says that the outcome depends on the selection. The point on the final sample is put to a reader in questions/gurunandan-2020.yaml.'+sel+' '+S),
('fig4a-d-reading-speech-production','partially_reproduced','Cell 56: medians give 1.39, 1.14, -0.57, so the order holds but the sizes do not. Production changes in the opposite direction.',S+sel),
('fig4b-d-reading-speech-production','partially_reproduced','Cell 58: the order holds under all divisors, but speech is small (0.15 to 0.24), not medium.',S+sel),
('exp2-hemisphere-switches','partially_reproduced','Cell 60: 7, 4 and 1 switches. Production is not 0.',S+sel),
('exp2-dissociation-maintained','partially_reproduced','Cell 62: 13 of 17 stay opposite, and the median change of the others is above 0.',S+sel),
('fig5ia-comprehension-production-differ','reproduced','Cell 65: MANOVA p = 0.0004 and 1.6e-8.',S+sel),
('fig5ib-comprehension-production-differ','reproduced','Cell 67: MANOVA p = 2.9e-7 and 4.7e-13.',S+sel),
('fig5ia-comprehension-production-dissociate','partially_reproduced','Cell 69: the index rises and distances are larger (p = 1.5e-10). The change is 5702% or 2008%, against 1042 +- 104.',"The robust fit now follows R's cov.trob, stopping rule included, so the second figure is 2038%. "+S+sel),
('fig5ib-comprehension-production-dissociate','reproduced','Cell 71: the robust fit gives +43.62% (tolerance 42.64 to 52.12), and the distance test has p = 9e-14. The covariance reading gives -58%. (Problem 2) It passes only with the robust ellipse, and the conclusion must say so. (Problem 3) The outcome changes under `all` and `final`. (Problem 6) The docstring cites stat_ellipse, but the function iterates to 1e-8; from memory, the R routine behind it stops at 0.01. fig5ib is only 1 percentage point inside its tolerance, so a shift of about 0.2 degrees in one axis could flip it. Printing the percentage at a convergence tolerance of 0.01 would settle this.',"Outcome changed from reproduced to partially_reproduced. The source of cov.trob confirms that it stops at 0.01. The function now follows it, and the rise is 39.34%, outside the tolerance. The converged fit used before gives 43.62%. The criterion's reading (b) is the default of common plotting software, so the default run decides, and the converged fit is a variant. The percentage is printed at five tolerances. The conclusion says that the covariance reading gives a fall. The outcome no longer depends on the selection."),
('fig5iia-reading-speech-same','reproduced','Cell 73: MANOVA p = 0.23 and 0.83.',S+sel),
('fig5iib-reading-speech-same','reproduced','Cell 75: MANOVA p = 0.22 and 0.074.',S+sel),
('fig5iia-reading-speech-converge','reproduced','Cell 77: the robust fit gives an 89.6% fall, and the test has p = 0.068 or 0.061. The median distance is larger in the advanced group. (Problem 2) It passes only with the robust fit, and only as "fall of the index". The conclusion must say so. (Problem 3) The outcome changes under `all`.',"The conclusion says all three. With R's own stopping rule the fall is 89.56%, still within tolerance."+sel+' '+S),
('fig5iib-reading-speech-converge','not_reproduced','Cell 79: the index falls by 56% or 74%, not 27%. Distances rise significantly (p = 0.003 and 0.007), opposite to the claim. (Problem 11) The claims file states "a significant fall in cluster separation". The paper says only "post-training change" beside "converged further", so the direction is an inference. If only significance were required, the test part would hold, but 27.13% would still be missed. The outcome would then be partial.','The point is put to a reader in questions/gurunandan-2020.yaml, and the notebook prints the outcome if only significance is asked (partially reproduced). The claim is judged as the claims file has it. '+S+sel),
]
assert [v[0] for v in V]==[o['claim'] for o in d['outcomes']]
d['verifications']=[{'date':'2026-12-31','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. It checked the archive's file lists and events files for the blocked claims and tested helpers on synthetic inputs. It did not download the LI workbook. Cell numbers are those of the handed-over notebook. A table of every LI with its mark, which it asked for, is now printed in the data check. Its report is transcripts/gurunandan-2020/verifier-1-report.md.",
 'results':[{'claim':c,'agrees':True,'outcome':o,'reason':rs,'response':rp} for c,o,rs,rp in V]}]
# keep the record's order of keys: verifications last
raw=open(A).read()
open(A,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=100))
q={'questions':[
 {'claim':'fig5iib-reading-speech-converge','question':'The statement gives "a significant fall in cluster separation" and the criterion requires smaller distances after training. The paper reports a significant "post-training change in cluster separation" and does not print its direction. Should the test part require only a significant change, with the direction taken from "converged further" stated as an inference, or does the paper support requiring a fall?',
  'passage':'Results, Learning-dependent changes in lateralization, paragraph 3, "reading and speech comprehension converged further with increasing proficiency ... Experiment II: participants displayed 27.13% increase in comprehension–production overlap after training, Wilcoxon signed-rank test of post-training change in cluster separation: V = 39 306, p = 0.0005"',
  'why':'On the deposited indices the distances between reading and speech grow significantly after training. Under the criterion as written the claim is not reproduced. If only a significant change is required, the test part holds and the claim is partially reproduced, since the 27.13% is missed either way. Raised by the verifier in round 1.'},
 {'claim':'fig4b-ldi-increase','question':"The claims file's opening comment says of Experiment II that the final sample of 19 is the one to analyse. The printed statistics of Figures 2 and 4 for Experiment II are matched exactly by the deposited workbook, which holds 21 subjects for reading and speech and 19 for production, and not by the 19 alone. Should the file say that the laterality claims are tested on the subjects of the deposited indices?",
  'passage':'Methods, Experiment II, "The final experimental group consisted of 19 right-handed native Spanish adolescents ... Data from five other participants were discarded because of excessive head motion during MRI scanning, and these were not counted in the final sample."; Results, Learning-dependent changes in lateralization, paragraph 2, across modalities V = 374.5, p = 0.023',
  'why':'With all deposited subjects fig4b-ldi-increase is reproduced, with the printed V. With only the 19 it is not (across modalities p = 0.078). fig2b-comprehension-variable-production-left and fig3b-q-reading-speech-production also change with the sample. Raised by the verifier in round 1.'}]}
open('questions/gurunandan-2020.yaml','w').write(yaml.dump(q,sort_keys=False,allow_unicode=True,width=100))
E
cp attempts/gurunandan-2020-01.yaml $TMPDIR/rec.bak
python3 $TMPDIR/text.py && git diff --stat && (python tools/entry.py all entries/gurunandan-2020 2>&1 | tail -8); ls tools | tr '\n' ' '; date -u
```

```
attempts/gurunandan-2020-01.yaml                   | 386 +++++++++++++++++----
 entries/gurunandan-2020/README.md                  |  11 +-
 entries/gurunandan-2020/laterality.py              |  26 +-
 .../reproduce_gurunandan_2020.ipynb                | 188 +++++++---
 4 files changed, 492 insertions(+), 119 deletions(-)
Installed kernelspec registry-gurunandan-2020 in executed/gurunandan-2020/.venv/share/jupyter/kernels/registry-gurunandan-2020
0 error(s)
pass  reproduce_gurunandan_2020.ipynb  (25 s)
__pycache__ agent_run.py api_schemas archive_transcripts.sh archives author_notes.py authors.py backfill_summaries.py blind.sh build_dryad_targets.py build_ebrains_targets.py build_figshare_targets.py build_openneuro_targets.py build_osf_targets.py build_physionet_targets.py build_reuse_targets.py build_site.py build_sparc_targets.py build_targets.py build_zenodo_targets.py bump_protocol.sh changed_entries.py claims_check.py colab.py contributors.py conversion_issue.py datasets.py entry.py flagged.py get_papers.sh institutions.py intake.py journals.py migrate_paper_first.py notify.py paper_keys.py paper_match.py paper_records.py papers_manifest.py progress.py protocol.sh publish_site.py readme_row.py replicates.py roots.py run_entry.py runner site_assets site_worker social_card.html stage_files.py submission.py targets_diff.py transcript.py use_protocol.py Thu Dec 31 13:51:44 UTC 2026
```

**Agent**

Clean run, 0 errors. Before finishing I'm checking the new sentences against the numbers. Two claims about fig2b under the other selections, and one range in fig2a, need verifying.

**Agent calls Bash**

```bash
cat > $TMPDIR/y.py <<'E'
import sys; sys.path.insert(0,'entries/gurunandan-2020')
import laterality as lat
f=lat.list_files('ds003545'); d=lat.read_li(f,'II'); fin=sorted(set(d[d.modality=='Production'].subject))
for how in('all','final'):
    s=lat.select(d,how,fin).groupby(['modality','language']).li.agg(['mean','std','min']); s['lo']=s['mean']-s['std']; s['hi']=s['mean']+s['std']; print(how); print(s.round(4))
E
executed/gurunandan-2020/.venv/bin/python $TMPDIR/y.py
git diff | grep '^+' | grep -n -i -w "rather" ; git diff | grep '^+' | grep -n "—"; grep -n -i "rather\|—" questions/gurunandan-2020.yaml
python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/gurunandan-2020-01.yaml'))
import collections; print(collections.Counter(o['outcome'] for o in a['outcomes'])); print(len(a['findings']), list(a))
print(yaml.safe_load(open('questions/gurunandan-2020.yaml'))['questions'][0]['claim'])
E
git diff attempts | grep '^-' | head -60; git status --short
```

```
all
                       mean     std   min      lo      hi
modality   language                                      
Production L1        0.3718  0.3861 -0.60 -0.0144  0.7579
           Ln        0.3570  0.4732 -0.82 -0.1162  0.8301
Reading    L1       -0.1547  0.3876 -0.80 -0.5423  0.2329
           Ln        0.1764  0.4058 -0.65 -0.2294  0.5822
Speech     L1       -0.2674  0.3411 -0.85 -0.6086  0.0737
           Ln       -0.0382  0.4523 -0.85 -0.4906  0.4141
final
                       mean     std   min      lo      hi
modality   language                                      
Production L1        0.4499  0.2870 -0.16  0.1629  0.7370
           Ln        0.4493  0.3619 -0.40  0.0874  0.8111
Reading    L1       -0.1728  0.3470 -0.73 -0.5198  0.1742
           Ln        0.1673  0.3948 -0.60 -0.2276  0.5621
Speech     L1       -0.3106  0.2995 -0.85 -0.6100 -0.0111
           Ln       -0.0230  0.4418 -0.85 -0.4648  0.4187
Counter({'reproduced': 17, 'partially_reproduced': 7, 'not_reproduced': 4, 'blocked': 4})
13 ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications']
[... 76 more lines not kept]
```

**Agent**

The "all" explanation holds, but the "final" one was incomplete: speech in L1 also stops being bilateral there. I'll correct both sentences, print the numbers behind them, and do the last full run.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
N='entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb'; nb=json.load(open(N)); C={c['id']:c for c in nb['cells']}
def r(i,a,b):
    t=''.join(C[i]['source']); assert t.count(a)==1,(i,a); C[i]['source']=t.replace(a,b).splitlines(keepends=True)
r('c037','The other selections give 0.053 to 0.091.','The remaining selections give 0.053 to 0.096.')
r('c046','it is partially reproduced (smallest reading LI -0.73).','it is partially reproduced (smallest reading LI -0.73, and speech in L1 is just off bilateral under (a), mean plus SD -0.011).')
r('c045','by_selection(spread_claim, "II")','''by_selection(spread_claim, "II")
print("\\nMean minus SD and mean plus SD, for the selections that change the outcome:")
for how in ("marked", "all", "final"):
    s = chosen[how]["II"].groupby(["modality", "language"]).li.agg(["mean", "std"])
    print(f"    {how:7s}", {f"{m} {l}": (round(v["mean"] - v["std"], 3), round(v["mean"] + v["std"], 3)) for (m, l), v in s.iterrows()})''')
open(N,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
python tools/entry.py all entries/gurunandan-2020 2>&1 | tail -3 &
python tools/claims_check.py --help 2>&1 | head -5 & wait
python3 $TMPDIR/dump.py executed/gurunandan-2020/reproduce_gurunandan_2020.ipynb 0 200 > $TMPDIR/nb3.txt; grep -A4 "Mean minus SD" $TMPDIR/nb3.txt | tail -4; grep "^\*\*Result" $TMPDIR/nb3.txt | cut -c1-60 | sort | uniq -c | sort -rn | cut -c1-40; grep -c "Traceback" $TMPDIR/nb3.txt
python3 - <<'E'
import yaml,re,os
a=yaml.safe_load(open('attempts/gurunandan-2020-01.yaml'))
t=open(os.environ['TMPDIR']+'/nb3.txt').read()
s=dict(re.findall(r'^\| ([\w-]+) \| ([a-z, ]+) \|$',t[t.rindex('## Summary'):],re.M)); rd=dict(re.findall(r'^\| ([\w-]+) \| ([^|]+) \|$',open('entries/gurunandan-2020/README.md').read(),re.M))
for o in a['outcomes']:
    want=o['outcome'].replace('_',' ')
    assert s[o['claim']].startswith(want) and rd[o['claim']].lower().startswith(want),o['claim']
    if want!='blocked':
        m=re.search(r'## '+o['claim']+r'\n.*?\*\*Result: ([a-z ]+)\.',t,re.S); assert m[1]==want,(o['claim'],m[1])
print('record, conclusions, summary, README agree')
E
date -u
```

```
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
Installed kernelspec registry-gurunandan-2020 in executed/gurunandan-2020/.venv/share/jupyter/kernels/registry-gurunandan-2020
0 error(s)
pass  reproduce_gurunandan_2020.ipynb  (41 s)

-->     marked  {'Production L1': (0.163, 0.737), 'Production Ln': (0.087, 0.811), 'Reading L1': (-0.546, 0.152), 'Reading Ln': (-0.192, 0.586), 'Speech L1': (-0.606, 0.027), 'Speech Ln': (-0.491, 0.414)}
    all     {'Production L1': (-0.014, 0.758), 'Production Ln': (-0.116, 0.83), 'Reading L1': (-0.542, 0.233), 'Reading Ln': (-0.229, 0.582), 'Speech L1': (-0.609, 0.074), 'Speech Ln': (-0.491, 0.414)}
    final   {'Production L1': (0.163, 0.737), 'Production Ln': (0.087, 0.811), 'Reading L1': (-0.52, 0.174), 'Reading Ln': (-0.228, 0.562), 'Speech L1': (-0.61, -0.011), 'Speech Ln': (-0.465, 0.419)}
      2 **Result: reproduced.** Comprehe
      1 **Result: reproduced.** r is pos
      1 **Result: reproduced.** With the
      1 **Result: reproduced.** With com
      1 **Result: reproduced.** The Grou
      1 **Result: reproduced.** Reading 
      1 **Result: reproduced.** Reading 
      1 **Result: reproduced.** Reading 
[... 22 more lines not kept]
```

**Agent**

The round-1 revision is finished: one outcome changed, and every point in the report is either fixed or answered. The final full run passes with 0 errors. The record, notebook conclusions, summary and README agree on all 32 outcomes. Nothing is committed.

## Outcomes
There are now 17 reproduced, 7 partially reproduced, 4 not reproduced and 4 blocked. The verifier agreed with all 32 original outcomes.

**`fig5ib-comprehension-production-dissociate` goes from reproduced to partially reproduced.** The verifier suspected that my robust ellipse fit ran longer than the R routine it cites.
- **Cause:** the source of that routine, `cov.trob`, confirms it stops earlier. Run that way, the index rises 39.34%, outside the 42.64 to 52.12 tolerance. My fully converged fit had given 43.62%.
- **Why it decides:** the criterion names the default of common plotting software, so the default run sets the outcome. The converged result is shown as a variant.
- **Other claims:** no other outcome changes under the corrected fit.

## Added
- A table of every laterality index with its outlier mark.
- The values behind each laterality claim, under all five selections of the indices.
- The fig5ib percentage at five stopping tolerances.
- A check of the printed W = 1998.5 for reading against speech in Experiment I. It fits 56 and 57 values, but the workbook has 56 of each.
- A new finding on the paper: two Figure 2 labels in Experiment I may be exchanged.
- Two questions for a reader: whether the paper supports a "fall" in cluster separation (`fig5iib-reading-speech-converge`), and which sample the laterality claims should use.

## Corrected
- The `exp2-ln-proficiency` failure is now attributed to the deposited score column, where the last eight subjects all have 46.
- Conclusions now say when an outcome depends on the selection of indices or on the ellipse fit.
- The Experiment I sample is called an unconfirmed assumption.
- The search pattern for audio files is fixed; it still finds none.

## Not done
- The laterality indices were not recomputed from the images, so the contrast and toolbox mean stay unverified, as the notebook says.
- Values printed only in the paper's figures could not be compared, because the figures were not supplied.
- Wrong and missing responses share one code in the files, so the other accuracy reading cannot be run.

## End of run

31 turns, 7 minutes, $2.70 at API prices, result: success.
