# brezovec-2022 · verifier-2 · run 52479585592

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '^d' | head -60; wc -c *.md *.y*ml *.json 2>/dev/null
```

**Agent calls Bash**

```bash
cat round-1-report.md
```

```
.:
total 1080
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .bashrc
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env.development
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env.local
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env.production
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env.test
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .github
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .mcp.json
-rw-r--r-- 1 runner runner       0 Dec 29 08:44 .npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 08:11 .ripgreprc
[... 48 more lines not kept]
```

```
## A. Outcomes

All 54 claims in the claims file are treated as tested, and none as blocked. I get 32 reproduced, 15 partially reproduced and 7 not reproduced.

† means the outcome depends on taking positive dRotLabZ as a right turn, which the evidence in the files does not support (problem 1).

| claim | outcome | reason |
|---|---|---|
| figs1e-walking-bouts | reproduced | Cell 61: all nine flies have moving periods and at least 2 still periods of 10 s or longer (longest 15 to 79 s). |
| fig3-movement-threshold-sd | reproduced | Pooled, signed: 1.88 mm/s and 60.1 deg/s, both within tolerance. |
| fig1c-39-percent-correlated | reproduced | The voxel map gives 37.3 to 41.1% in six of eight combinations. The supervoxel map, which the claims file says the text best supports, gives 52.7 to 62.2% and fails. |
| fig1d-tuning-category-volumes | partially_reproduced | No combination matches all three values. On the voxel map turning-only is the smallest category, and 77 to 87% of turning voxels are also tuned to forward velocity. |
| fig1d-tuning-preference | not_reproduced | The all-three share is 17.2 to 40.9%, against 10 ± 1. |
| fig1-forward-mirror-symmetric | reproduced | Forward r is 0.74 to 0.78; the rotational maps give 0.35 to 0.52. |
| fig1-turning-ipsilateral | reproduced † | 64281 against 37415 voxels (right) and 52128 against 19265 (left). Per fly, p = 0.098 and 0.027. With the other sign it fails for both directions. |
| figs2-almost-all-neuropils | reproduced | 100% of 41 regions pass at (a) and (b), and 93 to 95% at 5%. The forward-only share ranges from 6 to 87%. |
| figs2b-turning-only-regions | reproduced | IPS, AOTU and VES rank 1, 3, 5 (signed) or 3, 1, 4 (clipped), all above the whole-brain value. |
| figs2c-mb-lal-forward-and-turning | reproduced | Forward plus one turn is the largest category in both: MB 43%, LAL 44%. |
| figs2a-smp-sip-forward-only | partially_reproduced | It holds for SMP (22.9% against 15.1%; 53.5% of correlated voxels). In SIP f
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; ls -d paper docs; python3 - <<'E'
import json
nb=json.load(open('reproduce_brezovec_2022.ipynb'))
o=open('nb.txt','w')
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    o.write(f'\n##### [{i}] {c["cell_type"]}\n{s}\n')
    for x in c.get('outputs',[]):
        t=''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))
        o.write('--- OUT '+x['output_type']+'\n'+t+'\n')
E
wc nb.txt; grep -n '^##### ' nb.txt | tail -5; head -c 3000 brezovec-2022-02.yaml; echo; echo =======; head -c 5000 brezovec-2022.yaml
```

```
# Brezovec et al., whole-brain maps of walking velocity, on DANDI:000727

