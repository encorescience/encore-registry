# willmore-2010 · author-revise-2 · run 51858048194

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/willmore-2010 transcripts/willmore-2010 paper | head -80; cat transcripts/willmore-2010/verifier-2-report.md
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

```
Fri Dec 25 22:38:59 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/willmore-2010-01.yaml; cat transcripts/willmore-2010/author-revise-1-report.md; ls -la executed/willmore-2010 questions/willmore* ; cat questions/willmore-2010.yaml
```

```
Exit code 1
schema_version: 3
id: willmore-2010-01
datasets:
- archive: crcns
  id: v2-1
  version: unversioned
  relation: primary
paper: doi:10.1523/jneurosci.4099-09.2010
date: 2026-12-25
entry: willmore-2010
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/willmore-2010; python3 - <<'E'
import json
n=json.load(open('reproduce_willmore_2010.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n=== {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
E
```

**Agent calls Bash**

```bash
cd entries/willmore-2010; cat README.md entry.yaml; cat strf.py measures.py
```

```
<persisted-output>
Output too large (69.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c272fca3-c0fb-427f-9304-5a5f2aa1daf1/tool-results/bsdwgnu9p.txt

Preview (first 2KB):
=== 0 markdown id=52e4a74c 
# Reproducing Willmore, Prenger and Gallant (2010) from CRCNS v2-1

**Paper.** Willmore BDB, Prenger RJ, Gallant JL (2010). Neural representation of natural images in visual area V2. *Journal of Neuroscience* 30(6), 2102-2114. [doi:10.1523/jneurosci.4099-09.2010](https://doi.org/10.1523/jneurosci.4099-09.2010). The claims file was written from the version of record (PubMed Central page, no PDF, displayed equations missing).

**Data set.** [CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), streamed from the archive's public bucket. CRCNS data sets have no versions and the paper cites none, so the version is recorded as `unversioned`; the archive's MD5 checksums, printed in the first data check, say which files were read.

**What it holds.** Responses of V2 neurons only. The natural image runs of 96 of them match the paper's V2 sample. The paper's 46 V1 neurons are not in it, so every claim that compares V1 with V2 is blocked.

**From outside the data set.** The nine 3 x 3 mother wavelets of the Berkeley wavelet transform (BWT), from the first author's code (MATLAB File Exchange 19860, version 1.1.0). The metadata of CRCNS pvc-4 are read once, to show that it does not hold the missing V1 neurons.

**The model.** One STRF per neuron: 1458 half-wave rectified wavelet channels at 10 lags, fitted by boosting (`strf.py`). Details the paper leaves open are the readings P1 to P6 of the claims file. The first reading of each is adopted and the others are shown.

**Open readings.** Where a criterion leaves a detail open, it is applied to every reading on its own and all results are printed. If the readings agree, that is the outcome. If they do not, one is adopted for a reason taken from the paper's words, stated at the
[... 3 more lines not kept]
```

```
<persisted-output>
Output too large (48.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c272fca3-c0fb-427f-9304-5a5f2aa1daf1/tool-results/bojonnbq2.txt

Preview (first 2KB):
/bin/bash: line 1: cd: entries/willmore-2010: No such file or directory
# Willmore, Prenger & Gallant (2010) from CRCNS v2-1

Tests the findings of [Willmore et al. (2010)](https://doi.org/10.1523/jneurosci.4099-09.2010) on
[CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), recordings of macaque V2 neurons shown rapid
sequences of natural images. A model of each neuron's tuning, a weighted sum of rectified wavelet
channels, is fitted by boosting to 96 V2 neurons, the paper's V2 count. The paper's 46 V1 neurons are
not in the data set, so the claims that compare the two areas are blocked, except where V2 alone decides the outcome.

| Claim | Outcome |
|---|---|
| strf-prediction-accuracy | Partially reproduced |
| prediction-correlation | Reproduced |
| prediction-no-cluster-difference | Not reproduced |
| table1-bwt-predicts-best | Partially reproduced |
| table1-linear-model | Partially reproduced |
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc attempts/willmore-2010-01.yaml; sed -n 60,330p attempts/willmore-2010-01.yaml
```

```
998 11503 70147 attempts/willmore-2010-01.yaml
  outcome: reproduced
  notebook: reproduce_willmore_2010.ipynb
  output: claim:prediction-correlation
  measured: 0.324
  assumed: true
  notes: The median over 50 V2 neurons is 0.324, and between 0.319 and 0.324 over the five draws. The
    mean is 0.338, just outside the tolerance. On the second reserved tenth the median is 0.168 (96 neurons).
    A correlation of 0.3 over the 590 scored frames has p = 9.8e-14, so the part of the statement on p
    < 1e-7 holds; 36 of 50 neurons reach it on their own.
  deviations:
  - Tested on the 96 V2 neurons alone. The 46 V1 neurons of the paper are not in the data set.
  - Scored on the 50 of 73 neurons whose validation images were all shown at least 10 times (Methods,
    Cross-validation of STRFs); 23 of the 96 have no 60 Hz validation run.
  - Assumed, the first reading of each open detail of the pipeline (P1 to P6 of the claims file). These
    are the central 3 x 3 CRF diameters, ten lags, two contiguous reserved tenths, the stop at the best
    correlation on the first, one fit per neuron, and all lags summed. The notebook shows the others.
  - The paper does not say which tenths are reserved. They are drawn with the seed of strf-prediction-accuracy,
    as all claims share the fits. The last two tenths were used first, and this was changed to the seeded
    draw after results had been seen; the last tenths are shown as a variant.
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,620p attempts/willmore-2010-01.yaml
```

```
- The paper does not say which tenths are reserved. They are drawn with the seed of strf-prediction-accuracy,
    as all claims share the fits. The last two tenths were used first, and this was changed to the seeded
    draw after results had been seen; the last tenths are shown as a variant.
  - The null of the test is the uniform distribution, the standard choice, with 1000 samples.
  - Weights are summed over all lags, reading (a) of P6. The peak latency only, reading (b), is shown beside it.
- claim: fig6c-cluster-b-more-suppressed
  outcome: reproduced
  notebook: reproduce_willmore_2010.ipynb
  output: claim:fig6c-cluster-b-more-suppressed
  assumed: true
  seed_sensitive: true
  notes: Median E is 1.00 in A (13 neurons) and 0.31 in B (83); Welch t = 9.45, df = 21, p = 4.5e-09. Over the draws
    p is 4.5e-09, 0.00065, 3.9e-05, 0.035 and 1.2e-06, the fourth being partial. Over the eight readings of
    the classes p is at most 8.2e-06. At the peak latency only p = 2.6e-05 (reproduced, reproduced, partial,
    not, reproduced over the draws). The result is largely built in. The direction is given by the naming of
    A (random divisions renamed in the same way reach p = 5.9e-05 at the smallest of 1000), and the
    clustered vectors contain the suppressive sums. Clusters made from the 13 excitatory classes alone do
    not differ in E (p = 0.48; 0.17, 0.01, 0.014 and 9.3e-05 under the other draws). With random reserved frames, or the whole image as the region, the claim is not reproduced.
  deviations:
  - Tested on the 96 V2 neurons alone. The 46 V1 neurons of the paper are not in the data set.
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 620,2000p attempts/willmore-2010-01.yaml | head -c 28000
```

```
blocked_by: data_missing
  notes: The claim needs the V1 neurons, which are not in the data set. The lab's V1 data set, CRCNS pvc-4,
    was checked. Its natural image recordings are 23 V1 cells at 72 Hz without a repeated 600 image validation
    set, not the paper's sample. The median E in V2 is 0.30 to 0.35 with a positive threshold and 0.48
    to 0.54 with half-squaring, over the readings (paper 0.30 and 0.47).
- claim: table1-logistic-threshold
  outcome: blocked
  blocked_by: data_missing
  notes: The claim needs the V1 neurons, which are not in the data set. The lab's V1 data set, CRCNS pvc-4,
    was checked. Its natural image recordings are 23 V1 cells at 72 Hz without a repeated 600 image validation
    set, not the paper's sample. The median E in V2 is 0.37 to 0.47 with rectified wavelets and -0.07
    to -0.06 without (paper 0.15).
- claim: table1-contrast-normalization
  outcome: blocked
  blocked_by: data_missing
  notes: The claim needs the V1 neurons, which are not in the data set. The lab's V1 data set, CRCNS pvc-4,
    was checked. Its natural image recordings are 23 V1 cells at 72 Hz without a repeated 600 image validation
    set, not the paper's sample. The median E in V2 is 0.35 with the contrast filter and 0.32 with normalized
    contrast (paper 0.28 and 0.38).
- claim: fig8a-no-strength-bias
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/willmore-2010/author-revise-1-report.md; ls -laR executed/willmore-2010 | head -30; ls questions; git status --short | head
```

```
I've worked through every point in the round-1 report. Four outcomes changed, one of them against the verifier's view. The entry passes its checks and ran cleanly with `entry.py all`, and I compared the conclusions with the new outputs. Nothing is committed.

The 33 claims now stand at 6 reproduced, 8 partially reproduced, 7 not reproduced and 12 blocked.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `jackknife-excitation-index` | blocked | not reproduced | V2 alone decides it: the mean is 0.41, 0.41 or 0.35, against 0.186 to 0.314 allowed. It is also outside for every draw of the reserved tenths, for the whole image and at peak latency. |
| `fig4-subclusters` | reproduced | partially reproduced | I now reshuffle the complete sample, as the Methods describe. Only B divides (A has p = 0.309). |
| `fig7-suppression-by-subcluster` | reproduced | partially reproduced | B1 and B2 are tied (0.419 and 0.427, p = 0.92), so B2 is not shown to be strongest. |
| `cluster-a-single-channel` | partially reproduced | not reproduced | The verifier gave "partially", but also objected that I took the more favourable reading. With the first reading it fails under every draw. |

## What I added
- **Readings:** each reading of a cluster or excitation index criterion is now judged separately, for all five draws.
- **Cluster test:** it also calls 38 of 40 simulated single groups "two clusters", so it does not show separate groups.
- **A against B:** the difference in suppression is largely built in. Without the suppressive classes in the clustering, it disappears (p = 0.48).
- **Bimodality:** simulated single groups with the same 12 ties at E = 1 are always rejected too, so this is not evidence for two groups.
- **Other requested outputs:**
  - the excitation index at peak latency
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; python3 - <<'E'
import json,os
n=json.load(open('executed/willmore-2010/reproduce_willmore_2010.ipynb'))
s=json.load(open('entries/willmore-2010/reproduce_willmore_2010.ipynb'))
print(len(n['cells']),len(s['cells']),[i for i,(a,b) in enumerate(zip(n['cells'],s['cells'])) if ''.join(a['source'])!=''.join(b['source'])])
out=''
for i,c in enumerate(n['cells']):
    out+=f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+'\n'
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',''))
        out+='--- out\n'+t+'\n'
open(os.environ['TMPDIR']+'/nb.txt','w').write(out); print(len(out))
E
cat executed/willmore-2010/.clean-run.json executed/willmore-2010/result.json; echo $TMPDIR; cat entries/willmore-2010/entry.yaml
head -c 24000 $TMPDIR/nb.txt
```

```
79 79 []
137321
{
 "entry": "willmore-2010",
 "hash": "436346d2a34b44d85ddbf09962a96f9730d6b9f1918799109111e3a92ec819d6",
 "finished": 1798237402,
 "results": [
  {
   "notebook": "reproduce_willmore_2010.ipynb",
   "ok": true,
   "seconds": 3027,
   "sha256": "cde7807883fbadabcb3206ae98f515c5092911f8e3696d720ec759d24f38e3a8"
  }
 ]
}
{
 "entry": "willmore-2010",
 "python": "3.13",
 "results": [
  {
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/nb.txt | head -c 29000
```

```
trials} for k in names}


def weights(name, c):
    h = fits[c]["h"][name]
    return h[:, :1458] if name == "contrast_filter" else h  # the contrast filter is not a wavelet


def index(name):
    return np.array([strf.excitation_index(weights(name, c)) for c in ids])


frac = np.array([M.explainable_fraction(trials[c]) for c in full])
print("Validation sets with at least 10 presentations of every image:", len(full), "of", len(trials))
print("Explainable fraction of the variance of the mean response, 'cov' and 'corr' (min, median, max):",
      np.percentile(frac[:, 0], [0, 50, 100]).round(2), np.percentile(frac[:, 1], [0, 50, 100]).round(2))
fit = pd.DataFrame({k: dict(empty=sum(not fits[c]["h"][k].any() for c in ids),
                            capped=sum(bool(fits[c]["info"][k].get("capped")) for c in ids),
                            median_steps=np.median([fits[c]["info"][k].get("best", np.nan) for c in ids]),
                            median_nonzero=np.median([(fits[c]["h"][k] != 0).sum() for c in ids])) for k in names}).T
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +53001 $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +82001 $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +111001 $TMPDIR/nb.txt | head -c 29000
```

```
ion  scale  row  column  in_CRF  lag  excitatory  suppressive  sum_exc  sum_sup
  e0017      B1  0.337   0.460  0.632          True            0      2    1       1    True    2          64           51    0.474    0.235
  e0018      B1  0.451   0.593  0.287          True           90      2    1       2   False    2          45           26    0.507    0.192
  e0021      A2  1.000   1.000  0.054         False           90      3    1       3   False    3           5            0    0.018   -0.000
  e0022      B1 -0.161   0.282  0.511         False            0      3    4       5    True    2          32           62    0.276    0.394
  e0024      A2  0.686   0.733  0.377         False          135      2    1       1    True    2          39            7    0.406    0.048
  e0026      B2  0.319   0.067  0.065         False           45      3    4       3    True    4          27           15    0.211    0.112
  e0028      B2  0.387   0.648  0.451          True          135      3    5       3    True    3          62           29    0.645    0.258
  e0029      B2  0.236   0.689    NaN         False           45      2    1       1    True    3         119           86    0.248    0.153
  e0032      B2  0.244   0.789  0.485          True           90      3    1       6   False    3          66           37    0.508    0.286
  e0033      B2  0.558   0.875  0.173          True          135      3    2       5   False    1          54           17    0.186    0.054
  e0034      A1  1.000   1.000  0.139          True           90      3    5       4    True    3           2            0    0.011   -0.000
  e0035      B2  0.103   0.479  0.326          True           90      2    1       2   False    3         173          177    1.175    0.961
  e0037      B2  0.818   0.733  0.229         False          135      3    4       3    True    3          13            1    0.074    0.004
  e0039      B2  0.265   0.500  0.366          True          135      1    0       0   
[... 279 more lines not kept]
```

