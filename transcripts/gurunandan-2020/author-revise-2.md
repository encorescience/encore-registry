# gurunandan-2020 · author-revise-2 · run 52979768287

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/gurunandan-2020/verifier-2-report.md; ls -la entries/gurunandan-2020 entries/gurunandan-2020/* transcripts/gurunandan-2020 paper questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533fa4d6-0aea-4d31-bc99-a31c2409785d/tool-results/bct1dv5v7.txt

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
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533fa4d6-0aea-4d31-bc99-a31c2409785d/tool-results/buk2nqi7q.txt

Preview (first 2KB):
Thu Dec 31 14:32:30 UTC 2026
**Round 2 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**

Cell numbers are zero-based indices in the current notebook. The claims file has 32 claims and the attempt record 32 outcomes, in the same order: 17 reproduced, 7 partially reproduced, 4 not reproduced, 4 blocked. The README and Summary tables match the record.

I did not download the dataset or re-run the notebook. The notebook now prints every laterality index (LI) in cell 4, so I recomputed these from that table for all five selections:
- the Figure 2 and Figure 4 W and V;
- the rank-based F of Figure 5I;
- all joint-distribution percentages.

Every value I compared with a printed one agrees.

## 1. Outcomes and assumptions

**I agree with all 32 outcomes.**

[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533fa4d6-0aea-4d31-bc99-a31c2409785d/tool-results/buk2nqi7q.txt | head -c 28000
```

```
Thu Dec 31 14:32:30 UTC 2026
**Round 2 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**

Cell numbers are zero-based indices in the current notebook. The claims file has 32 claims and the attempt record 32 outcomes, in the same order: 17 reproduced, 7 partially reproduced, 4 not reproduced, 4 blocked. The README and Summary tables match the record.

I did not download the dataset or re-run the notebook. The notebook now prints every laterality index (LI) in cell 4, so I recomputed these from that table for all five selections:
- the Figure 2 and Figure 4 W and V;
- the rank-based F of Figure 5I;
- all joint-distribution percentages.

Every value I compared with a printed one agrees.

## 1. Outcomes and assumptions

**I agree with all 32 outcomes.**

- **fig5ib-comprehension-production-dissociate (changed to partially reproduced): agree.**
  - My separate SVD version of the `cov.trob` algorithm gives index values 0.1975 and 0.2752, a rise of 39.3%, as in cell 95. That is outside 42.64 to 52.12.
  - The criterion names "the default of common plotting software", so using the default stopping rule is reasonable.
  - The converged fit (43.62%) would pass. The conclusion says so.
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533fa4d6-0aea-4d31-bc99-a31c2409785d/tool-results/buk2nqi7q.txt
```

```
rw-r--r--  1 runner runner  1918 Dec 31 14:14 pimentel-2017.yaml
-rw-r--r--  1 runner runner 14441 Dec 31 14:14 plitt-2021.yaml
-rw-r--r--  1 runner runner  3386 Dec 31 14:14 plitt-2023.yaml
-rw-r--r--  1 runner runner  5340 Dec 31 14:14 powell-2021.yaml
-rw-r--r--  1 runner runner  1365 Dec 31 14:14 prakash-2022.yaml
-rw-r--r--  1 runner runner  2667 Dec 31 14:14 prentice-2016.yaml
-rw-r--r--  1 runner runner  6688 Dec 31 14:14 prince-2025.yaml
-rw-r--r--  1 runner runner  3481 Dec 31 14:14 qi-2026.yaml
-rw-r--r--  1 runner runner  4374 Dec 31 14:14 raicevic-2023.yaml
-rw-r--r--  1 runner runner  2966 Dec 31 14:14 rajebhosale-2025.yaml
-rw-r--r--  1 runner runner  1544 Dec 31 14:14 ramachandran-2022.yaml
-rw-r--r--  1 runner runner  2825 Dec 31 14:14 ramirez-haro-2026.yaml
-rw-r--r--  1 runner runner  6414 Dec 31 14:14 ray-2022.yaml
-rw-r--r--  1 runner runner  3033 Dec 31 14:14 reichmann-2022.yaml
-rw-r--r--  1 runner runner  2999 Dec 31 14:14 reinke-2026.yaml
-rw-r--r--  1 runner runner 10192 Dec 31 14:14 rich-2014.yaml
-rw-r--r--  1 runner runner  3590 Dec 31 14:14 robotka-2023.yaml
-rw-r--r--  1 runner runner  2686 Dec 31 14:14 rockhill-2024.yaml
-rw-r--r--  1 runner runner  3539 Dec 31 14:14 rodgers-2014.yaml
-rw-r--r--  1 runner runner  6062 Dec 31 14:14 rodgers-2022.yaml
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 docs/protocol.md
```

```
nts.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep guru; cat attempts/gurunandan-2020-01.yaml
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533fa4d6-0aea-4d31-bc99-a31c2409785d/tool-results/bk7yzlsuj.txt

Preview (first 2KB):
gurunandan-2020-01.yaml
schema_version: 3
id: gurunandan-2020-01
datasets:
- archive: openneuro
  id: ds003545
  version: 1.0.0
  doi: 10.18112/openneuro.ds003545.v1.0.0
  relation: primary
- archive: openneuro
  id: ds003542
  version: 1.0.0
  doi: 10.18112/openneuro.ds003542.v1.0.0
  relation: primary
paper: doi:10.1523/jneurosci.0851-20.2020
date: '2026-12-31'
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/gurunandan-2020.yaml entries/gurunandan-2020/README.md entries/gurunandan-2020/entry.yaml; ls executed executed/gurunandan-2020; python - <<'E'
import json
nb=json.load(open('entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    if i<45: print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533fa4d6-0aea-4d31-bc99-a31c2409785d/tool-results/b52roeh2c.txt

Preview (first 2KB):
questions:
- claim: fig5iib-reading-speech-converge
  question: The statement gives "a significant fall in cluster separation" and the criterion requires
    smaller distances after training. The paper reports a significant "post-training change in cluster
    separation" and does not print its direction. Should the test part require only a significant change,
    with the direction taken from "converged further" stated as an inference, or does the paper support
    requiring a fall?
  passage: 'Results, Learning-dependent changes in lateralization, paragraph 3, "reading and speech comprehension
    converged further with increasing proficiency ... Experiment II: participants displayed 27.13% increase
    in comprehension–production overlap after training, Wilcoxon signed-rank test of post-training change
    in cluster separation: V = 39 306, p = 0.0005"'
  why: On the deposited indices the distances between reading and speech grow significantly after training.
    Under the criterion as written the claim is not reproduced. If only a significant change is required,
    the test part holds and the claim is partially reproduced, since the 27.13% is missed either way.
    Raised by the verifier in round 1.
- claim: fig4b-ldi-increase
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/gurunandan-2020.yaml | grep -n -i -B3 -A12 "MODTEST\|fig5iib-reading-speech\|76 " | head -150; cat entries/gurunandan-2020/laterality.py
```

```
49-#   production. (2) Which mean of the toolbox is meant by "robust mean laterality index". The readings are
50-#   the plain, the trimmed and the weighted mean the toolbox gives.
51-#
52:# MODTEST. Comparison of LIs between two modalities (Results, Lateralization in comprehension and
53-#   production, "Wilcoxon signed-rank tests of paired samples"). All groups or time points and both
54-#   languages are pooled, since one test is given per experiment. The text and the printed W disagree.
55:#   A signed-rank statistic cannot exceed 1711 with 58 pairs (29 x 2) or 2926 with 76 pairs (19 x 2 x 2),
56-#   but W = 1998.5 (I) and W = 3840 (II) are printed for reading against speech. The readings are (a) the
57-#   signed-rank test as written, pairs matched on subject, language and time, (b) the two-sample Wilcoxon
58-#   rank-sum test on the same values, whose range (up to 3364 and 5776) holds the printed W. The printed p
59-#   of reading against speech follows from neither. With 58 values per modality a rank-sum W of 1998.5 has
60:#   p of about 0.08, not 0.021, and with 76 a W of 3840 has p of about 0.0005, not 0.012 (normal
61-#   approximation). So an exact match of W in I would not be significant under (b); report W beside p.
62-#
63-# CORR. (Methods, Laterality analyses; Results, Learning-dependent changes, paragraph 1.) Pearson's r of
64-#   Ln LI on L1 LI over subjects, per group (I) or time (II) and modality. Cohen's q is the difference of
65-#   the Fisher z-transformed r of the two groups or times (the definition of q; the paper prints no
66-#   formula).
67-#
68-# LDI. (Methods, Laterality analyses.) Lateralized dissociation index, |LI_L1 - LI_Ln| x hem, with hem = 1
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p attempts/gurunandan-2020-01.yaml
```

```
notebook: reproduce_gurunandan_2020.ipynb
  output: claim:exp1-groups-matched
  notes: Age (p = 0.57), L1 proficiency (p = 0.65) and sex (p = 0.59) do not differ between the groups.
    IQ is not in the dataset and was not tested.
  deviations:
  - IQ is not in participants.tsv and could not be tested.
  - The final sample is not labelled. It is taken as the subjects with comprehension LI rows, whose group
    sizes match the paper. This is an unconfirmed assumption, since the sexes of the advanced group (10
    F, 5 M against 8 F, 7 M) and the mean ages do not match. All scanned subjects give the same outcome.
- claim: exp2-ln-proficiency
  outcome: not_reproduced
  notebook: reproduce_gurunandan_2020.ipynb
  output: claim:exp2-ln-proficiency
  measured:
  - 58.0
  - 60.84
  notes: 'Ln rises from 58.00 to 60.84 in the final sample, both within tolerance, but the change is not
    significant (p = 0.32), nor over all 24 (p = 0.68). L1 does not change (p = 0.56). The failure is
    attributed to the deposited column, not to the paper: the last eight subjects, five of them in the
    final sample, all have 46 after training. Without them the increase is significant (58.00 to 66.14,
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/gurunandan-2020-01.yaml
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/533fa4d6-0aea-4d31-bc99-a31c2409785d/tool-results/bpf976fk5.txt

Preview (first 2KB):
    production 1 of 3). Pairs on the same side move apart (median change 0.195 in the absolute difference
    and 0.230 in the signed index, 30 pairs), most in reading.
  deviations:
  - The LIs are those the authors deposited. They were not recomputed from the images.
  - The paper mentions no exclusion of outliers. LIs marked yellow are left out, because derivatives/README
    of both datasets says they "were excluded from analyses and figures".
- claim: fig5ia-comprehension-production-differ
  outcome: reproduced
  notebook: reproduce_gurunandan_2020.ipynb
  output: claim:fig5ia-comprehension-production-differ
  notes: Comprehension and production differ in the basic (MANOVA p = 0.00036) and the advanced group
    (p = 1.6e-08), and by the ANOVA-type statistic. On ranks, and with sub-25's unmarked outlier out,
    that statistic is 11.73 and 22.96, the F values the paper prints.
  deviations:
  - The LIs are those the authors deposited. They were not recomputed from the images.
  - The paper mentions no exclusion of outliers. LIs marked yellow are left out, because derivatives/README
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/gurunandan-2020.yaml entries/gurunandan-2020/README.md entries/gurunandan-2020/entry.yaml; ls executed executed/gurunandan-2020
```

```
questions:
- claim: fig5iib-reading-speech-converge
  question: The statement gives "a significant fall in cluster separation" and the criterion requires
    smaller distances after training. The paper reports a significant "post-training change in cluster
    separation" and does not print its direction. Should the test part require only a significant change,
    with the direction taken from "converged further" stated as an inference, or does the paper support
    requiring a fall?
  passage: 'Results, Learning-dependent changes in lateralization, paragraph 3, "reading and speech comprehension
    converged further with increasing proficiency ... Experiment II: participants displayed 27.13% increase
    in comprehension–production overlap after training, Wilcoxon signed-rank test of post-training change
    in cluster separation: V = 39 306, p = 0.0005"'
  why: On the deposited indices the distances between reading and speech grow significantly after training.
    Under the criterion as written the claim is not reproduced. If only a significant change is required,
    the test part holds and the claim is partially reproduced, since the 27.13% is missed either way.
    Raised by the verifier in round 1.
- claim: fig4b-ldi-increase
  question: The claims file's opening comment says of Experiment II that the final sample of 19 is the
    one to analyse. The printed statistics of Figures 2 and 4 for Experiment II are matched exactly by
    the deposited workbook, which holds 21 subjects for reading and speech and 19 for production, and
    not by the 19 alone. Should the file say that the laterality claims are tested on the subjects of
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in list(enumerate(nb['cells']))[a:b]:
    print(f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
python $TMPDIR/show.py entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb 0 29
```

```
=== 0 markdown None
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
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb 29 72
```

```
=== 29 markdown None
## exp1-accuracy-interaction

> In Experiment I comprehension accuracy shows a Group x Language interaction. The advanced group is more accurate than the basic group in Ln, and the groups do not differ in L1.

=== 30 code ['claim:exp1-accuracy-interaction']
samples = {"final sample": final["I"], "final sample with comprehension LIs": [s for s in final["I"] if s != "sub-07"],
           "final sample without sub-26": [s for s in final["I"] if s != "sub-26"], "all with events": list(people["I"].index)}
for blank in (True, False):
    for name, who in samples.items():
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
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb 72 120
```

```
=== 72 markdown None
## fig4a-d-reading-speech-production

> In Experiment I the proficiency-related change in hemispheric dominance (Cohen's d of the lateralized dissociation index) is large in reading, medium in speech comprehension and small in verbal production.

=== 73 code ['claim:fig4a-d-reading-speech-production']
def d_claim(how, e, show):
    rows = {}
    for m in lat.MODALITIES:
        q = points[how][e][points[how][e].modality == m]
        first, second = lat.LEVELS[e]
        if e == "I":
            x, y = q[q.level == first].ldi, q[q.level == second].ldi
            rows[m] = {"(a) medians / pooled SD": (y.median() - x.median()) / lat.pooled_sd(x, y),
                       "(b) means / pooled SD": (y.mean() - x.mean()) / lat.pooled_sd(x, y)}
        else:
            pair = q.pivot(index="subject", columns="level", values="ldi").dropna()
            d = pair[second] - pair[first]
            rows[m] = {"(a) SD of changes": d.mean() / d.std(), "(b) pooled SD": d.mean() / lat.pooled_sd(pair[first], pair[second]),
                       "(c) SD before": d.mean() / pair[first].std()}
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 358,520p attempts/gurunandan-2020-01.yaml
```

```
of both datasets says they "were excluded from analyses and figures".
  - The ANOVA-type statistic of reading (b) is the two-sample form of Brunner, Dette and Munk, run on
    values and on ranks. The paper does not name it.
- claim: fig5ia-comprehension-production-dissociate
  outcome: partially_reproduced
  notebook: reproduce_gurunandan_2020.ipynb
  output: claim:fig5ia-comprehension-production-dissociate
  measured: 5702.1
  notes: 'The index is higher in the advanced group and distances are larger (p = 1.5e-10 over all pairs),
    but the increase is 5702% or 2038%, not 1042%. The angle in the basic group is only 2 to 5 degrees,
    so the percentage is unstable: across selections it runs from 606% to 7280%.'
  deviations:
  - The LIs are those the authors deposited. They were not recomputed from the images.
  - The paper mentions no exclusion of outliers. LIs marked yellow are left out, because derivatives/README
    of both datasets says they "were excluded from analyses and figures".
  - How the ellipse is estimated is open. The robust fit is a multivariate t with 5 degrees of freedom,
    computed as MASS cov.trob does by default (stop at a weight change below 0.01), the routine behind
    ggplot2's stat_ellipse. The sample covariance and the fully converged fit are shown beside it.
- claim: fig5ib-comprehension-production-dissociate
  outcome: partially_reproduced
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,900p attempts/gurunandan-2020-01.yaml
```

```
output: finding-participants
  about: data
- kind: metadata_error
  statement: Demographics differ from the paper. In ds003545 all ages are 16 or 17 (final sample mean
    16.2, paper 17.2). In ds003542 the 15 advanced subjects are 10 F and 5 M (paper 8 and 7), and participants.json
    gives their course level as C2 (paper C1).
  severity: minor
  datasets:
  - openneuro-ds003542
  - openneuro-ds003545
  notebook: reproduce_gurunandan_2020.ipynb
  output: finding-participants
- kind: methods_unavailable
  statement: Questions for the authors. (1) Were LIs beyond 2 SD left out of all tests, as the datasets'
    README says and the paper does not, and by which rule for the speech values of sub-22 and sub-10?
    (2) Which test is the one-way MANOVA with fractional degrees of freedom? The printed F values are
    those of a rank-based ANOVA-type statistic. (3) How were the ellipses of the joint distribution difference
    fitted? The sign of the change in Experiment II depends on the estimator, and whether its size matches
    depends on when the robust fit stops. (4) What is the divisor of Cohen's d in Figure 4, and is d taken
    on the signed index? (5) Which subjects and values gave W = 1998.5 for reading against speech in Experiment
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/outs.py <<'E'
import json,sys
nb=json.load(open('executed/gurunandan-2020/reproduce_gurunandan_2020.ipynb'))
for i in map(int,sys.argv[1:]):
    print('\n###',i)
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text',[]))[:6000])
E
python $TMPDIR/outs.py 9 10 15 20 26 37 40 67 86 104; cat executed/gurunandan-2020/result.json | head -40; grep -n "reviewed\|findings" schema*/*attempt* -r | head -40
```

```
### 9
participant_id  sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12  sub-13  sub-14  sub-15  sub-16  sub-17  sub-18  sub-19  sub-20  sub-21  sub-22  sub-23  sub-24
Ln_ses-01           51      60      58      51      37      55      72      74      55      40      58      54      72      65      37      75      40      42      58      55      62      75      75      63
Ln_ses-02           58      72      66      58      45      60      85      77      74      58      62      57      85      72      45      69      46      46      46      46      46      46      46      46

