# aubonnet-2026 · verifier-2 · run 53176801495

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc -c *; cat round-1-report.md
```

```
.:
total 2328
drwxr-xr-x 6 runner runner     4096 Jan  1 18:58 .
drwxr-xr-x 8 runner runner     4096 Jan  1 18:58 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 17:52 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 17:52 .bashrc
drwxr-xr-x 5 runner runner     4096 Jan  1 18:58 .claude
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env.development
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env.development.local
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env.local
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env.production
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env.production.local
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env.test
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .env.test.local
drwx------ 2 runner runner     4096 Jan  1 18:58 .git
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 17:52 .gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 17:52 .github
-rw-r--r-- 1 runner runner        0 Jan  1 18:58 .gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 17:52 .idea
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; head -c 50000 aubonnet-2026-01.yaml
```

```
<persisted-output>
Output too large (54KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f62fb4da-f759-4e3c-818e-81b4e8215dd1/tool-results/bfprfl0qv.txt

Preview (first 2KB):
# Aubonnet et al. (2026) from OpenNeuro ds003944 and ds003947

Tests the findings of [Aubonnet et al. (2026)](https://doi.org/10.1007/s10548-026-01249-9) on the two
OpenNeuro datasets it pools, [ds003944](https://openneuro.org/datasets/ds003944/versions/1.0.1) and
[ds003947](https://openneuro.org/datasets/ds003947/versions/1.0.1), both at version 1.0.1: resting EEG of 78
people with first-episode psychosis (FEP) and 60 controls (CTR).

| Claim | Outcome |
|---|---|
| Sample of 78 FEP and 60 CTR, 51 medicated and 27 unmedicated | Reproduced |
| FEP lower on MCCB scores, IQ and matrix reasoning, not vocabulary | Reproduced |
| Symptoms do not differ with medication | Reproduced |
| GAS higher in medicated FEP | Reproduced |
| Channel array does not affect regional alpha power | Reproduced |
| Regional alpha power differs between groups | Reproduced |
| One network of lower connectivity in FEP | Partially reproduced (assumption) |
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +50001 aubonnet-2026-01.yaml; ls -la paper; cat plots.py
```

```
<persisted-output>
Output too large (44.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f62fb4da-f759-4e3c-818e-81b4e8215dd1/tool-results/bq001mbj9.txt

Preview (first 2KB):
v-pftd-medicated
  outcome: not_reproduced
  notebook: reproduce_aubonnet_2026.ipynb
  output: claim:figs5-total-ev-pftd-medicated
  notes: The sign is the paper's but r = -0.33 (n = 29) with p = 0.083 (0.083 to 0.090 over five seeds);
    no reading has p < 0.05, with either correlation in the formula.
  deviations:
  - The shared pipeline is rebuilt in Python with the differences listed in the notebook's summary (resampling
    to 250 Hz before ICA, asrpy, python-picard, mne-icalabel, and MNE with OpenMEEG on the fsaverage template
    in place of EEGLAB and Brainstorm). The ICA amplifies differences in rounding between processors,
    so single connections, and p-values near a threshold, can change a little on another machine.
  - Open details O1 to O4 and O6 and the backfit's centring were run one at a time against the main reading.
    The reading with deletion now deletes bad windows before the ICA, with a new ICA only where more than
    10% of a recording is deleted (33 recordings), for time. O1 and O2 were also changed together.
  - To fit the time limit the 200 restarts run on every tenth window, only the better half of them goes
    on after 5, 10 and 20 iterations, and the best five solutions are then refined on all windows. Readings
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat aubonnet-2026.yaml
```

```
<persisted-output>
Output too large (70.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f62fb4da-f759-4e3c-818e-81b4e8215dd1/tool-results/bgdqn2lmp.txt

Preview (first 2KB):
# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
# value printed inside those figures was not. Claims resting on them record the paper's stated
# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
#
# Code. None is linked ("Analysis scripts are available from the corresponding author upon
# reasonable request"), so none was read. No data file of either dataset was looked at.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/im; cat > $TMPDIR/d.py <<'E'
import json,base64,os
nb=json.load(open('reproduce_aubonnet_2026.ipynb'));t=os.environ['TMPDIR']
o=open(t+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### CELL {i} {c['cell_type']} ec={c.get('execution_count')}\n"+''.join(c['source'])+"\n")
    for k,u in enumerate(c.get('outputs',[])):
        d=u.get('data',{})
        o.write(f"--- OUT {k} {u['output_type']}\n")
        if 'text' in u:o.write(''.join(u['text']))
        if 'text/plain' in d:o.write(''.join(d['text/plain'])+'\n')
        if 'image/png' in d:
            open(f"{t}/im/c{i}_{k}.png",'wb').write(base64.b64decode(''.join(d['image/png'])));o.write(f"[IMG c{i}_{k}]\n")
        if 'traceback' in u:o.write(str(u))
E
python3 $TMPDIR/d.py; wc $TMPDIR/nb.txt; ls $TMPDIR/im; echo $TMPDIR
```

```
1988  28481 189069 /tmp/claude-1001/nb.txt
c102_2.png
c105_2.png
c108_11.png
c10_1.png
c112_1.png
c115_1.png
c118_1.png
c121_9.png
c13_1.png
c14_1.png
c21_1.png
c24_1.png
c27_2.png
c30_1.png
c35_1.png
c38_1.png
c41_3.png
c44_2.png
c47_2.png
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import yaml,collections
r=yaml.safe_load(open('aubonnet-2026-01.yaml'))
print(r.keys())
res=[k for k in r if isinstance(r[k],list)]
for k in r:
    if k not in('outcomes','results','claims'):
        print('==',k);print(yaml.dump(r[k],width=200,allow_unicode=True))
E
python3 $TMPDIR/r.py > $TMPDIR/rec.txt; wc $TMPDIR/rec.txt; head -c 29000 $TMPDIR/rec.txt
```

```
406  4434 28790 /tmp/claude-1001/rec.txt
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications'])
== schema_version
3
...

== id
aubonnet-2026-01
...

== datasets
- archive: openneuro
  doi: 10.18112/openneuro.ds003944.v1.0.1
  id: ds003944
  relation: primary
  version: 1.0.1
- archive: openneuro
  doi: 10.18112/openneuro.ds003947.v1.0.1
  id: ds003947
  relation: primary
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p README.md; ls -la paper
```

```
# Aubonnet et al. (2026) from OpenNeuro ds003944 and ds003947

Tests the findings of [Aubonnet et al. (2026)](https://doi.org/10.1007/s10548-026-01249-9) on the two
OpenNeuro datasets it pools, [ds003944](https://openneuro.org/datasets/ds003944/versions/1.0.1) and
[ds003947](https://openneuro.org/datasets/ds003947/versions/1.0.1), both at version 1.0.1: resting EEG of 78
people with first-episode psychosis (FEP) and 60 controls (CTR).

| Claim | Outcome |
|---|---|
| Sample of 78 FEP and 60 CTR, 51 medicated and 27 unmedicated | Reproduced |
| FEP lower on MCCB scores, IQ and matrix reasoning, not vocabulary | Reproduced |
| Symptoms do not differ with medication | Reproduced |
| GAS higher in medicated FEP | Reproduced |
| Channel array does not affect regional alpha power | Reproduced |
| Regional alpha power differs between groups | Reproduced |
| One network of lower connectivity in FEP | Partially reproduced (assumption) |
| Static strength lower in FEP | Not reproduced |
| Static clustering coefficient lower in FEP | Not reproduced |
| Edge-wise index lower in FEP | Reproduced (assumption) |
| Static path length does not differ | Reproduced |
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/o.py <<'E'
import yaml,collections
r=yaml.safe_load(open('aubonnet-2026-01.yaml'))
c=yaml.safe_load(open('aubonnet-2026.yaml'))
print({k:(type(v).__name__) for k,v in c.items()})
cl=c.get('claims')
print(len(cl),len(r['outcomes']),collections.Counter(o['outcome'] for o in r['outcomes']),[x['id'] for x in cl]==[o['claim'] for o in r['outcomes']])
cnt=collections.Counter(d for o in r['outcomes'] for d in o.get('deviations',[]))
ds={d:i for i,d in enumerate(cnt)}
for d,i in ds.items():print('D',i,cnt[d],d)
for o in r['outcomes']:
    p=dict(o);dd=p.pop('deviations',[]);p.pop('notebook')
    print('\n#',p.pop('claim'),p.pop('outcome'),'D',[ds[d] for d in dd]);
    for k,v in p.items():print('  ',k,':',v)
E
python3 $TMPDIR/o.py > $TMPDIR/out.txt; wc -c $TMPDIR/out.txt; head -c 29500 $TMPDIR/out.txt
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/out.txt
```

```
32133 /tmp/claude-1001/out.txt
{'schema_version': 'int', 'paper': 'str', 'claims': 'list', 'checks': 'list'}
44 44 Counter({'reproduced': 16, 'blocked': 15, 'not_reproduced': 11, 'partially_reproduced': 2}) True
D 0 1 The data hold 143 recordings under 143 ids. Five people have two ids (sub-XXXX and sub-XXXXA); each person is counted once, with the id without the A. This gives the paper's 138.
D 1 1 sub-2000 and sub-2054 have no chlorpromazine value. They are counted as unmedicated, which gives the paper's 27.
D 2 1 One person lacks all MCCB scores and another the attention and overall scores; they are left out per score, as the criterion says.
D 3 1 sub-2015 and sub-2178 have no SAPS or SANS scores and are counted as zero, as the counts of Table S2 show the paper did.
D 4 1 Scale scores are sums of items with the global rating, and SANS item 8 (inappropriate affect) is counted under affective flattening; this gives the means of Table S1. The paper does not state the scoring.
D 5 1 Two people without a GAS score are left out.
D 6 25 The shared pipeline is rebuilt in Python with the differences listed in the notebook's summary (resampling to 250 Hz before ICA, asrpy, python-picard, mne-icalabel, and MNE with OpenMEEG on the fsaverage template in place of EEGLAB and Brainstorm). The ICA amplifies differences in rounding between processors, so single connections, and p-values near a threshold, can change a little on another machine.
D 7 6 Open details O1 to O4 were run one at a time against the main reading (most probable ICLabel class, bad windows kept, sign-aligned mean, band-pass and Hilbert transform on the whole recording). The reading with deletion now deletes bad windows before the ICA, with a new ICA only where more than 10% of a recording is deleted (33 recordings), for time. O1 and O2 were also changed together.
D 8 8 Open details O1 to O4 were run one at a time against the main reading (most probable ICLabel class, bad windows kept, sign-aligned mean, band-p
[... 203 more lines not kept]
```

```
output : numbered-states
   notes : Blocked because the claim is on a numbered state, and the states found here cannot be matched to the paper's numbers. The paper describes its states in words and gives no centroids. Here no state is led by the default mode network, and the one visual state is not lateralised, so no assignment meets the matching rule of fig3-bns-topography, which says that such claims then cannot be judged. No state meets it for any of the three metrics in any reading (|r| of 0.28 or less in the main reading), so no numbering would reproduce it. All five states are shown in the cell numbered-states.

# fig8b-graph-bns5-attention blocked D []
   blocked_by : methods_underspecified
   output : numbered-states
   notes : Blocked because the claim is on a numbered state, and the states found here cannot be matched to the paper's numbers. The paper describes its states in words and gives no centroids. Here no state is led by the default mode network, and the one visual state is not lateralised, so no assignment meets the matching rule of fig3-bns-topography, which says that such claims then cannot be judged. No state meets it in either group in any reading, so no numbering would reproduce it. All five states are shown in the cell numbered-states.

# fig8b-temporal-bns4-attention blocked D []
   blocked_by : methods_underspecified
   output : numbered-states
   notes : Blocked because the claim is on a numbered state, and the states found here cannot be matched to the paper's numbers. The paper describes its states in words and gives no centroids. Here no state is led by the default mode network, and the one visual state is not lateralised, so no assignment meets the matching rule of fig3-bns-topography, which says that such claims then cannot be judged. No state meets it in any reading (the largest r in the main reading is 0.38, corrected p = 0.079), so no numbering would reproduce it. All five states are shown in the cell numbered-states.

# figs2-pca-
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
##### CELL 0 markdown ec=None
# Aubonnet et al. (2026): static and dynamic alpha-band networks in first-episode psychosis

**Paper.** "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9.

**Data.** OpenNeuro ds003944, version 1.0.1 (doi:10.18112/openneuro.ds003944.v1.0.1) and OpenNeuro ds003947, version 1.0.1 (doi:10.18112/openneuro.ds003947.v1.0.1). Both are pinned to 1.0.1 because the paper cites that version; it is also the newest. Every file is read from the archive into memory by its version id.

**Text read.** The claims file `claims/aubonnet-2026.yaml` was written from the article on PubMed Central (PMC13569610) and its supplement. Method details it lacks were taken from the same texts, and the helpers cite the passage. The open details O1 to O9 are those listed at its head.

**Abbreviations.** FEP is first-episode psychosis, CTR controls, wPLI the weighted phase lag index, CPL characteristic path length, GCP the global connectivity power (SD of the connectivity values of a window), BNS a brain network state, CV the coefficient of variation.

| Claim | Status | Finding |
|---|---|---|
| `cohort` | tested | Sample of 78 FEP and 60 CTR, 51 medicated and 27 unmedicated |
| `tables1-cognition-lower` | tested | FEP lower on MCCB scores, IQ and matrix reasoning, not vocabulary |
| `tables2-symptoms-not-different` | tested | Symptoms do not differ with medication |
| `tables2-gas-higher-medicated` | tested | GAS higher in medicated FEP |
| `tables3-array-no-effect` | tested | Channel array does not affect regional alpha power |
| `tables3-alpha-power-group` | tested | Regional alpha power differs between groups |
| `figs1-nbs-lower-connectivity` | tested | One network of lower connectivity in FEP |
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
stream
sub-2174 and sub-2174A: Psychosis, F, White; ages 19.400 and 19.406 (2 days apart); 67 of 67 scores identical
sub-2176 and sub-2176A: Psychosis, M, Black; ages 18.894 and 18.946 (19 days apart); 67 of 67 scores identical
sub-2177 and sub-2177A: Psychosis, F, White; ages 21.396 and 21.415 (7 days apart); 67 of 67 scores identical
sub-2193 and sub-2193A: Control, M, White; ages 19.737 and 19.740 (1 days apart); 67 of 67 scores identical
sub-2221 and sub-2221A: Control, M, White; ages 23.877 and 23.940 (23 days apart); 67 of 67 scores identical
distance between cognitive test profiles: the five pairs [0. 0. 0. 0. 0.] | nearest other pair 2.16
--- OUT 1 display_data
<Figure size 600x260 with 1 Axes>
[IMG c13_1]

##### CELL 14 code ec=7
# Three recordings hold a stretch of exact zeros on every channel, near the start, with nothing that says so
gap = pd.Series({s: R[s]["zero_s"] for s in R}); print("seconds of exact zeros on all 60 channels:", gap[gap > 0.05].round(1).to_dict(), "| other recordings at most", gap[gap <= 0.05].max())
fig, ax = plt.subplots(1, 4, figsize=(12, 2.4), sharey=True)
for a, s in zip(ax, list(gap[gap > 0.05].index)[:3] + ["sub-2122"]):
    a.plot(np.arange(7500) / 250, R[s]["cz"][:7500], lw=.5, color=BLUE if gap[s] < .05 else ORANGE); a.set(title=s + (" (reference)" if gap[s] < .05 else ""), xlabel="s", ylim=(-400, 400))
ax[0].set_ylabel("Cz, mean removed (uV)"); plt.tight_layout(); plt.show()
--- OUT 0 stream
seconds of exact zeros on all 60 channels: {'sub-2124': 21.0, 'sub-2135': 14.0, 'sub-2176A': 11.0} | other recordings at most 0.0
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29500
```

```
s that leave any edge")
fig, ax = plt.subplots(figsize=(4, 2.8)); groups(ax, {"FEP": ENI["main"][fep], "CTR": ENI["main"][ctr]}, "Edge-wise index, main reading", "mean wPLI"); plt.show()
--- OUT 0 stream
main               network p = 0.044, 75 edges: FEP 0.575, CTR 0.593, t = -3.27, p = 0.0015
iclabel_flags      network p = 0.044, 80 edges: FEP 0.563, CTR 0.579, t = -3.28, p = 0.0017
windows_deleted    network p = 0.033, 113 edges: FEP 0.572, CTR 0.590, t = -3.25, p = 0.0016
plain_mean         network p = 0.052, 57 edges: FEP 0.570, CTR 0.587, t = -3.13, p = 0.0023
window_spectrum    network p = 0.049, 49 edges: FEP 0.754, CTR 0.766, t = -2.99, p = 0.0033
flags_and_deletion network p = 0.033, 114 edges: FEP 0.562, CTR 0.579, t = -3.30, p = 0.0016
no_zero_windows    network p = 0.044, 75 edges: FEP 0.574, CTR 0.592, t = -3.29, p = 0.0014
--- OUT 1 stream
no_asr_message     network p = 0.144, 5 edges: FEP 0.581, CTR 0.601, t = -2.96, p = 0.0036
main, five seeds: p = [0.0015, 0.0013, 0.001, 0.0013, 0.0013]
--- OUT 2 stream
with shuffled groups, an index built the same way has p < 0.05 in 100% of the 92 shuffles that leave any edge
--- OUT 3 display_data
<Figure size 400x280 with 1 Axes>
[IMG c50_3]

##### CELL 51 markdown ec=None
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt | head -c 29500
```

```
)):]); v.append((abs(stats.ttest_ind(y[k][fep[k]], y[k][ctr[k]]).statistic), (T._tstat(X[k], ctr[k][None])[0] > 2.5).sum()))
v = np.array(v); t0_, e0_ = abs(stats.ttest_ind(y[~quiet & fep], y[~quiet & ctr]).statistic), (T._tstat(X[~quiet], ctr[~quiet][None])[0] > 2.5).sum()
print(f"without the {quiet.sum()} people of no_asr_message ({(quiet & ctr).sum()} CTR, {(quiet & fep).sum()} FEP): |t| of strength {t0_:.2f}, {e0_} edges with t > 2.5 | without any {quiet.sum()} people, 1000 draws: |t| {np.percentile(v[:, 0], [2.5, 50, 97.5]).round(2)}, edges {np.percentile(v[:, 1], [2.5, 50, 97.5]).round()} (2.5, 50, 97.5%); as low as the {quiet.sum()} in {np.mean(v[:, 0] <= t0_):.1%} and {np.mean(v[:, 1] <= e0_):.1%} of draws")
--- OUT 0 stream
r and p of a symptom scale are those of strength; 'of 3' counts the correlations of strength, clustering and CPL that meet the criterion
ICLabel windows mean  p strength  p clustering  p CPL  NBS edges  p extent  p intensity  r PFTD  p PFTD  PFTD of 3  r BIZB  p BIZB  BIZB of 3  r ANA  p ANA  ANA of 3  r AVA  p AVA  AVA of 3
 argmax    kept flip       0.087         0.083  0.093         75     0.045        0.045  -0.300   0.109          0  -0.468   0.050          0 -0.643  0.001         3 -0.675  0.001         3
 argmax    kept mean       0.097         0.092  0.102         57     0.053        0.065  -0.277   0.139          0  -0.471   0.049          0 -0.651  0.001         3 -0.681  0.001         3
 argmax deleted flip       0.071         0.067  0.076        113     0.032        0.036  -0.304   0.103          0  -0.474   0.046          0 -0.610  0.003         3 -0.694  0.000         3
 argmax deleted mean       0.081         0.080  0.086         88     0.040        0.048  -0.279   0.135          0  -0.476   0.046          0 -0.620  0.002         3 -0.699  0.000         3
   flag    kept flip       0.108         0.106  0.124         80     0.045        0.046  -0.263   0.161          0  -0.438   0.068          0 -0.632  0.002         3 -0.7
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +117501 $TMPDIR/nb.txt | head -c 29500
```

```
- OUT 3 stream
  seed +3000 (clustering and permutations):  []
--- OUT 4 stream
  seed +4000 (clustering and permutations):  []
--- OUT 5 stream
  gcp_normalised: []
--- OUT 6 stream
  uncentred_backfit: []
--- OUT 7 stream
  centred_windows: []
--- OUT 8 stream
  iclabel_flags: []
--- OUT 9 stream
  windows_deleted: ['occurrence[4] t = -2.68, p = 0.040']
--- OUT 10 stream
  plain_mean: []
--- OUT 11 stream
  window_spectrum: []
--- OUT 12 stream
  flags_and_deletion: ['EV[3] t = +2.66, p = 0.040', 'coverage[3] t = +2.66, p = 0.038', 'occurrence[2] t = -2.62, p = 0.048']
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147001 $TMPDIR/nb.txt | head -c 29500
```

```
= [-0.514 -0.438 -0.269 -0.524 -0.497], p = [0.044 0.111 0.463 0.037 0.056] | total EV r = -0.614, p = 0.0028 | meet the criterion: 3 of 6 | total EV with Pearson's correlation r = -0.597, p = 0.0034, count with it 3 of 6
seed +1000         GCP r = [-0.508 -0.254 -0.451 -0.531 -0.521], p = [0.044 0.504 0.092 0.031 0.035] | total EV r = -0.614, p = 0.0029 | meet the criterion: 4 of 6 | total EV with Pearson's correlation r = -0.615, p = 0.0032, count with it 4 of 6
seed +2000         GCP r = [-0.542 -0.508 -0.425 -0.507 -0.31 ], p = [0.025 0.041 0.123 0.041 0.35 ] | total EV r = -0.610, p = 0.0030 | meet the criterion: 4 of 6 | total EV with Pearson's correlation r = -0.607, p = 0.0023, count with it 4 of 6
seed +3000         GCP r = [-0.27  -0.496 -0.535 -0.539 -0.405], p = [0.458 0.055 0.032 0.03  0.161] | total EV r = -0.612, p = 0.0021 | meet the criterion: 3 of 6 | total EV with Pearson's correlation r = -0.578, p = 0.0051, count with it 3 of 6
seed +4000         GCP r = [-0.511 -0.522 -0.516 -0.283 -0.43 ], p = [0.042 0.037 0.04  0.421 0.118] | total EV r = -0.613, p = 0.0032 | meet the criterion: 4 of 6 | total EV with Pearson's correlation r = -0.622, p = 0.0019, count with it 4 of 6
--- OUT 1 display_data
<Figure size 1100x540 with 6 Axes>
[IMG c112_1]

##### CELL 113 markdown ec=None
**Result: partially reproduced (on an assumption).** Four of the six correlations meet the criterion in the main reading: GCP in three states (r = -0.51 to -0.58) and total explained variance (r = -0.63, p = 0.002). GCP in a fourth state has r = -0.496, p = 0.041, and in the fifth r = -0.43, p = 0.089. Under the other seeds four, three, four and four hold, always at least half. Total explained variance with Pearson's correlation (r = -0.65, p = 0.001) leaves the count at four. The cross-spectrum within windows turns the sign of the GCP correlations and leaves one of six, so the outcome rests on the main reading.

##### CELL 114 markdown ec=None
### GCP, total explained variance
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +176501 $TMPDIR/nb.txt
```

```
: (-0.52, 0.618), 'iclabel_flags': (-1.02, 0.312), 'windows_deleted': (-1.17, 0.251), 'plain_mean': (-1.05, 0.3), 'window_spectrum': (-1.28, 0.202), 'flags_and_deletion': (-1.11, 0.272), 'second_sessions': (-1.01, 0.32), 'no_zero_windows': (-1.01, 0.318), 'no_asr_message': (-0.66, 0.519)}

If the nearest states stood for BNS 2, 4 and 5 {'BNS 2': 'state 1', 'BNS 4': 'state 4', 'BNS 5': 'state 5'} (main reading; BNS 1 and 3 have no candidate)
  fig6-medicated-cpl-cv-bns2-lower: BNS 2 t = -0.68, p = 0.928
  fig7a-coverage-bns2-social-cognition: 0 of 1 meet the criterion | BNS 2 coverage x SOC COG r = -0.23, p = 0.717
  fig7b-occurrence-bns5-social-cognition: 0 of 1 meet the criterion | BNS 5 occurrence x SOC COG r = +0.28, p = 0.558
  figs3-gcp-ev-cognition: 0 of 4 meet the criterion | BNS 2 EV x SOC COG r = -0.22, p = 0.731; BNS 5 EV x SOC COG r = +0.11, p = 0.976; BNS 2 GCP_CV x WM r = -0.21, p = 0.450; BNS 5 EV x VIS r = +0.11, p = 0.902
  figs5-gcp-cv-bns5-hallucinations: 0 of 1 meet the criterion | BNS 5 GCP_CV x HALL r = -0.34, p = 0.205
  fig8a-graph-bns5-alogia: 0 of 3 meet the criterion | BNS 5 strength_mean x ALO r = +0.11, p = 0.987; BNS 5 clustering_mean x ALO r = +0.13, p = 0.975; BNS 5 CPL_mean x ALO r = -0.11, p = 0.986
  fig8b-graph-bns5-attention: 0 of 3 meet the criterion | BNS 5 strength_mean x ATT r = +0.23, p = 0.652; BNS 5 clustering_mean x ATT r = +0.28, p = 0.532; BNS 5 CPL_mean x ATT r = -0.01, p = 1.000
  fig8b-graph-bns5-attention: 0 of 3 meet the criterion | BNS 5 strength_mean x ATT r = +0.03, p = 0.999; BNS 5 clustering_mean x ATT r = +0.02, p = 1.000; BNS 5 CPL_mean x ATT r = -0.05, p = 0.982
  fig8b-temporal-bns4-attention: 0 of 3 meet the criterion | BNS 4 coverage x ATT r = +0.07, p = 0.987; BNS 4 duration x ATT r = +0.08, p = 0.993; BNS 4 occurrence x ATT r = -0.02, p = 1.000
--- OUT 9 display_data
<Figure size 1100x280 with 3 Axes>
[IMG c121_9]

##### CELL 122 markdown ec=None
No outcome is drawn from this table. Some findings would 
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 aubonnet-2026.yaml
```

```
# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
# value printed inside those figures was not. Claims resting on them record the paper's stated
# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
#
# Code. None is linked ("Analysis scripts are available from the corresponding author upon
# reasonable request"), so none was read. No data file of either dataset was looked at.
#
# Data the paper used, as it reports them. 138 people from the two OpenNeuro datasets (versions
# 1.0.1 of each), retrieved November 29, 2023: 78 with first-episode psychosis (FEP; 23 female) and
# 60 controls (CTR; 26 female). FEP is split into medicated (51) and unmedicated (27, being 14
# drug-free and 13 drug-naive, Table S1). One 5 min resting EEG with eyes open per person, 60-channel
[... 568 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import yaml
c=yaml.safe_load(open('aubonnet-2026.yaml'))
for x in c['claims'][13:]:
    print('\n#',x['id'],'|',x['statement'],'\n  Q:',x.get('quote'),'\n  INF:',x.get('inferred'),'\n  EXP:',x.get('expected'),'\n  CRIT:',x['criterion'])
print(c['checks'])
E
python3 $TMPDIR/c.py > $TMPDIR/cl.txt; wc -c $TMPDIR/cl.txt; head -c 29800 $TMPDIR/cl.txt
```

```
24776 /tmp/claude-1001/cl.txt

# fig4-cpl-cv-bns1-lower | The coefficient of variation of characteristic path length within BNS 1 is lower in FEP than in controls. 
  Q: the only significant difference between FEP and CTR was a lower coefficient of variation of CPL in BNS 1 for FEP 
  INF: None 
  EXP: None 
  CRIT: Shared pipeline, steps P1 to P7, with states matched as in fig3-bns-topography. Reproduced when the FEP mean is lower with corrected p < 0.05 in BNS 1. Partially reproduced when that holds in the other default mode state only. The five states' results are all shown.

# dynamic-no-other-group-difference | Apart from the coefficient of variation of CPL in BNS 1, no state or graph metric differs significantly between FEP and controls, coverage and occurrence of the states included. 
  Q: Among all BNS and graph theory metrics analyzed, the only significant difference between FEP and CTR was a lower coefficient of variation of CPL in BNS 1 for FEP ... these five states were observed in both groups without significant differences in coverage 
  INF: None 
  EXP: None 
  CRIT: Shared pipeline, steps P1 to P7. A claim of absence, over every metric the Methods define other than the CV of CPL in BNS 1, namely GCP and its CV, explained variance per state and in total, coverage, duration, occurrence, and mean, SD and CV of strength, clustering coefficient and CPL. Reproduced when none has corrected p < 0.05; not reproduced when any does. Coverage and occurrence are reported on their own.

# static-no-correlation-whole-group | Static connectivity metrics correlate with no cognitive or psychopathological score, in FEP as a whole or in controls. 
  Q: No significant correlations were found between static connectivity metrics and cognitive or psychopathological measures in either FEP or CTR 
  INF: None 
  EXP: None 
  CRIT: Shared pipeline, steps P1 to P4 and P8. A claim of absence, over strength, clustering coefficient, CPL and the edge-wise index (when it exists) wi
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/im; python3 -c "
from PIL import Image
import glob
g=[['c7_2','c10_1','c13_1','c14_1'],['c21_1','c24_1','c27_2','c30_1','c35_1','c38_1'],['c41_3','c44_2','c47_2','c50_3','c53_4'],['c56_9','c60_2','c63_1','c66_1'],['c69_1','c72_1','c75_1','c78_1'],['c83_2','c86_10','c89_1'],['c92_17','c95_17','c98_4'],['c102_2','c105_2','c108_11','c118_1'],['c112_1'],['c115_1'],['c121_9']]
for i,q in enumerate(g):
    ims=[Image.open(f+'.png').convert('RGB') for f in q]
    W=max(x.width for x in ims)
    # flow layout
    rows=[];cur=[];w=0
    for x in ims:
        if cur and w+x.width>max(W,1100): rows.append(cur);cur=[];w=0
        cur.append(x);w+=x.width
    rows.append(cur)
    H=sum(max(x.height for x in r) for r in rows);WW=max(sum(x.width for x in r) for r in rows)
    o=Image.new('RGB',(WW,H),'white');y=0
    for r in rows:
        xx=0
        for x in r:o.paste(x,(xx,y));xx+=x.width
        y+=max(x.height for x in r)
    o.save(f'm{i}.png');print(i,o.size)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent**

The saved outputs come from a different run than the conclusion text: for example, cell 41 prints 75 edges and cell 42 says 92. I'm checking the plots next, then listing every mismatch.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c7_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c10_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c13_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c14_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c21_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c24_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c27_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c30_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c35_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c38_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c41_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c44_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c47_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c50_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c53_4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c56_9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c60_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c63_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c66_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c69_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c72_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c75_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c78_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c83_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c86_10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c89_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c92_17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c95_17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c98_4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c102_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c105_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c108_11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c112_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c115_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c118_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/c121_9.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat plots.py; python3 - <<'E'
import json
nb=json.load(open('reproduce_aubonnet_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c.get('id'),c['metadata']) if c['metadata'] else None
E
grep -n "S1B\|0.0002\|16 metrics" $TMPDIR/nb.txt | head; cat states.py | head -150
```

```
"""Small plotting helpers (colours that color-blind readers can tell apart)."""
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#E69F00", "#009E73", "#777777"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})


def groups(ax, data, title, ylabel):
    """Box plot with every person's value; data: {label: values}."""
    v = [np.asarray(x)[np.isfinite(x)] for x in data.values()]
    ax.boxplot(v, showfliers=False, widths=0.5, medianprops=dict(color="k"))
    for i, (x, c) in enumerate(zip(v, (BLUE, ORANGE, GREEN, GREY))):
        ax.plot(i + 1 + np.linspace(-.18, .18, len(x)), x, "o", ms=3, color=c, alpha=.7)
    ax.set_xticks(range(1, len(v) + 1), [f"{k}\n(n={len(x)})" for k, x in zip(data, v)]); ax.set_title(title, fontsize=9); ax.set_ylabel(ylabel)


def scatter(ax, sets, title, xlabel, ylabel):
    """Residual scatter with fits; sets: {label: (x, y)}."""
    for (k, (x, y)), c in zip(sets.items(), (ORANGE, BLUE)):
        ax.plot(x, y, "o", ms=4, color=c, alpha=.8, label=k); b = np.polyfit(x, y, 1); u = np.array([x.min(), x.max()]); ax.plot(u, np.polyval(b, u), color=c)
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import yaml,re
t=open('paper/10.1007-s10548-026-01249-9.txt').read(); n=lambda s:re.sub(r'\W+',' ',s).lower()
T=n(t)
for x in yaml.safe_load(open('aubonnet-2026.yaml'))['claims']:
    for p in (x.get('quote') or '').split('...'):
        if p.strip() and n(p).strip() not in T: print(x['id'],'|',p[:150])
E
python3 $TMPDIR/q.py
grep -n "delet\|0.9\|keep\|cut" prep.py | head -60
python3 - <<'E'
import yaml
r=yaml.safe_load(open('aubonnet-2026-01.yaml'));t=open('README.md').read()
s=''.join(__import__('json').load(open('reproduce_aubonnet_2026.ipynb'))['cells'][123]['source'])
for o in r['outcomes']:
    l=[x for x in s.split('\n') if '`'+o['claim']+'`' in x][0]; c=[q.strip() for q in l.split('|')]
    name=c[1].split(' (`')[0]; rl=[x for x in t.split('\n') if x.startswith('| '+name+' |')]
    a=bool(o.get('assumed'))
    if (c[3]=='yes')!=a or not rl or ('assumption' in rl[0])!=a or o['outcome'].split('_')[0] not in c[2].lower() : print(o['claim'],l,rl)
E
```

Result: not kept, because it reads the paper's text.

**Agent**

# Round 2 verification report

**Main finding.** The conclusion text does not describe the run saved in the notebook. The printed outputs match my round-1 numbers (75 edges, p = 0.044; CV of GCP in state 3, p = 0.015). Most signal-level conclusions, the record's notes and some responses quote another run (92 edges, p = 0.038). All 44 outcome labels survive on the printed outputs. Several stated reasons, two `assumed` marks and one `seed_sensitive` mark do not.

## 1. Outcomes and assumptions

The claims file and the attempt record both have 44 claims, in the same order. The record gives 16 reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked. **I agree with all 44 outcomes.** The README and Summary tables agree with the record in outcome and assumption mark.

**Claims file.** I found no misreading. Every quote in it is in the paper's text, and the main Figures 2 to 8 still cannot be checked.

**Outcomes marked `assumed: true`**

| Claim | Stated and reasonable? |
|---|---|
| `figs1-nbs-lower-connectivity`, `fig2-static-edgeni-lower` | Yes. The plain mean gives p = 0.052 (cell 41). |
| `figs11-five-states` | Reversal is reasonable, but the stated reason is wrong here. "Without the reversal the main reading gives k = 3" fails for 11 criteria as ranks, which gives k = 5 (cell 86). Five of eight combinations pick 5. |
| `dynamic-no-other-group-difference` | Yes, but the readings and metrics named are wrong (section 2). |
| `dynamic-no-other-correlation-whole-group` | **Not supported.** No reading or seed has a hit in cell 108. The mark needs the other run to be shown. |
| `fig6-medicated-total-ev-lower` | Yes. Pearson with flags and deletion gives p = 0.045 (cell 98). |
| `dynamic-medicated-unmedicated-no-difference` | The assumption is right. **`seed_sensitive: true` is not supported**: all five seeds give a difference (cell 95). |
| `figs8-gcp-ana-unmedicated` | Yes. `windows_deleted` (2 of 6) also falls below half and is not named. |
| `figs9-gcp-ava-unmedicated` | Yes, but flags with deletion gives 2 of 6, not 3. |
| `figs2-pca-dimensionality` | Yes. |

- The uncentred explained variance is now stated as an assumption (cell 82), with its reason and the fact that it was chosen after seeing both totals. That is reasonable.
- `tables2-symptoms-not-different` depends on counting two people as zero. This is stated and well supported by the paper's own counts.

## 2. Text against printed outputs

Conclusions in cells 22, 25, 28 and 31 are correct. The sentences below are not supported.

**Errors that change what a reader concludes**

| Cell | Text | Printed |
|---|---|---|
| 87 | "at k = 3 in the four that do not" | One of those four picks 5 (cell 86). |
| 87 | "with ranks by 11.1 against 3.6 and 12.0 against 4.5" | Both are infinite at k = 5. |
| 87 | "one to three of eight", "the others pick 3 or 4" | One to six of eight; some pick 6. |
| 87 | "two to five of the eight pick 5" in the other readings | `plain_mean` has one. |
| 93 | "Coverage (p of 0.40 or more) and occurrence (0.45 or more)" | Smallest p are 0.247 and 0.197 (cell 92). |
| 93 | "ICLabel's flags (CV of GCP in one state, p = 0.031)" | That reading has none. `windows_deleted` has occurrence p = 0.040. |
| 93 | Flags with deletion: "occurrence of one state, p = 0.009, and two SDs near 0.05" | EV p = 0.040, **coverage p = 0.038**, occurrence p = 0.048. |
| 93 | Pearson total "p = 0.049 and 0.045 in those same two readings"; mean form "p = 0.026" under a seed | One reading only (0.042). No seed has a hit; the smallest for the mean form is 0.074. |
| 96 | "three values are lower": CV of strength, CV of clustering, SD of CPL | One value: CV of GCP in state 3, t = −2.79, p = 0.015 (cell 95). |
| 96 | "Three of the other four seeds give such differences and one gives none, so the result depends on the seed" | All four do. |
| 109 | "gives one: duration of one state with speed of processing in CTR, r = -0.51" | No hit. The largest \|r\| in CTR in that reading is 0.41 (cell 108). |
| 113 | "Four of the six", "GCP in three states", Pearson "leaves the count at four" | Five of six, GCP in four states, count five (cell 112). |
| 116 | "under the other seeds two, one, one and one" | One in each (cell 115). |
| 116 | "ICLabel's flags four, bad windows deleted four, both together three" | 3, 4 and 2. The variant `second_sessions` also has 3. |
| 122 | CV of GCP and hallucinations, "which one state meets"; CPL and BIZB, "which three meet" | 0 and 2 states (cell 121). The first belongs under "would fail in every state". |
| 79 | "only with the plain mean in the main reading of the other two details" | Also above 0.05 with flags, kept, plain mean (0.052, cell 78). |
| 123 | "as one of five seeds gives none" | False (cell 95). |
| 123 | "75 edges in an earlier run on another machine and has 92 in this one" | This notebook prints 75 (cell 41). |

**Numbers from the other run, same conclusion**

| Cell | Text | Printed |
|---|---|---|
| 8 | gradients "at most 1.8e-4"; "ten clean recordings" | 6.5e-4; 11 (cell 7) |
| 36 | F = 0.47, p = 0.49; 0.41 to 0.89 | 0.51, 0.476; 0.398 to 0.876 |
| 39 | F = 4.36, p = 0.039; 0.021 to 0.039 | 4.42, 0.037; 0.020 to 0.037 |
| 42 | 92 edges, 48 nodes, p = 0.038 and 0.041; 97% | 75, 44, 0.044 and 0.044; 96% |
| 42 | plain mean 0.051 and 0.056; "ten people", 6 edges | 0.052 and 0.063; 11 people, largest network 5 edges |
| 42 | 8 to 322 edges; 1054 at threshold 1.5 | 6 to 328; 1033 |
| 45 | p = 0.084; range to 0.104; datasets 0.029 and 0.96; variants 0.085 and 0.24 | 0.087; to 0.108; 0.027 and 0.91; 0.089 and 0.23 |
| 48 | p = 0.080; 0.067 to 0.101; 0.081 | 0.083; 0.067 to 0.106; 0.084 |
| 51 | 92 edges; 0.573 against 0.591; p = 0.0016 | 75; 0.575 against 0.593; 0.0015 |
| 54 | CTR 1.729; p = 0.090; 0.075 to 0.117; t = 1.67, −1.75, −1.75 | 1.728; 0.093; 0.077 to 0.124; 1.65, −1.73, −1.74 |
| 57 | smallest p 0.104, main 0.111; 55 edges, p = 0.053; 0.0503 with deletion | 0.107, 0.117; 48 edges, 0.057; 0.0588 |
| 61 | largest 0.30, "0.31 in any"; "Eight correlations" | 0.29, 0.30 in any reading (0.34 in `no_asr_message`); nine |
| 64 | largest 0.32 | 0.31 |
| 67 | p = 0.097 to 0.108 | 0.099 to 0.109 |
| 70 | r = −0.469, −0.468, +0.456 | −0.468, −0.467, +0.455 |
| 73 | r = −0.656, −0.655, +0.666; p ≤ 0.0008; seeds ≤ 0.0017 | −0.643, −0.642, +0.652; ≤ 0.0011; ≤ 0.0021 |
| 76 | r = −0.696, −0.696, +0.678; p ≤ 0.0005; seeds ≤ 0.0013 | −0.675, −0.674, +0.655; ≤ 0.0010; ≤ 0.0016 |
| 79 | 60 to 123 edges; "3 to 4%"; "Seven of the ten are controls" | 57 to 114; 5.5% and 3.7%; 8 of 11 |
| 87 | 1.34 against 1.23; 1.85 against 1.06 | 1.51 against 1.27; 2.01 against 1.17 |
| 90 | laterality −0.005, +0.029 | −0.007, +0.028 |
| 93 | smallest p 0.069; other EV forms 0.077 | 0.068; 0.141 |
| 99 | 0.7798 against 0.7842, p = 0.082; Pearson 0.039 | 0.7799 against 0.7843, 0.085; 0.045 |
| 103 | p = 0.070, smallest 0.059; Pearson r = −0.18, p = 0.28 | 0.072, smallest 0.056; −0.11, 0.50 |
| 106 | p = 0.083 | 0.085 |
| 109 | seeds to 0.48; EV forms to 0.48 | 0.46; 0.46 |
| 113 | total r = −0.63, p = 0.002; Pearson r = −0.65 | −0.613, 0.0029; −0.607 |
| 116 | total r = −0.68, p = 0.0005; GCP −0.34 to −0.52; Pearson r = −0.46 | −0.654, 0.0013; −0.41 to −0.51; −0.39 |
| 119 | 81.6%, 92.8%; 76.9%, 89.4%, 5.2 | 82.5%, 92.7%; 78.0%, 89.3%, 5.2 |
| 123 | 33 recordings | 34 (cell 7) |

**README.** "It takes about 56 minutes" is not supported; cell 124 prints 48. "Convergence of every ICA" was checked, but a few runs did not reach tolerance (cell 7).

**Attempt record**
- The notes repeat all the conclusion errors above. Other fields are stale too:
  - `measured`: `figs1` [92, 48] should be [75, 44]; `figs2` [81.6, 92.8, 4.32] should be [82.5, 92.7, 4.31].
  - The deviations say 33 recordings; cell 7 prints 34.
  - The Figure S1B finding gives 92, 408 and 1054 edges; cell 41 prints 75, 416 and 1033.
  - The first `methods_unavailable` finding lists correlations in the state metrics as changing between readings; cell 108 does not show this.
- `dynamic-medicated-unmedicated-no-difference`: "3, 5, 4, 0 and 7 of 76, so the seed +3000 would give the outcome reproduced" is false. Cell 95 gives 1, 1, 3, 1 and 1.
- Blocked-claim notes that cell 121 contradicts:

| Claim | Note | Printed |
|---|---|---|
| `figs5-gcp-cv-bns5-hallucinations` | "one state meets the criterion (r = -0.53, p = 0.023), so the outcome would depend on the numbering" | None does, in any reading |
| `fig7b-occurrence-bns5-social-cognition` | "No state meets it in any reading (the largest r in the main reading is 0.28)" | One does in `plain_mean`; the largest r is 0.34 |
| `figs6-graph-bizb-unmedicated` | CPL in "three states" | Two |
| `fig8b-temporal-bns4-attention` | largest r 0.38, p = 0.079 | 0.14, p = 0.884 |
| `fig6-medicated-cpl-cv-bns2-lower` | lower "in two states", and "in one" with deletion | Three, and two |

- Smaller stale values: `fig4` 0.66 (0.689), `fig5a` 0.17 (0.08), `fig6-medicated-cpl` 0.36 (0.449), `fig6-unmedicated` 0.063 (0.093), `unmedicated-lacks` p = 0.33 and 0.067 (0.314 and 0.096), `fig7a` r = −0.20 (−0.23).

**My round-1 reasons** are stated faithfully, close to my own words, with section B points correctly attached. The responses are less reliable: several "in the new run" statements are not what this notebook shows. These are the 92 edges, the finite ranks combinations, the seed with no difference, r = −0.51, four of six for ANA, and one state for hallucinations.

**Not shown by any output:** the 20-restart test, the same-residual test at k of 3, 5 and 7, and the four-recording comparison. The record or Summary presents the first and last as done outside the notebook. The residual test is described only as "in tests".

## 3. Round-1 points

**Resolved**
- B1: all forms of explained variance are tested.
- B2: the assumption is stated and Pearson's correlation is shown.
- B3: the nearest-state assignment is shown and discussed.
- B5: the near miss is stated.
- B6: the sign is fixed and the variant excluded as evidence.
- B7: a noise reference is added.
- B8: a variant without the zero windows is added.
- B9: the warning is explained and convergence is printed, though cell 8 misquotes both.
- B10: the restarts are stated as a deviation.
- B11: deletion now comes before the ICA where more than 10% is lost; the rest is a stated deviation.
- B13: the paper's threshold discrepancy is recorded.
- Section C: source simulation and combined static readings are added.

**Partly resolved**
- B4: the notes are added, but those for hallucinations, `fig7b` and `figs6` are wrong for this run.
- B12: the scan covers all readings, but the text says the ranks are finite and they are not.

**What remains that bears on a conclusion**
1. Text, notes, `measured` and responses must be matched to the saved outputs, or both runs reported with their ranges.
2. Remove or justify `seed_sensitive` on the medication comparison and `assumed` on `dynamic-no-other-correlation-whole-group`.
3. Correct the basis of `figs11-five-states`.
4. State that coverage differs in one reading (p = 0.038), because the claim's quote names coverage.

## 4. Critical findings

**No finding is rated `critical`**, so there are no `versions` or `fixed_in` fields to check for one.

The only `major` finding is number 1, the five repeated people. Cell 13 shows it: 67 of 67 scores are identical in each pair, with ages 1 to 23 days apart. Cell 7 shows that no two recordings are copies.

It is close to `critical`, because one person is filed as two participants and no file says so. I would keep `major`. The recordings are real and distinct, the shared id stem and identical rows reveal the repeat, and the paper's 138 implies its authors noticed.

The cells named for the five `minor` data findings (14 to 18) show what they state, and `minor` is right. The one exception is the remark about EEGLAB's flat-channel rule, which is not printed.

## 5. Plots

I opened all 36 images. None contradicts the printed numbers, but several contradict the text beside them:
- **Cell 95:** one ring, on the CV of GCP. Cell 96 describes three other values.
- **Cell 86:** stars mark infinite values at k = 5. Cell 87 gives finite ones. The plot also omits the "as is" combinations, where three of four pick 3.
- **Cell 41:** the main bar is 75 edges, not 92.

**Hard to read or incomplete**
- **Cell 24:** the IQ values stretch the axis, so the error bars and the small IQ difference cannot be seen.
- **Cell 83:** the grey noise curve is hidden under the orange one.
- **Cell 10:** only ds003944 is shown for the simulated sources.
- **Cell 98:** the axis runs from about 0.755 to 0.825. This is acceptable for a box plot, but the group difference is only 0.004.

**Missing plots**
- **Cell 89:** laterality, which is part of the `fig3-bns-topography` claim, is printed but not plotted.
- **Cell 121:** only the CV of CPL for all FEP against CTR is plotted. There is no plot for the medicated or unmedicated comparisons, nor for any blocked correlation claim (`fig5a`, `fig7a`, `fig7b`, `figs3`, both `figs5` claims, `figs6`, `figs10`, `fig8a`, both `fig8b`).

The `major` finding has a clear plot (cell 13).

## End of run

58 turns, 3 minutes, $2.13 at API prices, result: success.