```
)))
print("Under the five draws, (a), (b), size of A:", [(int(o["dominated"]["a"]), int(o["dominated"]["b"]), o["sizes"]["A1"] + o["sizes"]["A2"]) for o in draws])
print("A1 mean suppression under the five draws:", [M.mean_by_cluster(o)["A1"]["sup"].round(5).tolist() for o in draws])
by_draw("cluster-a-single-channel")
--- out
Neurons of cluster A dominated by one channel: (a) more than half of the excitatory weight 6 of 13; (b) more than twice the next 8 of 13
A1: median E 1.00; mean suppression at 0, 45, 90 degrees [0.0, 0.0, 0.0]; with 45 as the mean of its two orientations [0.0, 0.0, 0.0]
A1 neurons with a suppressive weight on any wavelet: 0 of 7 ; on the constant term: 1
Nonzero wavelet weights per neuron of A: [1, 1, 2, 2, 2, 2, 3, 4, 5, 6, 16, 45, 46] ; median in B: 103.0
Under the five draws, (a), (b), size of A: [(6, 8, 13), (6, 14, 26), (5, 14, 39), (4, 13, 38), (3, 13, 47)]
A1 mean suppression under the five draws: [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.00201, 0.0, 0.0], [0.0, 0.00058, 0.0], [0.08701, 0.12853, 0.08739]]
The criterion applied to each reading alone, five draws of the reserved tenths (R, P, N or yes/no; adopted draw first):
  (a): N N N N N
  (b): P P N N N


=== 49 markdown 
**Result: not reproduced.** One channel holds more than half of the excitatory weight in 6 of 13 neurons, just short of most. This reading, the first of the claims file, is adopted as the plain sense of "dominated by a single channel". By the other reading, more than twice the next channel, 8 of 13 are dominated and the claim would be partially reproduced. The second part fails under both: no neuron of A1 has a suppressive weight on any wavelet, so there is no suppression to be largest at 90 degrees. With the adopted reading neither part holds under any draw. The neurons of A mostly have STRFs of a few weights, so A may not be the paper's cluster A.

=== 50 code ['claim:cluster-b-few-excitatory-many-suppressive']
[... 317 more lines not kept]
```

```
(n 50); Spearman -0.17
  E at the peak latency only, P6 (b): r = 0.08, r2 = 0.01, p = 0.59 (n 50); Spearman -0.02
draw 3: E against validation r, r = -0.24, r2 = 0.06, p = 0.1 (n 50); Spearman -0.17
  E at the peak latency only, P6 (b): r = 0.03, r2 = 0.00, p = 0.85 (n 49); Spearman -0.01
draw 4: E against validation r, r = -0.18, r2 = 0.03, p = 0.21 (n 50); Spearman -0.11
  E at the peak latency only, P6 (b): r = 0.15, r2 = 0.02, p = 0.3 (n 50); Spearman 0.15
all neurons with a validation run: r = -0.38, r2 = 0.14, p = 0.00099 (n 73); Spearman -0.32
second reserved 10%: r = -0.30, r2 = 0.09, p = 0.0031 (n 96); Spearman -0.28


=== 68 markdown 
**Result: reproduced.** In V2, E shares 8% of its variance with the prediction correlation, and at most 13% under the other draws, well below half, the reading adopted for "no strong relationship". There is a weak relationship: r = -0.28 with p = 0.049, so neurons that are predicted better have somewhat more suppression, and the stricter reading of the claims file, no significant correlation, fails. It also fails under draws 1 and 2 and over all 73 neurons (p = 0.00099). With E at the peak latency only there is no relationship at all (r = -0.01, p = 0.96). The looser reading is adopted because "no strong relationship" are the paper's words.

=== 69 code ['claim:jackknife-excitation-index']
def jack(name, lag):
    """Mean and jackknife SEM of E by the three readings of the criterion, over the neurons with ten nonempty fits."""
    x = np.array([fits[c]["jackknife"][name][lag] for c in ids])
    x = x[np.isfinite(x).all(1)]
    sem = lambda v: np.sqrt(.9 * ((v - v.mean(-1, keepdims=True)) ** 2).sum(-1))
    return len(x), [(x.mean(), sem(x.mean(0))), (x.mean(), sem(x).mean()), (np.median(x, 0).mean(), sem(np.median(x, 0)))]
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 40,200p entries/willmore-2010/README.md; cat entries/willmore-2010/measures.py; grep -n "excitation_index" -B3 -A22 entries/willmore-2010/strf.py | head -80; grep -rnE "largely|built in" entries/willmore-2010/*.py entries/willmore-2010/README.md; python3 -c "
import yaml;d=yaml.safe_load(open('claims/willmore-2010.yaml'))
for c in d['claims']:
  if c['id'] in('cluster-a-single-channel','fig8b-no-fit-quality-bias','fig6f-suppression-in-crf','fig5b-v2-example','fig6ab-excitation-index','fig6bc-bimodal'): print(c['id'],'|',c['statement'],'|',c.get('criterion'),'\n')
"; head -90 claims/willmore-2010.yaml; ls questions | grep will
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c272fca3-c0fb-427f-9304-5a5f2aa1daf1/tool-results/byx4b9arw.txt

Preview (first 2KB):
Fri Dec 25 22:39:45 UTC 2026
| table1-contrast-normalization | Blocked: data missing |
| fig8a-no-strength-bias | Blocked: data missing |
| fig9-suppression-increases-selectivity | Blocked: data missing |
| fig9b-suppressive-channel-twice | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper does not say which tenths of the data are reserved to stop the fits. They are drawn at random
here, and eight of the outcomes change with the draw; the notebook and the attempt record say which.
Cluster A is named by its weaker suppression, as there are no V1 neurons to name it by, so the differences
in suppression between the clusters are partly built in. The cluster and dip tests do not show separate
groups of neurons here. The record, with the reasons and the differences from the paper's method, is
[`attempts/willmore-2010-01.yaml`](../../attempts/willmore-2010-01.yaml).

Checks made on the data: the PSTH against the single trials, the display rate, the ranges of CRF sizes
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/willmore-2010/verifier-1-report.md; grep -nE "excitation index|inset|systematic relationship|strong relationship" paper/10.1523*.txt | cut -c1-900; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*'):
    print(f)
E
grep -n -A60 '"verifications"' schemas/attempt*.json | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c272fca3-c0fb-427f-9304-5a5f2aa1daf1/tool-results/byx4b9arw.txt; head -c 27000 $F | tail -c 25000
```

```
s are arrays of
10 lags by channels; for the rectified BWT the channels are the positive, then the negative parts of the
729 coefficients of strf.META, whose last one (the constant) has no orientation and is left out of every
class (P1).
"""
import itertools
import zlib

import diptest
import numpy as np
from scipy import stats
from scipy.cluster.hierarchy import linkage, to_tree
from scipy.spatial.distance import pdist

from strf import META, _corr, excitation_index, peak_lag

WAVE = np.concatenate([np.flatnonzero(META["scale"] > 0)] * 2) + np.repeat([0, 729], 728)
SCALE, ORI, EVEN, IY, IX = (np.tile(META[k][:728], 2) for k in ("scale", "ori", "even", "iy", "ix"))
CRF = np.tile(META["crf"][:728], 2)  # central square at scale level 2, and level 3 wavelets inside it

[... 452 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c272fca3-c0fb-427f-9304-5a5f2aa1daf1/tool-results/byx4b9arw.txt; tail -c +27001 $F; sed -n 460,520p schemas/attempt.schema.json; sed -n 65,130p entries/willmore-2010/v2data.py
```