Ln_ses-02 of sub-17 to sub-24: [46, 46, 46, 46, 46, 46, 46, 46] ; Ln_ses-01 of the same subjects: [40, 42, 58, 55, 62, 75, 75, 63]
Longest run of one value in Ln_ses-01 is 2 subjects
Longest run of one value in Ln_ses-02 is 8 subjects
Mean change, sub-01 to sub-16: 8.0625 ; sub-17 to sub-24: -12.75


### 10
Experiment I, _bold.nii.gz: subjects with fewer than 10 files: {'sub-08': 4, 'sub-29': 4, 'sub-34': 2}
Experiment I, _events.tsv: subjects with fewer than 10 files: {'sub-08': 4, 'sub-29': 4, 'sub-32': 4, 'sub-34': 0}
Experiment II, _bold.nii.gz: subjects with fewer than 16 files: {'sub-15': 14, 'sub-17': 12, 'sub-21': 13, 'sub-23': 14, 'sub-24': 8}
Experiment II, _events.tsv: subjects with fewer than 16 files: {'sub-24': 0}

Experiment II, images missing for subjects who have LIs: ['sub-17 ses-01 compLn run-1', 'sub-17 ses-01 compLn run-2', 'sub-17 ses-01 prodLn run-1', 'sub-17 ses-01 prodLn run-2', 'sub-21 ses-01 compLn run-1', 'sub-21 ses-01 compLn run-2', 'sub-21 ses-01 prodLn run-1', 'sub-23 ses-01 compL1 run-1', 'sub-23 ses-01 compL1 run-2', 'sub-15 ses-01 compLn run-1', 'sub-15 ses-01 compLn run-2']