This entry tests 54 claims of [Brezovec et al.](https://doi.org/10.1016/j.cub.2023.12.063) (Current Biology) on version 0.240106.0043 of [DANDI:000727](https://dandiarchive.org/dandiset/000727/0.240106.0043), which holds calcium imaging of the whole brain and ball tracking of nine walking flies.

- `reproduce_brezovec_2022.ipynb`: the analysis, one section per claim or group of claims.
- `flywalk.py`: streams the registered movies once (about 80 GB) and keeps voxel sums, supervoxels, filters and projections.
- `atlas.py`: the neuropil atlas and the hemibrain connectome, brought to the common space.
- `nblast.py`: NBLAST scores between hemibrain skeletons.

Checks made on the data: the counts, rates and ranges of every series used, whether two flies share a recording, whether imaging and behavior share a clock in each half of each recording, the z-scoring of the registered movie, and the imaging plane of each registered voxel, recovered from the activity.

Problems found: no slice times and no map from the registered movie to the raw one, no voxel size for the registered movie, wrong units on the FicTrac series, no atlas or mean brain in the files, and neither the direction of a turn nor the side of the brain documented (the registered movie is a mirror image of the raw stack). Outcomes that depend on the side of the brain use the paper's pairing of turn and side, and the notebook shows the other one.

The notebook needs about 30 minutes, 4 CPUs and 13 GB of memory, and a fast connection.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
ls: cannot access 'docs': No such file or directory
paper
  2996  43496 279633 nb.txt
2885:##### [115] code
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; tail -c +2900 brezovec-2022-02.yaml | head -c 40000
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3e552116-405f-4095-b1df-f7486e575b4f/tool-results/bn7mlino6.txt

Preview (first 2KB):
10.1016-j.cub.2023.12.063.supp.pdf
10.1016-j.cub.2023.12.063.txt
n is taken; the readings of the criterion
        are run.
  - claim: fig1c-39-percent-correlated
    outcome: reproduced
    notebook: reproduce_brezovec_2022.ipynb
    output: claim:fig1c-39-percent-correlated
    measured: 37.3
    notes: The voxel map at p = 1e-4 gives 37.3% of the atlas volume with signed and 41.1% with clipped
      forward velocity, both within 39 +/- 3.9. The supervoxel map at the Bonferroni threshold, which
      the sentence describes, gives 53 to 62% and does not match. In single flies 4 to 27% of the atlas
      is correlated with at least one component. The match rests on the voxel map; the supervoxel map,
      the reading the text best supports, is above the range.
    deviations:
      - Every second plane of the deposited registered movie is read (43 planes of 91, 4 um apart; the
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +42900 brezovec-2022-02.yaml | head -c 38000
```

```
<persisted-output>
Output too large (37.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3e552116-405f-4095-b1df-f7486e575b4f/tool-results/b330m0urk.txt

Preview (first 2KB):
n ipsilateral and contralateral change places.
      - The notch is put at 1.8797 Hz, the volume rate of the files, since the Methods remove a peak "at
        exactly the volume imaging rate (1.8 Hz)" (Cross-Correlation Analysis). 1.8 Hz as printed is shown
        as a variant. The filter's quality factor is given nowhere; 2, 10 and 30 are run, with both readings
        of the strongest 40%.
      - The files give no slice times. The imaging plane of each registered voxel is recovered by matching
        its activity to the raw movie, and a plane's time follows from the frame rates of the two scans.
      - Supervoxels are clustered on a random projection of the time series (128 numbers per pixel), inside
        the brain, at 2000 per plane as a density. The projection was drawn under the claim's seed only,
        since the pass over the movies takes over ten minutes.
      - The neuropil atlas is the whole-brain version of the Ito labels (VirtualFlyBrain DrosAdultBRAINdomains,
        JRC2018U), not the half-brain repository the paper cites, brought to the FDA with the affine part
        of BIFROST only.
    assumed: true
  - claim: figs3d-acceleration-same-pattern
    outcome: partially_reproduced
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +80900 brezovec-2022-02.yaml
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3e552116-405f-4095-b1df-f7486e575b4f/tool-results/bww3r6yxh.txt

Preview (first 2KB):
criterion are run as well, here and in every result that uses the regions
        or masks.
    assumed: true
  - claim: fig6d-networks-distinct
    outcome: not_reproduced
    notebook: reproduce_brezovec_2022.ipynb
    output: claim:fig6d-networks-distinct
    notes: With the code's walking variable three cells are in both recovered networks (APL_R, LHCENT3_R
      and DPM_R), and five with the code's contours. With the combined-speed variable, which recovers
      Table S1 best, one cell is in both. Searches that share no cell are those that lose most of the
      turning list or find no forward network. Table S1 itself lists LHCENT3_R in both.
    deviations:
      - Assumed that the side of the brain with low x is ipsilateral to turns with positive dRotLabZ.
        This is the paper's own pairing. Figure 1B calls positive velocities clockwise, and the connectome
        code sets the mask of positive dRotLabZ (index 1) against the right hemisphere, which the atlas
        puts at low x. It also follows from the files if neither the camera image nor the microscope image
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import yaml,sys
r=yaml.safe_load(open('brezovec-2022-02.yaml'))
print([ (k, len(v) if hasattr(v,'__len__') else v) for k,v in r.items()])
from collections import Counter
print(Counter(o['outcome'] for o in r['outcomes']), len(r['outcomes']))
D={}
for o in r['outcomes']:
    ids=[]
    for d in o.get('deviations',[]) or []:
        D.setdefault(d,len(D)+1); ids.append(D[d])
    ex={k:v for k,v in o.items() if k not in('claim','outcome','notebook','output','notes','deviations')}
    print(f"* {o['claim']} [{o['outcome']}] {ex} dev={ids}\n  {o.get('notes')}")
open('dev.txt','w').write('\n'.join(f'{v}. {k}' for k,v in D.items()))
E
python3 $TMPDIR/d.py > rec1.txt; wc -c rec1.txt dev.txt; head -c 28000 rec1.txt
```

```
26717 rec1.txt
 4190 dev.txt
30907 total
[('schema_version', 3), ('id', 16), ('datasets', 1), ('paper', 29), ('date', datetime.date(2026, 12, 29)), ('entry', 13), ('provenance', 4), ('inputs', 8), ('outcomes', 54), ('findings', 15), ('verifications', 1)]
Counter({'reproduced': 33, 'partially_reproduced': 15, 'not_reproduced': 6}) 54
* figs1e-walking-bouts [reproduced] {} dev=[]
  Under both readings all nine flies have moving periods and at least two still periods of 10 s or longer. The longest still period of a fly is between 15 and 79 s. Flies move for 13 to 57% of the recording.
* fig3-movement-threshold-sd [reproduced] {'measured': [1.88, 60.1]} dev=[1]
  With all flies pooled and signed velocities, 0.75 s.d. is 1.88 mm/s and 60.1 degrees/s, both within tolerance. The mean of the flies' own values gives 1.66 mm/s and 56.4 degrees/s, also within tolerance. With clipped velocities the rotational value is 32 to 44 degrees/s, outside it.
* fig1c-39-percent-correlated [reproduced] {'measured': 37.3, 'assumed': True} dev=[2, 3, 4, 5]
  The voxel map at p = 1e-4 gives 37.3% of the atlas volume with signed and 41.1% with clipped forward velocity, both within 39 +/- 3.9. The supervoxel map at the Bonferroni threshold, which the sentence describes, gives 53 to 62% and does not match. In single flies 4 to 27% of the atlas is correlated with at least one component. The match rests on the voxel map; the supervoxel map, the reading the text best supports, is above the range.
* fig1d-tuning-category-volumes [partially_reproduced] {'measured': [13.3, 21.7, 3.3], 'assumed': True} dev=[2, 3, 5]
  No combination matches all three values. On the voxel map with clipped forward velocity, 13.3% of the mean brain is correlated with forward velocity only, 21.7% with forward velocity and turning, and 3.3% with turning only; the paper has 15, 20 and 4. The order holds in every reading of the voxel map, and 77 to 87% of the voxels correlated with turning are also correlated with forward ve
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 rec1.txt | head -c 29000
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat dev.txt
```

```
1. The paper does not say over what the standard deviation is taken; the readings of the criterion are run.
2. Every second plane of the deposited registered movie is read (43 planes of 91, 4 um apart; the paper's planes are 5 um apart), on its 2 um grid, where the paper has 256 x 128 x 49 voxels.
3. The files give no slice times. The imaging plane of each registered voxel is recovered by matching its activity to the raw movie, and a plane's time follows from the frame rates of the two scans.
4. Supervoxels are clustered on a random projection of the time series (128 numbers per pixel), inside the brain, at 2000 per plane as a density. The projection was drawn under the claim's seed only, since the pass over the movies takes over ten minutes.
5. The neuropil atlas is the whole-brain version of the Ito labels (VirtualFlyBrain DrosAdultBRAINdomains, JRC2018U), not the half-brain repository the paper cites, brought to the FDA with the affine part of BIFROST only.
6. The measure of symmetry is the criterion's assumption.
7. Assumed that the side of the brain with low x is ipsilateral to turns with positive dRotLabZ. This is the paper's own pairing. Figure 1B calls positive velocities clockwise, and the connectome code sets the mask of positive dRotLabZ (index 1) against the right hemisphere, which the atlas puts at low x. It also follows from the files if neither the camera image nor the microscope image is mirrored. The pairing would be wrong if exactly one of them is, which the files do not say. Then ipsilateral and contralateral change places.
8. The way of measuring the diameter is open; the width matches, the circle does not.
9. The measure is the criterion's assumption.
10. The profile across the layers is the criterion's assumption.
11. The profile over dorsal-ventral depth is the criterion's assumption. The layers are curved, and a straight axis can blur them.
12. The notch is put at 1.8797 Hz, the volume rate of the files, since the Methods remove a peak "at ex
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import yaml
r=yaml.safe_load(open('brezovec-2022-02.yaml'))
for k in r:
  if k not in('outcomes','inputs'): print('==',k); print(yaml.dump(r[k],width=200,sort_keys=False,allow_unicode=True))
" > rest.txt; wc -c rest.txt; head -c 29000 rest.txt
```

```
26298 rest.txt
== schema_version
3
...

== id
brezovec-2022-02
...

== datasets
- archive: dandi
  id: '000727'
  version: 0.240106.0043
  doi: 10.48324/dandi.000727/0.240106.0043
  relation: primary

== paper
doi:10.1016/j.cub.2023.12.063
...

[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 nb.txt
```

```
##### [0] markdown
# Brezovec et al., Mapping the neural dynamics of locomotion across the Drosophila brain

Paper: Brezovec, Berger, Hao, Chen, Druckmann and Clandinin, Current Biology, [doi:10.1016/j.cub.2023.12.063](https://doi.org/10.1016/j.cub.2023.12.063).

Dataset: [DANDI:000727](https://dandiarchive.org/dandiset/000727/0.240106.0043), version 0.240106.0043. The paper cites the draft. This is the only published version, and the draft holds the same files.

The claims were written from the author manuscript in PubMed Central (PMC13747254), with its supplement and the code at github.com/lukebrez/brezovec_topography, commit bc5b65c.

The nine registered GCaMP movies are streamed once and reduced as they arrive (`flywalk.py`). The neuropil atlas and the hemibrain connectome come from outside the dataset (`atlas.py`, `nblast.py`), as the paper's did. No claim is blocked.

| claim | data | |
|---|---|---|
| `figs1e-walking-bouts` | dataset | tested |
| `fig3-movement-threshold-sd` | dataset | tested |
| `fig1c-39-percent-correlated` | dataset | tested |
| `fig1d-tuning-category-volumes` | dataset | tested |
| `fig1d-tuning-preference` | dataset | tested |
| `fig1-forward-mirror-symmetric` | dataset | tested |
| `fig1-turning-ipsilateral` | dataset | tested |
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 nb.txt | head -c 29500
```

```
,281 voxels of the hemisphere at low x and 37,415 of the other, and turns with negative dRotLabZ with 19,265 and 52,128. Each direction has its own side. That this side is the ipsilateral one is the paper's pairing of sign and side, and it also follows if neither the camera image nor the microscope image is mirrored. If exactly one of them is mirrored, the same maps are contralateral and the claim fails for both directions. The ipsilateral side is higher in 7 of 9 flies for each direction (Wilcoxon p = 0.098 and 0.027).

##### [19] markdown
### figs2-almost-all-neuropils

Almost all neuropils contain signals correlated with behavior, with velocity preferences that differ strongly between regions.

> Although almost all neuropils contained signals that were correlated with behavior, their velocity preferences were highly non-uniform across brain regions

*Results, Neural encoding of velocity space is widespread across the brain, paragraph 3; Figure S2A to S2D*

### figs2b-turning-only-regions

The voxels tuned to turning only, which are rare, take up a significant fraction of the Inferior Posterior Slope (IPS), the Anterior Optic Tubercle (AOTU) and the Vest (VES).

> the Inferior Posterior Slope (IPS), the Anterior Optic Tubercle (AOTU) and the Vest (VES) have a significant fraction of their volumes occupied by the relatively rare signals associated only with angular velocity

*Results, Distinct topographic maps of locomotor signals exist in multiple brain regions, paragraph 1; Figure S2B*

### figs2c-mb-lal-forward-and-turning
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 nb.txt | head -c 29500
```

```
s, {k}: all flies {o[0]}; without one fly each', o[1:], f'; s.e. over flies, x1000, median {1000 * np.median(F_.std(0, ddof=1) / 3):.0f}')
--- OUT stream
FB Y, dorsal to ventral, 2 um steps from y = 29: r x1000 [3, 5, 6, 10, 13, 14, 14, 14, 17, 18, 19, 19, 19, 19, 23, 25, 27, 30, 33, 37, 41, 45, 49, 52, 55, 56, 57, 60, 62, 64, 70, 78] peaks [6, 10] trough / lower peak [0.95]
FB fwd, dorsal to ventral, 2 um steps from y = 29: r x1000 [6, 6, 9, 13, 16, 16, 17, 17, 20, 21, 22, 22, 22, 23, 27, 30, 32, 35, 38, 43, 48, 52, 56, 60, 63, 64, 65, 68, 70, 72, 79, 88] peaks [6, 10] trough / lower peak [0.98]
FB ipsi, dorsal to ventral, 2 um steps from y = 29: r x1000 [11, 5, 9, 10, 9, 11, 10, 11, 13, 14, 14, 14, 14, 17, 18, 20, 22, 23, 25, 27, 30, 32, 34, 36, 37, 37, 40, 41, 41, 42, 43, 45] peaks [3, 5, 9] trough / lower peak [0.9, 0.93]
mean of per-fly correlations, fwd: all flies ([4, 6, 10], [0.99, 1.0]); without one fly each [([4, 8, 10], [0.94, 1.0]), ([6, 10], [1.0]), ([4, 10], [0.94]), ([4, 6, 10], [0.99, 0.99]), ([5, 10], [1.0]), ([4, 10], [0.99]), ([5, 10], [0.97]), ([4, 6, 10], [0.97, 0.98]), ([4, 10], [0.97])] ; s.e. over flies, x1000, median 5
mean of per-fly correlations, ipsi: all flies ([3, 5, 9], [0.96, 0.95]); without one fly each [([3, 5, 9], [0.95, 0.96]), ([3, 5, 9], [0.92, 0.97]), ([3, 5, 10, 27], [0.96, 0.95, 0.98]), ([3, 5, 9], [0.91, 0.98]), ([3, 5, 9], [0.99, 0.93]), ([3, 5, 9], [0.89, 0.96]), ([5, 9], [0.96]), ([3, 5, 9], [0.98, 0.96]), ([5, 9], [0.87])] ; s.e. over flies, x1000, median 2


##### [37] markdown
**Result: not reproduced.** The correlation with forward velocity and with ipsilateral turning rises from the dorsal to the ventral edge of the fan-shaped body. On this rise there are small local peaks at matching depths (bins 6 and 10 for forward velocity, 3, 5 and 9 for ipsilateral turning), but the troughs between them are 0.90 to 0.98 of the lower peak. In the mean of the per-fly correlations the first forward peak moves between bins 4 and 6 
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 nb.txt | head -c 29500
```

```
and the Saddle (SAD) follow the earliest regions, the Central Complex spans the start of movement, and the optic lobes (Medulla, Lobula, Lobula Plate) peak only after the change in velocity.

> Soon afterward, specific areas associated with extensive descending neuron innervation, such as the Gnathal Ganglion (GNG) and the Saddle (SAD) also display peak correlations with future changes in forward velocity ... emerged only after the change in velocity, and persisted in some cases for more than a second

*Results, The temporal relationship between neural activity and behavior varies across brain regions, paragraph 2; Figure 3B*

##### [56] code
EARLY, OPT, CX = ['LH', 'SIP', 'MB', 'AL'], ['ME', 'LO', 'LOP'], ['PB', 'FB', 'EB', 'NO']
def forward_order(P_, show=False):
    T = pd.DataFrame({h: {b: 1000 * P_.time(sreg(b), 0, h) for b in BASES} for h in HOW}); T['kept'] = [int((sreg(b) & P_.keep[:, 0]).sum()) for b in BASES]
    if show: print(T.sort_values('median').round().to_string())
    out = []
    for h in HOW:
        v = T[h].dropna(); third = v.rank() <= len(v) / 3; ok = [bool(b in v and v[b] < 0 and third[b]) for b in EARLY]
        e = v.reindex(EARLY).mean(); f_ = lambda b: P_.t[sreg(b) & P_.keep[:, 0], 0]
        p1 = all((f_(b) < 0).any() and v.get(b, -9e9) > e for b in ('GNG', 'SAD')); cx = np.concatenate([f_(b) for b in CX]); p2 = (cx < 0).any() and (cx > 0).any()
        o = [f_(b) for b in OPT]; p3 = [all(len(x) and (x > 0).mean() >= c for x in o) for c in (1, .95)]
        out.append((h, 'early regions', dict(zip(EARLY, ok)), 'sequence parts', (bool(p1), bool(p2), p3)))
    return out, {b: round(float((P_.t[sreg(b) & P_.keep[:, 0], 0] > 0).mean()), 2) for b in OPT + CX}
for n, P_ in ALLV.items():
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +118001 nb.txt | head -c 29500
```

```
ES': [-140, -140], 'AL': [-60, -60], 'LH': [-40, -20], 'MB': [-100, -120]}; contralateral turn 0 of 6; inputs 4 of 4 {'LAL': [-100, -100], 'IPS': [-200, -200], 'WED': [-120, -140], 'AOTU': [-200, -180]}
      navigation [190.  80. 100. 110.], mean 120; optic [370. 370. 550.], mean 430; after 0 in 14 of 14
      ipsilateral earlier in 27 of 28 paired regions (96%), median difference -180 ms; later in ['AVLP']
   p10: motor and olfactory, lead on both sides 5 of 6 {'IPS': [-300, -260], 'GOR': [0, -220], 'VES': [-280, -240], 'AL': [-240, -140], 'LH': [-320, -260], 'MB': [-240, -180]}; contralateral turn 2 of 6; inputs 4 of 4 {'LAL': [-260, -160], 'IPS': [-300, -260], 'WED': [-260, -280], 'AOTU': [-280, -220]}
Q10 notch at 1.8 Hz
   mode: motor and olfactory, lead on both sides 4 of 6 {'IPS': [-260, -220], 'GOR': [80, 80], 'VES': [-240, -220], 'AL': [-180, -100], 'LH': [40, -260], 'MB': [-200, -180]}; contralateral turn 0 of 6; inputs 4 of 4 {'LAL': [-260, -160], 'IPS': [-260, -220], 'WED': [-160, -200], 'AOTU': [-260, -200]}
      navigation [ 60.  90. 120. 130.], mean 100; optic [150. 120. 530.], mean 267; after 0 in 14 of 14

--- OUT stream
      ipsilateral earlier in 22 of 28 paired regions (79%), median difference -145 ms; later in ['ATL', 'FLA', 'ICL', 'PLP', 'SCL', 'SPS']
   median: motor and olfactory, lead on both sides 4 of 6 {'IPS': [-240, -220], 'GOR': [80, 60], 'VES': [-200, -200], 'AL': [-100, -80], 'LH': [0, -60], 'MB': [-60, -140]}; contralateral turn 0 of 6; inputs 4 of 4 {'LAL': [-20, -140], 'IPS': [-240, -220], 'WED': [-140, -160], 'AOTU': [-220, -200]}
      navigation [120.  80. 100. 130.], mean 108; optic [350. 420. 580.], mean 450; after 0 in 14 of 14
      ipsilateral earlier in 24 of 28 paired regions (86%), median difference -165 ms; later in ['AVLP', 'FLA', 'PLP', 'SCL']
   p10: motor and olfactory, lead on both sides 5 of 6 {'IPS': [-320, -280], 'GOR': [20, -240], 'VES': [-320, -300], 'AL': [-260, -140], 'LH': [-360, -280], 'MB': [-280, -220
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147501 nb.txt | head -c 29500
```

```
upervoxels); smallest forward R2 in IPS, SMP, SIP, FB 0.061
                           fwd                   zpos                   zneg
IPS R    0.16 (p 0.001, n 217)  0.08 (p 0.001, n 230)  0.03 (p 0.065, n 229)
IPS L    0.18 (p 0.001, n 192)  0.03 (p 0.105, n 202)  0.10 (p 0.001, n 252)
SMP R    0.37 (p 0.001, n 217)  0.05 (p 0.047, n 168)  0.08 (p 0.005, n 150)
SMP L    0.39 (p 0.001, n 201)  0.01 (p 0.573, n 169)  0.15 (p 0.001, n 204)
SIP R    0.15 (p 0.001, n 133)  0.02 (p 0.415, n 129)   0.13 (p 0.008, n 97)
SIP L    0.33 (p 0.001, n 107)   0.04 (p 0.314, n 94)  0.16 (p 0.002, n 110)
FB       0.06 (p 0.001, n 276)  0.01 (p 0.498, n 255)  0.05 (p 0.005, n 251)
LAL R    0.19 (p 0.001, n 192)  0.12 (p 0.001, n 187)  0.22 (p 0.001, n 175)
LAL L    0.15 (p 0.001, n 196)  0.13 (p 0.001, n 187)  0.13 (p 0.001, n 201)
MB_ML R  0.13 (p 0.001, n 162)  0.04 (p 0.090, n 156)  0.03 (p 0.273, n 149)
MB_ML L  0.24 (p 0.001, n 145)  0.17 (p 0.001, n 142)  0.14 (p 0.001, n 142)
PLP R    0.07 (p 0.001, n 281)  0.03 (p 0.034, n 282)  0.01 (p 0.466, n 225)
PLP L    0.13 (p 0.001, n 230)  0.03 (p 0.139, n 204)  0.02 (p 0.215, n 235)
Q2 strongest by peak {'LAL': {'right': [-100, 160], 'left': [-100, 160]}, 'MB_ML': {'right': [-140, 180], 'left': [-140, 140]}, 'PLP': {'right': [0, 40], 'left': [20, 40]}, 'ME': {'right': [300, 600], 'left': [220, 400]}, 'LO': {'right': [300, 540], 'left': [220, 520]}}
Q2 strongest by r {'LAL': {'right': [-100, 160], 'left': [-100, 140]}, 'MB_ML': {'right': [-140, 180], 'left': [-140, 140]}, 'PLP': {'right': [20, 40], 'left': [20, 40]}, 'ME': {'right': [280, 560], 'left': [200, 320]}, 'LO': {'right': [220, 520], 'left': [180, 500]}}
Q10 strongest by peak {'LAL': {'right': [-100, 160], 'left': [-140, 180]}, 'MB_ML': {'right': [-200, 180], 'left': [-160, 140]}, 'PLP': {'right': [40, 20], 'left': [40, 40]}, 'ME': {'right': [220, 600], 'left': [200, 380]}, 'LO': {'right': [260, 580], 'left': [180, 560]}}
Q10 strongest by r {'LAL': {'right': [-100, 160],
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +177001 nb.txt | head -c 29500
```

```
reproduced.** (`figs1e-walking-bouts`) Under both readings all nine flies have moving periods and at least two still periods of 10 s or longer. The longest still period of a fly is between 15 and 79 s. Flies move for 13 to 57% of the recording.

**Result: reproduced.** (`fig3-movement-threshold-sd`) With all flies pooled and signed velocities, 0.75 s.d. is 1.88 mm/s and 60.1 degrees/s, both within tolerance. The mean of the flies' own values gives 1.66 mm/s and 56.4 degrees/s, also within tolerance. With clipped velocities the rotational value is 32 to 44 degrees/s, outside it.

##### [85] markdown
## The connectome

The behavior masks are the supervoxels with a unique contribution of at least 0.01, sampled at the hemibrain voxels of 2.6 x 2.6 x 5 um.

##### [86] markdown
### fig6ab-dna02-overlap

The descending neuron DNa02, known to control turning, overlaps the ipsilateral turning map far more than most neurons do. Its Sorensen-Dice score is 0.0931, against a mean of 0.0043, and ranks 6th of 24,691 hemibrain neurons.

> We calculated the Sørensen-Dice coefficient of overlap between these two masks as 0.0931, compared to an average of 0.0043 for randomly selected neurons ... DNa02 was the 6 th highest scoring neuron in the dataset

*Results, Registering functional signals to the connectome, paragraph 3; Figure 6A and 6B*

### fig6b-other-dns-high-rank

[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +206501 nb.txt | head -c 29500
```

```
ween(a, fo):.0f}, {between(b, fo):.0f}, with each other {between(a, b):.0f}')
    x = between(tu0, fo); lt = np.log10(TOT + 1); order = np.argsort(TOT)
    for s_ in (0, 1000, 2000, 3000, 4000):
        g = np.random.default_rng(zlib.crc32(b'brezovec-2022/fig6d-networks-interconnected') + s_); n_ = len(tu0) + len(fo)
        ra = [between(q[:len(tu0)], q[len(tu0):]) for q in (g.choice(len(TOT), n_, replace=False) for _ in range(1000))]
        pos = np.argsort(order)[np.r_[tu0, fo]]; rb = []                      # matched: a neuron within 50 ranks of total synapses
        for _ in range(1000):
            q = order[np.clip(pos + g.integers(-50, 51, n_), 0, len(TOT) - 1)]; rb.append(between(q[:len(tu0)], q[len(tu0):]))
        print(f'  synapses between the networks {x:.0f}; seed +{s_}: 97.5th percentile of random sets {np.percentile(ra, 97.5):.0f} (median {np.median(ra):.0f}), matched for total synapses {np.percentile(rb, 97.5):.0f} (median {np.median(rb):.0f})')
    D3 = {t: [i for i in np.flatnonzero(np.char.startswith(HE.name, t))] for t in ('DNa02', 'DNa03', 'DNa04')}
    for mn in (1, 5):
        I_ = {}
        for t, i in D3.items():
            c = np.setdiff1d(tu, i); w = np.asarray(HE.adj[c][:, i].sum(1)).ravel(); I_[t] = (int(w.sum()), set(c[w >= mn]))
        k = list(I_); print(f'  inputs of at least {mn} synapses:', {t: f'{v[0]} synapses from {len(v[1])} cells' for t, v in I_.items()}, '; shared, of the smaller set', {f'{p}/{q}': round(len(I_[p][1] & I_[q][1]) / max(1, min(len(I_[p][1]), len(I_[q][1]))), 2) for p, q in ((k[0], k[1]), (k[0], k[2]), (k[1], k[2]))})
print('\nEach walking variable and accuracy, contours of Figure S7: groups of the forward network (types, cells); synapses between the networks against random sets (97.5th percentile of 1000)')
for (wk, an, cn), w in ALT.items():
    if cn[0] != 'b': continue
    tu, fo = np.setdiff1d(w['turning'], w['forward']), w['forward']; g = np.random.default_rng(zlib.crc32(b'brezovec-2022/fig6d-network
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +236001 nb.txt | head -c 22000
```

```
3 (all 7.1, null 9.7); 100-110 um 73.6 (all 5.5, null 8.1); above the null in 15 of 15 bins
   r > 0.15: 13 clusters; 0-10 um 1110 (all 535, 97.5% of null 3873, 1 pairs); 90-100 um 468.4 (all 7.1, null 38.8); 100-110 um 51.6 (all 5.5, null 21.3); above the null in 5 of 15 bins
   r > 0.2: 0 clusters, no pairs
clusters of fly 098, forward: highest r 0.269; clusters above 0.1, 0.15, 0.2: [668, 147, 24]
   r > 0.1: 668 clusters; 0-10 um 1384 (all 535, 97.5% of null 616, 789 pairs); 90-100 um 64.7 (all 7.1, null 8.0); 100-110 um 57.5 (all 5.5, null 6.4); above the null in 15 of 15 bins
   r > 0.15: 147 clusters; 0-10 um 3260 (all 535, 97.5% of null 786, 94 pairs); 90-100 um 219.4 (all 7.1, null 11.0); 100-110 um 153.5 (all 5.5, null 10.6); above the null in 15 of 15 bins
   r > 0.2: 24 clusters; 0-10 um 3962 (all 535, 97.5% of null 1637, 7 pairs); 90-100 um 279.9 (all 7.1, null 43.0); 100-110 um 134.4 (all 5.5, null 38.3); above the null in 12 of 15 bins
clusters of fly 098, other turn sign: highest r 0.188; clusters above 0.1, 0.15, 0.2: [85, 3, 0]
   r > 0.1: 85 clusters; 0-10 um 1119 (all 535, 97.5% of null 917, 49 pairs); 90-100 um 29.7 (all 7.1, null 22.3); 100-110 um 15.7 (all 5.5, null 18.8); above the null in 6 of 15 bins
   r > 0.15: 3 clusters; 0-10 um nan (all 535, 97.5% of null nan, 0 pairs); 90-100 um nan (all 7.1, null nan); 100-110 um nan (all 5.5, null nan); above the null in 0 of 15 bins
   r > 0.2: 0 clusters, no pairs
clusters of fly 099, right turn: highest r 0.203; clusters above 0.1, 0.15, 0.2: [198, 18, 1]
   r > 0.1: 198 clusters; 0-10 um 1799 (all 542, 97.5% of null 775, 111 pairs); 90-100 um 158.7 (all 6.1, null 8.8); 100-110 um 93.4 (all 4.8, null 7.7); above the null in 14 of 15 bins
   r > 0.15: 18 clusters; 0-10 um 1210 (all 542, 97.5% of null 3012, 2 pairs); 90-100 um 541.4 (all 6.1, null 25.1); 100-110 um 415.6 (all 4.8, null 17.0); above the null in 10 of 15 bins
   r > 0.2: 1 clusters, no pairs
clusters of fly 099, forward: highest r 0.
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +258001 nb.txt
```

```
[580, 260]}}
   mode: motor and olfactory, lead on both sides 0 of 6 {'IPS': [60, 40], 'GOR': [60, 260], 'VES': [160, 180], 'AL': [200, 280], 'LH': [20, 20], 'MB': [80, 140]}; contralateral turn 4 of 6; inputs 0 of 4 {'LAL': [180, 180], 'IPS': [60, 40], 'WED': [40, 40], 'AOTU': [140, 140]}
      navigation [ 40.  90. 130. 130.], mean 98; optic [140. 120. 510.], mean 257; after 0 in 14 of 14

--- OUT stream
      ipsilateral earlier in 5 of 28 paired regions (18%), median difference 160 ms; later in ['AL', 'AMMC', 'AOTU', 'ATL', 'AVLP', 'CRE', 'EPA', 'FLA', 'GA', 'GOR', 'IB', 'IPS', 'IVLP', 'LAL', 'LO', 'LOP', 'ME', 'PVLP', 'SIP', 'SLP', 'SMP', 'VES', 'MB']
   median: motor and olfactory, lead on both sides 0 of 6 {'IPS': [40, 40], 'GOR': [100, 320], 'VES': [140, 180], 'AL': [180, 280], 'LH': [40, 40], 'MB': [100, 160]}; contralateral turn 4 of 6; inputs 0 of 4 {'LAL': [180, 180], 'IPS': [40, 40], 'WED': [20, -20], 'AOTU': [80, 140]}
      navigation [110.  80. 100. 130.], mean 105; optic [370. 480. 580.], mean 477; after 0 in 14 of 14
      ipsilateral earlier in 2 of 28 paired regions (7%), median difference 165 ms; later in ['AL', 'AMMC', 'AOTU', 'ATL', 'AVLP', 'CRE', 'EPA', 'FLA', 'GA', 'GOR', 'IB', 'ICL', 'IPS', 'IVLP', 'LAL', 'LH', 'LO', 'LOP', 'ME', 'PVLP', 'SIP', 'SLP', 'SMP', 'SPS', 'VES', 'MB']
   p10: motor and olfactory, lead on both sides 3 of 6 {'IPS': [-240, -200], 'GOR': [-260, 80], 'VES': [-400, -40], 'AL': [-40, 200], 'LH': [-20, -40], 'MB': [-20, 0]}; contralateral turn 5 of 6; inputs 3 of 4 {'LAL': [-160, -140], 'IPS': [-240, -200], 'WED': [-160, -280], 'AOTU': [-4140, 80]}


##### [107] markdown
## Problems in the data

##### [108] markdown
### No slice times, and no way back from the registered movie

The paper used a time stamp per slice. The files hold one start time and one rate, and the registered movie mixes imaging planes within a plane.

[... 222 more lines not kept]
```

**Agent**

I've read the notebook and the attempt record. Next I'll check each outcome against the criteria in the claims file.

**Agent calls Bash**

```bash
python3 -c "
import yaml
r=yaml.safe_load(open('brezovec-2022.yaml'))
print([k for k in r['claims'][0]], len(r['claims']))
for c in r['claims']:
  print('*',c['id'],{k:v for k,v in c.items() if k not in('id','quote','source','statement','data')})
" > cl.txt; wc -c cl.txt; head -c 29000 cl.txt
```

```
42910 cl.txt
['id', 'statement', 'source', 'quote', 'criterion'] 54
* figs1e-walking-bouts {'criterion': "Ball velocity smoothed with a Savitzky-Golay filter of 500 ms (25 samples), order 3 (Methods, Behavior Tracking; the code agrees). Moving is defined by the paper's threshold, 1.8 mm/s for forward and 60 degrees/s for rotational velocity (Figure 5B legend). The paper gives no rule for joining samples into bouts. The readings are (a) a sample is moving when either velocity exceeds its threshold, with no joining; (b) the same, with gaps under 1 s joined. The 1 s is this reader's choice. Reproduced when, under either reading, every one of the nine flies has both moving periods and at least one non-moving period of 10 s or longer. Grooming cannot be told from quiescence by ball velocity and is not judged."}
* fig3-movement-threshold-sd {'expected': [{'quantity': '0.75 s.d. of forward velocity', 'value': 1.8, 'tolerance': 0.18, 'unit': 'mm/s'}, {'quantity': '0.75 s.d. of rotational velocity', 'value': 60, 'tolerance': 6, 'unit': 'degrees/s'}], 'criterion': "Velocities smoothed as in the Methods (Savitzky-Golay, 500 ms, order 3), at 50 Hz, forward velocity from the 9 mm ball diameter (Methods, Behavior Tracking). The paper does not say over what the standard deviation is taken. The readings are (a) all flies pooled; (b) the mean of the nine flies' own standard deviations; each with (i) the signed velocity or (ii) the velocity clipped at zero, as the code clips it for the filters and models. Reproduced when one reading puts both values within tolerance; partially reproduced when only one of the two values can be matched."}
* fig1c-39-percent-correlated {'expected': {'quantity': 'brain volume correlated with at least one velocity component', 'value': 39, 'tolerance': 3.9, 'unit': '%'}, 'criterion': "Methods, Data Preprocessing, Supervoxel Creation and Correlation Analysis. GCaMP6f after motion correction, high-pass filtering (minus a Gaussian of 2 min sigma truncated at 
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 cl.txt | head -c 29500
```

```
, left or right velocity; the threshold is not given for Figure 5, and the 0.01 of the behavior mask (Results, connectome section; code) is used. Activity is averaged over each region, and its Pearson correlation with each velocity component is taken below that component\'s threshold, 1.8 mm/s or 60 degrees/s (Figure 5B and 5C legends). The code has no script for this. Open are (a) time points pooled over flies, or (b) a correlation per fly, averaged. "Highly" has no number. Reproduced when, under one reading, all nine correlations (three regions, three components) are positive with p < 0.05 and, for each region, their mean is above that of the correlations with the two components that are not its own above the threshold (this comparison is this reader\'s). Partially reproduced when all nine are positive and significant only. The test in Figure 5C is not named.', 'depends_on': ['fig5a-unique-maps-sparser']}
* fig5c-one-component-when-moving {'criterion': 'Regions, averages, readings (a) and (b) and thresholds as in fig5c-correlated-when-stopped, for time points above each component\'s threshold (Figure 5B and 5C legends). "Strong" has no number. Reproduced when, under one reading, each region\'s largest correlation is with its own component and is at least twice the next largest (this reader\'s factor). Partially reproduced when its own component is the largest in all three regions without that factor.', 'depends_on': ['fig5a-unique-maps-sparser']}
* figs6a-turning-voxels-connected {'expected': [{'quantity': 'normalized connectivity at 5 um, all clusters', 'value': 0.71, 'tolerance': 0.071}, {'quantity': 'normalized connectivity at 100 um, all clusters', 'value': 0.01, 'tolerance': 0.005}, {'quantity': 'normalized connectivity at 5 um, angular velocity r above 0.2', 'value': 6.33, 'tolerance': 0.633}, {'quantity': 'normalized connectivity at 100 um, angular velocity r above 0.2', 'value': 0.18, 'tolerance': 0.018}], 'criterion': 'Methods, Parcellation of Functional 
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 cl.txt
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat flywalk.py | head -c 29000
```

```
"""Loading and measures for Brezovec et al. (2023, Current Biology) on DANDI:000727.

Nothing is written to disk. The registered GCaMP movies (157 GB compressed over nine flies) are
streamed once, by HTTP range requests, and are reduced as they arrive. Every second plane is read (about 80 GB).

Where the parameters come from
  Methods  the paper's STAR Methods. code: github.com/lukebrez/brezovec_topography, commit bc5b65c.
  Behaviour: Savitzky-Golay, 25 samples (500 ms), order 3 (Methods, Behavior Tracking); forward velocity
    is dRotLabY and rotation dRotLabZ (code, load_behavior_fictrac.py); ball diameter 9 mm.
  Supervoxels: 2000 per z-plane, Ward, spatial connectivity (Methods, Agglomerative Clustering).
  Filters: -5 to 5 s in 20 ms steps (Methods, Cross-Correlation Analysis).
  Turning: `zpos` and `zneg` are the positive and the negative part of dRotLabZ, taken as positive numbers, as in
    the code ('Z_pos', 'Z_neg'). Which of them is a right turn is settled in the notebook, not here.
Assumptions and standard choices made here are marked ASSUMPTION or STANDARD where they occur.
"""
import re, time, threading
import numpy as np, requests, h5py, remfile
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor as _PPE
import multiprocessing
from isal import isal_zlib
[... 437 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "clockwise|notch|1\.8 ?Hz|imaging rate|hemisphere|posterior head|cuticle|mirror|flip|right turn|ipsilateral to" paper/*.txt | cut -c1-600 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent**

The mid-size checks are done by eye. Now I'll script the ones that need exact comparison: round-1 reasons, cell labels, notebook against record, the other-sign fly count and the paper quotes.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import yaml,json,re
r=yaml.safe_load(open('brezovec-2022-02.yaml')); C=yaml.safe_load(open('brezovec-2022.yaml')); nb=json.load(open('reproduce_brezovec_2022.ipynb'))
rep=open('round-1-report.md').read()
R={}
for l in rep.splitlines():
    m=re.match(r'\| (\S+) \| (.+?) \| (.+) \|$',l)
    if m and m[1]!='claim' and not m[1].startswith('--'): R[m[1]]=(m[2],m[3])
print(len(R)); from collections import Counter
print(Counter(re.sub(r'[†(].*','',v[0]).strip() for v in R.values()))
for v in r['verifications'][0]['results']:
    a=R[v['claim']]
    if a[1]!=v['reason'] or a[0]!=v['outcome']: print('DIFF',v['claim'],'|',a[0],'->',v['outcome'],'|', '' if a[1]==v['reason'] else (a[1]+' => '+v['reason']))
ids=[c['id'] for c in C['claims']]; print('ids match',set(ids)==set(o['claim'] for o in r['outcomes']))
# summary vs record
s=''.join(nb['cells'][119]['source']); S=dict(re.findall(r'\| `(\S+)` \| (.+?) \|',s))
for o in r['outcomes']:
    if S[o['claim']].replace(' ','_')!=o['outcome']: print('summary mismatch',o['claim'])
# tags
T={}
for i,c in enumerate(nb['cells']):
    for t in c['metadata'].get('tags',[])+[str(c['metadata'].get('label',''))]+[c.get('id','')]:
        if t: T.setdefault(t,[]).append(i)
print({k:v for k,v in T.items() if 'claim' in k or 'finding' in k})
for o in r['outcomes']+r['findings']:
    if 'output' in o and o['output'] not in T: print('no tag',o['output'])
# notes vs notebook results
md='\n'.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown'); mdn=' '.join(md.split())
for o in r['outcomes']:
    for q in re.split(r'(?<=[.?]) (?=[A-Z])',' '.join(o['notes'].split())):
        if q not in mdn: print('NOTE-ONLY',o['claim'],':',q)
# markdown outcome labels
# other sign
t=''.join(x for x in [ ''.join(''.join(y.get('text',[])) for y in nb['cells'][98]['outputs'])])
n=0
for m in re.finditer(r'fly (\d+), other turn sign.*\n(.*)',t):
    L=m[2]; a=[float(x) for x in re.findall(r'0-10 um (\S+) \(all \S+ 97.5% of null (\S+),',L)[0]]; b=[[float(x) for x in z] for z in re.findall(r'(?:90-100|100-110) um (\S+) \(all \S+ null (\S+)\)',L)]
    print(m[1],a,b,a[0]>a[1],[p>q for p,q in b])
p=' '.join(open('paper/10.1016-j.cub.2023.12.063.txt').read().split()); nz=lambda x:re.sub(r'\W+','',x).lower(); P=nz(p)
for c in C['claims']:
    for q in c['quote'].split(' ... '):
        if nz(q) not in P: print('QUOTE?',c['id'],q[:150])
for k in ('clockwise','notch','quality factor','completely distinct','flip','Peltier'):
    for m in list(re.finditer(k,p))[:4]: print(k,'::',p[max(0,m.start()-250):m.end()+250])
E
python3 $TMPDIR/c.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^# ---------.*filters/,$p' flywalk.py | head -90; tail -c 6000 flywalk.py; grep -n -i "left turn\|labels it\|break_point\|flip" nb.txt flywalk.py atlas.py brezovec-2022.yaml | head -20
```

```
# ---------------------------------------------------------------- temporal filters
TIME = -LAGS[:500][::-1]                                      # s; negative: the activity comes first
_x = np.arange(50); GCAMP = (1 - np.exp(-_x / 4)) * np.exp(-_x / 8)        # impulse response in 20 ms steps (code; sign as in the code)

RATE = 1.8797144377676087                                     # volumes per s, starting_time.rate of all nine files (checked in the notebook)

def notch_gain(f, Q, f0):
    """Gain at frequency f of the notch run forwards and backwards, as in clean."""
    from scipy.signal import iirnotch, freqz
    return float(np.abs(freqz(*iirnotch(f0, Q, FPS), worN=[f], fs=FPS)[1][0])**2)

def clean(H, Q=30, deconv=True, f0=RATE):
    """Filters (..., 500 lags) as the paper cleans them: notch, time flipped to run forwards, least squares
    deconvolution, Gaussian of 3 steps, first and last 5 samples set to the next one (code, deconvolution.py).
    The notch removes "a power peak in the frequency spectrum at exactly the volume imaging rate (1.8 Hz)" (Methods,
    Cross-Correlation Analysis). ASSUMPTION. That rate is 1.8797 Hz in the files, so the notch is put there; 1.8 Hz as
    printed is a variant. The code does not define its notch, and Q, its quality factor, is given nowhere. Returned
    in the order of TIME."""
    from scipy.signal import iirnotch, filtfilt
    from scipy.linalg import toeplitz
[... 160 more lines not kept]
```

**Agent**

# Verifier report, round 2: brezovec-2022

I checked the record, notebook, README and claims file against each other. `docs/protocol.md` was not in my materials, so I followed the task text. All paper quotes in the claims file occur in the supplied text, and I found no place where it misreads the paper.

## 1. Outcomes and assumptions

**I agree with all 54 outcomes** (33 reproduced, 15 partially reproduced, 6 not reproduced). Two of these changed my view:

- **figs3c-width-grows-with-lag, reproduced.** I now agree. With the notch at 1.8797 Hz, Q10 gives R = 0.496 (cell 53), and the criterion asks for one reading. The match is weak: 1 of 12 values, spread over 0.10 to 0.60.
- **fig6d-network-sizes, partially reproduced.** I now agree. Walking variable Wb with the Figure S7 contours recovers 0.59 and 0.63 of the two lists (cell 90). The record rightly calls this fragile. The adopted variable Wa recovers exactly half of the turning list, which is not enough.

Agreements that need a caveat:

- **fig2e-fsb-layers, not reproduced.** Read literally, the criterion is met. Forward peaks at bins 6 and 10 and ipsilateral peaks at bins 5 and 9 agree within one voxel, with a trough between them (cell 36). I still agree, because the troughs are only 2 to 10% deep and the forward peaks move when a fly is left out. This is a judgement that overrides the letter of the criterion.
- **figs3d-acceleration-same-pattern, partially reproduced.** This depends on which sign is a right turn, not only on the pairing of turn and side.
  - If positive dRotLabZ is a left turn, the panel's right turn is `zneg`. Its values are 0.824 to 0.881, all above 0.8 (cell 63), and the claim would be reproduced.
  - Cell 110 says positive is a left turn if neither image is mirrored. The record gives the numbers but not this consequence.
- **fig5a-state-not-unique, not reproduced.** This rests on requiring the code's definition of walking. The record states that and gives the alternative.

**Assumptions**

- **Pairing of turn and side.** It is stated and now reasonable. The video and the registration together support it if neither image is mirrored, or if both are.
- **Contrary evidence is left out.** The deviation calls it "the paper's own pairing". The claims file header says the paper's scripts order positive dRotLabZ as the left turn. I raised this in round 1, and neither the record nor the notebook mentions it.
- **Other assumptions.** The notch rate, recovered slice times, affine registration, walking variable and Figure S7 contours are stated and reasonable.
- **Missing flag.** `fig5a-unique-maps-sparser` and `fig5a-forward-state-similar` lack `assumed: true`, although they use the same recovered slice times as flagged outcomes. Their results hold under every reading.

## 2. Sentences the outputs do not support

**Wrong**

1. **figs6a**, cell 99, the record's note and its response: "both distances exceed the null in five of the nine flies."
   - Cell 98 shows **four**: 087, 089, 097 and 098, using the 90–100 um bin.
   - With the 100–110 um bin it is two (087 and 097). Fly 100 fails at 5 um.
2. **figs6a**, cell 99 and note: "The absolute values are hundreds of times the paper's."
   - This is true per voxel only. Per um3, the criterion's other reading, dividing by the printed 33.8 gives about 8 to 24 times.
   - My round-1 reason made the same mistake: 17 against 0.71 is about 24 times.
3. **fig3cd-angular-motor-regions-lead**, cell 60 and note: "With the other pairing of turn and side two or three of the six lead by the 10th percentile."
   - This covers only filters chosen by peak (cell 106). The outcome rests on filters chosen by correlation.
   - For those, the other pairing equals the printed contralateral result, **5 of 6** (cell 59). That would be a partial reproduction.
4. **Cell 8**: "The other pairing is run for every result that depends on it." The README says the same: "the notebook shows the other one."
   - It was not run for the lobula and fan-shaped body profiles, the filters chosen by correlation, the network searches or the NBLAST replacement.
5. **Cell 8**: "What the results need is only that these two belong together." This is false for figs3d (section 1).
6. **Summary (cell 119)** and the walking-variable deviation: the other two readings are run "in every result that uses the regions or masks."
   - They were not run for figs6c (cell 87) or figs7 (cell 103), and both carry this deviation.
7. **Finding 12**: "median correlation 0.34 to 0.49." Cell 66 now gives 0.345 to 0.480. The claim's own note has the correct 0.34 to 0.48.
8. **Finding 7**: "no region's mode is later than 720 ms after deconvolution." This holds with the notch at the volume rate. The Q2 variant at 1.8 Hz gives 740 ms (cell 50).

**Incomplete or without printed support**

9. **figs6a** `measured` gives 1766 and 143.8, while cell 98 prints 1754 and 143.7. "It varies by about 1% between runs" has no output behind it.
10. **figs6a** note: "The outcome is the same under all five seeds." Cell 98 prints only the number of bins passed, not whether the 5 and 100 um bins pass.
11. **fig3cd-turning-input-regions-lead**, cell 60: "with every notch factor at the volume rate." This needs "after deconvolution". Without it, 2 of 4 regions lead by mode and 1 of 4 by median (cell 59).
12. **fig6b-other-dns-high-rank**, cell 88: the note omits that DNa04 leaves the top 1% with the other walking variables (rank 404 with Wb, 650 with Wc, cell 87).
13. **fig2e** response: "The result says that this is a judgement." Only the record's note says so. The result in cell 37 does not.

All other result sentences, Summary counts and table entries, README statements and notes agree with the outputs.

**My round-1 reasons in the record.** All 54 are carried over, 53 word for word and one with "rather than" changed to "instead of". Two qualifiers were dropped:
- The † mark on 12 claims, meaning the outcome depends on the turn sign.
- "(weak)" on fig2a-plp-column.

## 3. Round-1 points

| point | status |
|---|---|
| 1. Turn sign | Mostly resolved. Mirroring evidence was added and most other-pairing runs are shown. Items 3 to 5 above and the omitted code labelling remain. |
| 2. Notch frequency | Resolved. The gain at 1.8797 Hz is 0.0 at every Q (cell 48). |
| 3. Walking variables downstream | Resolved for the Figure 5C regions and the networks. Not run for figs6c and figs7. |
| 4. Unique walking inside the brain | Resolved. Wc stays below 1% and Wa above it (cell 76). |
| 5. Affine-only registration | Resolved as a sensitivity test with 4 um shifts (cells 45 and 87). It shows that NO coverage and the exact Dice ranks are not firm, and the record says so. |
| 6. Contours read by eye | Resolved. The derivation is stated and 30 settings are shown. |
| 7. Range across variables | Resolved (cell 50). |
| 8. Edge bins as peaks | Resolved. |
| 9. Table S1 readings | Resolved. The limit is stated and the missing cell is named. |
| 10. Approximations | Stated. No action needed. |

**What remains that bears on a conclusion**

- Whether exactly one image is mirrored cannot be settled from the files. If so, these change:
  - fig1-turning-ipsilateral, fig3cd-ipsilateral-first and fig4ij would fail.
  - fig4a-lh-angular-gradient and fig3cd-angular-motor would become partial.
  - fig2a-plp-column, fig2h, fig3cd-turning-input, fig6ab and fig6b would weaken or fail.
  - The network results are untested under that pairing.
- figs3d changes to reproduced if positive dRotLabZ is a left turn.
- figs3c and fig6d-network-sizes each depend on one favourable setting.

## 4. Critical findings

**No finding is rated `critical`.** Five of the 15 findings carry a severity: two `major` and three `minor`. No finding gives `versions` or `fixed_in`.

I would not raise any of them to `critical`. The closest is finding 2 (turn sign, side and mirrored movie), and cell 111 shows what it states. It establishes missing documentation and a reversed z axis, not that the data are filed under the wrong side, so `major` is right. It should also mention the paper's scripts that label positive as left.

Cells 109, 113, 115 and 117 show what the other four rated findings state, and I agree with their ratings.

Findings 10 and 11 ask the same question about the contours and could be merged.

## End of run

28 turns, 3 minutes, $2.46 at API prices, result: success.