```
than in V1; the median excitation index is 0.73 in V1 and 0.28 in V2, a significant difference. | E per neuron from the standard STRF, as defined in the opening comment from the Figure 6 legend. The tolerances are the paper's jackknife SEMs of E. A Kruskal-Wallis one-way ANOVA of E by area. Reproduced when both medians are within tolerance and the test has p < 0.05 with V1 higher; partially reproduced when the test holds and a median is outside. P1 to P6 apply. 

fig6bc-bimodal | The distribution of the excitation index is significantly non-unimodal in V2 and in the combined V1 and V2 sample, which the paper takes as two distinct groups of neurons in V2. | Hartigan's dip test with 1000 bootstraps on E (Figure 6 legend), for V2 and for the combined sample. Reproduced when both have p < 0.05; partially reproduced when one has. The bootstrap null is not named; the uniform distribution is the standard choice for this test. 

fig6f-suppression-in-crf | For most V2 neurons the suppressive weights lie mainly inside the classical receptive field, so the suppression is not surround suppression. | For each V2 neuron, C = (sum h_CRF - sum h_nCRF) / (sum h_CRF + sum h_nCRF) over the suppressive weights, the CRF being the central square of the STRF at scale level 2 and the nCRF the surrounding squares (Figure 6 legend). Reproduced when C > 0 in more than half of the V2 neurons that have suppressive weights. Which scales enter is open. The readings are (a) the wavelets of scale level 2 only; (b) levels 2 and 3, a level 3 wavelet being in the CRF when it lies in the central square; (c) as (b) with the coarsest wavelets counted in the CRF. P1, P5 and P6 apply. 

cluster-a-single-channel | Most neurons of cluster A are dominated by a single excitatory wavelet channel, with weak suppression at 90 degrees to the primary excitatory orientation (subcluster A1). | A wavelet channel is the group of rectified wavelets of one orientation, frequency and position over phases (Results, Wavelet
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'E'
import json,hashlib
P='entries/willmore-2010/reproduce_willmore_2010.ipynb'
raw=open(P).read(); nb=json.loads(raw)
assert json.dumps(nb,indent=1,ensure_ascii=False)+'\n'==raw or print('format differs')
C=nb['cells']; assert len(C)==79
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
rep(8,"and the CRF sizes lie in the paper's range.","and the CRF sizes, 0.46 to 6.77 degrees, lie in the paper's range of 0.5 to 10.4 degrees once the smallest is rounded.")
rep(24,'''print(f"\\nAll {len(trials)} neurons with a validation run:")''','''out = pred["r median"][(pred["r median"] < .27) | (pred["r median"] > .33)]
print("Readings of the pipeline whose median r is outside the tolerance:", out.round(3).to_dict())
print(f"\\nAll {len(trials)} neurons with a validation run:")''')
rep(25,"The mean, 0.338, is just outside.","The mean, 0.338, is just outside. So is the median under some other readings of the pipeline: above the tolerance with the whole image as the region (0.340) and with the mean of the ten jackknives (0.338), and below it when fitting stops at the first fall of the prediction (0.191 and 0.243).")
put(26,src(26)+'''
once = {c["id"]: np.concatenate([r["n"] for r in c["est"]]) for c in cells}
once = np.array([(v[v > 0] == 1).mean() for v in once.values()])
print(f"Training frames with a response that were presented once: median over neurons {np.median(once):.0%}; more than half of them in {(once > .5).sum()} of {len(once)} neurons")
moved = {}
for c in cells:  # the validation images that also occur in training, and the ten frames their response can reach, left out
    if shared.get(c["id"]):
        at = [i for i, x in enumerate(movies[c["val"][0]["movie"]]["img"][None]) if x.tobytes() in shared[c["id"]]]
        k = np.isfinite(trials[c["id"]]).any(1)
        q = k & ~np.isin(np.arange(10, 10 + len(k)), [i + d for i in at for d in range(10)])
        p, y = fits[c["id"]]["val"]["bwt"], np.nanmean(trials[c["id"]], 1)
        moved[c["id"]] = strf._corr(p[q], y[q]) - strf._corr(p[k], y[k])
print(f"Change of r in the {len(moved)} neurons with a validation image in training, without that image: {min(moved.values()):.3f} to {max(moved.values()):.3f}")''')
rep(27,"the mean is 0.338.","the mean is 0.338. Under other readings of the pipeline the median is just above the tolerance with the whole image as the region (0.340) and with the mean of the ten jackknives (0.338), and below it when fitting stops at the first fall (0.191 and 0.243).")
rep(27,"On the second reserved tenth, mostly single presentations, the median","SINGLE")
rep(30,"V1 cannot be tested.","The alternatives were fitted under one draw of the reserved tenths, so the effect of the draw on this result is not known. V1 cannot be tested.")
rep(32,"The V1 half, and","The models were fitted under one draw of the reserved tenths, so the effect of the draw is not known. The V1 half, and")
rep(35,"(41 in the paper).","(41 in the paper). Three other readings of the pipeline, in the table near the end, do not reach p < 0.001: `bwt_best_mse` and `bwt_whole_image_draw_2` would be partially reproduced, and `bwt_fall_mse`, whose STRFs have few weights, not reproduced.")
rep(43,"Taken literally, the order of the four raw means would meet the criterion in the adopted fit.","Taken literally, the order of the four raw means would meet the criterion in the adopted fit and draw 4. With vectors of length 1 it would in draws 1 and 2 as well, but there the rank of B2 over B1 is given by its naming.")
rep(48,'''by_draw("cluster-a-single-channel")''','''print("  the same with 45 degrees as the mean of its two orientations:", [(M.mean_by_cluster(o)["A1"]["sup"] / [1, 2, 1]).round(5).tolist() for o in draws],
      "; median E of A1:", [round(float(np.median(o["E"][o["label"] == "A1"])), 2) for o in draws])
by_draw("cluster-a-single-channel")''')
rep(49,"With the adopted reading neither part holds under any draw.","With the adopted reading neither part holds under any draw. If the two oblique orientations are averaged and not summed, the suppression of A1 in draw 4 is largest at 90 degrees by a hair (0.0874 against 0.0870 at 0 degrees), and the second part holds there.")
rep(53,"as existence only. One neuron of B2, z0109,","as existence only. B2 is the part of B with the larger suppression on vectors of length 1. One of its neurons, z0109,")
rep(53,"count, no neuron meets it. Draw 3 finds another neuron, e0080,","count, no neuron meets it in the adopted draw. Draw 3 finds another neuron, e0080, which meets that too,")
rep(58,"E is summed over all lags,","The formula of E is in the inset of Figure 6, which the text at hand lacks. It is inferred, as in the claims file, from the legend, \"a contrast ratio between the summed excitatory (h+) and suppressive (h-) weights\", in the form of the paper's other contrast index, C: E = (sum h+ - sum |h-|) / (sum h+ + sum |h-|). Every claim on E, and the naming of cluster A, rests on this.\n\nE is summed over all lags,")
put(62,"""**Result: reproduced**, but partly by construction. Median E is 1.00 in A and 0.31 in B (Welch p = 4.5e-09), and at the peak latency 1.00 and 0.58 (p = 2.6e-05). A is named here for its higher E, so the direction is given. The size of the difference is not: random divisions renamed in the same way reach p < 0.05 in 6% of cases, and p = 5.9e-05 at the smallest. The clustering also sees the suppressive sums. Clusters made from the 13 excitatory classes alone do not differ in E in the adopted draw (p = 0.48) or in draw 1 (0.17), and do in draws 2, 3 and 4 (0.01, 0.014 and 9.3e-05).

The result depends on the fit. Under draw 3 the difference is weaker (p = 0.035, partially reproduced). In the table near the end, the claim is not reproduced with random reserved frames, nor with the whole image as the region under the adopted draw; under the five other choices of the reserved tenths, the whole image gives reproduced, not, partially, not and partially reproduced. It also fails when fitting stops at the first fall, and is partially reproduced with the mean of the ten jackknives.""")
rep(66,"per square, the center is stronger in 44 of 74.","per square, the center is stronger in 44 of 74, but this is not the paper's formula. One other fit reverses the result: in the table near the end, `bwt_fall_mse`, which stops at the first rise of the mean-square error, meets the criterion by readings (a) and (c) of the scales, at all lags and at the peak latency. It leaves STRFs of a few weights and predicts poorly (median r 0.243), so the outcome stands.")
rep(68,'The looser reading is adopted because "no strong relationship" are the paper\'s words.','Both readings use the paper\'s words: the Figure 8 legend says "no strong relationship", and the Results say that there is no "systematic relationship". The looser one is adopted because it is the wording of the claim\'s statement.')
rep(70,"is within tolerance of the paper's 0.064, so the consistency over jackknives is similar.","is within tolerance of the paper's 0.064 in the adopted draw, and so it is in draws 1 and 3 (0.061 and 0.058). It is below the tolerance in draws 2 and 4 (0.048 and 0.039) and with the whole image (0.047).")
rep(73,"The top division, pooling over scales, the absence of an animal difference, and the failures of the claims on C, on single channels and on counted suppressive channels hold under nearly every reading.","Pooling over scales, the absence of an animal difference, and the failures of the claims on C, on single channels and on counted suppressive channels hold under nearly every reading. The top division holds in 16 of the 19 fits when the columns are reshuffled, the adopted test, but in 11 of 19 when the rows are, with 3 partial and 5 not reproduced.")
rep(77,"The alternative models were fitted under one draw only.","The alternative models were fitted under one draw only, so the effect of the draw on the Table 1 claims is not known. The formula of E is inferred from the Figure 6 legend, as the inset that holds it was not available, and that of explainable variance could not be obtained.")
rep(77,"is largely built into how the clusters are made and named.","is partly built into how the clusters are made and named: the naming fixes its direction, not its size. The median correlation is within the paper's tolerance in the adopted fit and every draw, but just above it with the whole image as the region or the mean of the ten jackknives.")
rep(77,"- One 30 Hz movie","- For 10 neurons one validation image is also in the training movie, and 3 neurons were shown a training movie twice.\n- One 30 Hz movie")
def code(tag,s):
    return dict(cell_type='code',execution_count=None,id=hashlib.sha1(tag.encode()).hexdigest()[:8],metadata=dict(tags=[tag]),outputs=[],source=s.splitlines(True))
a=code('finding-validation-image-in-training','''for c in cells:  # images of the validation movie that also occur, pixel for pixel, in a training movie of the neuron
    if c["val"]:
        a = {x.tobytes(): i for i, x in enumerate(movies[c["val"][0]["movie"]]["img"][None])}
        for name in sorted({r["movie"] for r in c["est"]}):
            for j, x in enumerate(movies[name]["img"][None]):
                if x.tobytes() in a:
                    print(f"{c['id']}: frame {a[x.tobytes()]} of {c['val'][0]['movie']} is frame {j} of {name}")
print("Images compared at 27 x 27 pixels. Paper: none of the validation images were in the training set")''')
b=code('finding-movie-shown-twice','''for c in cells:  # runs of one neuron with the same training movie
    for name, n in collections.Counter(r["movie"] for r in c["est"]).items():
        if n > 1:
            print(f"{c['id']}: {name} ({len(movies[name]['img'][None])} images) in", [(r["file"], int((r["n"] > 0).sum())) for r in c["est"] if r["movie"] == name], "(run, frames with a response)")''')
C[19:19]=[a,b]
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
cp entries/willmore-2010/reproduce_willmore_2010.ipynb $TMPDIR/orig.ipynb
python3 $TMPDIR/edit_nb.py; git diff --stat; grep -n "def split" -A30 entries/willmore-2010/strf.py; grep -n '"img"' -r entries/willmore-2010/*.py; grep -n '"val"\]' entries/willmore-2010/strf.py; grep -n "none of\|cross-validation" paper/10.1523*.txt | cut -c1-1500 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
R=$PWD; cat > $TMPDIR/test_nb.py <<'E'
import json,sys,os,contextlib
R=sys.argv[1]; sys.path.insert(0,R+'/entries/willmore-2010')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open(R+'/entries/willmore-2010/reproduce_willmore_2010.ipynb'))['cells']
g={'__name__':'nbtest'}
def run(i):
    s=''.join(nb[i]['source']); assert nb[i]['cell_type']=='code'; print('=====',i,flush=True); exec(compile(s,f'c{i}','exec'),g)
def find(tag): return next(i for i,c in enumerate(nb) if tag in c['metadata'].get('tags',[]))
if __name__=='__main__':
    for i in (1,3,4,5,9,11,find('finding-validation-image-in-training'),find('finding-movie-shown-twice')): run(i)
    allc=g['cells']; sh=[c for c in allc if g['shared'].get(c['id'])]
    import numpy as np
    once=[ (np.concatenate([r['n'] for r in c['est']])) for c in allc]
    print('SINGLE all', np.percentile([(v[v>0]==1).mean() for v in once],[0,25,50,75,100]), sum((v[v>0]==1).mean()>.5 for v in once), 'median pres', np.percentile([np.median(v[v>0]) for v in once],[0,25,50,75,100]))
    full=[c for c in allc if c['val'] and c not in sh and c['id'] in('e0017','z0114')]
    g['cells']=sh[:2]+full
    for i in (find('fits'),21+2,find('claim:strf-prediction-accuracy'),find('claim:prediction-correlation')): run(i)
E
date -u; time executed/willmore-2010/.venv/bin/python $TMPDIR/test_nb.py $R 2>&1 | tail -150; date -u
```

```
Fri Dec 25 22:41:01 UTC 2026
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 16090 of natrev-apr-160.index60.2.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 16415 of natrev-apr-160.index60.2.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 17043 of natrev-apr-160.index60.2.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 41 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 1164 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 2479 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 3492 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 3982 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 5398 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 7718 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 8198 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 9709 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 11585 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 11939 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 13370 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 15184 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is frame 17379 of natrev-apr-160.index60.3.pixel.imsm
r0347: frame 407 of natrev-apr-160.index60.conf.pixel.imsm is
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
P='entries/willmore-2010/reproduce_willmore_2010.ipynb'
nb=json.load(open(P)); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(True)
i=next(k for k,c in enumerate(C) if 'finding-validation-image-in-training' in c['metadata'].get('tags',[]))
rep(i,'''        for name in sorted({r["movie"] for r in c["est"]}):
            for j, x in enumerate(movies[name]["img"][None]):
                if x.tobytes() in a:
                    print(f"{c['id']}: frame {a[x.tobytes()]} of {c['val'][0]['movie']} is frame {j} of {name}")
''','''        for name in sorted({r["movie"] for r in c["est"]}):
            hit = [(j, a[x.tobytes()], int(np.ptp(x.astype(float)))) for j, x in enumerate(movies[name]["img"][None]) if x.tobytes() in a]
            if hit:
                print(f"{c['id']}: {len(hit)} frames of {name}, the first being frame {hit[0][0]}, show frame {sorted({h[1] for h in hit})} of {c['val'][0]['movie']} (range of gray levels {hit[0][2]})")
''')
k=next(k for k,c in enumerate(C) if 'SINGLE' in ''.join(c['source']))
rep(k,'SINGLE',"On the second reserved tenth the responses are nearly all to single presentations (95% of a neuron's training frames, in the median), and the median")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
R='entries/willmore-2010/README.md'; s=open(R).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("groups of neurons here. The record,","groups of neurons here. The formula of the excitation index is inferred from the legend of Figure 6, as\nthe inset that gives it was not in the text at hand. The record,")
open(R,'w').write(s)
print(''.join(C[k]['source']))
E
python3 $TMPDIR/edit2.py
cat > $TMPDIR/t.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
sys.argv=['x',sys.argv[1]]
import test_nb as T, numpy as np
r=np.random.default_rng(0); im=r.integers(0,255,(5,729)).astype('uint8'); tr=np.concatenate([im[[2]],r.integers(0,255,(4,729)).astype('uint8'),im[[2]]])
T.g.update(np=np,cells=[dict(id='x',val=[dict(movie='v')],est=[dict(movie='t')])],movies=dict(v=dict(img={None:im}),t=dict(img={None:tr})))
T.run(T.find('finding-validation-image-in-training'))
for c in T.nb:
    if c['cell_type']=='code': compile(''.join(c['source']),'c','exec')
E
executed/willmore-2010/.venv/bin/python $TMPDIR/t.py $PWD
python3 - <<'E'
import json
for i,c in enumerate(json.load(open('entries/willmore-2010/reproduce_willmore_2010.ipynb'))['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and ('—' in s or ' rather' in s): print('style',i)
E
grep -c "" entries/willmore-2010/README.md; python3 tools/entry.py check entries/willmore-2010; date -u
```

```
**Result: reproduced.** The median correlation on the validation set is 0.324 in V2, within 0.27 to 0.33 under all five draws; the mean is 0.338. Under other readings of the pipeline the median is just above the tolerance with the whole image as the region (0.340) and with the mean of the ten jackknives (0.338), and below it when fitting stops at the first fall (0.191 and 0.243). A correlation of 0.3 over the 590 scored frames has p = 9.8e-14, below the paper's 1e-7. On the second reserved tenth the responses are nearly all to single presentations (95% of a neuron's training frames, in the median), and the median is 0.168 (0.169 without the three neurons shown a training movie twice).
===== 19
x: 2 frames of t, the first being frame 0, show frame [2] of v (range of gray levels 254)
Images compared at 27 x 27 pixels. Paper: none of the validation images were in the training set
63
0 error(s)
Fri Dec 25 23:09:46 UTC 2026
```

**Agent calls Bash**

```bash
date -u; time python3 tools/entry.py all entries/willmore-2010 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cat transcripts/willmore-2010/verifier-2.md | head -60; grep -n "B2" claims/willmore-2010.yaml | cut -c1-600 | head; tail -30 attempts/willmore-2010-01.yaml | head -3; python3 -c "
import yaml
s=open('attempts/willmore-2010-01.yaml').read();d=yaml.safe_load(s)
for w in (90,95,99,100,105,110): 
  t=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True); import difflib; print(w,sum(1 for l in difflib.unified_diff(s.splitlines(),t.splitlines(),n=0)))
"
```

```
Exit code 143
Command timed out after 1h 0m 0s
Fri Dec 25 23:10:08 UTC 2026
```

