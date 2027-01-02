# song-2023 · verifier-2 · run 53236387468

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100 | xargs ls -la; cat round-1-report.md; f=$(find . -name '*.y*ml' | grep -v '^./\.'); for i in $f; do echo "=== $i"; cat $i; done
```

```
<persisted-output>
Output too large (135.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8db085e2-cf55-4e71-9622-befd9bc26a44/tool-results/b5sg69z0s.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner    4670 Jan  2 03:25 ./README.md
-rw-r--r-- 1 runner runner  104135 Jan  2 03:42 ./paper/10.3389-fnhum.2023.1221944.txt
-rw-r--r-- 1 runner runner 3207101 Jan  2 03:25 ./reproduce_song_2023.ipynb
-rw-r--r-- 1 runner runner   11707 Jan  2 03:25 ./round-1-report.md
-rw-r--r-- 1 runner runner   75130 Jan  2 03:25 ./song-2023-01.yaml
-rw-r--r-- 1 runner runner   51284 Jan  2 03:25 ./song-2023.yaml
-rw-r--r-- 1 runner runner   52557 Jan  2 03:25 ./song.py
# Verifier report, round 1: Song et al. (2023), ds004562 v1.0.4

My outcomes for the 30 claims are 26 reproduced, 3 partially reproduced, 1 not reproduced and 0 blocked. Numbers in brackets are notebook cell indices. Where the claims file names a best-supported reading (Harvard-Oxford atlas, at least one significant voxel), I judged on that one.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig4a-speed-by-context | reproduced | Day 2 gives 1.721 and 2.439 dots/s. Both values are within tolerance under all three readings [15]. |
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "round-1-report.md"
}
```

```
1	# Verifier report, round 1: Song et al. (2023), ds004562 v1.0.4
2	
3	My outcomes for the 30 claims are 26 reproduced, 3 partially reproduced, 1 not reproduced and 0 blocked. Numbers in brackets are notebook cell indices. Where the claims file names a best-supported reading (Harvard-Oxford atlas, at least one significant voxel), I judged on that one.
4	
5	## A. Outcomes
6	
7	| Claim | My outcome | Reason |
8	|---|---|---|
9	| fig4a-speed-by-context | reproduced | Day 2 gives 1.721 and 2.439 dots/s. Both values are within tolerance under all three readings [15]. |
10	| fig4a-day2-improvement | reproduced | Day 2 exceeds day 1 in every context (+0.017, +0.246, +0.146) and in the mean (+0.136). None of these is significant (p ≥ 0.095), and the test is not judged [17]. |
11	| fig4a-rotations-comparable | reproduced | p = 0.1886 and 0.9870, identical to the paper [19]. |
12	| fig4a-mirror-faster | reproduced | All four p-values equal the paper's, with mirror faster [21]. |
13	| fig4a-performance-above-zero | reproduced | The lowest 95% CI bound is 1.213 [23]. |
14	| fig4b-trajectories-follow-direction | reproduced | On day 2, every direction in every context has a share of at least 0.798, against the 0.5 cut-off [25]. |
15	| fig5a-erasing-activation | reproduced | All nine regions are found in all three contexts. Only the local-maximum reading with Harvard-Oxford gives partial, because DLPFC has no peak at -90 [29]. |
16	| fig5a-contexts-alike | reproduced | No region differs between contexts. Dice is 0.90 to 0.92 [31]. |
17	| fig5b-preparation-activation | reproduced | All eight regions are found, and 68% of the preparation voxels are also active in erasing [33]. ACC under AAL rests on 24 voxels. |
18	| fig5b-preparation-versus-erasing | reproduced | Against +90, voxels and largest t both fall in DLPFC, BG and cerebellum and rise in OP [35]. All three regions are still significant in preparation, contrary to the Discussion's stronger wording. |
19	| fig6-visual-directi
[... 88 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Song et al. (2023) from OpenNeuro ds004562
2	
3	Tests the findings of [Song et al. (2023)](https://doi.org/10.3389/fnhum.2023.1221944) on
4	[OpenNeuro ds004562](https://openneuro.org/datasets/ds004562/versions/1.0.4), snapshot 1.0.4: fMRI of 22 people who
5	erased dots with a cursor that was rotated by +90 or -90 degrees or mirrored.
6	
7	| Claim | Outcome |
8	|---|---|
9	| Erasing speed 1.7 dots/s in rotation and 2.4 in mirror contexts | Reproduced |
10	| Slightly faster on day 2 than on day 1 | Reproduced |
11	| The two rotation contexts do not differ in speed | Reproduced |
12	| Mirror is faster than either rotation on both days | Reproduced |
13	| Speed above zero in every context | Reproduced |
14	| Cursor trajectories follow the required direction | Reproduced |
15	| Nine regions active during erasing | Reproduced (assumption) |
16	| Same regions active in the three contexts | Reproduced (assumption) |
17	| Preparation activates eight regions, largely those of erasing | Reproduced (assumption) |
18	| Less DLPFC, basal ganglia and cerebellum, more occipital pole, in preparation | Reproduced |
19	| Visual direction decoded from the occipital area | Reproduced |
20	| Movement direction decoded from nine regions | Reproduced (assumption) |
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l song-2023*.yaml; head -c 48000 song-2023-01.yaml | head -c 28000
```

```
1073 song-2023-01.yaml
   793 song-2023.yaml
  1866 total
schema_version: 3
id: song-2023-01
datasets:
- archive: openneuro
  id: ds004562
  version: 1.0.4
  doi: 10.18112/openneuro.ds004562.v1.0.4
  relation: primary
paper: doi:10.3389/fnhum.2023.1221944
date: 2027-01-01
entry: song-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 song-2023-01.yaml | head -c 28000
```

```
performance-negative-correlation
  outcome: reproduced
  notebook: reproduce_song_2023.ipynb
  output: claim:fig10b-mirror-performance-negative-correlation
  notes: 188772 voxels, 80.1% of those tested, have a significant negative slope (largest t 9.70), and
    all thirteen regions hold some. Draper-Stoneman gives 190332 voxels and the same outcome. Over the
    five seeds 186700 to 192840 voxels are significant. When a region must hold a local maximum of the
    CONN atlas, SMA, basal ganglia and hippocampus have none, which would make the outcome partially reproduced.
    The accuracies come from training and test data of the same blocks. With held-out blocks 1216 voxels
    are significant (smallest pFWE 0.020, 1000 permutations). A signal that belongs to single blocks raises
    such accuracies. In a simulation with a pattern for each block and none for the context they are 18
    to 50 points above chance, and with held-out blocks within 3 points of it. The correlation is therefore
    reproduced as the paper computed it, and does not by itself show that the representation of context
    varies with performance. Without sub-12, sub-14 and sub-18 the slope is significant in 183165 voxels
    and all thirteen regions are found. With 80% of the brain significant the list of regions tells little,
    as the map touches every region of the atlas. Open for the authors is which atlas was used and when
    a region was called significant.
  deviations:
  - The images are preprocessed in Python after the steps of SPM12 (Methods, MR imaging and pre-processing).
    ANTs registration replaces unified segmentation, cubic interpolation replaces 7th-degree splines,
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 song-2023-01.yaml
```

```
n the region" is a weak test when maps are large. The
      rule comes from the claims file and is applied correctly.
    response: The same table covers this map, and the conclusion says that the list is a weak test. Outcome
      unchanged, as the rule is the criterion's.
  - claim: rotation-vs-mirror-no-whole-brain-result
    agrees: true
    outcome: reproduced
    reason: No voxel is significant. The smallest pFWE is 0.064 to 0.076 by seed, and 0.057 with the code's
      outlier rule, so the margin is thin [45]. Problem 3, affects a conclusion. The null result is close
      to threshold, and two open choices were not varied, the TFCE height and extent parameters with variance
      smoothing, and the covariate, computed only with outlier trials left out. Either choice could change
      the outcome.
    response: Run with 5000 permutations each, with the covariate from all trials, with the variance smoothed,
      with E = 1, with H = 1, with 26 neighbours, with the outlier rule of the code, and without sub-12,
      sub-14 and sub-18. The smallest pFWE is 0.056 to 0.176 and no voxel is significant in any, so the
      outcome stands without an assumption.
  - claim: fig9-preparation-rotation-vs-mirror-op
    agrees: true
    outcome: reproduced
    reason: 2605 OP voxels at pFWE < 0.05, 1720 at < 0.01 [47].
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 song-2023.yaml
```

```
# Claims for Song et al. (2023), Frontiers in Human Neuroscience,
# doi:10.3389/fnhum.2023.1221944, whose data are in OpenNeuro ds004562.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at.
#
# TEXT READ: the version of record as served by PubMed Central (PMC10562562, JATS flattened to text),
# main text with Methods and figure legends. The article cites no supplement. The figures themselves
# were not available (no PDF), so nothing here is read off an image. The extracted text has lost the
# displayed equations (the erasing-speed formula and the three transformation matrices); the speed is
# defined in words in Methods, Task performance, and computed in the code.
#
# CODE READ: github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation, commit
# 81be0e3ae13344b284fac5c7fc0de5e78a1069d5 (MATLAB, SPM12, CONN, The Decoding Toolbox). It holds the
# stimulus script, the behavioural analysis and its tests, the preprocessing, both first-level models,
# every decoding design and the group-level SPM models. It does NOT hold the TFCE step, the FDR step,
# any ROI extraction or ROI test, or any atlas or region labelling. It also holds the participants'
# behavioural result files (.mat); these were not opened.
#
# DATA THE PAPER USED: 23 right-handed adults scanned, one excluded for an incomplete scan, 22
[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 song-2023.yaml
```

```
t mirror and five for +90 against mirror, averaged over the ten
    (Methods, decoding analysis 5; Step3_mvpa06_PreparePeriod04). The group test is a one-sample
    t-test with no covariate (Methods and Step3_mvpa06_PreparePeriod06). Reproduced when OP (R) has
    voxels with pFWE < 0.05.
- id: fig9-preparation-cerebellum-fdr
  statement: >-
    With weaker control for multiple comparisons (FDR), the cerebellum might also differentiate
    rotation from mirror contexts during preparation.
  source: >-
    Results, Decoding results for visual, movement, and task-context representations, paragraph 3;
    Figure 9
  quote: >-
    Figure 9 displays voxels with weak control for multiple comparisons (i.e., FDR < 0.05, corrected
    for the whole brain, n = 22, one-sided, TFCE). This suggests that the cerebellum might also
    differentiate between the rotation and mirror contexts during the preparation period.
  statistics:
  - test: one-sided group t-test, TFCE
    p: 0.05
    p_relation: "<"
    corrected: FDR over the whole brain
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v; cat > $TMPDIR/d.py <<'E'
import json,os,sys,base64
nb=json.load(open('reproduce_song_2023.ipynb'));T=os.environ['TMPDIR']+'/v/'
out=open(T+'nb.txt','w');idx=[]
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']);ids=c.get('metadata',{})
    out.write(f"\n######## [{i}] {c['cell_type']} id={c.get('id')} meta={ids}\n{s}\n")
    k=0
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if o['output_type']=='error':t=str(o)
        out.write('--- OUT\n'+t+'\n')
        for m,v in o.get('data',{}).items():
            if m.startswith('image/'):
                p=T+f'c{i}_{k}.'+m[6:9];k+=1
                open(p,'wb').write(base64.b64decode(''.join(v)));idx.append(p)
print(idx)
E
python3 $TMPDIR/d.py; wc -c $TMPDIR/v/nb.txt; grep -n '^######## ' $TMPDIR/v/nb.txt; echo $TMPDIR
python3 -c "
import yaml,collections
a=yaml.safe_load(open('song-2023-01.yaml'));c=yaml.safe_load(open('song-2023.yaml'))
print(len(a['outcomes']),len(c['claims']),[x['id'] for x in c['claims']]==[x['claim'] for x in a['outcomes']],collections.Counter(x['outcome'] for x in a['outcomes']),sum(x.get('assumed',False) for x in a['outcomes']))"
```

```
['/tmp/claude-1001/v/c5_0.png', '/tmp/claude-1001/v/c7_0.png', '/tmp/claude-1001/v/c9_0.png', '/tmp/claude-1001/v/c15_0.png', '/tmp/claude-1001/v/c19_0.png', '/tmp/claude-1001/v/c22_0.png', '/tmp/claude-1001/v/c25_0.png', '/tmp/claude-1001/v/c28_0.png', '/tmp/claude-1001/v/c34_0.png', '/tmp/claude-1001/v/c39_0.png', '/tmp/claude-1001/v/c42_0.png', '/tmp/claude-1001/v/c45_0.png', '/tmp/claude-1001/v/c48_0.png', '/tmp/claude-1001/v/c55_0.png', '/tmp/claude-1001/v/c58_0.png', '/tmp/claude-1001/v/c61_0.png', '/tmp/claude-1001/v/c64_0.png', '/tmp/claude-1001/v/c67_0.png', '/tmp/claude-1001/v/c70_0.png', '/tmp/claude-1001/v/c73_0.png', '/tmp/claude-1001/v/c78_0.png', '/tmp/claude-1001/v/c81_0.png', '/tmp/claude-1001/v/c85_0.png', '/tmp/claude-1001/v/c85_1.png', '/tmp/claude-1001/v/c88_0.png', '/tmp/claude-1001/v/c88_1.png', '/tmp/claude-1001/v/c91_0.png', '/tmp/claude-1001/v/c95_0.png', '/tmp/claude-1001/v/c97_0.png', '/tmp/claude-1001/v/c100_0.png', '/tmp/claude-1001/v/c103_0.png', '/tmp/claude-1001/v/c108_0.png', '/tmp/claude-1001/v/c111_0.png', '/tmp/claude-1001/v/c114_0.png', '/tmp/claude-1001/v/c118_0.png', '/tmp/claude-1001/v/c121_0.png']
191427 /tmp/claude-1001/v/nb.txt
2:######## [0] markdown id=c000 meta={}
54:######## [1] code id=c001 meta={'execution': {'iopub.execute_input': '2027-01-02T02:34:16.740605Z', 'iopub.status.busy': '2027-01-02T02:34:16.740480Z', 'iopub.status.idle': '2027-01-02T02:34:23.866276Z', 'shell.execute_reply': '2027-01-02T02:34:23.865610Z'}}
86:######## [2] markdown id=c002 meta={}
93:######## [3] code id=c003 meta={'execution': {'iopub.execute_input': '2027-01-02T02:34:23.867929Z', 'iopub.status.busy': '2027-01-02T02:34:23.867741Z', 'iopub.status.idle': '2027-01-02T02:52:27.815938Z', 'shell.execute_reply': '2027-01-02T02:52:27.815167Z'}, 'tags': ['process']}
102:######## [4] markdown id=c004 meta={}
107:######## [5] code id=c005 meta={'execution': {'iopub.execute_input': '2027-01-02T02:52:27.817402Z', 'iopub.status.busy': '2027-01-02T02:52
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i -E 's/ meta=\{.execution.*(.tags.: .*)\}$/ \1/' $TMPDIR/v/nb.txt; wc -c $TMPDIR/v/nb.txt; head -c 29000 $TMPDIR/v/nb.txt
```

```
181599 /tmp/claude-1001/v/nb.txt

######## [0] markdown id=c000 meta={}
# Reproducing Song et al. (2023) from OpenNeuro ds004562

**Paper.** Song et al. (2023), Neural representations for multi-context visuomotor adaptation and the impact of common representation
on multi-task performance, Frontiers in Human Neuroscience, doi:10.3389/fnhum.2023.1221944.

**Dataset.** OPENNEURO:ds004562, snapshot 1.0.4 (doi:10.18112/openneuro.ds004562.v1.0.4). The paper names no version, so the most
recent published snapshot is used. It holds fMRI of 23 people during visuomotor adaptation, their behaviour on two days and the raw
behavioural files. Everything is streamed.

**Claims.** From `claims/song-2023.yaml`, which was written from the version of record at PubMed Central (PMC10562562), text and legends
without the figure images, and the paper's code at commit 81be0e3. Letters such as S, O or T below refer to the shared methods in
that file.

**Inputs from outside the dataset.** The atlases of CONN, the intracranial mask of SPM12, the Juelich atlas of FSL and the MNI152NLin6Asym template,
pinned in `song.py`.

All 30 claims are tested and none is blocked.
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/v/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/v/nb.txt | head -c 29000
```

```
n == len(found) else "partially_reproduced" if 2 * n >= len(found) else "not_reproduced"

def judge(sig, t, wanted, show=True):
    """R: the regions found, under each reading of atlas, presence and premotor area; the counting rule of the claims file."""
    pk = peaks(t, sig); out = {}; table = {}
    for a, at in (("a", "HO"), ("b", "AAL")):
        for pm in ((1, 2) if "PM" in wanted else (1,)):
            m = [extra["PM_BA6"] if (w == "PM" and pm == 2) else REG[at][w] for w in wanted]
            for p, v in (("i", sig), ("ii", pk)):
                n = [int((v & k).sum()) for k in m]; name = f"{a},{p}" + (f",PM{pm}" if "PM" in wanted else "")
                out[name] = outcome([x > 0 for x in n]); table[name] = n
    if show:
        m = [REG["HO"][w] for w in wanted]; d = pd.DataFrame(table, index=wanted).T.astype(float)
        d.loc["largest t"] = [t[k].max() for k in m]; d.loc["region size"] = [k.sum() for k in m]
        print("voxels (i) or local maxima (ii) found, by reading (atlas a Harvard-Oxford, b AAL):"); print(d.round(1).to_string(float_format=lambda x: f"{x:g}"))
        print("outcomes:", out)
    return out

def show_map(t, sig, title, wanted=None, values=None, ylabel=None, sig2=None, label2=None):
    """Significant t on the template, and below it the subjects' values behind it, by region."""
[... 359 more lines not kept]
```

```
c038 'tags': ['claim:fig5a-contexts-alike']
S3 = {c: U["main", "main", c][1] for c in CTX}
t = pd.DataFrame({c: [int((S3[c] & REG["HO"][w]).sum()) for w in WANT5A] for c in CTX}, index=WANT5A); t["same"] = (t[CTX] > 0).nunique(axis=1) == 1
print(t.to_string()); print("regions in which the contexts differ:", int((~t.same).sum()))
for at, pm in (("HO", 2), ("AAL", 1), ("AAL", 2)):
    f = [[bool((S3[c] & (extra["PM_BA6"] if w == "PM" and pm == 2 else REG[at][w])).any()) for c in CTX] for w in WANT5A]; print(f"atlas {at}, PM reading {pm}: differ in", sum(len(set(x)) > 1 for x in f))
pk = {c: peaks(U["main", "main", c][0], S3[c]) for c in CTX}; print("presence reading (ii): differ in", [w for w in WANT5A if len({bool((pk[c] & REG["HO"][w]).any()) for c in CTX}) > 1])
for i, j in ((0, 1), (0, 2), (1, 2)): a, b = S3[CTX[i]], S3[CTX[j]]; print(f"Dice {CTX[i]} and {CTX[j]}: {2 * (a & b).sum() / (a.sum() + b.sum()):.3f}")
fig, ax = plt.subplots(1, 7, figsize=(13, 2.4)); n = sum(S3[c].astype(int) for c in CTX)
for a, z in zip(ax, (-50, -26, -2, 14, 30, 46, 62)): a.imshow(t2[:, :, (z + 70) // 2].T, origin="lower", cmap="gray", vmax=9000); i = a.imshow(np.where(n > 0, n, np.nan)[:, :, (z + 70) // 2].T, origin="lower", cmap="viridis", vmin=1, vmax=3); a.axis("off"); a.set_title(f"z = {z}")
plt.colorbar(i, ax=ax, ticks=[1, 2, 3], label="contexts"); fig.suptitle("Number of contexts in which a voxel is active during erasing"); plt.show()
--- OUT
            rotation+90  rotation-90  mirror  same
LOC                6942         7277    7629  True
S1                 3766         3661    4143  True
M1                 4949         4947    5511  True
PM                 4949         4947    5511  True
SMA                1255         1261    1257  True
PPA                5202         5287    5836  True
BG                 2045         1933    2235  True
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 $TMPDIR/v/nb.txt | head -c 29000
```

```
id_z = song.grid_points()[..., 2]; pm = sig & REG["HO"]["PM"]; print(f"premotor voxels: {int(pm.sum())}, of which below z = 40 mm (ventral): {int((pm & (x < 40)).sum())}; area 6 of the Juelich atlas: {int((sig & extra['PM_BA6']).sum())}")
show_map(t, sig, 'Movement direction, TFCE pFWE < 0.05', WANT, G["movement"], "accuracy minus 50%")
--- OUT
38761 voxels at pFWE < 0.05, largest t 7.93
voxels (i) or local maxima (ii) found, by reading (atlas a Harvard-Oxford, b AAL):
              M1   BG   PM  cerebellum  SMG  DLPFC  ACC  temporal  thalamus
a,i,PM1     2394  977 2394        1612   16   1205  248      1188      1267
a,ii,PM1       4    4    4          10    0      1    3         3         0
a,i,PM2     2394  977 1937        1612   16   1205  248      1188      1267
a,ii,PM2       4    4    4          10    0      1    3         3         0
b,i,PM1     1872 1214 1872        1844   34   1378  306      2425      1098
b,ii,PM1       5    3    5          10    0      6    2         9         1
b,i,PM2     1872 1214 1937        1844   34   1378  306      2425      1098
b,ii,PM2       5    3    4          10    0      6    2         9         1
largest t    5.1  4.8  5.1         4.1  2.9    4.1  3.5       4.1         7
region size 8634 3299 8634       22705 4054   5667 2593     11099      2635
outcomes: {'a,i,PM1': 'reproduced', 'a,ii,PM1': 'partially_reproduced', 'a,i,PM2': 'reproduced', 'a,ii,PM2': 'partially_reproduced', 'b,i,PM1': 'reproduced', 'b,ii,PM1': 'partially_reproduced', 'b,i,PM2': 'reproduced', 'b,ii,PM2': 'partially_reproduced'}
by seed (reading a,i): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced'] | code's outlier rule: reproduced
regions found at pFWE < 0.01: ['M1', 'BG', 'PM', 'temporal', 'thalamus']
premotor voxels: 2394, of which below z = 40 mm (ventral): 560; area 6 of the Juelich atlas: 1937
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116001 $TMPDIR/v/nb.txt | head -c 29000
```

```
7 voxels, all within 4 mm of the occipital lobe, and is not a stable region of its own (fig9-preparation-cerebellum-fdr), so this test says little about the cerebellum. With the smoothed map the constant is positive and significant, t = 2.161 and one-sided p = 0.0215, but outside the tolerance around the paper's t of 3.978. With the unsmoothed map it is not significant (t = 1.652, p = 0.057), which alone would be not reproduced. Over the five seeds t is 1.90 to 2.17 (smoothed) and 1.33 to 1.87 (unsmoothed), and the outcome is the same. The region of 18 voxels from 50000 permutations gives t = 2.07 (smoothed, p = 0.026) and 1.49 (unsmoothed, p = 0.077). Its 8 voxels more than 2 mm from the occipital lobe give 1.95 (p = 0.032) and 0.84 (p = 0.204). Open for the authors is how the region was drawn, its size, and which map its value came from. Assumed that the value of the region is the mean of the normalized and smoothed map (reading a), as that is the map of every group analysis in the paper. The paper does not say.

######## [83] markdown id=c077 meta={}
## Decoding accuracy against performance

######## [84] markdown id=c078 meta={}
### `fig10a-rotation-performance-negative-correlation`

> Across participants, mean rotation performance correlated negatively with the accuracy of decoding -90 against +90 in regions including premotor area, M1, SMA, superior frontal gyrus, ACC, DLPFC, middle temporal gyrus, temporal pole and cerebellum.

Results, Task-context representation commonality correlates to task performance, paragraph 2; Figure 10A.

######## [85] code id=c079 'tags': ['claim:fig10a-rotation-performance-negative-correlation']
WANT10A = ["PM", "M1", "SMA", "SFG", "ACC", "DLPFC", "MTG", "TP", "cerebellum"]; sig, t = sigmap("A-"), tmap("A-")
print(f"{int(sig.sum())} voxels at pFWE < 0.05, largest t (negative slope) {t.max():.2f}, smallest pFWE {T['A-', 0]['fwe'].min():.4f}"); J = judge(sig, t, WANT10A)
print("by seed (a,i,PM1):", [judge(sigmap("A-", x), t, WANT10
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +145001 $TMPDIR/v/nb.txt | head -c 29000
```

```
s>

######## [101] markdown id=c094 meta={}
**Result: Not reproduced, resting on an assumption.** Both regions tell the two rotations apart (2310 and 1491 voxels), but both also hold voxels with a significant negative correlation, 904 in SPL and 63 in the precuneus. Over the five seeds these are 831 to 904 and 23 to 63. AAL gives 351 and 159. The precuneus comes close to the paper's pattern, with 1.1% of its 5613 voxels correlated. When a region must hold a local maximum of the CONN atlas, the pattern holds in the precuneus and not in SPL, which would be partially reproduced. The map of Figure 10A comes from accuracies with training and test data from the same blocks, so it may follow signals of single blocks (fig10a-rotation-performance-negative-correlation). Open for the authors is which atlas was used and when a region was called significant. Assumed that a region is found when it holds at least one significant voxel, with regions from the atlas of CONN (readings a and i). The paper names no atlas and no rule. Its figures label coloured areas, it uses CONN, and its region names match that atlas.

######## [102] markdown id=c095 meta={}
### `rotation-decoding-regions-mostly-correlated`

> Most of the areas that distinguished the two rotation contexts also showed a negative correlation between mean rotation performance and the accuracy of decoding the two contexts.

Discussion, Differentiating rotation from mirror structure and distinguishing rotations angles, paragraph 3; Figures 8 and 10A.

######## [103] code id=c096 'tags': ['claim:rotation-decoding-regions-mostly-correlated']
W8 = ["precuneus", "SPL", "SMG", "BG", "M1", "SMA", "ACC", "MTG", "TP", "hippocampus", "cerebellum"]
def most(x=0, at="HO"):
    d, c = sigmap("rotations", x), sigmap("A-", x); f = [w for w in W8 if (d & REG[at][w]).any()]; g = [w for w in f if (c & REG[at][w]).any()]; return len(g), len(f), (d & c).sum() / max(1, d.sum())
for at in ("HO", "AAL"): a, n, v = most(0, at); print(f"atlas {at}
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +174001 $TMPDIR/v/nb.txt
```

```
are active during erasing against 34.7% of all voxels. Open for the authors is which atlas was used and when a region was called significant. Assumed that a region is found when it holds at least one significant voxel, with regions from the atlas of CONN (readings a and i). The paper names no atlas and no rule. Its figures label coloured areas, it uses CONN, and its region names match that atlas.

######## [123] markdown id=c116 meta={}
## Summary

26 claims are reproduced, 1 partially and 3 not. 12 outcomes rest on an assumption about a method the paper leaves open, and the other
readings are shown in each section. No outcome changes with the seed. Counts of voxels can differ by a few from one type of processor to another.

| Claim | Outcome |
|---|---|
| Erasing speed 1.7 dots/s in rotation and 2.4 in mirror contexts | Reproduced |
| Slightly faster on day 2 than on day 1 | Reproduced |
| The two rotation contexts do not differ in speed | Reproduced |
| Mirror is faster than either rotation on both days | Reproduced |
| Speed above zero in every context | Reproduced |
| Cursor trajectories follow the required direction | Reproduced |
| Nine regions active during erasing | Reproduced (assumption) |
| Same regions active in the three contexts | Reproduced (assumption) |
| Preparation activates eight regions, largely those of erasing | Reproduced (assumption) |
| Less DLPFC, basal ganglia and cerebellum, more occipital pole, in preparation | Reproduced |
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import yaml,re,glob
n=lambda s:re.sub(r'[\W_]+','',s).lower()
p=n(open(glob.glob('paper/*')[0]).read());c=yaml.safe_load(open('song-2023.yaml'))
for x in c['claims']:
    for part in re.split(r'\s\.\.\.\s',x['quote']):
        if n(part) not in p: print(x['id'],'QUOTE?',part[:150])
E
python3 $TMPDIR/q.py
grep -n -i -E 'context_pairs|DIFFERS|seed|unwarp' song.py | head -40
grep -n -i -E 'field of view|FOV|voxel size|unwarp|7th|atlas|168|outlier|extent|weak control|FDR' paper/*.txt | cut -c1-900 | head -40
ls -la $TMPDIR/v | head -50; python3 -c "
import struct,glob
for f in sorted(glob.glob('$TMPDIR/v/*.png')): d=open(f,'rb').read(24); print(f.split('/')[-1],struct.unpack('>II',d[16:24]))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c19_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c22_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c25_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c28_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c34_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c39_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c42_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c45_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c48_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c55_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c58_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c61_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c64_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c67_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c70_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c73_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c78_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c81_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c85_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c85_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c88_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c88_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c91_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c95_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c97_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c100_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c103_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c108_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c111_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c114_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c118_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c121_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c15_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c7_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c9_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c5_0.png"
}
```

Result: no output.

**Agent**

Notebook, records and plots are read. I'm now checking how the helper module handles BOLD values outside the group mask, because two claims depend on it.

**Agent calls Bash**

```bash
grep -n -E 'mask1|"con"|nan|def normalise|def process|fill' song.py | head -60; grep -n -A45 'def normalise' song.py; grep -n -A110 'def process(' song.py; grep -n -A40 'def designs' song.py
```

```
47:TEMPLATE_VERSIONS = {}              # filled by template(): the S3 version ids that were read
167:            out[i] = np.nan
669:def normalise(t1, At, mean, Ab, tpl, Atp, tpl_mask):
716:def process(s, outliers, url_bold, url_json, url_t1, url_events, template, icv, four=True):
726:    region = ndimage.binary_dilation(ndimage.binary_fill_holes(mean > g0 / 2), iterations=2)
746:           "mask_voxels": int(mask.sum()), "mean": wmean, "like_first": like_first, "mask1": (smooth8(wmean) > 80)[icv], "slice_times": times,
747:           "wmask": warp(mask, coords, 0) > 0.5, "maps": {}, "raw": {}, "con": {}, "rho": {}, "empty": {}}
763:                res["con"][rule, name, c] = smooth8(warp(vol, coords))[icv]
782:def process_all(files, outliers, tpl, icv, subjects=ANALYSED, workers=4):
669:def normalise(t1, At, mean, Ab, tpl, Atp, tpl_mask):
670-    """Where each point of the MNI grid lies in the functional image, in voxels: (3, x, y, z).
671-    DIFFERS: ANTs in place of SPM12's unified segmentation. Bias correction, affine and SyN registration of the
672-    head to the MNI152NLin6Asym T1 template (the space of the FSL atlases), the template's brain mask carried back,
673-    the same registration of the brain alone, and a rigid registration of the mean functional image to the T1
674-    image by mutual information, all at 2 mm."""
675-    import ants
676-    # fixed seed of the rigid and affine metrics, a standard choice; registration()'s own random_seed argument is
677-    # ignored by antspyx 0.6.3, and without this every run starts from the clock
678-    ants.config.set_ants_deterministic(on=True, seed_value=1)
679-    head = ants.resample_image(_ants(np.clip(t1, 0, np.percentile(t1, 99.7)), At), (2, 2, 2), False, 0)
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re,json
a=yaml.safe_load(open('song-2023-01.yaml'));nb=json.load(open('reproduce_song_2023.ipynb'))
md={}
for i,c in enumerate(nb['cells']):
    for t in c['metadata'].get('tags',[]):
        md[t]=(i,''.join(nb['cells'][i+1]['source']))
N=lambda s:re.sub(r'\s+',' ',s).strip()
for o in a['outcomes']:
    i,t=md[o['output']]
    body=N(re.sub(r'^\*\*Result:.*?\*\*','',t))
    n=N(o['notes'])
    if not body.startswith(n): print(i,o['claim'],'NOTES DIFFER')
    elif body!=n: print(i+1,'extra:',body[len(n):][:90])
    lab=re.match(r'\*\*Result: ([^*]*)\*\*',t).group(1); print('   ',i+1,lab,'|',o['outcome'],o.get('assumed'))
# flag every number in conclusions not in printed output of whole notebook
out=''
for c in nb['cells']:
    for o in c.get('outputs',[]): out+=''.join(o.get('text',[]))+' '
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and ('**Result' in s or i==123):
        print(i,[x for x in re.findall(r'\d+\.\d+|\d{3,}',s) if x not in out])
E
```

```
20 Reproduced. | reproduced None
    23 Reproduced. | reproduced None
    26 Reproduced. | reproduced None
    29 Reproduced. | reproduced None
    32 Reproduced. | reproduced None
    35 Reproduced. | reproduced None
40 extra:  Assumed that a region is found when it holds at least one significant voxel, with regions
    40 Reproduced, resting on an assumption. | reproduced True
43 extra:  Assumed that a region is found when it holds at least one significant voxel, with regions
    43 Reproduced, resting on an assumption. | reproduced True
46 extra:  Assumed that a region is found when it holds at least one significant voxel, with regions
    46 Reproduced, resting on an assumption. | reproduced True
    49 Reproduced. | reproduced None
    56 Reproduced. | reproduced None
59 extra:  Assumed that a region is found when it holds at least one significant voxel, with regions
    59 Reproduced, resting on an assumption. | reproduced True
62 extra:  Assumed that a region is found when it holds at least one significant voxel, with regions
    62 Reproduced, resting on an assumption. | reproduced True
    65 Reproduced. | reproduced None
    68 Reproduced. | reproduced None
[... 53 more lines not kept]
```

**Agent**

# Verifier report, round 2: Song et al. (2023), ds004562 v1.0.4

Numbers in brackets are cell indices of the current notebook. The attempt record has 30 outcomes: 26 reproduced, 1 partially reproduced, 3 not reproduced. 12 are marked `assumed: true`. All 30 match the claims file, the notebook labels, the Summary and the README.

## 1. Outcomes and assumptions

**I agree with all 30 stated outcomes.** Two of them differ from my round-1 view:

- **`rotation-structure-regions`, not reproduced: I now agree.**
  - The paper says areas "lacked significance" and names whole regions. Here each region has 2636 to 5172 FDR-significant voxels in the second map, for example 5172 of 5511 in SFG.
  - Only 1.1% of the first map is absent from the second [97]. The 15 to 55 leftover voxels per region are not a fair basis for "reproduced".
- **`context-regions-overlap-visual-movement`, not reproduced: I now agree.**
  - The voxel share of 0.257 is close to the 0.240 expected of an unrelated map. The region count could not have failed [118].

The author justifies both by a protocol rule. `docs/protocol.md` was not among my materials, so I agree on the merits and have not checked the rule. The sentences "The verifier would call this partially reproduced" [98, 119, matching record notes] and the Summary bullet on two differing outcomes [123] should be updated.

**Assumptions.** All 12 are stated in both the record and the conclusion, and all are reasonable:

| Assumption | Claims | Comment |
|---|---|---|
| CONN atlas, at least one significant voxel | 8 | The claims file's best-supported reading. It is lenient for "found" claims and strict for `ppa-distinguishes-angle-without-correlation`, where 63 of 5613 precuneus voxels count against the paper. The notes say so. |
| Smoothed map for the cerebellar region | 1 | Reasonable. The unsmoothed reading alone would be not reproduced, and this is stated. |
| Whole regions | 1 | Reasonable, as above. |
| Share counted in regions | 1 | Named best supported by the claims file. This count also could not fail, and the notes say it is a weak test. |
| Overlap counted in voxels | 1 | Reasonable, as above. |

No unmarked outcome needs the flag.

**Claims file.** Every quote is in the paper's text. I found no misreading.

## 2. Sentences against printed outputs

**The conclusions were not written from this execution.** Many numbers in the conclusions and record notes differ slightly from the printed outputs. No outcome changes. The Summary says "Counts of voxels can differ by a few from one type of processor to another" [123], but some differences are in the tens, and t and p values differ too.

| Conclusion | Written | Printed |
|---|---|---|
| [40] | mirror 73414 | 73416 [37] |
| [46] | 36897 | 36898 [37] |
| [56] | 17751 voxels; LOC 2333; t 12.37; seeds 17681 to 17965 | 17743; 2329; 12.38; 17679 to 17967 [51, 55] |
| [59] | 38698; SMG 17; seeds 35788 to 40187 | 38761; 16; 35815 to 40247 [51, 58] |
| [62] | 53955; t 7.06; seeds 53955 to 56170 | 53970; 7.07; 53970 to 56237 [51, 61] |
| [65] | 0.0862 with E = 1 | 0.0860 [64] |
| [68] | 3622; OP from 2593 | 3620; from 2595 [67] |
| [71] | 3457 (twice), 3622 | 3459, 3620 [67, 70] |
| [74] | t 2.92; 0.751 | 2.93; 0.752 [73] |
| [82] | unsmoothed p 0.077; t 0.84 | 0.0764; 0.8455 [81] |
| [86] | 87686; t 6.06; seeds from 79129; 131221 | 87705; 6.07; from 79154; 131183 [51, 85, 93] |
| [89] | 188772; 190332; seeds 186700 to 192840; 183165 | 188774; 190323; 186698 to 192848; 183171 [51, 88, 93] |
| [98] | 5171; 87686 | 5172; 87705 [97] |
| [101] | 1491; seeds from 831 and 23; AAL 159 | 1492; 832 and 24; 158 [100] |
| [109] | 87686 | 87705 [106] |
| [112] | 0.265 | 0.266 [111] |
| [115] | 188772; 165092; 0.791 | 188774; 165089; 0.786 [114] |
| [119] | 20.8%; 23.9% | 20.7%; 24.0% [118] |
| [122] | 25.6% | 25.5% [121] |
| [123] | 188772; 165092 | 188774; 165089 |

The record also contradicts itself on `mirror-alternative-explanations-absent`: 165092 in the notes, 165089 in the deviations.

**Statements that go beyond the outputs**

- **Record finding on the 168-pixel rule: "No outcome depends on it here."** The cited cell [5] shows only the trial counts.
  - No result under the code's outlier rule is printed for both preparation-activation claims, both region-of-interest claims, four-direction decoding, BOLD, the mirror alternatives, the overlap, or the movement match.
  - Either print these or limit the sentence to the claims that were run.
- **[65] "None of the choices the paper leaves open changes the outcome."** This is true of the variants run, each changed one at a time. "None of the variants run" would be exact.
- **[11] and the screen finding: "implies a 1000 x 750 screen … and 800 x 600".** The same cell prints largest y values of 876 and 700, beyond both screens. This is not mentioned.
- **Response on `fig9-preparation-cerebellum-fdr`: "18 cerebellar voxels remain, all in the occipital cluster".** 18 is the count before removing voxels near the occipital lobe. 8 remain beyond 2 mm and 2 beyond 4 mm. The output shows only that their clusters touch occipital voxels [70].

**README.** The numbers and the table are supported. "Most of the effect is gone" with held-out blocks omits the Summary's own caution that those maps are noisier and do not show the correlation is absent.

**My round-1 reasons.** They are stated faithfully, condensed but in my wording, and attached to the right claims. Two details were dropped without changing the sense: my own simulation figures, and the 2 to 3 cerebellar voxels that also pass pFWE. The notes do state the latter.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 cerebellar FDR region | Resolved. 50,000 permutations and distances to the occipital lobe are shown, and "met to the letter" is stated [70, 71, 81]. |
| B2 shared blocks in Figure 10 | Resolved. The simulation and held-out comparison are shown [95], and the caveat is in every dependent conclusion. |
| B3 near-threshold null | Resolved. The variants give 0.056 to 0.176, none significant [64]. |
| B4 weak region rule | Resolved. There is a coverage table [53] and the caveat is in the text. It is missing only from [122], which calls the match loose instead. |
| B5 FDR under the code's rule | Resolved. Now 5000 permutations and 47 voxels [70]. |
| B6 single region | Resolved. The cluster is cut up by atlas region, and none has p < 0.05 [108, 111]. |
| B7 preprocessing differences | Resolved. Listed in the record and Summary. |
| B8 smaller BOLD mask | Resolved for the mirror test, apart from the wrong count. See below for the rotation test. |
| B9 dead code | Resolved. Removed from `song.py`. |
| Motion, registration, high-motion subjects, equal outlier counts | Resolved [7, 15, 64, 93]. |
| Region labels against the paper's figures | Open. The figures are not available. |

**What remains that bears on a conclusion**

1. The written numbers should be regenerated from the delivered execution.
2. **`bold-not-correlated-rotation` [111]:** the region mean uses all 87,705 voxels and is not limited to the group activation mask, unlike the mirror test [114].
   - `warp` sets values outside a subject's image to zero, so incomplete coverage can dilute the mean. This is not stated.
   - I do not expect a change of outcome, but the restricted value should be printed.
3. The meaning of Figure 10 and its dependent claims stays limited by the shared blocks. This is now said clearly.

## 4. Critical findings

No finding is rated `critical`, and none is rated `major`. The five data findings are all `minor`, and I agree with each:

| Finding | Cell | Shown? |
|---|---|---|
| Raw files without subject | [9] | Yes, 23 of 23 matched on both days. |
| sub-16, last block | [10] | Yes, 0 dots and 17 samples. |
| Day 1 screen | [11] | Start positions yes. See section 2 on the y range. |
| Slice spacing | [12] | Yes, but the cell reads the metadata of sub-01 only. |
| Six trials over 3.6 s | [5] | Yes. |

The other findings are about the paper and carry no severity. None gives `versions` or `fixed_in`. I saw no sign in the outputs of a data error that should be critical: no duplicate images (largest correlation 0.766), and events and images share a clock [5].

## 5. Plots

I opened all 36 images. None contradicts the printed numbers, and there are no `critical` or `major` findings to check. Problems:

- **[97] misleads.**
  - It shows voxels in the first map only and in both maps, but not voxels in the second map alone. The outlined regions look largely empty, although most of their voxels are FDR-significant in the second map, which is the reason for the outcome.
  - The title says "yellow", but the colour is orange.
  - The 15 to 55 voxels per region cannot be made out.
- **[114], right panel.** It averages BOLD over the full Figure 10B mask, while the test uses the 165,089-voxel mask. The title does not say so.
- **[70] is hard to read.** The 7 voxels are tiny, and the pFWE colour covers voxels that also pass FDR.
- **[100].** "Green" is teal, and the 63 precuneus voxels that decide that region are barely visible.
- **[91].** The y axis has no label.
- **[81].** Only the smoothed reading is plotted. The unsmoothed one, which fails, is not.
- **[108, 111].** "Largest cluster" should read "the only cluster".

**Missing plots**

- `fig4a-performance-above-zero` [31] has none of its own but points to the intervals in [19], which is adequate.
- The findings in [10], [11] and [12], and the long trials in [5], have none. Dots per block for sub-16 and the cursor range against the implied screen would be useful.
- The simulation in [95] is only a table.
- The direction shares judged in [34] are only a table. The trajectories drawn there are a third of the valid trials, as labelled.

## End of run

56 turns, 2 minutes, $1.97 at API prices, result: success.
