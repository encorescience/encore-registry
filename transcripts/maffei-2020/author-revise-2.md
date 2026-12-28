# maffei-2020 · author-revise-2 · run 52119900872

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls entries/maffei-2020 entries/maffei-2020/* transcripts/maffei-2020 questions paper; cat transcripts/maffei-2020/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cba214a6-3e90-41ef-902f-47e38449b5d0/tool-results/bb8cqedgt.txt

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
Sun Dec 27 14:40:25 UTC 2026
 M tools/build_site.py
 M tools/site_assets/list.js
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
entries/maffei-2020/README.md
entries/maffei-2020/entry.yaml
entries/maffei-2020/reproduce_maffei_2020.ipynb
entries/maffei-2020/requirements.in
entries/maffei-2020/requirements.lock.txt
entries/maffei-2020/visspeech.py

entries/maffei-2020:
README.md
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*[Aa]uthor/{p=1} p' docs/protocol.md | grep -n "Hand over for verification" ; F=$(grep -n "Hand over for verification" docs/protocol.md | tail -1 | cut -d: -f1); sed -n "$((F-5)),$((F+140))p" docs/protocol.md; ls attempts* registry* 2>/dev/null | grep -i maffei; git ls-files | grep maffei-2020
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
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/maffei-2020/README.md entries/maffei-2020/entry.yaml; python - <<'E'
import json
nb=json.load(open('entries/maffei-2020/reproduce_maffei_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c.get('id')}")
    s=''.join(c['source'])
    if c['cell_type']=='markdown' : print(s)
    else: print('\n'.join(s.splitlines()[:4]))
E
```

```
<persisted-output>
Output too large (42.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cba214a6-3e90-41ef-902f-47e38449b5d0/tool-results/b3lomqclv.txt

Preview (first 2KB):
# Maffei et al. (2020) from Zenodo record 4575702

Tests the findings of [Maffei et al. (2020)](https://doi.org/10.1371/journal.pone.0234695) on
[Zenodo record 4575702](https://zenodo.org/records/4575702), which holds the paper's group-level SPM12
analyses for three contrasts: language (Italian or Arabic), rendering mode (Forward or Backward) and their
interaction, over 12 time bins in 20 participants. The record has no behaviour, clips, participants' images or
analysis of all stimuli against rest.

| Claim | Outcome |
|---|---|
| Table 1, whole-brain clusters (eight claims) | Reproduced |
| Table 1, regions of interest (PMvs/PMd for language, PMvi for rendering mode) | Reproduced |
| FGa and FGb clusters share no voxel | Reproduced |
| Smallest effect size of Table 1 | Reproduced |
| No language effect in PMvi, MT+/V5, TVSA; no interaction in posterior regions or PMvs/PMd | Reproduced |
| Language effect in left FFA and right pITS | Reproduced, with an assumption |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cba214a6-3e90-41ef-902f-47e38449b5d0/tool-results/b3lomqclv.txt; head -c 24000 $P | tail -c 22000
```

```
needs images that are not in the
record. With an approximation of that test, the time courses of OTS and IOG, PMvs/PMd and left IPS would match less
well. The deposited model treats the time bins as independent, which its residuals contradict. In a variant that
allows for this, three of the eight whole-brain clusters (precuneus, left FGb, right IPS) are not significant.

Checks made: the design, degrees of freedom, contrasts and grid against the Methods; the deposited F-maps
against the deposited estimates; the covariance the model assumes against its residuals; and the direction of the
contrasts against the paper's figures as the text describes them.

- `reproduce_maffei_2020.ipynb`: the analysis. It takes about five minutes, nearly all of it reading from Zenodo.
- `visspeech.py`: loading, SPM's random field inference for F-maps, clusters, regions of interest and tests per
  time bin.

The attempt record is [`attempts/maffei-2020-01.yaml`](../../attempts/maffei-2020-01.yaml).
schema_version: 1
name: maffei-2020
type: reproduction
title: Brain sensitivity to visible speech in a familiar language (Maffei et al. 2020)
description: Tests the fMRI findings of Maffei and colleagues (2020) on Zenodo record 4575702, which holds
  the group SPM analyses of three contrasts (language, rendering mode and their interaction) over 12
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cba214a6-3e90-41ef-902f-47e38449b5d0/tool-results/b3lomqclv.txt; tail -c +24000 $P
```

```
duced.** The level of the correction does not change this outcome, only the region that fails. One sphere is significant under each reading: the left FFA at the peak level (F = 3.97, p = 0.0028) and
the TVSA at the cluster level (37 voxels, p = 0.0037), against the threshold of 0.0042. Each is under one reading only, and the
TVSA is close to the threshold. The left FFA effect is the edge of the FGb cluster that the paper reports (peak at -30 -60 -4), so it is not a separate site.
The other seven spheres are not significant under either of these two readings. The absence in pITS is weak evidence, since
only 22 (left) and 82 (right) of about 257 voxels are in the mask. With dependent bins no sphere is significant at either level, so the outcome rests on the deposited model's treatment of the bins as independent.

##### 60 markdown cell-060
### roi-interaction-pmvi

> Language and rendering mode interact in the left PMvi (IFG pars opercularis).

##### 61 code cell-061
print("(a) small-volume test")
roi_table("LangxTimeRev", ["PMvi 1", "PMvi 2"])
f = inter["F"][2][vs.voxel(inter, (-56, 10, 6))]
print(f"(b) interaction at the rendering-mode peak (-56, 10, 6): F = {f:.2f}, p = {stats.f.sf(f, *vs.df_of(inter)):.2g}")

##### 62 markdown cell-062
**Result: not reproduced.** The interaction is not significant in either sphere (largest F = 1.94, corrected p = 0.53; no voxel above
p < 0.001), nor at the rendering-mode peak (F = 0.87, p = 0.57). Anywhere in the PMvi cluster it reaches at most F = 2.14. Table 1 of the
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 398,638p docs/protocol.md; sed -n 795,830p docs/protocol.md
```

```
### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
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
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/maffei-2020-01.yaml; head -c 28000 attempts/maffei-2020-01.yaml
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/maffei-2020-01.yaml | head -c 29000
```

```
er,
    threshold 0.0042. Sphere (-48 12 9), 0.0025 at the peak and 0.0086 for the cluster. Whole cluster
    k = 111, of which 49 voxels are in the first sphere named; its highest maximum is F = 4.30 at (-62
    4 10), which Table 1 does not list. Whole-brain p-FWE = 0.062. Variant with dependent bins (degrees
    of freedom times the Greenhouse-Geisser epsilon, not the paper's method), neither sphere is significant
    at either level (smallest p = 0.0070).
  deviations:
  - SPM12 inference written again in Python and applied to the deposited F-map; the first level and the
    preprocessing are not checked.
  - Non-sphericity as in the deposited SPM.mat, which models an unequal variance per time bin and no covariance
    between bins. The residuals of neighbouring bins correlate at 0.19 to 0.25 (-0.09 expected if independent).
    So the bins are not independent as modelled (epsilon 0.76 to 0.83), and the p-values are probably
    too small. A variant that allows for this is shown.
  - Correction at the peak level (a) and at the cluster level (b, voxels inside the sphere, as SPM counts
    them), with SPM's analytic resels for a sphere. The cluster level with the whole cluster's extent
    is shown as a variant.
  - Table 1's k matches the whole cluster, not the voxels inside the sphere.
- claim: roi-rendering-absent
  outcome: not_reproduced
  notebook: reproduce_maffei_2020.ipynb
[... 454 more lines not kept]
```

```
999  9326 61238 attempts/maffei-2020-01.yaml
schema_version: 3
id: maffei-2020-01
datasets:
- archive: zenodo
  id: '4575702'
  version: '4575702'
  doi: 10.5281/zenodo.4575702
  relation: primary
paper: doi:10.1371/journal.pone.0234695
date: 2026-12-27
entry: maffei-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 attempts/maffei-2020-01.yaml | head -c 29000
```

```
. F = 4.086 and whole-cluster
      k = 111. The listed peak is not the cluster''s maximum, which is F = 4.30 at (-62, 4, 10).'
    response: No change of outcome. The variant with dependent bins was added, in which neither sphere
      is significant.
  - claim: roi-rendering-absent
    agrees: true
    outcome: not_reproduced
    reason: 'Cell 45: it fails under both readings. Left FFA is significant at the peak level (p = 0.0028)
      and TVSA at the cluster level (p = 0.0037).'
    response: The conclusion now says that the level changes only the region that fails, and that pITS
      is weakly tested. The variant with dependent bins was added, in which no sphere is significant.
  - claim: table1-interaction-ifg-triang
    agrees: true
    outcome: reproduced
    reason: 'Cell 28: k = 193, p-FWE = 0.0045, F = 6.119 and 3.729.'
    response: No change of outcome. The conclusion now says that the match is with the authors' own group
      map, and shows the variant with dependent bins.
  - claim: table1-interaction-lingual
    agrees: true
    outcome: reproduced
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la executed/maffei-2020 2>/dev/null; (time python tools/entry.py all entries/maffei-2020) 2>&1 | tail -20; grep -noE "t ?\([0-9]+\)[^.;]{0,30}|t-test[^.]{0,120}" paper/*.txt | head -40; cat questions/maffei-2020.yaml 2>/dev/null; cat entries/maffei-2020/visspeech.py | head -80
```

**Agent calls Bash**

```bash
grep -n -A25 "reviewed: Round 2" attempts/*.yaml | grep -iE "reviewed|reason|response" | head -40; grep -ln "earlier notebook\|round-1 notebook\|round 1 notebook" attempts/*.yaml | head; cat docs/agents/author-revise-2.md 2>/dev/null; ls docs/agents; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s['properties']['verifications'],indent=1)[:5000] if s else '')
E
ls
```

Result: not kept, because it reads the paper's text.

```
attempts/adams-2017-01.yaml:564:  reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusion cells
attempts/adams-2017-01.yaml-583-    numbers the verifier cites are those of the notebook it reviewed; the new cell after the
attempts/adams-2017-01.yaml-589-    reason: 'Cell 16: 217 / 162 / 55, Mild 64, Medium 70, Severe 24, all within tolerance.'
attempts/ammann-2025-01.yaml:647:  reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusion cells
attempts/ammann-2025-01.yaml-649-    assumptions reasonable (the target hand well supported except for PD41's more-affected recording)
attempts/ammann-2025-01.yaml-652-    the data, so the raw-data steps stay unchecked by it. Cell numbers in the reasons are those of the
attempts/ammann-2025-01.yaml-665-    reason: 'Data missing: no age or gender (cells 7 and 8).'
attempts/ammann-2025-01.yaml-666-    response: No change of outcome. The cell finding-missing-variables now prints the recordings' fields
attempts/ammann-2025-01.yaml-671-    reason: BF+0 0.352 and 0.580 (cell 22).
attempts/ammann-2025-01.yaml-672-    response: No change of outcome. The deviation on pooling states 1 and 8 now gives the trial counts
attempts/anderson-2025-01.yaml:639:  reviewed: Round 2. The full executed notebooks with the conclusions and summaries, the entry's README and the attempt
attempts/anderson-2025-01.yaml-649-    reason: I agree with the stated outcome. The notebook agrees with its outputs.
attempts/anderson-2025-01.yaml-650-    response: No change.
attempts/anderson-2025-01.yaml-654-    reason: I agree with the stated outcome. The notebook agrees with its outputs.
attempts/anderson-2025-01.yaml-655-    response: No change.
attempts/anderson-2025-01.yaml-659-    reason: I agree with the stated outcome. The notebook agrees with its outputs.
attempts/anderson-2025-01.yaml-660-    response: No change.
attempts/anderson-2025-01.yaml-664-    reason: I agree with the stated outco
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/maffei-2020/result.json executed/maffei-2020/.clean-run.json; grep -no ".\{200\}(78).\{100\}" paper/*.txt; python - <<'E'
import json
nb=json.load(open('executed/maffei-2020/reproduce_maffei_2020.ipynb'))
for i in (1,3,52,58,70,72,75,78,81,84,87,90,93,96):
    c=nb['cells'][i]
    print('#####',i,c['metadata'].get('tags'),c['metadata'].get('execution'))
    if i in(1,58,70,90): print(''.join(c['source']))
    if i in (1,52,58,81,90,96):
      for o in c['outputs']: print(''.join(o.get('text','') or o.get('data',{}).get('text/plain','')))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/agents/author-revise.md; sed -n 560,590p attempts/adams-2017-01.yaml; grep -n -B3 -A12 "I agree with all\|agrees with all" attempts/*.yaml | head -60; grep -n "def simple_effects" -A25 entries/maffei-2020/visspeech.py; grep -n "def roi_test" -A45 entries/maffei-2020/visspeech.py; git log --oneline -3; grep -n "runtime_minutes" -r docs schemas tools | head; grep -n maffei -r summaries queue targets papers | head
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`. In round 2 the verifier also reviews each finding rated `critical`: record what it said under the round's `findings` (the finding's number in the record's `findings`, from 1, whether it agreed, the severity it would give where it differs, and its reason in its own words). Where it did not agree, change the finding's `severity` to the verifier's, or keep it and record why under `response`. Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings. Do not commit or push: the workflow commits your changes.

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not 
[... 169 more lines not kept]
```

**Agent**

The report agrees with all 42 outcomes, so what remains is wording and disclosure. Before editing, I'm checking the cells and criteria involved.

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/maffei-2020/reproduce_maffei_2020.ipynb'))
c=nb['cells'][44]; print(''.join(c['source'])); 
for o in c['outputs']: print(''.join(o.get('text','')))
for i in (72,75,78,84,87,93):
    print('#',i); [print(''.join(o.get('text',''))) for o in nb['cells'][i]['outputs']]
E
for c in fig4g-ifg-triang-shifted roi-rendering-absent; do grep -n -A32 "id: $c" claims/maffei-2020.yaml; done
grep -n '"dependent\|def dependent' -A22 entries/maffei-2020/visspeech.py | head -40; sed -n 185,266p entries/maffei-2020/visspeech.py; git diff --stat
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cba214a6-3e90-41ef-902f-47e38449b5d0/tool-results/bhlxjzk0y.txt

Preview (first 2KB):
rows = []
for n, m in maps.items():
    for r, xyz in vs.ROIS.items():
        t, d = vs.roi_test(m, xyz), vs.roi_test(dependent[n], xyz)
        whole = vs.p_rf(t["k_whole"] / np.prod(m["fwhm"]), vs.threshold(m), vs.df_of(m), vs.sphere_resels(m)) if t["k_whole"] else 1.0
        rows.append({"map": n, "region": r, "voxels": t["voxels"], "F": t["F"], "at": t["peak"], "p_unc": t["p_uncorrected"],
                     "p_peak": t["p_peak"], "k_inside": t["k_inside"], "p_cluster": t["p_cluster"], "k_whole": t["k_whole"], "p_whole": whole,
                     "dep_peak": d["p_peak"], "dep_cluster": d["p_cluster"]})
roi = pd.DataFrame(rows).set_index(["map", "region"])

def roi_table(name, regions):
    t = roi.loc[name].loc[regions]
    show = t.copy()
    show["F"] = show["F"].round(2)
    for c in ("p_unc", "p_peak", "p_cluster", "p_whole", "dep_peak", "dep_cluster"):
        show[c] = [f"{v:.2g}" + ("*" if c != "p_unc" and v < vs.ALPHA_ROI else "") for v in t[c]]
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cba214a6-3e90-41ef-902f-47e38449b5d0/tool-results/bhlxjzk0y.txt; grep -n "false pos\|^# \|^left\|^right\|significant with" $P | cut -c1-230 | head -90; tail -n 160 $P; grep -n "vs.dependent\|dependent = " entries/maffei-2020/reproduce_maffei_2020.ipynb
```

```
26:# 72
28:left FGa (main test) (-34, -66, -14), language
37:   false positives of the pooled t at p < 0.05, if the approximate error is right: 11% (median over bins)
39:   (a) bin 1 = first FIR bin : bins [1, 2, 3], expected sign +: right sign 3/3, phase mean x1000 35.7, significant with that sign 3/3
40:   (b) bin 1 = second FIR bin: bins [1, 2, 3], expected sign +: right sign 3/3, phase mean x1000 27.0, significant with that sign 2/3
41:   (a) bin 1 = first FIR bin : bins [6, 7, 8], expected sign -: right sign 3/3, phase mean x1000 -24.8, significant with that sign 2/3
42:   (b) bin 1 = second FIR bin: bins [6, 7, 8], expected sign -: right sign 2/3, phase mean x1000 -11.4, significant with that sign 1/3
44:   (a) bin 1 = first FIR bin : bins [1, 2, 3], expected sign +: right sign 3/3, phase mean x1000 35.7, significant with that sign 3/3
45:   (b) bin 1 = second FIR bin: bins [1, 2, 3], expected sign +: right sign 3/3, phase mean x1000 27.0, significant with that sign 2/3
46:   (a) bin 1 = first FIR bin : bins [6, 7, 8], expected sign -: right sign 3/3, phase mean x1000 -24.8, significant with that sign 1/3
47:   (b) bin 1 = second FIR bin: bins [6, 7, 8], expected sign -: right sign 2/3, phase mean x1000 -11.4, significant with that sign 0/3
49:right FGa (shown) (38, -74, -12), language
58:   false positives of the pooled t at p < 0.05, if the approximate error is right: 10% (median over bins)
60:   (a) bin 1 = first FIR bin : bins [1, 2, 3], expected sign +: right sign 3/3, phase mean x1000 26.3, significant with that sign 3/3
61:   (b) bin 1 = second FIR bin: bins [1, 2, 3], expected sign +: right sign 3/3, phase mean x1000 27.7, significant with that sign 3/3
62:   (a) bin 1 = first FIR bin : bins [6, 7, 8], expected sign -: right sign 3/3, phase mean x1000 -15.9, significant with that sign 1/3
63:   (b) bin 1 = second FIR bin: bins [6, 7, 8], expected sign -: right sign 2/3, phase mean x1000 -8.6, significant with that sign 1/3
65:   (a) bin 1 = first FIR b
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import json
p='entries/maffei-2020/reproduce_maffei_2020.ipynb'
raw=open(p).read(); nb=json.loads(raw); C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
# outputs
sub(44,'''        rows.append({"map"''','''        dw = vs.p_rf(d["k_whole"] / np.prod(m["fwhm"]), vs.threshold(dependent[n]), vs.df_of(dependent[n]), vs.sphere_resels(m)) if d["k_whole"] else 1.0
        rows.append({"map"''')
sub(44,'"dep_cluster": d["p_cluster"]})','"dep_cluster": d["p_cluster"], "dep_whole": dw})')
sub(44,'"dep_peak", "dep_cluster"):','"dep_peak", "dep_cluster", "dep_whole"):')
sub(44,'''cluster level {list(t.index[t.dep_cluster < vs.ALPHA_ROI])}")''','''cluster level {list(t.index[t.dep_cluster < vs.ALPHA_ROI])}; "
          f"whole extent {list(t.index[t.dep_whole < vs.ALPHA_ROI])}")''')
s=''.join(C[58]['source']).rstrip('\n')
s+='''
print("The cluster that holds the largest F of each sphere (whole extent, p-FWE over the whole brain):")
for r in roi.loc["TimeRev"].index:
    hit = [c for c in found["TimeRev"] if r in ("MT+/V5 left", "MT+/V5 right", "FFA left", "TVSA", "PMvs/PMd 1", "PMvs/PMd 2")
           and c["where"][vs.voxel(mode, roi.loc[("TimeRev", r), "at"])]]
    for c in hit:
        print(f"   {r}: {c['k']} voxels, highest maximum at {c['maxima'][0][0]}, whole-brain p = {c['p']:.2g}, the FGb cluster: {bool((c['where'] & fgb['where']).any())}")'''
C[58]['source']=s.splitlines(keepends=True)
sub(43,"The columns `dep_` give the two levels in","The columns `dep_` give the three levels in")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n' if raw.endswith('\n') else '')
E
python $TMPDIR/ed.py && git diff --stat entries && (time python tools/entry.py all entries/maffei-2020) 2>&1 | tail -8
python - <<'E'
import json
nb=json.load(open('executed/maffei-2020/reproduce_maffei_2020.ipynb'))
for i in (1,46,49,52,55,58,61,64):
    print('#',i); [print(''.join(o.get('text',''))) for o in nb['cells'][i]['outputs']]
E
```

```
entries/maffei-2020/reproduce_maffei_2020.ipynb | 18 +++++++++++++-----
 1 file changed, 13 insertions(+), 5 deletions(-)
Installed kernelspec registry-maffei-2020 in executed/maffei-2020/.venv/share/jupyter/kernels/registry-maffei-2020
0 error(s)
pass  reproduce_maffei_2020.ipynb  (87 s)

real	1m42.876s
user	0m47.780s
sys	0m4.061s
# 1
loaded 3 analyses of Zenodo record 4575702 in 37 s

# 46
            voxels     F            at    p_unc    p_peak  k_inside p_cluster  k_whole   p_whole dep_peak dep_cluster dep_whole
region                                                                                                                         
PMvs/PMd 1     242  4.54  (-44, 6, 50)  3.7e-06  0.00048*        60   0.0011*       84  0.00042*  0.0021*     0.0028*   0.0015*
PMvs/PMd 2     247  4.05  (-44, 6, 48)  2.2e-05   0.0023*        11     0.016       84  0.00042*   0.0077       0.023   0.0015*
* below 0.0042. Significant at the peak level: ['PMvs/PMd 1', 'PMvs/PMd 2']; cluster level: ['PMvs/PMd 1']; whole extent: ['PMvs/PMd 1', 'PMvs/PMd 2']
variant, dependent bins (dep_): peak level ['PMvs/PMd 1']; cluster level ['PMvs/PMd 1']; whole extent ['PMvs/PMd 1', 'PMvs/PMd 2']
peak (-44, 6, 50), 0.0 mm from Table 1's; F = 4.537 (paper 4.54); whole cluster k = 84 (paper 84); whole-brain p-FWE = 0.13
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
import json
p='entries/maffei-2020/reproduce_maffei_2020.ipynb'
raw=open(p).read(); nb=json.loads(raw); C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
def why(sign): return f"This rests on the pooled t-test, an assumption made because it is the only form that can be computed exactly, and on the assumed sign of the contrast ({sign})."
L,M,I="Italian minus Arabic","Forward minus Backward","[IF-IB] minus [AF-AB]"
R="This rests on the pooled t-test, an assumption."
sub(0,"prints (IFG-triang, behaviour) are t(19).","prints for participants' data (IFG-triang, behaviour) are t(19).")
sub(73,R,why(L)); sub(76,R,why(L)); sub(79,R,why(L)); sub(85,R,why(M))
sub(91,R,why("Forward minus Backward and "+I)); sub(94,R,why(I+", and those of the other two contrasts for the order of the conditions"))
sub(97,R,why(I+", and those of the other two contrasts for the order of the conditions"))
for i,s in ((82,L),(88,M)):
    sub(i,"This depends on two assumptions, the pooled t-test and bin 1 as the first FIR bin.",
        f"This depends on two assumptions, the pooled t-test, made because it is the only form that can be computed exactly, and bin 1 as the first FIR bin. The sign of the contrast ({s}) is assumed too.")
sub(88,'so "uncorrected only" holds for bin 3 (q = 0.052).','so "uncorrected only" holds for bin 3 (q = 0.052). "Only" is the claims file\'s word; the paper says "at a lower statistical threshold".')
sub(91,"but bins 3 and 4 fail for Arabic at r = -1 and all bins fail for Italian at r = +1.",
 "but bins 3 and 4 fail for Arabic at r = -1 and all bins fail for Italian at r = +1. At either extreme one language has no significant bin of its set, so reading (i) would give not reproduced there.")
sub(50,"so the result rests on the deposited model's treatment of the bins as independent.",
 "so at the two levels tested the result rests on the deposited model's treatment of the bins as independent. With the whole cluster's extent both stay significant (p = 0.0028).")
sub(53,"right pITS does not (0.011 at the peak).","right pITS does not (0.011 at the peak, 0.023 for the cluster); with the whole extent both stay significant.")
sub(59,"The other seven spheres are not significant under either of these two readings.",
 """The other seven spheres are not significant under either of these two readings.
With the whole cluster's extent, a variant, six of the nine spheres are significant (both PMvs/PMd, both MT+/V5, left FFA and TVSA), which also speaks against an absence. For the left MT+/V5 and
the left FFA that cluster is FGb; the clusters of the other four are not significant over the whole brain (p-FWE from 0.46 to 0.65).""")
sub(59,"With dependent bins no sphere is significant at either level, so the outcome rests on the deposited model's treatment of the bins as independent.",
 "With dependent bins no sphere is significant at either level, and the claim would be reproduced, so the outcome rests on the deposited model's treatment of the bins as independent. In that variant only the left FFA stays significant with the whole extent (p = 0.00069), through the FGb cluster.")
sub(104,"disappear too.","disappear too at the two levels tested, and that claim would be reproduced. With the whole cluster's extent, PMvi, the right pITS and the rendering-mode effect in the left FFA stay significant in the variant.")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n' if raw.endswith('\n') else '')

def f(path,prs):
    s=open(path).read()
    for a,b in prs: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    open(path,'w').write(s)
f('entries/maffei-2020/README.md',[
 ("It takes about five minutes, nearly all of it reading from Zenodo.","It takes about two minutes, much of it reading from Zenodo."),
 ("| No rendering-mode effect in posterior regions or PMvs/PMd | Not reproduced |","| No rendering-mode effect in posterior regions or PMvs/PMd | Not reproduced; would be reproduced in the variant that allows for dependent time bins (below) |"),
 ("three of the eight whole-brain clusters (precuneus, left FGb, right IPS) are not significant.",
  "three of the eight whole-brain clusters (precuneus, left FGb, right IPS) are not significant.\nNeither are the two rendering-mode effects (left FFA, TVSA) that count against the absence in posterior regions, at the\npeak level or for the cluster inside the sphere."),
])
f('entries/maffei-2020/entry.yaml',[("runtime_minutes: 5","runtime_minutes: 2")])
E
python $TMPDIR/ed2.py
python - <<'E'
import yaml
s=open('attempts/maffei-2020-01.yaml').read(); d=yaml.safe_load(s)
for w in (99,100,101,102): print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==s)
E
(time python tools/entry.py all entries/maffei-2020) 2>&1 | tail -5; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/maffei-2020-01.yaml'
s=open(p).read(); d=yaml.safe_load(s)
O={o['claim']:o for o in d['outcomes']}
def sub(o,k,a,b):
    assert o[k].count(a)==1,(o.get('claim'),a); o[k]=o[k].replace(a,b)
old="the t-tests whose degrees of freedom the paper prints are t(19)."
TC=[]
for c,o in O.items():
    dv=o.get('deviations',[])
    for i,x in enumerate(dv):
        if old in x:
            dv[i]=x.replace(old,"the t-tests on participants' data whose degrees of freedom the paper prints (IFG-triang, behaviour) are t(19). The motion-energy test, on clips, is t(78)."); TC.append(c)
assert len(TC)==9,TC
sub(O['fig4g-ifg-triang-shifted'],'notes',"fail at r = -1 and all Italian bins at r = +1.","fail at r = -1 and all Italian bins at r = +1. At either extreme one language has no significant bin of its set, so reading (i) would give not reproduced.")
sub(O['fig4d-left-ips-trend'],'notes','so "uncorrected only" holds for bin 3 alone.','so "uncorrected only" holds for bin 3 alone ("only" is the claims file\'s word; the paper says "at a lower statistical threshold").')
sub(O['table1-rendering-pmvi'],'notes',"(smallest p = 0.0070)","(smallest p = 0.0070), though both are with the whole cluster's extent (0.0028)")
sub(O['roi-language-ffa-pits'],'notes',"(0.011 at the peak)","(0.011 at the peak, 0.023 for the cluster); with the whole extent both do")
o=O['roi-rendering-absent']
sub(o,'notes',"The level changes only the region that fails, not the outcome.","The level changes only the region that fails, not the outcome. With the whole cluster's extent, a variant, six of the nine spheres are significant (both PMvs/PMd, 0.0034; MT+/V5, 8.7e-05 left and 0.0020 right; left FFA, 8.7e-05; TVSA, 0.0032). The cluster is FGb for the left MT+/V5 and left FFA; the others are not significant over the whole brain (p-FWE 0.46 to 0.65).")
assert o['notes'].endswith("no sphere is significant at either level.")
o['notes']=o['notes'][:-1]+", so the claim would be reproduced; with the whole extent the left FFA alone stays significant (0.00069)."
F=d['findings'][8]; assert 'TVSA sphere passes' in F['statement']
F['statement']+=" Both effects rest on the deposited model's treatment of the time bins as independent. With the degrees of freedom reduced to allow for dependent bins, neither passes at the peak level or for the cluster inside the sphere, and the text's statement would hold."
r1=d['verifications'][0]
r1['reviewed']+=" Cell numbers in the reasons are those of the round-1 notebook, not of the present one; for example cell 55 there is now cell 72, and cell 74 is now cell 103."
a="The conclusion and deviations now say that the pooled t was chosen because it can be computed exactly, that the sign of the contrast is assumed, and what the other readings give."
n=0
for r in r1['results']:
    if a in r.get('response',''):
        n+=1; r['response']=r['response'].replace(a,"The deviations and the notebook's header now say that the pooled t was chosen because it can be computed exactly and that the sign of the contrast is assumed (the conclusion cell says so since round 2). The conclusion says what the other readings give.")
assert n==9,n
base="I agree with all 42 outcomes."
T="The pooled t (209 df) is reasonable: it is allowed by the criterion and is the only form that can be computed exactly. It is the more liberal choice, and this is stated. Bin 1 as the first FIR bin is reasonable and supported by the Methods. The sign of each contrast is reasonable and disclosed."
W="All eight deposited-settings p-values and all eight dependent-bins p-values of the whole-brain clusters match the notebook to rounding when recomputed from the printed resels, FWHM and F values."
V="The main peak and cluster p-values match to rounding when recomputed (PMvs/PMd, PMvi, left FFA, right pITS and TVSA)."
loses="In the dependent-bins variant it loses significance."
G="The +/-1 weights are reasonable; the similar residual variances in cell 3 support them."
extra={c:T for c in TC}
for c in O:
    if c.startswith('table1') and c not in('table1-language-pmvs-pmd','table1-rendering-pmvi'): extra[c]=W
for c in ('table1-language-precuneus','table1-rendering-left-fgb','table1-rendering-right-ips'): extra[c]+=" "+loses
extra['table1-language-pmvs-pmd']=V
extra['table1-rendering-pmvi']=V+" "+loses
for c in('fig4g-ifg-triang-shifted','fig4h-lingual-deactivation','fig5b-pmvi-italian-forward'): extra[c]+=" "+G
extra['fig4-iog-ots-like-fga']+=" With the approximate t(19) it would be not reproduced."
extra['fig4d-left-ips-trend']+=" The bin numbering changes the outcome, and with the approximate t(19) it would be not reproduced. \"Only\" in the statement is the reader's word."
extra['fig5a-pmvs-pmd-late-italian']+=" The bin numbering changes the outcome, and with the approximate t(19) it would be partial."
extra['fig4g-ifg-triang-shifted']+=" Cell 91 and the note say which bins fail under reading (i) at r = -1 and r = +1, but not the consequence: at either extreme one language has no significant bin of its set, so reading (i) would give not reproduced."
extra['roi-language-ffa-pits']=V+" Peak-level correction is reasonable, but it favours \"reproduced\". The Methods define \"p-corr\" as cluster-level, and the cluster level gives partial. Both facts are stated. In the dependent-bins variant right pITS loses significance."
extra['roi-rendering-absent']="It is rightly not marked as assumed, since it fails at both levels. Neither cell 59 nor the note mentions the whole-extent column of cell 58, where six of the nine spheres are significant; it would strengthen \"not reproduced\". In the dependent-bins variant the two effects that count against it disappear, so the claim would be reproduced. The ninth finding and the README row omit that caveat; I recommend adding it to both."
resp={c:"No change of outcome. The conclusion cell now gives the reason for the pooled t and says that the sign of the contrast is assumed. The deviation now limits t(19) to the tests on participants' data and names the motion-energy test, t(78)." for c in TC}
resp['fig4g-ifg-triang-shifted']+=" The conclusion and the note now say that reading (i) would give not reproduced at either extreme of r."
resp['fig4d-left-ips-trend']+=" The conclusion and the note now say that \"only\" is the claims file's word. The criterion does not depend on it, so no question was put to a reader."
resp['roi-rendering-absent']="No change of outcome. The conclusion and the note now give the whole-extent result and which clusters it comes from, and say that the claim would be reproduced with dependent bins. The ninth finding and the README carry the caveat. A new column, dep_whole, gives the whole extent with dependent bins. There the left FFA stays significant (0.00069), so the effects disappear only at the two levels of the criterion."
resp['table1-rendering-pmvi']="No change of outcome. The new column dep_whole shows that with the whole cluster's extent both spheres stay significant with dependent bins (0.0028); the conclusion and the note say so."
resp['roi-language-ffa-pits']="No change of outcome. The new column dep_whole shows that with the whole extent the right pITS stays significant with dependent bins; the conclusion and the note say so."
d['verifications'].append({'date':'2026-12-27','kind':'agent','by':r1['by'],
 'reviewed':"Round 2. The full executed notebook after the round-1 revision, with its conclusion cells and summary, the helper module, the claims file, this record and the README, with the paper. The verifier recomputed the cluster and small-volume p-values from the printed resels, FWHM and F values. It agrees with all 42 outcomes, finds the stated assumptions reasonable, and calls the points of round 1 resolved. Its report is transcripts/maffei-2020/verifier-2-report.md, and its cell numbers are those of the round-2 notebook. No finding is rated critical and it agrees that none should be, so the round has no findings to record; it also calls the major and minor ratings correct. It found no misreading in the claims file that changes a test. In reply to points that belong to no single claim, the README's run time is now about two minutes (it said five), and round 1 now says which notebook its cell numbers refer to.",
 'results':[{'claim':c,'agrees':True,'outcome':o['outcome'],'reason':base+(" "+extra[c] if c in extra else ""),'response':resp.get(c,"No change.")} for c,o in O.items()]})
import sys
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=WIDTH) if (WIDTH:=int(sys.argv[1])) else '')
E
echo ok
```

```
99 False
100 True
101 False
102 False
pass  reproduce_maffei_2020.ipynb  (92 s)

real	1m46.468s
user	0m45.577s
sys	0m3.107s
Sun Dec 27 14:45:34 UTC 2026
```

```
ok
```

**Agent calls Bash**

```bash
python $TMPDIR/rec.py 100 && git diff --stat; ls tools tests; python tools/entry.py --help | head -30; git diff entries | grep '^[-+]' | grep -n "—\|rather"; git diff attempts entries/maffei-2020/README.md | grep '^+' | grep -n "—\|rather"
( time python tools/entry.py check entries/maffei-2020 ) > $TMPDIR/a 2>&1 &
( time python tools/entry.py all entries/maffei-2020 ) > $TMPDIR/b 2>&1 &
( ls tools/validate*.py >/dev/null 2>&1 && python tools/validate*.py ) > $TMPDIR/c 2>&1 &
wait; tail -n 6 $TMPDIR/a $TMPDIR/b $TMPDIR/c
python - <<'E'
import json
nb=json.load(open('executed/maffei-2020/reproduce_maffei_2020.ipynb'))
for i in (0,50,53,59,73,82,88,91,94,97,104):
    s=''.join(nb['cells'][i]['source']); print('##',i); print(s if i!=0 and i!=104 else s[-1800:])
print([ (i,o) for i,c in enumerate(nb['cells']) for o in c.get('outputs',[]) if o['output_type']=='error' or o.get('name')=='stderr'])
print(''.join(nb['cells'][58]['outputs'][0]['text'])[-1500:])
E
```

```
attempts/maffei-2020-01.yaml                    | 452 ++++++++++++++++++++----
 entries/maffei-2020/README.md                   |   6 +-
 entries/maffei-2020/entry.yaml                  |   2 +-
 entries/maffei-2020/reproduce_maffei_2020.ipynb |  52 +--
 tools/build_site.py                             |  62 ++--
 tools/site_assets/list.js                       |   2 +-
 6 files changed, 462 insertions(+), 114 deletions(-)
tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py
[... 202 more lines not kept]
```

**Agent**

The round-2 report is dealt with: **no outcome changed and nothing is proposed for a third round**. The verifier agreed with all 42 outcomes: 18 reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked. I re-ran the entry (92 s); the checks pass with 0 errors, and I updated the conclusions to match the new outputs.

**Corrected, as the report asked**
- **README run time:** it now says about two minutes instead of five, and `entry.yaml` matches.
- **Nine time-course claims, record:** the deviations now limit t(19) to the tests on participants' data. They name the motion-energy test as t(78).
- **Nine time-course claims, notebook:** each conclusion now says why the pooled t-test was chosen and that the contrast's sign is assumed. The round-1 responses that wrongly said this was already there are corrected.
- **`fig4g-ifg-triang-shifted`:** the conclusion and note now say that reading (i) would give "not reproduced" at either extreme correlation (r = −1 or +1).
- **`roi-rendering-absent`:** the conclusion and note now report that six of the nine spheres are significant when the whole cluster is counted. The ninth finding and the README now carry the dependent-bins caveat.
- **Round-1 cell numbers:** the record now says they refer to the round-1 notebook.

**Added beyond the report**
- **New output:** the region tables now also show the whole-cluster result with dependent bins, and the `roi-rendering-absent` cell lists which cluster each significant sphere meets.
- **What it shows:** the report says three region effects are lost in the dependent-bins variant. That holds only at the two levels the criteria use. Counting the whole cluster, PMvi, the right pITS and the left FFA effect stay significant. The text now says so.

Round 2 is recorded for all 42 claims. It has no `findings` block because no finding is rated `critical`, and the verifier agreed that none should be.

**Not done**
- **No question for a reader:** the verifier noted that "only" in the `fig4d-left-ips-trend` statement is the reader's word, but found no misreading that changes a test. The criterion doesn't depend on it, so I noted it in the conclusion and the record instead.
- **Limits of the deposit:** the exact t(19) tests and the levels against rest still can't be computed from this record.

I did not commit or push. `tools/build_site.py` and `tools/site_assets/list.js` were already modified before this run, and I left them alone.

## End of run

21 turns, 6 minutes, $1.47 at API prices, result: success.