````
# willmore-2010 · verifier-2 · run 51850779612

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -80; cat round-1-report.md; for f in $(find . -maxdepth 2 \( -name '*.yaml' -o -name '*.yml' -o -iname 'README*' -o -name '*.json' \) -not -path './.claude/*'); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (144.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/722e4ea2-990a-48b7-bd0c-6dba4f82d49d/tool-results/begljd1jz.txt

Preview (first 2KB):
.:
total 492
drwxr-xr-x 6 runner runner    4096 Dec 25 22:28 .
drwxr-xr-x 8 runner runner    4096 Dec 25 22:28 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 21:31 .bash_profile
[... 59 more lines not kept]
````

**Agent calls Bash**

```bash
date -u; nproc; lscpu | grep -E "Model name|L2|L3"; free -g | head -2; uptime; pgrep -af "nbconvert|ipykernel|entry.py" | head; ls -la executed/willmore-2010; grep -n "timeout\|def run\|nbclient\|allow_errors" tools/entry.py | head -20
```

**Agent calls Bash**

```bash
sed -n 1,60p entries/willmore-2010/strf.py; sed -n 104,216p entries/willmore-2010/strf.py; sed -n 242,520p entries/willmore-2010/strf.py
```

```
Sat Dec 26 00:10:15 UTC 2026
4
Model name:                              AMD EPYC 7763 64-Core Processor
L2 cache:                                1 MiB (2 instances)
L3 cache:                                32 MiB (1 instance)
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
 00:10:15 up  1:38,  0 users,  load average: 5.40, 5.62, 5.79
2 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-omwdmekfiwtt.sh 2>/dev/null || true && export TMPDIR=/tmp/claude-1001 && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm && PATH="/bin:${PATH-}" /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm -f >/dev/null && \builtin test -x /bin/sh && \builtin export PATH=/home/runner/.cl
[... 13 more lines not kept]
```

```
"""The rectified BWT STRF of Willmore et al. (2010), its alternatives, and L2Boost.

Sources ("Methods" and "Results" are the paper's; "P1" to "P6" are the open details listed in
claims/willmore-2010.yaml):
- BWT: the triadic wavelets of Willmore et al. (2008), which the paper cites (Results, Wavelet STRFs).
  Their nine 3 x 3 filters are taken from makebw.m of the first author's code
  (MATLAB File Exchange 19860, version 1.1.0). 0 degrees is vertical structure.
- Rectification into positive and negative parts, standardized means and SDs: Methods, STRF estimation.
- Ten lags, 0 to 9 frames: P2 (a). Eleven lags: P2 (b).
- L2Boost: step of 1% of the SD of the PSTH, one coefficient per iteration, largest absolute
  gradient of the mean-square error (Methods, Boosting).
- Early stopping on a first reserved 10%, a second reserved 10% for testing (Methods, Boosting). The
  frames are cut into contiguous tenths, P3 (a). The paper does not say which are reserved, so the two are
  drawn with the seed of the claim strf-prediction-accuracy, and with four more seeds. All claims share the
  fits, so they share these seeds.
"""
import multiprocessing
from concurrent.futures import ProcessPoolExecutor

import numpy as np
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import os,sys
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,sys.argv[1]+'/entries/willmore-2010')
import numpy as np,time,cProfile,pstats,strf,pickle
r=np.random.default_rng(0)
# one synthetic neuron the size of the typical one (7800 frames)
T=8000
def movie(T): 
    im=(r.normal(size=(T,9,9)).repeat(3,1).repeat(3,2)*30+r.normal(size=(T,27,27))*10).astype(np.float32)
    return dict(img={None:im,3.0:im},mean=im.mean((1,2)),sd=im.std((1,2)))
mv=dict(e=movie(T),v=movie(600))
w=r.normal(size=729)*(r.random(729)<.03)
def psth(m): 
    x=np.maximum(mv[m]['img'][None].reshape(-1,729)@strf.BWT.T@w,0); x=np.roll(x,3)/x.std(); return r.poisson(.2+.15*x).astype(np.float32)
c=dict(id='s',index=0,est=[dict(psth=psth('e'),n=np.ones(T,int),movie='e',crf=3.0)],val=[dict(psth=psth('v'),n=np.full(600,10),movie='v',crf=3.0)])
t=time.time(); p=cProfile.Profile(); p.enable(); o=strf.fit_cell(c,mv,[1,2,3,4,5]); p.disable(); print('sec',time.time()-t)
pstats.Stats(p).sort_stats('tottime').print_stats(14)
pickle.dump(o,open(sys.argv[2],'wb')); print({k:v.get('ran') for k,v in o['info'].items()})
E
date -u; timeout 600 executed/willmore-2010/.venv/bin/python $TMPDIR/prof.py $PWD $TMPDIR/a.pkl; date -u
```

```
Sat Dec 26 00:10:26 UTC 2026
sec 40.76632523536682
         1018365 function calls (1018363 primitive calls) in 40.766 seconds

   Ordered by: internal time
   List reduced from 137 to 14 due to restriction <14>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     1421   28.754    0.020   28.935    0.020 entries/willmore-2010/strf.py:122(_back)
        4    3.728    0.932    3.812    0.953 entries/willmore-2010/strf.py:303(boost_logistic)
       87    2.195    0.025   33.711    0.387 entries/willmore-2010/strf.py:147(boost)
       26    1.933    0.074    2.233    0.086 entries/willmore-2010/strf.py:269(channels)
     9761    1.295    0.000    1.295    0.000 {method 'copy' of 'numpy.ndarray' objects}
    24238    0.760    0.000   30.807    0.001 entries/willmore-2010/strf.py:136(get)
       26    0.284    0.011    0.284    0.011 entries/willmore-2010/strf.py:65(rectify)
    25937    0.191    0.000    0.405    0.000 executed/willmore-2010/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:115(_mean)
    76608    0.165    0.000    0.165    0.000 {built-in method numpy.zeros}
    27851    0.144    0.000    0.144    0.000 {method 'reduce' of 'numpy.ufunc' objects}
        2    0.131    0.065   16.297    8.148 entries/willmore-2010/strf.py:410(tenths)
       13    0.107    0.008    2.650    0.204 entries/willmore-2010/strf.py:386(prepare)
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 633,735p tools/entry.py; grep -n "max.minutes" tools/entry.py; cat > $TMPDIR/bt.py <<'E'
import sys,re,os
b=int(sys.argv[3]); src=open(os.environ['TMPDIR']+'/prof.py').read()
src=src.replace("import numpy as np,time","import numpy as np,time",1)
src=src.replace("# one synthetic","D=strf.Columns.__init__.__defaults__; strf.Columns.__init__.__defaults__=(D[0],%d)\nN=[0,0]\n_g=strf.Columns.get\n# one synthetic"%b)
src=re.sub(r"p=cProfile.*?p.enable\(\); ","",src).replace("p.disable(); ","").replace("pstats.Stats(p).sort_stats('tottime').print_stats(14)","").replace("print({k","0 and print({k")
exec(compile(src,'x','exec'))
print('batch',b)
E
for b in 2 4 6 8; do timeout 300 executed/willmore-2010/.venv/bin/python $TMPDIR/bt.py $PWD $TMPDIR/b$b.pkl $b & done; wait
cat > $TMPDIR/cmp.py <<'E'
import pickle,sys,os,numpy as np
sys.path.insert(0,'entries/willmore-2010')
a=pickle.load(open(os.environ['TMPDIR']+'/b8.pkl','rb'))
for f in ('a','b2','b4','b6'):
    o=pickle.load(open(os.environ['TMPDIR']+f'/{f}.pkl','rb')); print(f,'fits differing:',[k for k in a['h'] if not np.array_equal(a['h'][k],o['h'][k])],'jack',[k for k in a['jackknife'] if not np.allclose(a['jackknife'][k],o['jackknife'][k],atol=1e-6)])
E
executed/willmore-2010/.venv/bin/python $TMPDIR/cmp.py; date -u
```

```
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 tools/entry.py all entries/willmore-2010 > $TMPDIR/run.log 2>&1; echo exit $?; tail -20 $TMPDIR/run.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/record.py <<'E'
import yaml,re
P='attempts/willmore-2010-01.yaml'
s=open(P).read()
d=yaml.safe_load(s)
O={o['claim']:o for o in d['outcomes']}
def rn(c,a,b,k='notes'):
    t=O[c][k]; assert t.count(a)==1,(c,a); O[c][k]=t.replace(a,b)
def rd(c,a,b):
    n=[i for i,x in enumerate(O[c]['deviations']) if a in x]; assert len(n)==1,(c,a)
    O[c]['deviations'][n[0]]=O[c]['deviations'][n[0]].replace(a,b)
out=' Other readings of the pipeline take the median out of the tolerance, to 0.340 with the whole image as the region, 0.338 with the mean of the ten jackknives, and 0.191 and 0.243 with fitting stopped at the first fall of the prediction.'
O['strf-prediction-accuracy']['notes']+=out
O['prediction-correlation']['notes']+=out+' The training frames, which hold the second reserved tenth, were nearly all presented once (95% in the median neuron).'
rn('table1-output-nonlinearity','0.30 to 0.35 with a positive threshold','0.30 to 0.36 with a positive threshold')
O['fig4-two-clusters']['notes']+=' Of the other readings of the pipeline, bwt_best_mse and bwt_whole_image_draw_2 would be partially reproduced and bwt_fall_mse, whose STRFs have few weights, not reproduced. The top division holds in 16 of 19 fits with the columns reshuffled and in 11 of 19 with the rows.'
rd('fig7-suppression-by-subcluster','both normalizations are shown and agree.','both normalizations are shown. By the literal order of the means they agree in the adopted draw and in draws 3 and 4, and not in draws 1 and 2 (raw partial, unit length reproduced).')
O['cluster-a-single-channel']['notes']+=' With 45 degrees as the mean of its two orientations, the suppression of A1 in draw 4 is largest at 90 degrees (0.0874 against 0.0870 at 0 degrees), so the second part would hold in that draw.'
rn('fig5b-v2-example','its validation set is hardly repeated.' if 'its validation set is hardly repeated.' in O['fig5b-v2-example']['notes'] else 'XX','its validation images were shown 5 times in the median and some not at all, below the 10 of the paper.')
O['fig5b-v2-example']['deviations'].append('B2 is named here as the part of B with the larger summed suppression on vectors of length 1, as the claims file defines B2 as the subcluster of B with the stronger suppression. The scale is an assumption.')
n=O['fig6c-cluster-b-more-suppressed']['notes']; i=n.index('The result is largely built in.')
O['fig6c-cluster-b-more-suppressed']['notes']=n[:i]+('The result is partly built in. The naming of A gives the direction but not the size of the difference. Random divisions renamed in the same way reach p < 0.05 in 6% of cases, and p = 5.9e-05 at the smallest of 1000. The clustered vectors also contain the suppressive sums. Clusters made from the 13 excitatory classes alone do not differ in E in the adopted draw (p = 0.48) or draw 1 (0.17), and do in draws 2, 3 and 4 (0.01, 0.014 and 9.3e-05). Other readings of the pipeline do not all agree. The claim is not reproduced with random reserved frames, with fitting stopped at the first fall, or with the whole image as the region under the adopted draw. Under draws 1 to 4 and the last tenths the whole image gives reproduced, not, partially, not and partially reproduced. The mean of the ten jackknives gives partially reproduced.')
n=O['fig6f-suppression-in-crf']['notes']; i=n.index('No reading of the criterion')
O['fig6f-suppression-in-crf']['notes']=n[:i]+('In the adopted fit no reading of the scales or lags reaches half. Among the other fits one does. With bwt_fall_mse, which stops when the mean-square error first rises (a reading of P4), readings (a) and (c) meet the criterion, over all lags and at the peak latency. That fit leaves STRFs of a few weights and predicts poorly (median correlation 0.243), so the outcome stands. Comparing the central square with the mean of the eight around it, the center is stronger in 44 of 74; this measure is not the formula of the paper.')
O['fig6f-suppression-in-crf']['deviations']+=['Assumed, only the wavelets of scale level 2 enter C, reading (a) of the claims file. Readings (b) and (c), with the finer and the coarsest wavelets, are shown beside it.','Weights are summed over all lags, reading (a) of P6. The peak latency only, reading (b), is shown beside it.']
rd('fig8b-no-fit-quality-bias','as these are the words of the statement and of the Figure 8 legend.','as these are the words of the statement and of the Figure 8 legend. The Results also say that there is no "systematic relationship", the words of reading (a).')
rn('jackknife-excitation-index','within tolerance under (a).','within tolerance under (a). Under (a) it is within tolerance in draws 1 and 3 too, and below it in draws 2 and 4 (0.048 and 0.039) and with the whole image (0.047).')
Ed='The formula of E is inferred from the legend of Figure 6 ("a contrast ratio between the summed excitatory (h+) and suppressive (h-) weights") in the form of the index C of the same figure, E = (sum h+ - sum |h-|) / (sum h+ + sum |h-|), as in the claims file. The inset that gives it was not available.'
for c,o in O.items():
    if o['outcome']=='blocked': continue
    if any('higher median E' in x for x in o['deviations']): o['deviations'].append(Ed.replace('The formula of E is','The formula of E, by which A is named, is'))
    elif c in('fig6bc-bimodal','fig6de-no-animal-difference','fig8b-no-fit-quality-bias','jackknife-excitation-index','table1-linear-model'): o['deviations'].append(Ed)
# findings
F=d['findings']; assert len(F)==11
a='Nine cells have movies at 60 Hz that hold each image for several frames (indexfast), which the stated image rate does not show.'
assert a in F[1]['statement']
F[1]['statement']=F[1]['statement'].replace(a,'Nine cells have only movies at 60 Hz of another kind (indexfast). In the one checked, 48% of the first 300 frames repeat the frame before, about two frames per image, which the stated image rate does not show.')
a='It is one frame in 600 and does not matter to the scores.'; assert a in F[5]['statement']
F[5]['statement']=F[5]['statement'].replace(a,'It is one frame in 600, and leaving it out changes the prediction correlation of a neuron by @@ at most.')
F[5]['output']='finding-validation-image-in-training'
F.append(dict(kind='other',about='data',statement='Three neurons (e0073, e0083 and r0318) were shown the same training movie in two runs, and nothing in the summaries marks it. Parts of the training data that are held out can then share images with the rest. Here 55% of the images of the stopping tenth of e0073, and 20% of that of e0083, were also in the training frames.',severity='minor',notebook='reproduce_willmore_2010.ipynb',output='finding-movie-shown-twice'))
# round 1: its problem 4, which was quoted under one claim only
R1={r['claim']:r for r in d['verifications'][0]['results']}
for c in('fig4-a2-broad-orientation','fig7-suppression-by-subcluster','fig7-excitation-similar','cluster-a-single-channel','fig5b-v2-example'):
    R1[c]['reason']+=' (Problem 4) Many cluster outcomes depend on the random draw. Single-draw outcomes for this claim should not be stated firmly.'
# round 2
N='No change.'
B='data_missing is correct.'
R={
'strf-prediction-accuracy':('Weak. Rests on reading the paper\'s proportion as r. The median r leaves the tolerance (0.33) with the whole image (0.340) and with the mean of the ten jackknives (0.338). Neither the conclusions nor the notes say so. The size of the shortfall in explained variance is unknown.','Outcome kept. The conclusion, the summary and the notes now name the readings of the pipeline under which the median leaves the tolerance. The shortfall stays unknown, as the formula is not available.'),
'prediction-correlation':('V2 only. The median r leaves the tolerance with the whole image (0.340) and with the mean of the ten jackknives (0.338), and neither the conclusions nor the notes say so. "Mostly single presentations" is not printed anywhere.','The two readings are now in the conclusion and the notes. The share of training frames presented once is printed (95% in the median neuron) and the sentence gives it.'),
'prediction-no-cluster-difference':('Fragile. The four other draws reverse it.','No change. The conclusion and the notes already say so.'),
'table1-bwt-predicts-best':('V2 half only, one draw. The effect of the draw is unknown.','The conclusion and the summary now say that the effect of the draw is not known. The alternative models were not fitted under more draws, as the notebook is close to its time limit.'),
'table1-linear-model':('V2 half only, one draw. The effect of the draw is unknown.','The conclusion and the summary now say that the effect of the draw is not known.'),
'fig4-two-clusters':('Agrees by the criterion only. A single correlated group passes the same test (38 of 40). The notes should say that bwt_best_mse and bwt_whole_image_draw_2 give P and bwt_fall_mse gives N; this point of round 1 was quoted, but neither the response nor the notes took it up. "The top division holds under nearly every reading" is fair for column reshuffling (16 of 19 R). For row reshuffling only 11 of 19 are R and 5 are N.','The three readings are now named in the conclusion and the notes. The sentence on the top division now gives the counts for columns and for rows.'),
'fig4-subclusters':('The Methods support the complete-sample reading.',N),
'fig7-suppression-by-subcluster':('The literal order of the means gives "reproduced". Treating a 0.008 difference as a tie is reasonable and stated. "Both normalizations are shown and agree" is true in the adopted draw, but not in draws 1 and 2 (raw P, unit length R).','The deviation is corrected, and the conclusion says where the two normalizations differ.'),
'fig7-excitation-similar':('Depends on whether 45 degrees is summed or averaged.','No change. The conclusion and the notes already say so.'),
'fig4-a2-broad-orientation':('Fragile. n = 7 and 6.','No change. The conclusion already calls it fragile.'),
'fig6bc-bimodal':('Weak. Produced by the ties at E = 1.','No change. The conclusion and the notes already say so.'),
'fig6c-cluster-b-more-suppressed':('Weak. That the claim is not reproduced with random reserved frames or the whole image holds only for the adopted draw; the other whole-image fits give R, N, P, N and P, and cell 62 does not mention that any pipeline reading fails. "Largely by construction" and "do not differ in E" are overstated. The clusters of excitatory classes do differ in draws 2, 3 and 4 (0.01, 0.014, 9.3e-05), and the renamed random divisions reach p < 0.05 in only 6% of cases, so naming fixes the direction but not the size of the effect. "Partly by construction" is what the outputs support.','Outcome kept. The conclusion, the summary and the notes now say partly by construction, give the result of the excitatory clusters by draw, and list which readings of the pipeline fail.'),
'fig6de-no-animal-difference':('V2 half only.',N),
'fig6f-suppression-in-crf':('"No reading of the criterion reaches half" is true for the scale and lag readings of the adopted fit. bwt_fall_mse, a P4 reading, gives R for (a) and (c), both over all lags and at the peak. That fit predicts poorly, so the outcome stands. "A figure drawn per position would look like the paper\'s" is a guess, as no figure was seen. The deviations do not list the adopted readings (scale level 2 only, all lags).','Outcome kept. The exception is stated in the conclusion and the notes, the guess about the figure is removed, and the two readings are listed as deviations.'),
'cluster-a-single-channel':('I gave "partially" in round 1. Adopting reading (a) is consistent and reasonable. "Neither part holds under any draw" is true for summed 45 degree weights. If 45 degrees is averaged over its two orientations, A1 suppression in draw 4 is largest at 90 degrees (0.0874 against 0.0870 and 0.064).','The conclusion and the notes state this exception, and the averaged sums are now printed for every draw.'),
'fig5b-v2-example':('Existence only. The deviations do not say how B2 is named. That the validation set of z0109 "is hardly repeated" is overstated, as the median is 5 presentations and the minimum 0; "below the paper\'s 10" would be accurate. "No neuron meets it" needs "in the adopted draw", because e0080 meets it in draw 3.','All three are corrected.'),
'cluster-b-few-excitatory-many-suppressive':('Reading (b) reverses it; this is stated.',N),
'suppression-diverse':('Weak. Rests on reading (b). With mean weight per wavelet, the largest share in (a) is 0.36.','No change. Both are in the conclusion and the notes.'),
'fig8b-no-fit-quality-bias':('Reading (b) only. The looser reading is adopted because "no strong relationship" are the paper\'s words, but the paper\'s Results also say there is no "systematic relationship", so both readings use its words.','The conclusion and the deviation now quote both phrases and give another reason, that the looser one is the wording of the claim\'s statement.'),
'fig10-frequency-pooling':('Existence only.',N),
'jackknife-excitation-index':('V2 alone decides it. That the SEM is within tolerance, "so the consistency over jackknives is similar", fails under reading (a) in draws 2 and 4 (0.048, 0.039) and for the whole image (0.047).','The conclusion and the notes now say in which draws the SEM is within the tolerance and in which it is below it. The remark on consistency is removed.'),
'table1-output-nonlinearity':(B+' "0.30 to 0.35 with a positive threshold" is wrong; cell 75 gives 0.30 to 0.36 (threshold_aa is 0.36).','Corrected in the notes.'),
}
res=[]
for o in d['outcomes']:
    a,b=R.pop(o['claim'],(B,N)); res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=a,response=b))
assert not R and len(res)==33
d['verifications']=d['verifications'][:1]+[dict(date='2026-12-25',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='The full executed notebook of the first revision with its conclusions and summary, the README, the helper modules, the claims file, this record and the round 1 report, with the paper\'s full text. It recomputed cluster sizes, medians of E, the ties at E = 1, the correlations and the mean suppression from the table of 96 neurons, and did not re-run the fits. It rated no finding critical and found none rated so, which leaves no critical finding to review. Of the data findings it noted that the claim of several frames per image rests on one movie, that the effect of the shared validation image was not tested, and that the three neurons shown a training movie twice could be added; all three are taken up. It also noted that the formula of E is inferred and that no outcome in the record said so, which is now a deviation of every outcome that uses E. The cell numbers it gives are those of the notebook it read. Its report is transcripts/willmore-2010/verifier-2-report.md.',
 results=res)]
t=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
assert yaml.safe_load(t)==d
open(P,'w').write(t)
print([l for l in t.splitlines() if '—' in l or 'rather' in l], len(t.splitlines()))
E
cp attempts/willmore-2010-01.yaml $TMPDIR/record-orig.yaml; grep -n "z0109 has" -A3 attempts/willmore-2010-01.yaml; python3 - <<'E'
import yaml;d=yaml.safe_load(open('attempts/willmore-2010-01.yaml'))
print([o['notes'] for o in d['outcomes'] if o['claim'] in('fig5b-v2-example','jackknife-excitation-index')])
E
sed -i "s/rn('fig5b-v2-example',.*XX',/rn('fig5b-v2-example','and its validation set is hardly repeated.','and/; s/^\(rn('fig5b-v2-example','and its validation set is hardly repeated.','and\)'/\1 /" $TMPDIR/record.py; grep -n "^rn('fig5b" $TMPDIR/record.py; python3 $TMPDIR/record.py
```

```
Sat Dec 26 00:13:33 UTC 2026
exit 1
Installed kernelspec registry-willmore-2010 in executed/willmore-2010/.venv/share/jupyter/kernels/registry-willmore-2010
took 66 minutes; the limit is 60
0 error(s)
FAIL  reproduce_willmore_2010.ipynb  (3931 s)
Sat Dec 26 01:19:19 UTC 2026
```

```
439:    that no neuron meets the rule in the adopted draw. z0109 has 4768 training images, and its validation
440-    set is hardly repeated. Suppression at two or more orientations is common (36 of 49); a strongest
441-    wavelet that is vertical, of middle scale and central is not (2 of 49).
442-  deviations:
['Judged as existence, since the text does not name the cell. One neuron of the 49 in B2, z0109, meets every part of the rule. Draw 3 finds one other neuron (e0080) and draws 1, 2 and 4 find none. The rule sets no strength, where the paper says strong suppressive channels. The strongest suppressive weight of z0109 is 0.3 of its strongest excitatory weight, and counting only suppressive weights of at least a quarter of that no neuron meets the rule in the adopted draw. z0109 has 4768 training images, and its validation set is hardly repeated. Suppression at two or more orientations is common (36 of 49); a strongest wavelet that is vertical, of middle scale and central is not (2 of 49).', 'Even a partial match needs the mean of both areas within tolerance, so V2 decides the outcome without V1, which is not in the data set. The jackknife mean of E in V2 is 0.41, 0.41 and 0.35 under the readings (a), (b) and (c), against 0.25 (0.186 to 0.314). The SEM is 0.061, 0.438 and 0.071 (paper 0.064), within tolerance under (a). Over the draws the means are 0.41 to 0.46 for (a) and (b) and 0.34 to 0.40 for (c), with the whole image as the region 0.40, 0.40 and 0.34, and at the peak latency only 0.61 or more, all outside.']
18:rn('fig5b-v2-example','and its validation set is hardly repeated.','and its validation images were shown 5 times in the median and some not at all, below the 10 of the paper.')
[] 1325
```

**Agent**

The notebook ran without errors but took 66 minutes, and the limit is 60. I'll compare its outputs with the verified copy and see where the extra time went.

**Agent calls Bash**

```bash
cp executed/willmore-2010/reproduce_willmore_2010.ipynb $TMPDIR/run66.ipynb; git show HEAD:executed/willmore-2010/reproduce_willmore_2010.ipynb >/dev/null 2>&1 && echo tracked; cat > $TMPDIR/diff.py <<'E'
import json,difflib,os,sys
a=json.load(open(sys.argv[1]))['cells'];b=json.load(open(sys.argv[2]))['cells']
def outs(c): return ''.join(''.join(o.get('text',[])) for o in c['outputs'])
def tag(c): return (c['metadata'].get('tags') or [''])[0]
B=[c for c in b if c['cell_type']=='code']
new=('finding-validation-image-in-training','finding-movie-shown-twice')
for c in B:
    if tag(c) in new: print('NEW',outs(c)[-2500:])
B=[c for c in B if tag(c) not in new]; A=[c for c in a if c['cell_type']=='code']
assert len(A)==len(B)
for x,y in zip(A,B):
    for l in difflib.unified_diff(outs(x).splitlines(),outs(y).splitlines(),n=0,lineterm=''):
        if not l.startswith(('---','+++','@@')): print(tag(y),l[:600])
E
ls $TMPDIR; python3 - <<'E'
import re,json,os
# rebuild the verified copy's outputs from the text dump taken at the start
t=open(os.environ['TMPDIR']+'/nb.txt').read()
print(len(t))
E
git log --oneline -3 -- executed | cat
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
def dump(p):
    out=[]
    for c in json.load(open(p))['cells']:
        if c['cell_type']=='code':
            out.append(((c['metadata'].get('tags')or[''])[0],''.join(c['source'])[:40],''.join((''.join(o.get('text',[]))) for o in c['outputs'])))
    return out
new=dump(T+'/run66.ipynb'); old=open(T+'/nb.txt').read()
import re
norm=lambda s:s.replace('--- out\n','')
oldlines=set(old.splitlines())
for tag,src,o in new:
    for l in o.splitlines():
        if l not in oldlines: print(tag or src,'|',l[:700])
E
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
__pycache__
a.pkl
b2.pkl
b4.pkl
b6.pkl
b8.pkl
bash-edit-diff
bt.py
cmp.py
diff.py
edit2.py
edit_nb.py
nb.txt
orig.ipynb
plugin-tool-staging
prof.py
record-orig.yaml
record.py
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json,os,re
c=json.load(open(os.environ['TMPDIR']+'/run66.ipynb'))['cells']
for x in c:
    for o in x.get('outputs',[]):
        for l in ''.join(o.get('text',[])).splitlines():
            if re.match(r'\[\d',l): print(l)
    e=x['metadata'].get('execution',{})
    if e: 
        from datetime import datetime as D
        k=lambda n:D.fromisoformat(e[n].replace('Z','+00:00'))
        t=(k('shell.execute_reply')-k('iopub.execute_input')).total_seconds() if 'shell.execute_reply' in e else 0
        if t>8: print(x['metadata'].get('tags'),round(t))
E
cat > $TMPDIR/mm.py <<'E'
import os,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np,time
r=np.random.default_rng(int(sys.argv[1])); n=790
S=np.maximum(r.normal(size=(n*10,1459)),0).astype(np.float32); S-=S.mean(0)
B=[(max(0,i*n-9),(i+1)*n) for i in range(10)]
V=np.asfortranarray(r.normal(size=(n+9,80)).astype(np.float32))
def a(): return [V[:h-l].T@S[l:h] for l,h in B]
def b(): return [(S[l:h].T@V[:h-l]).T for l,h in B]
def c():
    o=np.empty((80,1459),np.float32); return [np.matmul(V[:h-l].T,S[l:h],out=o).copy() for l,h in B]
def d(): return [np.concatenate([V[:h-l].T@S[l:h,q:q+365] for q in range(0,1459,365)],1) for l,h in B]
for nm,f in dict(a=a,b=b,c=c,d=d).items():
    f(); t=time.time(); k=0
    while time.time()-t<6: x=f(); k+=1
    print(sys.argv[1],nm,round((time.time()-t)/k*1000,1),'ms same bits',all(np.array_equal(p,q) for p,q in zip(x,a())),flush=True)
E
P=executed/willmore-2010/.venv/bin/python
$P -c "
import numpy,threadpoolctl" 2>/dev/null; $P -c "import numpy as np; np.show_config()" 2>/dev/null | grep -iA8 blas | head -12
for i in 1 2 3 4; do $P $TMPDIR/mm.py $i & done; wait; date -u
```

```
Sat Dec 26 01:20:24 UTC 2026
[3.4 min] 326 natural image runs listed, 228 of them at 60 Hz read
['load-responses'] 204
[5.9 min] 56 movies read, 455800 images
['load-movies'] 148
[63.6 min] 96 neurons fitted
['fits'] 3456
['claim:fig4-two-clusters'] 44
[65.4 min] readings done
None 40
[65.4 min] done
    "blas": {
      "name": "scipy-openblas",
      "found": true,
      "version": "0.3.34.237.2",
      "detection method": "pkgconfig",
      "include directory": "/opt/_internal/cpython-3.13.18/lib/python3.13/site-packages/scipy_openblas64/include",
      "lib directory": "/opt/_internal/cpython-3.13.18/lib/python3.13/site-packages/scipy_openblas64/lib",
      "openblas configuration": "OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY Haswell MAX_THREADS=64",
      "pc file directory": "/project/.openblas"
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; P=executed/willmore-2010/.venv/bin/python
sed -e 's/pickle.dump(o/0 and pickle.dump(o/' $TMPDIR/prof.py >/dev/null
sed -e 's/p=cProfile.Profile(); p.enable(); //; s/p.disable(); //; s/^pstats.*$//; s/^\(pickle.dump(o,open(sys.argv\[2\],.wb.))\);.*/\1/' $TMPDIR/prof.py > $TMPDIR/q.py
(OPENBLAS_CORETYPE=Haswell OPENBLAS_VERBOSE=2 $P $TMPDIR/q.py $PWD $TMPDIR/h.pkl) & (OPENBLAS_VERBOSE=2 $P $TMPDIR/q.py $PWD $TMPDIR/n.pkl) & (OPENBLAS_CORETYPE=SandyBridge $P $TMPDIR/q.py $PWD $TMPDIR/s.pkl) & wait
$P - <<'E'
import pickle,os,sys,numpy as np
sys.path.insert(0,'entries/willmore-2010')
L=lambda f:pickle.load(open(os.environ['TMPDIR']+f'/{f}.pkl','rb'))
n=L('n')
for f in 'hs':
    o=L(f); print(f,'fits differing',[k for k in n['h'] if not np.array_equal(n['h'][k],o['h'][k])],'val preds same bits',all(np.array_equal(n['val'][k],o['val'][k]) for k in n['val']))
E
date -u
```

**Agent calls Bash**

```bash
sed -n 60,560p tools/entry.py | grep -nE "error|problem|append\(" | head -80; python3 - <<'E'
import json,os
c=json.load(open('entries/willmore-2010/reproduce_willmore_2010.ipynb'))
print(c['metadata'],c['nbformat'],c['nbformat_minor'],len(c['cells']))
for i in range(28,40): print(i,c['cells'][i]['cell_type'],c['cells'][i]['metadata'],''.join(c['cells'][i]['source'])[:70].replace('\n','/'))
E
grep -n "notebook" -A4 entries/*/entry.yaml | grep -B1 -A8 "path" | awk 'NR<4'; for f in entries/*/entry.yaml; do n=$(grep -c "path:.*ipynb" $f); [ $n -gt 1 ] && echo $f $n; done | head -4
```

```
Sat Dec 26 01:22:19 UTC 2026
Core: Haswell
Core: Haswell
sec 41.645556926727295
sec 55.040534019470215
sec 69.96403217315674
h fits differing [] val preds same bits True
s fits differing [] val preds same bits False
Sat Dec 26 01:23:30 UTC 2026
```

```
22:        self.errors: list[str] = []
24:    def error(self, where, message: str) -> None:
25:        self.errors.append(f"{where}: {message}")
82:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
85:                 for err in sorted(schema(schema_name).iter_errors(_plain(data)), key=lambda e: list(e.path)))
90:    data, problem = _parsed(path.read_text())
91:    if problem:
92:        report.error(path.relative_to(ROOT), problem)
100:    for message in _schema_errors(path.read_text(), schema_name):
101:        report.error(path.relative_to(ROOT), message)
130:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
135:        report.error(rel / name, "notebook is not listed in entry.yaml")
137:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
141:            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
145:        report.error(rel, "no requirements.in")
147:        report.error(rel, "no requirements.lock.txt; run `tools/entry.py lock`")
151:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
158:                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")
169:            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
172:                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
[... 66 more lines not kept]
```

**Agent**

Pinning the library to its Haswell kernels gives bit-identical fits here and should make results repeat on other processors, so I'll do that. Now the split, with text updated to the new outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/split.py <<'E'
import json,copy,hashlib
D='entries/willmore-2010/'; P=D+'reproduce_willmore_2010.ipynb'
nb=json.load(open(P)); C=nb['cells']; assert len(C)==81
S=lambda c:''.join(c['source'])
def setc(c,s): c['source']=s.splitlines(True)
def F(x,kind=None):
    m=[c for c in C if x in S(c) and (kind is None or c['cell_type']==kind)]; assert len(m)==1,(x,len(m)); return m[0]
def tag(t):
    m=[c for c in C if t in c['metadata'].get('tags',[])]; assert len(m)==1,t; return m[0]
def rep(c,a,b):
    s=S(c); assert s.count(a)==1,(a,s.count(a)); setc(c,s.replace(a,b))
# --- helper
q=D+'strf.py'; s=open(q).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('parts=("bwt", "splits", "whole", "alt", "logistic")):\n    """Every fit of one neuron.','parts=("bwt", "jackknife", "splits", "whole", "alt", "logistic")):\n    """Every fit of one neuron, or those of `parts`.')
r('''        jk = jackknife("bwt", C, stop, allowed=bwt, nlag=10)
        keep("bwt_jackknife_mean", S, np.mean(jk, 0), {}, Sv)
''','''        if "jackknife" in parts:
            jk = jackknife("bwt", C, stop, allowed=bwt, nlag=10)
            keep("bwt_jackknife_mean", S, np.mean(jk, 0), {}, Sv)
''')
r('return fit_cell(args[0], _MOVIES, args[1])','return fit_cell(args[0], _MOVIES, args[1], parts=args[2])')
r('def fit_all(cells, movies, seeds, workers=4):\n    """fit_cell for every neuron,','def fit_all(cells, movies, seeds, parts, workers=4):\n    """fit_cell for every neuron,')
r('[(c, seeds) for c in order]','[(c, seeds, parts) for c in order]')
open(q,'w').write(s)
# --- pieces for notebook 2, before notebook 1 is changed
imp=F('for k in ("OPENBLAS_NUM_THREADS"'); 
rep(imp,'    os.environ[k] = "1"  # many small fits run in parallel processes\n','    os.environ[k] = "1"  # many small fits run in parallel processes\nos.environ["OPENBLAS_CORETYPE"] = "Haswell"  # the same rounding on every x86 processor with AVX2 (see "Rounding" above)\n')
load=[tag('load-responses'),F('def choose_cells','code'),tag('load-movies')]
bwt,lin=tag('claim:table1-bwt-predicts-best'),tag('claim:table1-linear-model')
im=C.index(bwt); assert C[im-1]['cell_type']=='markdown' and S(C[im-1]).startswith('## Alternative models')
alt=C[im-1:im+4]; assert C[im+2] is lin and S(C[im+3]).startswith('**Result')
v2=F('Median E in V2 by model')
fits=tag('fits'); san=F('names = list(fits[ids[0]]["h"])')
def md(s): return dict(cell_type='markdown',id=hashlib.sha1(s.encode()).hexdigest()[:8],metadata={},source=s.splitlines(True))
def code(s,*t): return dict(cell_type='code',execution_count=None,id=hashlib.sha1(('2'+s).encode()).hexdigest()[:8],metadata=dict(tags=list(t)) if t else {},outputs=[],source=s.splitlines(True))
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
N=[]
N.append(md("""# Alternative models of Willmore, Prenger and Gallant (2010), Table 1, from CRCNS v2-1

The second notebook of the entry. `reproduce_willmore_2010.ipynb` holds the header, the checks of the data and every other claim. This one fits the paper's alternative STRF models, and stands apart only to keep each notebook within the time limit.

**Paper.** [doi:10.1523/jneurosci.4099-09.2010](https://doi.org/10.1523/jneurosci.4099-09.2010). **Data set.** [CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), recorded as `unversioned`, 96 V2 neurons. The paper's V1 neurons are not in it.

**Rounding.** The fits are in single precision, and near ties between channels are settled by rounding. The linear algebra library is held to one set of routines, so that a run on another processor rounds the same way.

| Claim | Status |
|---|---|
| table1-bwt-predicts-best, table1-linear-model | tested on V2 |
| table1-spatial-structure, table1-output-nonlinearity, table1-logistic-threshold, table1-contrast-normalization | blocked: no V1 data (V2 values shown) |"""))
N.append(code('''import os

for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"  # many small fits run in parallel processes
os.environ["OPENBLAS_CORETYPE"] = "Haswell"  # the same rounding on every x86 processor with AVX2
import time
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import measures as M
import strf
import v2data

np.set_printoptions(legacy="1.25", suppress=True)  # plain numbers in printed lists
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
started = time.time()


def clock(what):
    print(f"[{(time.time() - started) / 60:.1f} min] {what}")'''))
N.append(md('## Loading and fitting\n\nThe same neurons, images, reserved tenths (the adopted draw) and fitting rule as in the first notebook. The rectified BWT is fitted again as the model to compare with.'))
for c in load:
    c=copy.deepcopy(c); c['id']=hashlib.sha1(('2'+S(c)).encode()).hexdigest()[:8]; N.append(c)
N.append(code('''fits = strf.fit_all(cells, movies, [M.seed("strf-prediction-accuracy")], ("bwt", "alt", "logistic"))
clock(f"{len(fits)} neurons fitted")''','fits'))
N.append(code('''ids = sorted(fits)
trials = {c["id"]: np.concatenate([r["r"] for r in c["val"]], 1)[10:] for c in cells if c["val"]}  # scored frames
full = [c for c in sorted(trials) if M.fully_repeated(trials[c])]
names = list(fits[ids[0]]["h"])
score = {k: {c: M.explained(fits[c]["val"][k], trials[c]) for c in trials} for k in names}


def index(name):  # E over the wavelets; the contrast filter is not one
    return np.array([strf.excitation_index(fits[c]["h"][name][:, :1458] if name == "contrast_filter" else fits[c]["h"][name]) for c in ids])


def summary(k, who):
    x = np.array([score[k][c] for c in who])
    return {"r mean": x[:, 0].mean(), "r median": np.median(x[:, 0]), "EV mean": np.nanmean(x[:, 1]), "EV median": np.nanmedian(x[:, 1])}


print("Neurons:", len(ids), "; with a validation run:", len(trials), "; with at least 10 presentations of every validation image:", len(full))
print("Rectified BWT, to compare with the first notebook:", {q: round(float(v), 3) for q, v in summary("bwt", full).items()}, "; median E", round(float(np.median(index("bwt"))), 2))
fit = pd.DataFrame({k: dict(empty=sum(not fits[c]["h"][k].any() for c in ids), capped=sum(bool(fits[c]["info"][k].get("capped")) for c in ids),
                            median_steps=np.median([fits[c]["info"][k].get("best", np.nan) for c in ids]),
                            median_nonzero=np.median([(fits[c]["h"][k] != 0).sum() for c in ids])) for k in names}).T
print("Fits: STRFs left empty, fits stopped by the iteration limit, steps taken and nonzero weights")
print(fit.to_string())''','sanity'))
N+=alt
a='print("  Rectified BWT, five draws'; t=S(v2); i=t.index(a)
N.append(md('## Claims that need V1 neurons\n\nV2 values of the excitation index for the four blocked claims on Table 1. They decide no outcome.'))
N.append(code(t[:i].rstrip()))
N.append(md('## Summary\n\n'+FAIL+'''

| Claim | Outcome |
|---|---|
| table1-bwt-predicts-best | partially reproduced |
| table1-linear-model | partially reproduced |
| table1-spatial-structure | blocked: data missing |
| table1-output-nonlinearity | blocked: data missing |
| table1-logistic-threshold | blocked: data missing |
| table1-contrast-normalization | blocked: data missing |

Both tested claims hold in V2 and are partial because V1 is not in the data set. The models were fitted under one draw of the reserved tenths only, so the effect of the draw is not known. The formula of E is inferred from the Figure 6 legend. The summary of all claims is in the first notebook.'''))
rep(alt[2],"in one summary, the median explained variance.","in one summary, the median explained variance.")
open(D+'alternative_models.ipynb','w').write(json.dumps(dict(cells=N,metadata=nb['metadata'],nbformat=4,nbformat_minor=5),indent=1,ensure_ascii=False)+'\n')
# --- notebook 1
for c in alt: C.remove(c)
setc(v2,'print("Median E in V2 of the rectified BWT: "+"five draws'.join(['','']) if 0 else 'print("Median E in V2 of the rectified BWT, five draws, last tenths, random frames, whole image:", [round(float(np.nanmedian(index(k))), 2) for k in READ[:8]], "; paper 0.28 (tolerance 0.064)")\n'+t[i:].split('\n',1)[1])
rep(fits,'strf.fit_all(cells, movies, SEEDS)','strf.fit_all(cells, movies, SEEDS, ("bwt", "jackknife", "splits", "whole"))')
f=F('`strf.fit_all` fits every model')
rep(f,'`strf.fit_all` fits every model to every neuron: the adopted STRF, its other readings, ten jackknives and the nine alternative models.','`strf.fit_all` fits every neuron: the adopted STRF, its other readings and ten jackknives. The nine alternative models are in the second notebook.')
h=C[0]
rep(h,"| Claim | Status |","**Rounding.** The fits are in single precision, and near ties between channels are settled by rounding, which can differ between processors. An earlier run on another processor gave every outcome as here, with small differences in some numbers. The largest were in draw 1, where A had 26 neurons and has 23 here. The linear algebra library is now held to one set of routines, so that a run on another processor rounds the same way.\n\n**Second notebook.** `alternative_models.ipynb` holds the claims on Table 1. It stands apart only to keep each notebook within the time limit.\n\n| Claim | Status |")
rep(h,"| table1-bwt-predicts-best, table1-linear-model | tested on V2 |","| table1-bwt-predicts-best, table1-linear-model | tested on V2, in `alternative_models.ipynb` |")
rep(h,"| blocked: no V1 data (V2 values shown) |","| blocked: no V1 data (V2 values shown in `alternative_models.ipynb`) |")
R=lambda t: C[C.index(tag(t))+1]
c=R('claim:fig4-two-clusters'); rep(c,"Three other readings of the pipeline, in the table near the end, do not reach p < 0.001: `bwt_best_mse` and `bwt_whole_image_draw_2` would be partially reproduced, and `bwt_fall_mse`, whose STRFs have few weights, not reproduced.","Four other readings of the pipeline, in the table near the end, do not reach p < 0.001: `bwt_best_mse` and `bwt_whole_image_draw_2` would be partially reproduced, and `bwt_fall` and `bwt_fall_mse`, whose STRFs have few weights, not reproduced.")
c=R('claim:fig4-subclusters'); rep(c,"(0.309, 0.998 and 1.000)","(0.294, 0.998 and 1.000)"); rep(c,"A then has p = 0.309","A then has p = 0.294"); rep(c,"(p = 0.183 and 0.215)","(p = 0.183 and 0.208)")
c=R('claim:prediction-no-cluster-difference'); rep(c,"where A is larger, there is no difference (p from 0.193 to 0.585)","where more scored neurons are in A, there is no difference (p from 0.193 to 0.808)")
c=[x for x in C if 'That suppression is strongest in B2 is not shown.' in S(x)][0]
rep(c,"under draws 1 to 3 a subcluster breaks the order","under draws 2 and 3 a subcluster breaks the order")
rep(c,"in the adopted fit and draw 4. With vectors of length 1 it would in draws 1 and 2 as well, but there","in the adopted fit and in draws 1 and 4. With vectors of length 1 it would in draw 2 as well, but there")
c=R('claim:fig7-excitation-similar'); rep(c,"Draws 1 and 3 give the same outcome, and in draws 2 and 4 two subclusters or fewer peak at 0.","Draw 3 gives the same outcome, and in draws 1, 2 and 4 two subclusters or fewer peak at 0.")
c=R('claim:cluster-a-single-channel'); rep(c,"(0.0874 against 0.0870 at 0 degrees)","(0.0874 against 0.0872 at 0 degrees)")
c=R('claim:fig5b-v2-example'); rep(c,"Draw 3 finds another neuron, e0080, which meets that too, and draws 1, 2 and 4 find none.","Draw 1 finds another neuron, e0022, and draw 3 finds e0080, which meets the stricter rule too; draws 2 and 4 find none.")
c=R('claim:suppression-diverse'); rep(c,"(0.596 against 0.672)","(0.597 against 0.673)"); rep(c,"(0.407)","(0.408)")
c=R('claim:fig6c-cluster-b-more-suppressed'); rep(c,"(0.01, 0.014 and 9.3e-05)","(0.0081, 0.014 and 9.3e-05)"); rep(c,"It also fails when fitting stops at the first fall, and is partially reproduced with the mean of the ten jackknives.","It also fails when fitting stops at the first fall, and with the mean of the ten jackknives.")
c=R('claim:jackknife-excitation-index'); rep(c,"The SEM of reading (a), 0.061, is within tolerance of the paper's 0.064 in the adopted draw, and so it is in draws 1 and 3 (0.061 and 0.058). It is below the tolerance in draws 2 and 4 (0.048 and 0.039) and with the whole image (0.047).","The SEM of reading (a) is 0.060 in the adopted draw and in draw 1, within tolerance of the paper's 0.064. It is below the tolerance in draws 2, 3 and 4 (0.050, 0.057 and 0.038) and with the whole image (0.047).")
c=F('Pooling over scales, the absence'); rep(c,"holds in 16 of the 19 fits when the columns are reshuffled, the adopted test, but in 11 of 19 when the rows are, with 3 partial and 5 not reproduced.","holds in 15 of the 19 fits when the columns are reshuffled, the adopted test, but in 12 of 19 when the rows are, with 2 partial and 5 not reproduced.")
c=F('V2 values for the blocked claims'); setc(c,"## Claims that need V1 neurons\n\nV2 values for the blocked claims, for the reader's interest. They decide no outcome. Those of the alternative models are in `alternative_models.ipynb`.")
c=F('| strf-prediction-accuracy | partially reproduced | yes |')
rep(c,"The alternative models were fitted under one draw only,","The alternative models, in the second notebook, were fitted under one draw only,")
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
e=open(D+'entry.yaml').read()
a='  runtime_minutes: 50\n'; assert a in e
e=e.replace(a,'  runtime_minutes: 45\n- path: alternative_models.ipynb\n  title: Alternative models of Willmore et al. (2010), Table 1\n  runtime_minutes: 45\n'); open(D+'entry.yaml','w').write(e)
s=open(D+'README.md').read()
r("- `reproduce_willmore_2010.ipynb`: the analysis. It takes about 50 minutes, most of it fitting; less on a fast machine.","- `reproduce_willmore_2010.ipynb`: the analysis, but for Table 1. It takes about 45 minutes, most of it fitting; less on a fast machine.\n- `alternative_models.ipynb`: the alternative models of Table 1, for `table1-bwt-predicts-best` and `table1-linear-model`. Also about 45 minutes.")
open(D+'README.md','w').write(s)
E
cp entries/willmore-2010/reproduce_willmore_2010.ipynb $TMPDIR/pre-split.ipynb; cp entries/willmore-2010/strf.py $TMPDIR/strf-orig.py
python3 $TMPDIR/split.py && python3 - <<'E'
import json,ast,builtins
for f in ('reproduce_willmore_2010','alternative_models'):
    C=json.load(open(f'entries/willmore-2010/{f}.ipynb'))['cells']
    defined=set(dir(builtins)); 
    src='\n'.join(''.join(c['source']) for c in C if c['cell_type']=='code'); t=ast.parse(src)
    for n in ast.walk(t):
        if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store): defined.add(n.id)
        elif isinstance(n,(ast.FunctionDef,)): defined.add(n.name)
        elif isinstance(n,ast.arg): defined.add(n.arg)
        elif isinstance(n,ast.alias): defined.add((n.asname or n.name).split('.')[0])
    print(f,len(C),'undefined:',{n.id for n in ast.walk(t) if isinstance(n,ast.Name)}-defined, 'ids unique',len({c['id'] for c in C})==len(C))
    for c in C:
        if 'Median E in V2' in ''.join(c['source']): print(''.join(c['source'])[:900],'\n---')