Experiment I, content of sub-16 compL1 run-3 events: b'onset\tduration\ttrial_type\tcorrect\r\n'
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "round: 2" attempts/*.yaml | head -3; f=$(grep -ln "round: 2" attempts/*.yaml | head -1); grep -n -A60 "round: 2" $f | head -90; grep -n -B3 -A10 "38 or\|review of the\|  findings:" $f | tail -30; git status --short; python - <<'E'
import re
t=open('paper/10.1523-jneurosci.0851-20.2020.txt').read()
for k in ['3840','final experimental group','trimmed']:
    for m in re.finditer(k,t): print(k,'::',t[max(0,m.start()-500):m.end()+400].replace('\n',' '),'\n')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; git status --short | head; sed -n 425,508p schema/attempt*.json 2>/dev/null || ls -d schema*; timeout 20 grep -n "claims_changed\|reviewed:" -m3 attempts/tingley-2021-01.yaml
```

```
Thu Dec 31 15:32:55 UTC 2026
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
schemas
496:  reviewed: >-
906:  reviewed: >-
```

**Agent calls Bash**

```bash
timeout 40 grep -lE "^  findings:" attempts/*.yaml | head -4; timeout 20 python - <<'E'
import re
t=open('paper/10.1523-jneurosci.0851-20.2020.txt').read()
for k in ['1998.5','final experimental group','Trio']:
    for m in re.finditer(k,t): print(k,'::',t[max(0,m.start()-700):m.end()+500].replace('\n',' '),'\n')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
timeout 60 python $TMPDIR/outs.py 12 14 16 43 95 107; timeout 20 python - <<'E'
import urllib.request,sys
sys.path.insert(0,'entries/gurunandan-2020')
try:
    import laterality as l
    for e,d in l.EXPERIMENTS.items():
        f=l.list_files(d); n=[x for x in f.index if x.startswith('derivatives') and 'README' in x]
        print(n)
        for x in n: print(repr(l.read_bytes(f,x)))
except Exception as x: print(repr(x))
E
```

```
### 12
Experiment I: comprehension events columns ['onset', 'duration', 'trial_type', 'correct']; production events columns ['onset', 'duration', 'trial_type']
  files that could hold behaviour (beh, scores, audio): []
  participants.tsv columns: ['age', 'sex', 'group', 'L1', 'Ln']

Experiment II: comprehension events columns ['onset', 'duration', 'trial_type', 'correct']; production events columns ['onset', 'duration', 'trial_type']
  files that could hold behaviour (beh, scores, audio): []
  participants.tsv columns: ['age', 'sex', 'scanner_model', 'L1_ses-01', 'L1_ses-02', 'Ln_ses-01', 'Ln_ses-02']


### 14
Experiment II age: {16: 17, 17: 7} mean 16.29 ; final sample 16.21 (0.42) (paper 17.2 (0.6))
Experiment I, final sample, sex by group: {('advanced', 'F'): 10, ('advanced', 'M'): 5, ('basic', 'F'): 7, ('basic', 'M'): 7} (paper: basic 7 F 7 M, advanced 8 F 7 M)
Experiment I, final sample, age by group: {'advanced': {'mean': 44.13, 'std': 10.36}, 'basic': {'mean': 41.93, 'std': 10.1}} (paper 42.9 (10.1), 44.5 (10.5))
Columns that could mark the final sample: []

participants.json, group: {'Basic': 'participants in Basque classes corresponding to a CEFR A2 level', 'Advanced': 'participants in Basque classes corresponding to a CEFR C2 level'} (paper: A2 and C1)


### 16
[... 76 more lines not kept]
```

**Agent**

The clock is fine: 15:33, with a hard stop at 19:15. Next I'll check the record schema and an example round-2 block, then make the edits.

**Agent calls Bash**

```bash
ls schemas; f=$(ls schemas/*attempt* | head -1); sed -n 440,595p $f; timeout 20 sed -n "$(grep -n '^  findings:' attempts/allen-2026-01.yaml | tail -1 | cut -d: -f1),+14p" attempts/allen-2026-01.yaml; n=$(grep -n '^- date' attempts/allen-2026-01.yaml | tail -1 | cut -d: -f1); sed -n "$n,$((n+22))p" attempts/allen-2026-01.yaml; ls tools; which uv
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
                  "type": "boolean"
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb'
raw=open(P).read(); nb=json.loads(raw)
dump=lambda: json.dumps(nb,indent=1,ensure_ascii=False)+"\n"
print("round trip identical:", dump()==raw)
def rep(i,old,new):
    s=''.join(nb['cells'][i]['source']); assert s.count(old)==1,(i,old,s.count(old))
    nb['cells'][i]['source']=s.replace(old,new).splitlines(keepends=True)
def add(i,new): 
    s=''.join(nb['cells'][i]['source']); nb['cells'][i]['source']=(s.rstrip("\n")+"\n"+new.strip("\n")).splitlines(keepends=True)

rep(1,"import struct\nimport warnings","import struct\nimport time\nimport warnings")
rep(1,'warnings.filterwarnings("ignore"','started = time.time()\nwarnings.filterwarnings("ignore"')
# 9: critical finding, everything it states
add(9,'''
# The paper's 19 are taken as the subjects with production LI rows. Table 1 prints 58.00 before and 62.89 after for them.
who = set(deposited["II"][deposited["II"].modality == "Production"].subject)
sample = table[table.participant_id.isin(who)]
for name, q in {"the 19": sample, "the 19 without sub-17 to sub-24": sample[sample.participant_id < "sub-17"]}.items():
    print(f"{name} (n {len(q)}): mean before {q['Ln_ses-01'].mean():.2f}, after {q['Ln_ses-02'].mean():.2f}, paired t test p = "
          f"{stats.ttest_rel(q['Ln_ses-02'], q['Ln_ses-01']).pvalue:.2g}")
kept = sample[sample.participant_id < "sub-17"]["Ln_ses-02"]
print(f"Mean after training that the other {len(sample) - len(kept)} would need for the printed 62.89: "
      f"{(62.89 * len(sample) - kept.sum()) / (len(sample) - len(kept)):.1f}")
''')
rep(11,"for e in files:\n","""for e in files:
    for name in [n for n in files[e].index if n.startswith("derivatives/") and "readme" in n.lower()]:
        print(f"Experiment {e}, {name}:\\n{lat.read_bytes(files[e], name).decode(errors='replace').strip()}\\n")
for e in files:
""")
# 15: every session, not only those with a compL1 run
rep(15,'''sidecars = [n for n in files["II"].index if n.endswith("task-compL1_run-1_bold.json")]
models = pd.Series({n.split("/")[-1][:13]: json.loads(lat.read_bytes(files["II"], n))["ManufacturersModelName"] for n in sidecars})
''','''# One functional image sidecar per session: the first in the file list (sub-23 has no compL1 images in session 1).
sidecars = {n.split("/")[-1][:13]: n for n in sorted(files["II"].index, reverse=True) if n.endswith("_bold.json") and n.startswith("sub-")}
models = pd.Series({k: json.loads(lat.read_bytes(files["II"], n))["ManufacturersModelName"] for k, n in sorted(sidecars.items())})
''')
rep(15,'''print("Subjects scanned on the Prisma:"''','''print("Prisma sessions per subject:", models[models.str.contains("Prisma")].groupby(lambda k: k[:6]).size().to_dict())
print("Subjects scanned on both models:", sorted(s for s, v in models.groupby(lambda k: k[:6]) if v.nunique() > 1))
print("Subjects scanned on the Prisma:"''')
rep(16,"Four other selections are run for every claim, so that\nits dependence on this choice is visible.","Four other selections are run for each of the 23 claims\non the LIs, so that its dependence on this choice is visible. The proficiency, matching and accuracy claims use no LIs.")
s=''.join(nb['cells'][16]['source']); a=s.index("In Experiment I, `marked+rule`")
nb['cells'][16]['source']=(s[:a]+'''In Experiment I the authors probably left out sub-25's unmarked value too: only without it do the tests of
Figure 4A across modalities and in reading, and the basic group's F of Figure 5, equal the printed ones. Both
`marked+rule` and `rule` leave it out and give the same values there, so these numbers cannot tell the two
apart. They differ on the marked speech values of sub-10 and sub-22, which are within 2 SD. Every claim has the
same outcome under `marked+rule` as under `marked`. Under `rule` fig2a-modality-differences is reproduced, and
the others are unchanged. In Experiment II the three selections are the same.''').splitlines(keepends=True)
rep(20,'''print(f"{name}: basic''','''print("Without an Ln score:", {g: v.index[v.Ln.isna()].tolist() for g, v in q.groupby("group")})
    print(f"{name}: basic''')
rep(21,"Two basic subjects have no score.","Two basic subjects of the final sample (sub-26 and sub-27) have no score.")
rep(38,"The remaining selections give 0.053 to 0.096.","The remaining selections give 0.053 to 0.096. The printed statistics cannot tell whether the authors used `marked+rule` (partially reproduced) or `rule` (reproduced), and neither gives the printed W of 1998.5 (1741.5 and 1827.5).")
rep(41,"the values the paper prints.","the values the paper prints. With the 78 reading and 80 speech values of the workbook, W = 3840 has p = 0.0123, which is the printed 0.012.")
rep(67,'''print("\\n(b) with sub-25's unmarked value also out (marked+rule):")
print(ldi_tests("marked+rule", "I", "absolute").to_string())''','''for how in ("marked+rule", "rule"):
    print(f"\\n(b) with sub-25's unmarked value also out ({how}):")
    print(ldi_tests(how, "I", "absolute").to_string())''')
rep(68,"With sub-25's unmarked outlier also out, W is","With sub-25's unmarked outlier also out (`marked+rule` or `rule`), W is")
rep(86,'''print("\\nWith sub-25's unmarked value also out (marked+rule):")
print(joint_tests("marked+rule", "I", "comprehension-production").to_string())''','''for how in ("marked+rule", "rule"):
    print(f"\\nWith sub-25's unmarked value also out ({how}):")
    print(joint_tests(how, "I", "comprehension-production").to_string())''')
rep(105,"The median distance is slightly larger in the advanced group, so only the index shows convergence.","The centroids are closer in the advanced group (0.104 against 0.229), but the median distance between points is slightly larger, so the distances between points do not show convergence.")
rep(109,'every point lies inside the axes.")','every point lies inside the axes.")\nprint(f"Time from the loading cell to here: {time.time() - started:.0f} s")')
rep(110,"ds003545 lacks images of one session for four subjects who have LIs.","ds003545 lacks some session 1 runs (2 to 4) of four subjects who have LIs.")
rep(110,"- LIs marked as outliers are left out, as the datasets' README says the authors did. The paper does not\n  mention it.","- LIs marked as outliers are left out, as the datasets' README says the authors did. The paper does not\n  mention it. The 23 claims on the LIs are run under five selections.")
open(P,'w').write(dump())
E
python $TMPDIR/edit.py && git diff --stat && grep -n "add_argument\|venv\|cache" tools/run_entry.py tools/entry.py | head -30
(time timeout 900 python tools/entry.py all entries/gurunandan-2020) 2>&1 | tail -30; date -u
```

```
round trip identical: True
 .../reproduce_gurunandan_2020.ipynb                | 64 +++++++++++++++-------
 1 file changed, 44 insertions(+), 20 deletions(-)
tools/entry.py:121:@functools.cache
tools/entry.py:132:@functools.cache
tools/entry.py:140:@functools.cache
tools/entry.py:609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
tools/entry.py:645:    venv = (output_dir / ".venv").resolve()
tools/entry.py:646:    python = venv / "bin" / "python"
tools/entry.py:650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
tools/entry.py:653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
tools/entry.py:667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
tools/entry.py:735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
tools/entry.py:736:    parser.add_argument("entry", type=Path, nargs="+",
tools/entry.py:738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
tools/entry.py:739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
tools/entry.py:740:    parser.add_argument("--max-minutes", type=float, default=60,
tools/entry.py:742:    parser.add_argument("--fresh", action="store_true",
tools/entry.py:744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
tools/entry.py:746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
[... 8 more lines not kept]
```

**Agent**

The notebook runs clean in 25 s. Next I'll check the changed outputs against the text, and confirm every other output is unchanged from the previous run.

**Agent calls Bash**

```bash
timeout 60 python $TMPDIR/outs.py 9 11 15 20 67 86 109; timeout 30 python - <<'E'
import json
s=json.load(open('executed/gurunandan-2020/reproduce_gurunandan_2020.ipynb'))
print([ (i,o['ename']) for i,c in enumerate(s['cells']) for o in c.get('outputs',[]) if o['output_type']=='error'])
c=json.load(open('entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb'))
print(''.join(c['cells'][16]['source']))
E
```

```
### 9
participant_id  sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12  sub-13  sub-14  sub-15  sub-16  sub-17  sub-18  sub-19  sub-20  sub-21  sub-22  sub-23  sub-24
Ln_ses-01           51      60      58      51      37      55      72      74      55      40      58      54      72      65      37      75      40      42      58      55      62      75      75      63
Ln_ses-02           58      72      66      58      45      60      85      77      74      58      62      57      85      72      45      69      46      46      46      46      46      46      46      46

Ln_ses-02 of sub-17 to sub-24: [46, 46, 46, 46, 46, 46, 46, 46] ; Ln_ses-01 of the same subjects: [40, 42, 58, 55, 62, 75, 75, 63]
Longest run of one value in Ln_ses-01 is 2 subjects
Longest run of one value in Ln_ses-02 is 8 subjects
Mean change, sub-01 to sub-16: 8.0625 ; sub-17 to sub-24: -12.75
the 19 (n 19): mean before 58.00, after 60.84, paired t test p = 0.32
the 19 without sub-17 to sub-24 (n 14): mean before 58.00, after 66.14, paired t test p = 0.00046
Mean after training that the other 5 would need for the printed 62.89: 53.8


### 11
Experiment I, derivatives/README:
JNeuro_LI_data_experiment1.xlsx contains the laterality index (LI) values for the Experiment-1 results published in Gurunandan et al. (JNeurosci, 2020).

Analysis pipeline used to acquire the laterality indices (see Gurunandan et al. 2020 for further details):

[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import re,yaml
P='attempts/gurunandan-2020-01.yaml'
t=open(P).read()
def norm(s): return r'\s+'.join(map(re.escape,s.split()))
def rep(old,new,n=1):
    global t
    m=re.findall(norm(old),t); assert len(m)==n,(old,len(m))
    t=re.sub(norm(old),lambda _:new,t)
rep("The printed 1998.5 for reading against speech is not matched by any selection (1741.5 to 1895.5).",
    "The printed 1998.5 for reading against speech is not matched by any selection (1741.5 to\n    1895.5), and the printed statistics cannot tell whether the marks with the rule added (partial) or the\n    rule alone (reproduced) was used.")
rep("so only the index shows convergence. With every value kept","so the distances between points do not show convergence, though the centroids are closer (0.104\n    against 0.229). With every value kept")
rep("729.5 and 3840, the values the paper prints.","729.5 and 3840, the values the paper prints. For reading against speech\n    p is 0.0123, as printed (0.012), with the 78 and 80 values of the workbook.")
rep("With sub-25's unmarked outlier also out, W is 584.5".replace("sub-25's","sub-25''s"),"With sub-25''s\n    unmarked outlier also out, by either selection that applies the 2 SD rule, W is 584.5")
rep("Without the eight it is.","Without the eight it is (58.00 to 66.14, p =\n    0.00046). For the printed 62.89 the five affected subjects of the 19 would need a mean of 53.8, so the\n    deposited values cannot be the ones behind Table 1. The tests are also in the cell tagged claim:exp2-ln-proficiency.")
rep("the image sidecars say. about: paper","the image\n    sidecars say (22 Prisma sessions, two for each).\n  about: paper\n  notebook: reproduce_gurunandan_2020.ipynb\n  output: finding-scanner")
rep("The outcome no longer depends on the selection.","The outcome no longer depends on the selection. In this entry the agreement and the outcome are\n      those of round 1, before the change; round 2 reviewed the changed outcome.")
d=yaml.safe_load(t)
base="I agree with all 32 outcomes."
yellow=" Assumption, yellow-marked LIs are left out. Reasonable, yes. In Experiment II this returns the printed W and V exactly (cells 40, 70)."
final=" The claims file says the final sample of 19 is the one to analyse. The printed Experiment II statistics are returned by all deposited subjects, not by the 19. This outcome would change under `final`."
R={
'exp1-ln-proficiency':(" The deviation \"Two of the 14 basic subjects (sub-26, sub-27) have no score\" is not supported by the outputs. Cell 20 prints only \"n 12 of 14\". The subject names are not printed.","Cell 20 now prints the subjects without a score, sub-26 and sub-27 in the final sample. No change of outcome."),
'exp2-ln-proficiency':(" The attribution to the deposited column is well supported (section 4).","Cell 9 now also prints the means and tests behind the finding on the column. No change of outcome."),
'fig2a-modality-differences':(" It is the outcome most open to the choice of selection. The evidence cannot separate `marked+rule` (partially reproduced) from `rule` (reproduced; p = 0.036 and 0.038). Neither returns the printed W of 1998.5: they give 1741.5 and 1827.5. Cell 38 already discloses the `rule` result. Only cell 16 needs correcting, and the outcome stands."+yellow,"Cell 16 is corrected and says that the printed values cannot tell the two selections apart. The conclusion and the notes say so too. No change of outcome."),
'fig2b-modality-differences':(" With the deposited 78 and 80 values, W = 3840 gives p = 0.0123 (cell 40), which matches the printed 0.012. Block MODTEST of the claims file says the printed p follows from neither test, which assumed 76 values per modality. No effect on an outcome.","The match of p is added to the conclusion and the notes, and the statement in block MODTEST is put to a reader in questions/gurunandan-2020.yaml. No change of outcome."),
'fig2a-comprehension-variable-production-left':(" It has the same outcome under all five selections (cell 43). Its flag is justified only by the alternative way of comparing SDs, which its note explains."+yellow,"No change."),
'fig2b-comprehension-variable-production-left':(yellow+final,"The sample to use is already asked of a reader in questions/gurunandan-2020.yaml, under fig4b-ldi-increase, which names this claim. No change of outcome."),
'fig3b-l1-ln-correlation-reverses':(yellow,"No change."),
'fig3a-q-reading-speech-production':(yellow,"No change."),
'fig3b-q-reading-speech-production':(yellow+final,"The sample to use is already asked of a reader in questions/gurunandan-2020.yaml, under fig4b-ldi-increase, which names this claim. No change of outcome."),
'fig4a-ldi-increase':(" The statement in cell 16 that `marked+rule` is probably what the authors used does not follow, because `rule` also drops sub-25. By my recomputation `rule` gives the same W (584.5, 41, 88, 53.5). My round-1 point B4 made the same error."+yellow,"Cell 16 is corrected, and cell 67 now prints the full table under `rule` beside `marked+rule`; the W are the same. No change of outcome."),
'fig4b-ldi-increase':(yellow+final,"The question to a reader is in questions/gurunandan-2020.yaml, which the verifier was not given. No change of outcome."),
'fig5ia-comprehension-production-differ':(" By my recomputation `rule` gives the same F (11.73) as `marked+rule`. Cells 67 and 86 print identical p-values for the two selections.","Cell 86 now prints the full table under `rule` too; F is 11.73 in both. No change of outcome."),
'fig5ib-comprehension-production-dissociate':(" My separate SVD version of the cov.trob algorithm gives index values 0.1975 and 0.2752, a rise of 39.3%, as in cell 95. That is outside 42.64 to 52.12. The criterion names \"the default of common plotting software\", so using the default stopping rule is reasonable. The converged fit (43.62%) would pass. The conclusion says so. One entry could mislead: the round-1 entry shows agrees true with outcome reproduced, while the outcome is now partially reproduced.","The response of the round-1 entry now says that its agreement is with the earlier outcome. No change of outcome."),
'fig5iia-reading-speech-converge':(" The assumptions, yellow-marked LIs left out and the robust ellipse with the default stopping rule, are reasonable. The sentence \"so only the index shows convergence\" is not supported. The centroids also come closer, from 0.229 to 0.104 (cell 104). \"The distances between points do not show convergence\" would be right.","The conclusion and the notes are corrected as suggested and give the distances between the centroids. No change of outcome."),
'fig5iib-reading-speech-converge':(" The claims file requires a \"significant fall in cluster separation\". The paper says only \"post-training change\", beside \"converged further\". If only significance were required, the outcome would be partially reproduced (cell 107).","The question to a reader is in questions/gurunandan-2020.yaml, which the verifier was not given. The claim is judged as the claims file has it. No change of outcome."),
}
blocked=" The corrected search in cell 12 still finds nothing."
res=[]
for o in d['outcomes']:
    c=o['claim']; extra,resp=R.pop(c,((blocked if o['outcome']=='blocked' else ''),"No change."))
    res.append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=base+extra,response=resp))
assert not R,R
v=dict(date='2026-12-31',kind='agent',by=d['verifications'][0]['by'],
 reviewed="The full executed notebook of the first revision, the README, the claims file and the attempt record (round 2). It recomputed the W and V of Figures 2 and 4, the rank-based F of Figure 5I and the joint-distribution percentages from the printed table of LIs, for all five selections. It did not download the dataset or re-run the notebook, and it was not given the questions file. Cell numbers are those of that notebook and are unchanged in the current one. It also found that cell 16 and the README said the five selections were run for every claim, when they are run for the 23 LI claims, that cell 110 overstated the images missing from ds003545, that 21 and not 22 Prisma sessions were counted, and that the derivatives README and the run time were not printed. All are corrected. Its report is transcripts/gurunandan-2020/verifier-2-report.md.",
 results=res,
 findings=[dict(finding=1,agrees=True,
  reason="The named cell, cell 9, shows 46 for all eight subjects from sub-17 to sub-24, with scores before training from 40 to 75. The means (58.00, and 60.84 against 62.89 in the paper) and the significance with and without the eight are in cell 26, not cell 9. All are correct. The finding should also point to cell 26. If the paper's 62.89 is the mean of these 19, the five affected subjects must average about 53.8 after training, not 46. The deposited values therefore cannot be the ones behind Table 1. I agree with critical. The repeated value is visible to someone who reads the column. However, no output or note from the files flags it, the values are plausible scores, and a paired test runs normally and gives the wrong answer on a main result.",
  response="Severity kept. Cell 9 now prints the means, the tests with and without the eight, and the mean of 53.8, so it shows the whole statement. The statement also points to the cell tagged claim:exp2-ln-proficiency (cell 26).")])
t=t.rstrip("\n")+"\n"+yaml.safe_dump([v],sort_keys=False,allow_unicode=True,width=100)
yaml.safe_load(t); open(P,'w').write(t)

Q='questions/gurunandan-2020.yaml'
q=dict(claim='fig2b-modality-differences',
 question="Block MODTEST says that the printed p of reading against speech follows from neither test, because a rank-sum W of 3840 with 76 values per modality has p of about 0.0005, not 0.012. That assumes 19 subjects with complete values. The deposited workbook has 78 reading and 80 speech values once the marked outliers are left out, and with those numbers W = 3840 has p = 0.0123, the printed value. Should the block say that the printed W and p of Experiment II agree under the rank-sum reading when the numbers of values are not fixed at 76?",
 passage="Results, Lateralization in comprehension and production, paragraph 1, \"Reading and speech comprehension also differed significantly (Experiment I: W = 1998.5, p = 0.021; Experiment II: W = 3840, p = 0.012)\"",
 why="No outcome changes, since the claim is reproduced under both readings. The block's remark suggests a disagreement within the paper that the deposited numbers of values remove. In Experiment I the printed W and p likewise agree for 56 and 57 values, though not for 58. Raised by the verifier in round 2.")
s=open(Q).read().rstrip("\n")+"\n"+yaml.safe_dump([q],sort_keys=False,allow_unicode=True,width=100)
yaml.safe_load(s); open(Q,'w').write(s)

E='entries/gurunandan-2020/README.md'; s=open(E).read()
for a,b in [("the notebook gives every claim's outcome and values under five selections.","the notebook gives the outcome and values of each of the 23 claims\non these indices under five selections."),("It takes under a minute.","It takes under a minute, and prints its own time.")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(E,'w').write(s)
E
cat > $TMPDIR/chk.py <<'E'
import json,re,yaml
d=yaml.safe_load(open('attempts/gurunandan-2020-01.yaml'))
nb=json.load(open('executed/gurunandan-2020/reproduce_gurunandan_2020.ipynb')); C=nb['cells']
rd=open('entries/gurunandan-2020/README.md').read(); summ=''.join(C[110]['source'])
bad=0;n=0;sel=0
for o in d['outcomes']:
    c=o['claim'];out=o['outcome'];w=out.replace('_',' ')
    if f"| {c} | {w}" not in summ or f"| {c} | {w.capitalize()}" not in rd: print('table',c);bad+=1
    if out=='blocked': continue
    i=next(i for i,x in enumerate(C) if 'claim:'+c in x['metadata'].get('tags',[]))
    if f"**Result: {w}.**" not in ''.join(C[i+1]['source']): print('conclusion',c);bad+=1
    text=''.join(''.join(k.get('text',[])) for k in C[i]['outputs'])
    m=re.search(r'^marked\s+(\w+_?reproduced|reproduced)',text,re.M); sel+=bool(m)
    got=m.group(1) if m else re.search(r'\b(not_reproduced|partially_reproduced|reproduced)\b',text).group(1)
    if got!=out: print('output',c,got,out);bad+=1
    n+=1
    for how in ('rule','marked+rule'):
        r=re.search(rf'^{re.escape(how)}\s+(\w*reproduced)',text,re.M)
        if r and r.group(1)!=out: print('differs under',how,c,r.group(1))
    # numbers of the conclusion that no output of the notebook prints
    allout=' '.join(''.join(k.get('text',[])) for x in C if x['cell_type']=='code' for k in x['outputs'])
    vals=[float(v) for v in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',allout)]
    for v in re.findall(r'(?<![\w-])\d+\.\d+(?:e-\d+)?',''.join(C[i+1]['source'])):
        x=float(v); dec=len(v.split('e')[0].split('.')[1]); tol=(0.5000001*10**-dec)*(10**int(v.split('e')[1]) if 'e' in v else 1)
        if not any(abs(abs(y)-x)<=tol for y in vals): print('unprinted number',c,v)
print(n,'tested claims;',sel,'with selections; problems',bad)
E
python $TMPDIR/rec.py && sed -n 380,384p attempts/gurunandan-2020-01.yaml
(timeout 300 python tools/entry.py all entries/gurunandan-2020 2>&1 | tail -8)
timeout 60 python $TMPDIR/chk.py; git diff attempts questions entries/gurunandan-2020/README.md | head -230
```

```
notebook: reproduce_gurunandan_2020.ipynb
  output: claim:fig5ib-comprehension-production-dissociate
  measured: 39.34
  assumed: true
  notes: 'With the robust ellipse, reading (b), the index rises by 39.34%, outside the tolerance of 47.38%
Installed kernelspec registry-gurunandan-2020 in executed/gurunandan-2020/.venv/share/jupyter/kernels/registry-gurunandan-2020
0 error(s)
pass  reproduce_gurunandan_2020.ipynb  (22 s)
differs under rule fig2a-modality-differences reproduced
unprinted number fig5iia-reading-speech-converge 87.27
unprinted number fig5iib-reading-speech-converge 27.13
unprinted number fig5iib-reading-speech-converge 27.13
28 tested claims; 23 with selections; problems 0
diff --git a/attempts/gurunandan-2020-01.yaml b/attempts/gurunandan-2020-01.yaml
index b2a72506..4743b254 100644
--- a/attempts/gurunandan-2020-01.yaml
+++ b/attempts/gurunandan-2020-01.yaml
@@ -135,7 +135,8 @@ outcomes:
     printed W (421 for reading and 824 for speech against production) are close to the rank-sum values
     found here with the two labels exchanged (787 for reading, 413.5 for speech), and so are the printed
[... 223 more lines not kept]
```

**Agent**

All 28 tested outcomes match the printed ones. The only conclusion numbers no cell prints are the paper's own targets, 87.27 and 27.13. One last hygiene check.

**Agent calls Bash**

```bash
date -u; git diff -U0 | grep '^+' | grep -n "—\|\brather\b"; git status --short -uno; timeout 60 python tools/entry.py check entries/gurunandan-2020; timeout 60 python - <<'E'
import json,yaml,subprocess
s=json.load(open('schemas/attempt.schema.json')); d=yaml.safe_load(open('attempts/gurunandan-2020-01.yaml'))
try:
    import jsonschema; jsonschema.validate(d,s); print('schema ok')
except ImportError: print('no jsonschema')
old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/gurunandan-2020-01.yaml']))
print('outcomes unchanged',[(o['claim'],o['outcome'],o.get('measured')) for o in d['outcomes']]==[(o['claim'],o['outcome'],o.get('measured')) for o in old['outcomes']])
print('findings order/severity',[(f['kind'],f.get('severity')) for f in d['findings']]==[(f['kind'],f.get('severity')) for f in old['findings']], len(d['findings']))
print([len(v['results']) for v in d['verifications']], len(yaml.safe_load(open('questions/gurunandan-2020.yaml'))['questions']))
E
```

```
Thu Dec 31 15:36:07 UTC 2026
 M attempts/gurunandan-2020-01.yaml
 M entries/gurunandan-2020/README.md
 M entries/gurunandan-2020/reproduce_gurunandan_2020.ipynb
 M questions/gurunandan-2020.yaml
0 error(s)
schema ok
outcomes unchanged True
findings order/severity True 13
[32, 32] 3
```

**Agent**

**Round 2 revision of `gurunandan-2020-01`**

**Outcomes:** none changed and none are proposed for change. The verifier agreed with all 32: 17 reproduced, 7 partially reproduced, 4 not reproduced and 4 blocked. It also agreed that finding 1 (`Ln_ses-02` in ds003545) is `critical`, so that rating stays. A third verification round is not needed.

**Corrected text**
- **Selection used in Experiment I (cell 16):** the notebook no longer says `marked+rule` is probably what the authors used. `rule` gives the same Figure 4A W and Figure 5 F, so the printed values cannot tell the two apart. The `fig2a-modality-differences` conclusion and notes now say this too.
- **Five selections:** the notebook and README now say these are run for the 23 laterality claims, not for every claim.
- **Missing images:** the summary now says ds003545 lacks some session 1 runs of four subjects.
- **`fig5iia-reading-speech-converge`:** the distances between points do not show convergence, but the group centroids are closer (0.104 against 0.229).
- **`fig2b-modality-differences`:** the text now notes that the printed p for reading against speech is matched as well (0.0123 against 0.012).
- **`fig5ib-comprehension-production-dissociate`, round 1 entry:** it now says the agreement recorded there was with the earlier outcome.

**Added output**
- **Critical finding (cell 9):** the cell now shows everything the finding states. It also shows that the five affected subjects would need a mean of 53.8 after training to give the printed 62.89.
- **Scanner:** every session is now checked. There are 22 Prisma sessions, two for each of 11 subjects, so "both sessions" holds. The finding now names its cell.
- **Smaller additions:** the notebook prints the `derivatives/README` text, the subjects without an Ln score, the `rule` tables for Figures 4A and 5I, and the run time.

**Question for a reader:** I added one, on the claims file's remark that the printed p for reading against speech in Experiment II follows from neither test. It affects no outcome. The two questions from round 1 are still open.

**Checks:** the entry re-ran cleanly in 22 s with 0 errors. Each tested outcome matches the notebook's output, its conclusion, the summary and the README. Round 2 is recorded for all 32 claims and the critical finding.

**Not done:** the laterality indices were not recomputed from the images, as before. One of my shell commands hung for an hour, but it changed nothing and cost no analysis.

## End of run

28 turns, 64 minutes, $1.77 at API prices, result: success.