E
date -u
```

```
reproduce_willmore_2010 76 undefined: set() ids unique True
print("Median E in V2 of the rectified BWT, five draws, last tenths, random frames, whole image:", [round(float(np.nanmedian(index(k))), 2) for k in READ[:8]], "; paper 0.28 (tolerance 0.064)")
print("  Rectified BWT at the peak latency only, five draws:", [round(float(np.median(o["Es"]["peak"])), 2) for o in draws])
print("\nFigure 9 within V2 (no V1 neuron to compare with): cluster A against cluster B, images of each neuron's own training movies")
print("strong: share of images with more than half of the largest predicted response; none: share with a response of zero or less; ratio: range of the suppressive over the excitatory hyperchannel")
for i, (q, name) in enumerate(LAGS.items()):
    x = np.array([fits[c]["fig9"][q] for c in main["neurons"]])
    print(f"  {name}:", "; ".join(f"{m} A {np.nanmedian(x[isA, j]):.3f}, B {np.nanmedian(x[~isA, j]):.3f}, Mann-Whitney p = {stats.mannwhit 
---
alternative_models 16 undefined: set() ids unique True
print("Median E in V2 by model (paper's V2 value, tolerance 0.064) and by reading:")
for m, p in PAPER.items():
    print(f"  {m}: paper {p[2]:.2f}; here", {k: round(float(np.nanmedian(index(k))), 2) for k in p[3]}) 
---
Sat Dec 26 01:24:25 UTC 2026
```

**Agent calls Bash**

```bash
date -u; grep -n "def entry_hash" -A22 tools/entry.py
cat > $TMPDIR/t2.py <<'E'
import os,sys,json,importlib.util
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OPENBLAS_CORETYPE"]="Haswell"
R,TMP=sys.argv[1:3]; sys.path.insert(0,R+'/entries/willmore-2010')
import numpy as np
C=json.load(open(R+'/entries/willmore-2010/alternative_models.ipynb'))['cells']
code=[''.join(c['source']) for c in C if c['cell_type']=='code']
g={}
exec(code[0],g); strf=g['strf']
r=np.random.default_rng(0)
def movie(T):
    im=(r.normal(size=(T,9,9)).repeat(3,1).repeat(3,2)*30+r.normal(size=(T,27,27))*10).astype(np.float32); return dict(img={None:im,3.0:im},mean=im.mean((1,2)),sd=im.std((1,2)))
T=1500; mv=dict(e=movie(T),v=movie(600)); cells=[]
for k in range(4):
    w=r.normal(size=729)*(r.random(729)<.03)
    def rate(m): x=np.maximum(mv[m]['img'][None].reshape(-1,729)@strf.BWT.T@w,0); x=np.roll(x,3)/x.std(); return .3+.3*x
    tr=r.poisson(rate('v')[:,None],(600,12)).astype(float)
    cells.append(dict(id=f'e{k}',index=k,est=[dict(psth=r.poisson(rate('e')).astype(np.float32),n=np.ones(T,int),movie='e',crf=3.0)],val=[dict(psth=tr.mean(1).astype(np.float32),r=tr,n=np.full(600,12),movie='v',crf=3.0)]))
if sys.argv[3]=='nb2':
    g.update(cells=cells,movies=mv)
    for s in code[4:]: exec(compile(s,'nb2','exec'),g)
else:
    sp=importlib.util.spec_from_file_location('old',TMP+'/strf-orig.py'); old=importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
    seeds=[1,2,3,4,5]; a=old.fit_cell(cells[0],mv,seeds)
    b=strf.fit_all(cells[:1],mv,seeds,("bwt","jackknife","splits","whole"))['e0']; c=strf.fit_all(cells[:1],mv,seeds[:1],("bwt","alt","logistic"))['e0']
    for n,x in (('nb1',b),('nb2',c)): print(n,len(x['h']),'same bits',all(np.array_equal(a['h'][k],x['h'][k]) for k in x['h']) and all(np.array_equal(a['val'][k],x['val'][k]) for k in x['val']),'jack',all(np.array_equal(a['jackknife'][k],x['jackknife'][k]) for k in x['jackknife']))
    print('all fits covered',set(b['h'])|set(c['h'])==set(a['h']))
E
P=executed/willmore-2010/.venv/bin/python
($P $TMPDIR/t2.py $PWD $TMPDIR nb2 2>&1 | tail -60 | cut -c1-170) & $P $TMPDIR/t2.py $PWD $TMPDIR same > $TMPDIR/same.log 2>&1 & wait; cat $TMPDIR/same.log; python3 tools/entry.py check entries/willmore-2010; date -u
```

```
Sat Dec 26 01:24:40 UTC 2026
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec2.py <<'E'
import os
T=os.environ['TMPDIR']; s=open(T+'/record.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("s=open(P).read()","s=open(os.environ['TMPDIR']+'/record-orig.yaml').read()"); s=s.replace("import yaml,re","import yaml,re,os",1)
r("0.30 to 0.36 with a positive threshold')","0.30 to 0.35 with a positive threshold (0.36 at most in the run the second round read)')")
r("bwt_best_mse and bwt_whole_image_draw_2 would be partially reproduced and bwt_fall_mse, whose STRFs have few weights, not reproduced. The top division holds in 16 of 19 fits with the columns reshuffled and in 11 of 19 with the rows.","bwt_best_mse and bwt_whole_image_draw_2 would be partially reproduced, and bwt_fall and bwt_fall_mse, whose STRFs have few weights, not reproduced. The top division holds in 15 of 19 fits with the columns reshuffled and in 12 of 19 with the rows.")
r("in the adopted draw and in draws 3 and 4, and not in draws 1 and 2 (raw partial, unit length reproduced).","in the adopted draw and in draws 1, 3 and 4, and not in draw 2 (raw partial, unit length reproduced).")
r("(0.0874 against 0.0870 at 0 degrees), so the second","(0.0874 against 0.0872 at 0 degrees), so the second")
r("(0.01, 0.014 and 9.3e-05). Other readings","(0.0081, 0.014 and 9.3e-05). Other readings")
r("The claim is not reproduced with random reserved frames, with fitting stopped at the first fall, or with","The claim is not reproduced with random reserved frames, with fitting stopped at the first fall, with the mean of the ten jackknives, or with")
r("Under draws 1 to 4 and the last tenths the whole image","Under five other choices of the reserved tenths the whole image")
r(" The mean of the ten jackknives gives partially reproduced.')","')")
r("Under (a) it is within tolerance in draws 1 and 3 too, and below it in draws 2 and 4 (0.048 and 0.039) and with the whole image (0.047).","Under (a) it is within tolerance in draw 1 too (0.060), and below it in draws 2, 3 and 4 (0.050, 0.057 and 0.038) and with the whole image (0.047).")
r("by @@ at most.","by 0.004 at most.")
r("'The conclusion is","'The conclusion is") if False else None
r("'The three readings are now named in the conclusion and the notes. The sentence on the top division now gives the counts for columns and for rows.'","'These readings are now named in the conclusion and the notes, with bwt_fall, which gives N in the present run. The sentence on the top division now gives the counts for columns and for rows (15 and 12 of 19 in the present run).'")
r("('\"Corrected in the notes.\"')","") if False else None
r("'Corrected in the notes.'","'Corrected in the notes. In the present run threshold_aa is 0.35, so the range is 0.30 to 0.35, and the notes give both.'")
r("The deviation is corrected, and the conclusion says where the two normalizations differ.","The deviation is corrected, and the conclusion says where the two normalizations differ. In the present run draw 1 gives R by both, so they differ in draw 2 only.")
r("The conclusion and the notes state this exception,","The conclusion and the notes state this exception (0.0874 against 0.0872 in the present run),")
r("'The conclusion and the notes now say in which draws the SEM","'The conclusion and the notes now say in which draws of the present run the SEM")
r("The alternative models were not fitted under more draws, as the notebook is close to its time limit.","The alternative models were not fitted under more draws, as that would take the notebooks over their time limit. The claim now has its section in a second notebook, alternative_models.ipynb, with the same fits.")
r("The cell numbers it gives are those of the notebook it read.","The cell numbers and values it gives are those of the notebook it read. The revision ran on another processor, where rounding settled some near ties of the single-precision fits otherwise. Every outcome is as before, and some numbers differ, mostly in draw 1. The linear algebra library is now held to one set of routines so that later runs round alike.")
# numbers that moved
i=s.index("Ed='The formula of E"); s=s[:i]+r'''
rn('table1-bwt-predicts-best','1.047 for the mean explained','1.048 for the mean explained')
for c in('table1-bwt-predicts-best','table1-linear-model'): O[c]['notebook']='alternative_models.ipynb'
rn('fig4-two-clusters','A has 13, 26, 39, 38 and 47','A has 13, 23, 39, 38 and 47')
rn('fig4-subclusters','p = 0.309 for A','p = 0.294 for A'); rn('fig4-subclusters','0 and 0.043, 0 and 0, 0.003 and 0.251','0 and 0.047, 0 and 0, 0.003 and 0.244'); rn('fig4-subclusters','0.215 for B','0.208 for B')
rn('prediction-no-cluster-difference','p is 0.420, 0.341, 0.585 and 0.193, with 13 to 26','p is 0.808, 0.341, 0.585 and 0.193, with 10 to 26')
rn('fig7-suppression-by-subcluster','reproduced in the adopted draw and draw 4, and partial in draws 1 to 3; the peak latency gives partial in four draws and not reproduced in draw 3.','reproduced in the adopted draw and draws 1 and 4, and partial in draws 2 and 3; the peak latency gives partial in three draws and not reproduced in draws 2 and 3.')
rn('fig7-excitation-similar','0.453, 0.210, 0.090 in B1','0.453, 0.210, 0.091 in B1'); rn('fig7-excitation-similar','(SEM 0.09, 0.07, 0.03, 0.01)','(SEM 0.09, 0.07, 0.03, 0.02)')
rn('fig7-excitation-similar','the criterion gives partial, partial, not, partial, not.','the criterion gives partial, not, not, partial, not.'); rn('fig7-excitation-similar','it gives reproduced, then partial in the four other draws.','it gives reproduced in the adopted draw and draw 1, and partial in the three others.')
rn('fig4-a2-broad-orientation','0.00046 and 0.00046, 0.029 and 0.054','0.0013 and 0.0013, 0.027 and 0.054'); rn('fig4-a2-broad-orientation','has p from 0.00035 to 0.96','has p from 0.00035 to 0.57')
rn('fig6c-cluster-b-more-suppressed','p is 4.5e-09, 0.00065, 3.9e-05, 0.035 and 1.2e-06','p is 4.5e-09, 1.6e-05, 4.3e-05, 0.035 and 1.2e-06'); rn('fig6c-cluster-b-more-suppressed','p is at most 8.2e-06','p is at most 1.5e-07')
rn('cluster-a-single-channel','6 and 14 of 26','6 and 12 of 23')
rn('fig5b-v2-example','Draw 3 finds one other neuron (e0080) and draws 1, 2 and 4 find none.','Draw 1 finds one other neuron (e0022), draw 3 finds e0080, and draws 2 and 4 find none.')
rn('cluster-b-few-excitatory-many-suppressive','17 of 69','19 of 72'); rn('cluster-b-few-excitatory-many-suppressive','reading (b) 52, 31, 30, 30 and 24','reading (b) 52, 34, 30, 30 and 24')
rn('suppression-diverse','is 0.596 against 0.672','is 0.597 against 0.673'); rn('suppression-diverse','0.72 to 0.83','0.70 to 0.83'); rn('suppression-diverse','0.407 (suppressive)','0.408 (suppressive)')
rn('fig10-frequency-pooling','42 of 69, 31 of 56, 36 of 57','41 of 72, 31 of 56, 35 of 57'); rn('fig10-frequency-pooling','and 14, 6, 5 and 5 over three','and 12, 6, 5 and 5 over three'); rn('fig10-frequency-pooling','(28 to 48%)','(28 to 49%)')
rn('jackknife-excitation-index','The SEM is 0.061,','The SEM is 0.060,')
rn('fig9-suppression-increases-selectivity','0.112 and 0.116 (p = 0.55)','0.113 and 0.116 (p = 0.53)')
assert 'p = 0.309 and 0.998' in d['findings'][8]['statement']; d['findings'][8]['statement']=d['findings'][8]['statement'].replace('p = 0.309 and 0.998','p = 0.294 and 0.998')
'''+s[i:]
open(T+'/record.py','w').write(s)
E
python3 $TMPDIR/rec2.py && python3 $TMPDIR/record.py && python3 tools/entry.py check entries/willmore-2010; date -u
```

```
[] 1334
0 error(s)
Sat Dec 26 01:25:57 UTC 2026
```

**Agent calls Bash**

```bash
grep -nE "0\.309|0\.0870|0\.596|0\.215|16 of|1\.047" entries/willmore-2010/*.ipynb entries/willmore-2010/README.md | cut -c1-200; grep -cE "—| rather" entries/willmore-2010/*.ipynb entries/willmore-2010/README.md; date -u; python3 tools/entry.py all entries/willmore-2010 > $TMPDIR/run.log 2>&1; echo exit $?; tail -20 $TMPDIR/run.log; date -u
```

```
entries/willmore-2010/alternative_models.ipynb:0
entries/willmore-2010/reproduce_willmore_2010.ipynb:0
entries/willmore-2010/README.md:0
Sat Dec 26 01:26:04 UTC 2026
exit 0
Installed kernelspec registry-willmore-2010 in executed/willmore-2010/.venv/share/jupyter/kernels/registry-willmore-2010
0 error(s)
pass  reproduce_willmore_2010.ipynb  (2738 s)
pass  alternative_models.ipynb  (1639 s)
Sat Dec 26 02:39:16 UTC 2026
```

**Agent**

Both notebooks pass, in 46 and 27 minutes. Now I'll check that the outputs match the run the text and record were written from.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
def cells(p): return [c for c in json.load(open(p))['cells']]
def lines(cs): return [l for c in cs for o in c.get('outputs',[]) for l in ''.join(o.get('text',[])).splitlines()]
old=set(lines(cells(T+'/run66.ipynb'))); D='executed/willmore-2010/'
for f in ('reproduce_willmore_2010','alternative_models'):
    cs=cells(D+f+'.ipynb'); new=lines(cs)
    print('##',f,len(new),'errors',sum(o['output_type']=='error' for c in cs for o in c.get('outputs',[])))
    for l in new:
        if l not in old: print('  diff:',l[:330])
    old_only=[l for l in old if l not in set(lines(cells(D+'reproduce_willmore_2010.ipynb'))+lines(cells(D+'alternative_models.ipynb')))]
print('missing from both now:'); [print('  ',l[:200]) for l in old_only]
E
python3 tools/entry.py check entries/willmore-2010; python3 tools/entry.py run entries/willmore-2010 | head -4
python3 - <<'E'
import yaml,re
n=yaml.safe_load(open('attempts/willmore-2010-01.yaml'));o=yaml.safe_load(__import__('subprocess').check_output(['git','show','HEAD:attempts/willmore-2010-01.yaml']))
print('outcomes unchanged',[ (x['claim'],x['outcome'],x.get('seed_sensitive')) for x in n['outcomes']]==[(x['claim'],x['outcome'],x.get('seed_sensitive')) for x in o['outcomes']], 'proposed',any('proposed' in x for x in n['outcomes']))
print(len(n['findings']),len(n['verifications'][1]['results']))
for c in('fig6c-cluster-b-more-suppressed','fig6f-suppression-in-crf','fig5b-v2-example'): print(next(x['notes'] for x in n['outcomes'] if x['claim']==c),'\n')
E
grep -n "minutes" entries/willmore-2010/README.md entries/willmore-2010/entry.yaml; git status --short | grep -v '^??'; date -u
```

```
## reproduce_willmore_2010 586 errors 0
  diff: [4.1 min] 326 natural image runs listed, 228 of them at 60 Hz read
  diff: [6.5 min] 56 movies read, 455800 images
  diff: [43.8 min] 96 neurons fitted
  diff: [45.5 min] readings done
  diff: Median E in V2 of the rectified BWT, five draws, last tenths, random frames, whole image: [0.35, 0.39, 0.36, 0.29, 0.37, 0.29, 0.31, 0.32] ; paper 0.28 (tolerance 0.064)
  diff: [45.5 min] done
## alternative_models 71 errors 0
  diff: [2.2 min] 326 natural image runs listed, 228 of them at 60 Hz read
  diff: [4.7 min] 56 movies read, 455800 images
  diff: [27.2 min] 96 neurons fitted
  diff: Neurons: 96 ; with a validation run: 73 ; with at least 10 presentations of every validation image: 50
  diff: Rectified BWT, to compare with the first notebook: {'r mean': 0.338, 'r median': 0.324, 'EV mean': 0.164, 'EV median': 0.122} ; median E 0.35
  diff:                      empty  capped  median_steps  median_nonzero
  diff: bwt                    0.0     0.0         126.5            96.0
  diff: bwt_best_mse           2.0     0.0         126.5            77.0
  diff: bwt_fall               8.0     0.0         126.5             2.0
  diff: bwt_fall_mse          10.0     0.0         126.5             5.5
  diff: bwt_no_constant        0.0     0.0         126.5            99.5
  diff: bwt_11_lags            0.0     0.0         130.5            99.5
[... 63 more lines not kept]
```

**Agent**

Every result matches, and no outcome changed. One last check: the notebook says the earlier run was on "another processor", which I inferred from the outputs, so I'm looking for direct evidence.

**Agent calls Bash**

```bash
grep -rnoiE "(EPYC [0-9A-Z]+|Xeon[^\"|]{0,40}|Model name.{0,60}|avx512[a-z]*)" transcripts/willmore-2010/*.md | sort | uniq -c | head; git status --short entries attempts questions; date -u
```

```
1 transcripts/willmore-2010/author-revise-1.md:389:Model name|Flags" | cut -c1-2000 | tr ' ' '\n' | grep -E "avx|Xeon|EPY
      4 transcripts/willmore-2010/author-revise-1.md:533:AVX512
      1 transcripts/willmore-2010/author-revise-1.md:533:AVX512CD
      1 transcripts/willmore-2010/author-revise-1.md:533:AVX512F
 M attempts/willmore-2010-01.yaml
 M entries/willmore-2010/README.md
 M entries/willmore-2010/entry.yaml
 M entries/willmore-2010/reproduce_willmore_2010.ipynb
 M entries/willmore-2010/strf.py
?? entries/willmore-2010/alternative_models.ipynb
Sat Dec 26 02:39:44 UTC 2026
```

**Agent calls Bash**

```bash
sed -n 380,395p transcripts/willmore-2010/author-revise-1.md | cut -c1-400; sed -n 525,536p transcripts/willmore-2010/author-revise-1.md | cut -c1-500; grep -c avx512 /proc/cpuinfo
```

````
18	#
19	# Data the paper used (Methods, Data collection; Results, paragraph 1): well isolated single neurons
20	# in parafoveal V1 (46) and V2 (96) of three awake, fixating male Macaca mulatta, tungsten
[... 858 more lines not kept]
```

**Agent calls Bash**

```bash
P=paper/10.1523-jneurosci.4099-09.2010.txt; grep -n -i -E "reshuffl|randomiz|jackknif|dominated|subcluster|Figure 7|diverse|hyperchannel" $P | cut -c1-1800; lscpu | grep -E "Model name|Flags" | cut -c1-2000 | tr ' ' '\n' | grep -E "avx|Xeon|EPYC|AMD|Intel" | tr '\n' ' '; cat entries/willmore-2010/v2data.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

    C0=strf.Cell(c['est']); (tr,st,te),_=C0.split("draw",np.random.default_rng([S[0],c['index']]))
    P,_,_=strf._join(c['est'],mov,True); X=strf.channels("bwt",P,None,None,tr); m,s=strf.standardize(X,tr); X=((X-m)/s).astype(np.float32)
    h,i=strf.boost(strf.Columns(X,C0.y,np.array_split(tr,10)),st); out[c['id']]=h['best']
    print(c['id'],i['best'],round(strf.excitation_index(h['best']),5),(h['best']!=0).sum(),round(time.time()-t,1),flush=True)
[... 9 more lines not kept]
````

**Agent**

I've worked through every point in the round-2 report. No outcome changed, and I proposed no changes. The entry passes its checks, and both notebooks ran cleanly within the time limit (46 and 27 minutes). Nothing is committed.

The 33 claims still stand at 6 reproduced, 8 partially reproduced, 7 not reproduced and 12 blocked. The verifier agreed with all of them, and no finding is rated `critical`, so there was none to review.

## Corrected wording
- **`fig6c`:** the difference between clusters A and B is now "partly", not "largely", by construction. The text says which draws and fits change the result.
- **`fig6f`:** the one alternative fit that would reproduce the claim is now stated. A guess about how the paper's figure looks is gone.
- **`strf-prediction-accuracy` and `prediction-correlation`:** both now say which alternative fits put the median correlation outside the tolerance.
- **`fig4-two-clusters`:** the alternative fits that fail are now named.
- **Table 1 claims:** the conclusions now say that the effect of the random draw is unknown.
- **Assumptions:** the inferred formula for the excitation index is now listed under each tested outcome that uses it.
- **Smaller points:** all the other sentences the report questioned are fixed.

## Added
- **Outputs:** the share of training frames shown only once (95% in the median neuron), and separate cells for two data findings.
- **Shared validation image:** leaving it out changes a neuron's correlation by at most 0.004.
- **New minor finding:** three neurons were shown the same training movie twice.

## Changes you might not expect
- **Second notebook:** the first full reruns went over the 60-minute limit on this slower machine. I moved the Table 1 models to `alternative_models.ipynb`; the fits are the same.
- **Some numbers moved:** results depend slightly on the processor, because rounding settles near-ties in the fits. This run differs from the verified one in some numbers, mostly in draw 1, and the text and record now match it. I fixed the math library's CPU setting so later runs should repeat, but I couldn't test that on another processor.

## Not done
- **More draws for the Table 1 models:** they would exceed the time limit.
- **Explained variance shortfall:** its exact size is still unknown, because the paper's formula could not be obtained.
- **Questions for a reader:** none added, as the verifier found no misreading that changes an outcome.

## End of run

41 turns, 241 minutes, $9.35 at API prices, result: success.
