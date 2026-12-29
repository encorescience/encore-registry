# hahn-2022 · author-revise-1 · run 52333833205

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/hahn-2022/verifier-1-report.md; ls -la entries/hahn-2022 entries/hahn-2022/* paper transcripts/hahn-2022; git status --short
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6745bbe5-2945-4972-a21d-c5175c329973/tool-results/bqn3qpmc2.txt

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
Mon Dec 28 16:24:44 UTC 2026
**A. Outcomes**

The claims file holds 32 claims: 18 tested, 14 blocked. "Two-sided p" below is twice the per-tail cluster p. The Methods set a critical alpha of 0.05 two-sided, and the deposited FieldTrip cfg has alpha 0.025 per tail with `correcttail` "no" (cell 40).

| Claim | My outcome | Reason |
|---|---|---|
| sample | reproduced | The counts are 17/11 adolescents and 25/16 adults, 28 and 41 in total. Coupling data exist for 28 adolescents and the 25 sleep-first adults (cell 12). |
| fig2a-adolescents-improve | reproduced | Block F(3.957, 94.962) = 6.948, p_GG = 0.00006, eta² 0.225. Group p = 0.327 and interaction p = 0.339 (cell 14). |
| fig2b-adults-improve | reproduced | Block F(4.673, 182.241) = 11.967, p < 0.001, eta² 0.235. Group p = 0.244 and interaction p = 0.742 (cell 16). |
| proficiency-matches-first-block | reproduced | Rho is 0.982 and 0.969, both p < 0.001. This uses n = 67, not the 69 the criterion names (cell 18). |
| fig2d-learning-curve-steeper-after-sleep | reproduced | F(1, 65) = 4.868, p = 0.031 (type III), and p = 0.032 (type II). The direction holds under both readings (cell 20). |
| fig2d-no-other-effects | reproduced | All six other effects have p ≥ 0.05 under both types. The smallest is 0.068, performance test, type II (cell 22). |
| fig2e-proficiency-condition-by-age | reproduced | Interaction F = 5.210, p = 0.026, with the stated directions (24.16 > 16.86 and 12.16 < 19.23). Test by condition has p = 0.175 or 0.158 (cell 24). |
| table5-morning-steeper-learning-curve | reproduced | The evening coefficient is -1.129 (p = 0.0043) over all tests and -1.294 (p = 0.028) on the first test (cell 26). |
| table6-time-of-day-and-sleep | reproduced | Proficiency: evening 5.751, p = 0.011; sleep 3.795, p = 0.096. Learning curve: p = 0.106 and 0.789 (cell 28). |
| fig2f-proficiency-vs-learning-curve | reproduced | Rho = -0.708, p = 1e-11, n = 69. It stays near -0.70 under all three outlier rules (cell 30). See B5 o
[... 124 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "hahn-2022" --include=*.yaml --include=*.yml --include=*.json . | grep -v node_modules | head -20; cat entries/hahn-2022/README.md entries/hahn-2022/entry.yaml; cat questions/hahn-2022.yaml; sed -n 1,60p tools/entry.py
```

```
grep: ./.mcp.json: Permission denied
./executed/hahn-2022/result.json
./executed/hahn-2022/.venv/share/jupyter/kernels/registry-hahn-2022/kernel.json
./executed/hahn-2022/.clean-run.json
./entries/hahn-2022/entry.yaml
./questions/hahn-2022.yaml
./papers/keys.yaml
./attempts/hahn-2022-01.yaml
./claims/hahn-2022.yaml
# Hahn et al. (2022) from Dryad qfttdz0gh

Tests the findings of [Hahn et al. (2022)](https://doi.org/10.7554/elife.66761) that can be tested on
[Dryad qfttdz0gh](https://doi.org/10.5061/dryad.qfttdz0gh) (version 164296), which holds the source
data of the main figures: juggling performance of 28 adolescents and 41 adults, and the coupling of
sleep spindles to slow oscillations in 53 of them.

| Claim | Outcome |
|---|---|
| Sample and group sizes | Reproduced |
| Adolescents and adults improve, with no group difference (Figure 2A, B) | Reproduced |
[... 141 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/hahn-2022/juggling.py"
}
```

```
1	"""Loading and measures for Hahn et al. (2022), Dryad doi:10.5061/dryad.qfttdz0gh, version 164296.
2	
3	The dataset is one zip of MATLAB files, one per figure panel of the paper, with the authors' plotting
4	scripts and a Readme. `load()` reads it in place, into memory.
5	
6	Where each parameter comes from:
7	
8	- Learning curve and task proficiency: least-squares line over the blocks of a performance test,
9	  slope, and value at x = 1 (claims file, opening comment; Methods, "Parameterizing juggling
10	  performance").
11	- Cluster tests: cluster alpha 0.05, maximum cluster sum, 1000 permutations, minimum number of
12	  neighbouring electrodes zero (Methods, "Statistical analyses"). The electrode neighbourhood, the
13	  independent-samples t statistic and the p-value convention (a p per tail, compared by the authors
14	  with 0.025) are read from the cfg of the authors' FieldTrip outputs in the dataset
15	  (Figure3C_stat.mat, Figure3D_stat.mat, Figure3E_stat.mat, Figure3B_stat.mat).
16	- Permutation p = (1 + number of permutations at least as extreme) / (1 + permutations), as in the
17	  deposited outputs (their smallest p is 1/1001).
18	- Sums of squares (type II or III) and sphericity correction (Greenhouse-Geisser or Huynh-Feldt) are
19	  open in the paper; the functions give each reading the claims file names.
20	- Time of day of each test: Methods, "Experimental design" (sleep-first evening, morning, evening;
[... 318 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420
}
```

```
420	  the notes. The outcome is the one under the claim's own seed: the criterion
421	  is applied as it is written. When the five do not all give that outcome,
422	  set `seed_sensitive: true` on the outcome (step 5).
423	- **Put loading and reusable measures in a helper module**, so later notebooks
424	  on the dataset can import it. Say in its docstring where a parameter comes
425	  from: the claim's criterion (which cites the paper or its code), the
426	  passage of the paper it was taken from (author, step 1.6), an assumption
427	  (say what and why), or a standard choice for a detail that cannot change a
428	  result (say so).
429	- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
430	  Aim for under ten minutes, and keep every notebook under sixty in your own
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/hahn-2022-01.yaml
```

```
schema_version: 3
id: hahn-2022-01
datasets:
  - archive: dryad
    id: qfttdz0gh
    version: '164296'
    doi: 10.5061/dryad.qfttdz0gh
    relation: primary
paper: doi:10.7554/elife.66761
date: '2026-12-28'
entry: hahn-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import nbformat
nb=nbformat.read('entries/hahn-2022/reproduce_hahn_2022.ipynb',4)
for i,c in enumerate(nb.cells): print(f"\n##### {i} {c.cell_type} {c.metadata.get('tags','')} {c.get('id')}\n{c.source}")
E
```

**Agent calls Bash**

```bash
cat claims/hahn-2022.yaml
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6745bbe5-2945-4972-a21d-c5175c329973/tool-results/b4j2imha4.txt

Preview (first 2KB):
##### 0 markdown  c000
# Reproducing Hahn et al. (2022) from Dryad qfttdz0gh

**Paper.** Hahn MA, Bothe K, Heib D, Schabus M, Helfrich RF, Hoedlmoser K (2022). Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in adolescents and adults. *eLife* 11:e66761. [doi:10.7554/elife.66761](https://doi.org/10.7554/elife.66761). The claims file was written from the version of record (Europe PMC, PMC8860438) with Supplementary file 1. It was amended on 2026-12-28 in answer to this attempt's question (`questions/hahn-2022.yaml`): fig3s2a-adolescent-wake-first-proficiency is now judged on every adolescent with a test after sleep.

**Dataset.** Dryad [doi:10.5061/dryad.qfttdz0gh](https://doi.org/10.5061/dryad.qfttdz0gh), version id 164296, published 2022-02-16. The paper cites the DOI without a version, and this is the only published version the archive lists. It is one zip, SHA-256 `4431e1a6a66c0fcd65b33909cc19ccda8c77e703ccf1d671ea04d0c596261c7d`, read in place.

**What it holds.** The source data of Figures 2A, B, D, E, F and 3B to E as MATLAB files, the authors' cluster-test outputs for Figures 3B to E, two plotting scripts and a Readme. There are no EEG recordings, spectra, sleep scores, event counts, vigilance-task times, adaptation-night values or ages.

**Method details settled by the deposited files.** The authors' FieldTrip outputs give the electrode neighbourhood, the independent-samples t statistic, and what their cluster p-values are: a p per tail, to be compared with 0.025 for a two-sided 0.05. Every cluster p below is given per tail (the paper's printed p) and two-sided (twice that).

**Random numbers.** Seeds are `zlib.crc32(b"hahn-2022/<claim id>")`. When a claim has several tested quantities, the k-th
[... 5 more lines not kept]
```

```
<persisted-output>
Output too large (52.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6745bbe5-2945-4972-a21d-c5175c329973/tool-results/b3ck6j2xj.txt

Preview (first 2KB):
# Claims for Hahn, Bothe, Heib, Schabus, Helfrich & Hoedlmoser (2022), eLife 11:e66761,
# "Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in
# adolescents and adults", doi:10.7554/elife.66761, on Dryad doi:10.5061/dryad.qfttdz0gh.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
# Amended 2026-12-28, in answer to a question (questions/hahn-2022.yaml): the criterion of
# fig3s2a-adolescent-wake-first-proficiency now takes every adolescent with a test after sleep,
# not only those with a third test.
#
# Text read: the version of record as served by Europe PMC (PMC8860438, open access JATS,
# flattened to paper/10.7554-elife.66761.txt): main text, Materials and methods, the legends of
# Figures 1 to 3 and of Figure 2-figure supplement 1 and Figure 3-figure supplements 1 to 4, and
# Supplementary file 1 (elife-66761-supp1.docx, Tables 1 to 8, flattened into the same text). No
# PDF was supplied, so the figures were not seen. The three display equations of "Parameterizing
# juggling performance" (slope, intercept, task proficiency) were lost in extraction; the
# sentences around them and the Figure 2C legend fix them as an ordinary least-squares line over
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6745bbe5-2945-4972-a21d-c5175c329973/tool-results/b4j2imha4.txt"
}
```

```
1	
2	##### 0 markdown  c000
3	# Reproducing Hahn et al. (2022) from Dryad qfttdz0gh
4	
5	**Paper.** Hahn MA, Bothe K, Heib D, Schabus M, Helfrich RF, Hoedlmoser K (2022). Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in adolescents and adults. *eLife* 11:e66761. [doi:10.7554/elife.66761](https://doi.org/10.7554/elife.66761). The claims file was written from the version of record (Europe PMC, PMC8860438) with Supplementary file 1. It was amended on 2026-12-28 in answer to this attempt's question (`questions/hahn-2022.yaml`): fig3s2a-adolescent-wake-first-proficiency is now judged on every adolescent with a test after sleep.
6	
7	**Dataset.** Dryad [doi:10.5061/dryad.qfttdz0gh](https://doi.org/10.5061/dryad.qfttdz0gh), version id 164296, published 2022-02-16. The paper cites the DOI without a version, and this is the only published version the archive lists. It is one zip, SHA-256 `4431e1a6a66c0fcd65b33909cc19ccda8c77e703ccf1d671ea04d0c596261c7d`, read in place.
8	
9	**What it holds.** The source data of Figures 2A, B, D, E, F and 3B to E as MATLAB files, the authors' cluster-test outputs for Figures 3B to E, two plotting scripts and a Readme. There are no EEG recordings, spectra, sleep scores, event counts, vigilance-task times, adaptation-night values or ages.
10	
11	**Method details settled by the deposited files.** The authors' FieldTrip outputs give the electrode neighbourhood, the independent-samples t statistic, and what their cluster p-values are: a p per tail, to be compared with 0.025 for a two-sided 0.05. Every cluster p below is given per tail (the paper's printed p) and two-sided (twice that).
12	
13	**Random numbers.** Seeds are `zlib.crc32(b"hahn-2022/<claim id>")`. When a claim has several tested quantities, the k-th in the order of the criterion uses the seed plus k - 1, and every reading of a quantity starts from the same seed. Each permutation test is repeated at the seed plus 1000, 2000, 3000 and 4000.
14	
15	| 
[... 587 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,110p claims/hahn-2022.yaml; grep -n "^  - id\|^  - claim\|^checks" claims/hahn-2022.yaml
```

```
#
# Data the paper used, as it reports them (Participants, Experimental design, PSG and sleep
# staging). 28 adolescents (one of 29 excluded for prior juggling; 13.11 +- 0.79 years; 23 male)
# and 41 young adults (22.24 +- 2.15 years; 25 male), none with juggling experience, split into a
# sleep-first group (17 adolescents, 25 adults) and a wake-first group (11 adolescents, 16
# adults). One hour of video-instructed juggling training, then three performance tests, each of
# 3-min blocks (3 blocks for adolescents, 5 for adults; 9 and 15 blocks in all), separated by a
# sleep and a wake retention interval in the order of the group. Two adolescents missed the third
# test. Performance per block is the number of three-ball cascades (consecutive catches divided
# by three). A psychomotor vigilance task (PVT, reaction time) before each test. PSG (F3, Fz, F4,
# C3, Cz, C4, P3, Pz, P4, O1, O2, mastoids, EMG, EOG) in an adaptation night and in the learning
# night of the sleep interval, for all except the adult wake-first group (so 28 adolescents and
# 25 adults have sleep data); adolescents ambulatory at 512 Hz (Alphatrace), adults in the lab at
# 500 Hz (Neuroscan); staged in 30-s epochs; re-referenced to the common average for analysis.
# Coupling correlations use the sleep-first group only (17 adolescents and 25 adults). The
# dataset is described as the behavioral and electrophysiological preprocessed data; which of
# the measures below (block counts, PVT times, spectra, event counts, coupling strength per
# electrode, both nights) it holds is for the author to find.
#
# Method fixed by the paper and used below.
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/hahn-2022.yaml'))
for c in d['claims']:
    if c['id'].startswith('fig3') or c['id'] in('partial-age-and-pvt','proficiency-matches-first-block','fig2f-proficiency-vs-learning-curve'): print(c['id'],'\n  S:',c['statement'],'\n  C:',c.get('criterion'),'\n  E:',c.get('expected'),'\n')
print(d.get('checks'))
E
ls /tmp/dryad/*/*; ls -la executed/hahn-2022; grep -ln "verifications" attempts/*.yaml | tail -3; nproc
```

```
proficiency-matches-first-block 
  S: The estimated task proficiency agrees closely with the observed performance in the first block of a test (rho 0.98 for test 1 and 0.97 for test 2). 
  C: Task proficiency as fixed in the opening comment, against the cascades of block 1 of the same test, Spearman correlation. Tolerances are 10% of the reported values; rho cannot exceed 1, so only the lower side binds. The sample is not stated; all 69 participants did tests 1 and 2 (the error df of 65 of Supplementary file 1, Tables 3 and 4, with four groups, gives 69), and that is the reading used. Reproduced when both rho are within tolerance with p < 0.001. 
  E: [{'quantity': 'Spearman rho, test 1', 'value': 0.98, 'tolerance': 0.098}, {'quantity': 'Spearman rho, test 2', 'value': 0.97, 'tolerance': 0.097}] 

fig2f-proficiency-vs-learning-curve 
  S: The change in task proficiency across the first retention interval correlates strongly and negatively with the change in learning curve, and the relation persists after outlier removal. 
  C: Changes are test 2 minus test 1 of slope and of task proficiency (opening comment). The Results say "after the retention interval" (the first, for every participant); the legend says "overnight change". Readings (a) the first retention interval for all 69 participants; (b) the sleep interval of each participant (test 2 minus 1 for sleep-first, test 3 minus 2 for wake-first, among those with a third test). Reproduced when under one reading rho is within tolerance with p < 0.001. The outlier rule of Figure 2-figure supplement 1D is not stated and that panel prints no value; rho after outlier removal is reported under the three readings of fig3s2fg-outlier-removal, and the notes say whether it stays negative with p < 0.05. 
  E: [{'quantity': 'Spearman rho', 'value': -0.71, 'tolerance': 0.071}] 

fig3s1a-power-higher-adolescents 
  S: NREM spectral power from 0.1 to 20 Hz was higher in adolescents than in adults, and the offset of the fractal (1/
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "two-sided\|critical alpha\|outlier\|Cz\b\|\bFz\b\|neighbo" paper/*.txt | cut -c1-900; f=$(grep -l "round: 1" attempts/*-2026-*.yaml attempts/*-202?-0?.yaml | tail -1); echo $f; grep -n -A45 "^verifications" $f; ls tools schema* | head -60; grep -rn -l verifications --include=*.json . | grep -v node_modules| head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'entries/hahn-2022')
import juggling as J, numpy as np
from scipy import stats
D=J.load(); B=J.behaviour(D); NB=J.neighbours(D)
for i,c in enumerate(J.CHANNELS): print(c,[J.CHANNELS[j] for j in np.flatnonzero(NB[i])])
for n in D: 
    for k,v in D[n].items():
        if 'chan' in k.lower() or 'label' in k.lower(): print(n,k,[str(x[0]) if hasattr(x,'__len__') and len(x) else x for x in v.ravel()])
for n,k in (("Figure3C_stat","stat"),("Figure3D_stat","statCorr_taskprof"),("Figure3E_stat","statCorr_learningcurve"),("Figure3B_stat","stat")):
    s=D[n][k][0,0]; print(n,s.dtype.names,[str(x[0]) for x in s["label"].ravel()] if "label" in s.dtype.names else None); print(s["cfg"].dtype.names)
    print({f:s["cfg"][f][0,0].ravel()[:3] for f in s["cfg"].dtype.names if f not in("neighbours","design","previous")})
print('\n'.join(J.readme()))
import re
for f in ("PlotFigure3.m",):
    t=J.text(f); print(len(t.splitlines())); print('\n'.join(f"{i}: {l}" for i,l in enumerate(t.splitlines(),1) if re.search(r"chan|Cz|Fz|C4|Figure3B|label|elec",l)))
print(B[B.first_block.isna()].to_string())
for g in("adol","adult"):
    s=D["Figure3B"][f"{g}_SO_component_timelock"]; e=D["Figure3B"][f"{g}_Spindle_timelock"]; t=D["Figure3B"]["time"][0]; c=D["Figure3C"][f"{g}_couplingstrength"]
    i=np.argmin(abs(t)); w=abs(t)<=1.25
    for nm,m in (("SO at 0",s[:,i]),("SO sd",s[:,w].std(1)),("SO p2p",s[:,w].max(1)-s[:,w].min(1)),("full sd lowpassed-ish",e[:,w].std(1))):
        print(g,nm,{ch:round(float(stats.pearsonr(m,c[:,j])[0]),3) for j,ch in enumerate(J.CHANNELS)})
E
source executed/hahn-2022/.venv/bin/activate; python $TMPDIR/a.py; deactivate
```

```
<persisted-output>
Output too large (122.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6745bbe5-2945-4972-a21d-c5175c329973/tool-results/byvy10o7t.txt

Preview (first 2KB):
F3 ['Fz', 'C3', 'Cz']
Fz ['F3', 'F4', 'C3', 'Cz', 'C4']
F4 ['Fz', 'Cz', 'C4']
C3 ['F3', 'Fz', 'Cz', 'P3', 'Pz']
Cz ['F3', 'Fz', 'F4', 'C3', 'C4', 'P3', 'Pz', 'P4']
C4 ['Fz', 'F4', 'Cz', 'Pz', 'P4']
P3 ['C3', 'Cz', 'Pz', 'O1']
Pz ['C3', 'Cz', 'C4', 'P3', 'P4', 'O1', 'O2']
P4 ['Cz', 'C4', 'Pz', 'O2']
O1 ['P3', 'Pz', 'O2']
O2 ['Pz', 'P4', 'O1']
Figure2F adol_learningcurve_change [np.float64(2.0), np.float64(-0.9999999999999956), np.float64(-0.5000000000000001), np.float64(-1.4999999999999982), np.float64(2.4999999999999987), np.float64(-0.4999999999999982), np.float64(4.000000000000004), np.float64(-3.5000000000000018), np.float64(2.9999999999999987), np.float64(3.552713678800501e-15), np.float64(3.000000000000002), np.float64(6.499999999999999), np.float64(-6.499999999999998), np.float64(-7.999999999999991), np.float64(4.999999999999999), np.float64(-2.0000000000000018), np.float64(8.500000000000002), np.float64(-4.440892098500626e-16), np.float64(7.500000000000005), np.float64(0.5000000000000002), np.float64(-1.0000000000000027), np.float64(5.500000000000003), np.float64(5.5), np.float64(1.4999999999999987), np.float64(0.9999999999999982), np.float64(-2.000000000000001), np.float64(-1.4999999999999982), np.float64(0.5000000000000007)]
...
</persisted-output>
```

**Agent**

The main correction so far is one consistent p-value convention for the cluster tests. I'm now checking what else the files say about the channels and the two adolescents.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6745bbe5-2945-4972-a21d-c5175c329973/tool-results/byvy10o7t.txt; grep -v "^Figure[23][A-F]* [a-z]*_[a-z]*curve\|label.*float" $f | cut -c1-1500 | tail -n +12 | head -230
```

```
Figure2F adol_taskproficiency_change [np.float64(-5.333333333333334), np.float64(-3.552713678800501e-15), np.float64(0.833333333333334), np.float64(3.833333333333332), np.float64(-0.8333333333333357), np.float64(5.833333333333339), np.float64(-8.666666666666675), np.float64(10.833333333333343), np.float64(6.333333333333334), np.float64(-0.6666666666666643), np.float64(-0.6666666666666714), np.float64(-10.166666666666668), np.float64(8.166666666666668), np.float64(4.0), np.float64(1.6666666666666643), np.float64(6.666666666666671), np.float64(-3.5000000000000098), np.float64(1.6666666666666676), np.float64(-15.500000000000014), np.float64(-0.1666666666666673), np.float64(-3.9999999999999964), np.float64(-10.833333333333345), np.float64(-3.1666666666666714), np.float64(1.1666666666666683), np.float64(-1.3333333333333317), np.float64(7.333333333333343), np.float64(2.833333333333334), np.float64(5.166666666666666)]
Figure2F adult_taskproficiency_change [np.float64(15.200000000000003), np.float64(13.400000000000006), np.float64(-5.199999999999996), np.float64(6.600000000000001), np.float64(12.600000000000001), np.float64(-1.0000000000000002), np.float64(-3.400000000000002), np.float64(-16.000000000000004), np.float64(2.200000000000001), np.float64(-7.599999999999998), np.float64(37.8), np.float64(7.600000000000001), np.float64(-3.4000000000000004), np.float64(-1.3999999999999995), np.float64(1.2000000000000028), np.float64(18.400000000000006), np.float64(-1.4000000000000004), np.float64(-9.200000000000003), np.float64(-4.0), np.float64(4.200000000000001), np.float64(20.199999999999996), np.float64(-1.600000000000005), np.float64(12.600000000000005), np.float64(2.6), np.float64(-23.400000000000002), np.float64(7.800000000000001), np.float64(-1.0000000000000018), np.float64(12.8), np.float64(3.200000000000002), np.float64(0.20000000000000284), np.float64(-3.9999999999999982), np.float64(3.6000000000000005), np.float64(1.0), np.float64(-8.800000000000004), np.float64(8.3999
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 289p paper/*.txt; grep -n "Figure 3B\|outlier removal\|two-sided" paper/*.txt | grep -o ".\{200\}two-sided.\{120\}" | sort -u | head -20
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['verifications'],indent=1))
E
ls attempts | wc -l; grep -l "round: 1" attempts/*.yaml | wc -l; f=$(grep -l "protocol: pilot-20" attempts/*.yaml | xargs grep -l "^verifications" | tail -1); echo $f; grep -A60 "^verifications" $f; grep -n "verif" tools/entry.py | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6745bbe5-2945-4972-a21d-c5175c329973/tool-results/byvy10o7t.txt; grep -n "Figure2A.mat" $f | head; n=$(grep -n "Figure2A.mat" $f | head -1 | cut -d: -f1); tail -n +$((n-8)) $f | cut -c1-1200; grep -n "'channel'" $f | cut -c1-200|head
```

```
2870:Figure2A.mat contains the juggling performance data (number of three ball cascades) of adolescents per block (n = 9) for the sleep-first group (adol_sleepfirst_blocks) and the wake-first group (adol_wakefirst_blocks). First columns of the matrices denote the subjects and the second columns the juggling blocks.
fill_between.m
Benjamin (2021). fill_between (https://github.com/drbenvincent/fill_between), GitHub
topoplot.m from the EEGLAB toolbox
Arnaud Delorme (2021). EEGLAB (https://github.com/sccn/eeglab), GitHub. 
cbrewer.m
Charles (2021). cbrewer : colorbrewer schemes for Matlab (https://www.mathworks.com/matlabcentral/fileexchange/34087-cbrewer-colorbrewer-schemes-for-matlab), MATLAB Central File Exchange

Source data description
Figure2A.mat contains the juggling performance data (number of three ball cascades) of adolescents per block (n = 9) for the sleep-first group (adol_sleepfirst_blocks) and the wake-first group (adol_wakefirst_blocks). First columns of the matrices denote the subjects and the second columns the juggling blocks.
Figure2A_linfits.mat contains slopes and intercepts of the linear fits for adolescents in the sleep-first and wake-first groups per performance test. 
Rows denote subjects
Column 1 denotes  slope of performance test 1
Column 2 denotes intercept of performance test 1
Column 3 denotes slope of performance test 2
Column 4 denotes intercept of performance test 2
Column 5 denotes slope of performance test 3
Column 6 denotes intercept of performance test 3
Figure2B.mat contains the juggling performance data (number of three ball cascades) of adults per block (n = 15) for the sleep-first group (adult_sleepfirst_blocks) and the wake-first group (adult_wakefirst_blocks). First columns of the matrices denote the subjects and the second columns the juggling blocks.
Figure2B_linfits.mat contains slopes and intercepts of the linear fits for adults in the sleep-first and wake-first groups per performance test. 
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e1.py <<'E'
import nbformat
p='entries/hahn-2022/reproduce_hahn_2022.ipynb'
nb=nbformat.read(p,4); C={c.id:c for c in nb.cells}
def rep(i,a,b,n=1):
    assert C[i].source.count(a)==n,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
def add(i,s): C[i].source+= "\n"+s
# channel order and neighbours
add('c004','''print("\\nElectrode order: chans in Figure3C, D and E.mat and the labels of the three statistics files all equal the order used here:",
      all([str(x[0]) for x in D[f]["chans"]["labels"].ravel()] == J.CHANNELS for f in ("Figure3C", "Figure3D", "Figure3E")) and
      all([str(x[0]) for x in D[f][k][0, 0]["label"].ravel()] == J.CHANNELS for f, k in (("Figure3C_stat", "stat"), ("Figure3D_stat", "statCorr_taskprof"), ("Figure3E_stat", "statCorr_learningcurve"))), J.CHANNELS)
print("Neighbours in the authors' cfg (symmetric:", bool((NB == NB.T).all()), "):")
for ch, row in zip(J.CHANNELS, NB):
    print("  ", ch, "-", ", ".join(np.array(J.CHANNELS)[row]))''')
add('c008','''print("PlotFigure3.m, lines that load Figure 3B or name a channel:", [l.strip() for l in J.text("PlotFigure3.m").splitlines() if "Figure3B" in l or "CH =" in l or "Channel" in l])
# Which electrode do the traces fit? Coupling strength is known at all 11. It should follow the size of the SO component in
# a participant's spindle-locked average at the same electrode. Four measures of that size, Pearson r with coupling strength.
tt = D["Figure3B"]["time"][0]
near = np.abs(tt) <= 1.25
size = {}
for g in ("adol", "adult"):
    so, full = D["Figure3B"][f"{g}_SO_component_timelock"], D["Figure3B"][f"{g}_Spindle_timelock"]
    size[g] = {"SO component, peak to peak": np.ptp(so[:, near], axis=1), "SO component, SD over time": so[:, near].std(1),
               "SO component at 0 s": so[:, np.abs(tt).argmin()], "whole average, SD over time": full[:, near].std(1)}
    for name, v in size[g].items():
        r = [np.corrcoef(v, c)[0, 1] for c in D["Figure3C"][f"{g}_couplingstrength"].T]
        print(f"{g}, {name}: highest at {J.CHANNELS[int(np.argmax(r))]};", dict(zip(J.CHANNELS, np.round(r, 2).tolist())))
# Both groups together (each centred), peak to peak: chance of so high a largest r over the 11 electrodes when participants are shuffled within group.
z = lambda a: (a - a.mean(0)) / a.std(0)
pp = [z(size[g]["SO component, peak to peak"]) for g in ("adol", "adult")]
CS = np.r_[z(D["Figure3C"]["adol_couplingstrength"]), z(D["Figure3C"]["adult_couplingstrength"])]
r = np.concatenate(pp) @ CS / 53
for step, g in zip(J.SEED_STEPS, J.rngs("fig3b-spindle-locked-amplitude")):
    null = [(np.concatenate([g.permutation(v) for v in pp]) @ CS / 53).max() for _ in range(1000)]
    print(f"both groups, seed + {step}: Cz r = {r[4]:.2f}, Fz r = {r[1]:.2f}, next highest {np.sort(r)[-2]:.2f} at {J.CHANNELS[int(np.argsort(r)[-2])]}; p of the largest r = {(1 + sum(n >= r.max() for n in null)) / 1001:.4f}")''')
add('c021','''# The two adolescents without block counts. Three whole, non-negative counts must give their deposited slope and proficiency:
# with first count a, the third is a + 2 slope and the second is 3 (proficiency + slope) minus the other two.
from itertools import product
for t in (1, 2):
    x = B[B.test == t]
    gone = x[x.first_block.isna()]
    options = []
    for s in gone.itertuples():
        total, rise = round(3 * (s.prof + s.slope)), round(2 * s.slope)
        ok = [a for a in range(total + 1) if a + rise >= 0 and total - 2 * a - rise >= 0]
        options.append(ok)
        print(f"test {t}, {s.subject}: slope {s.slope:.2f}, proficiency {s.prof:.2f}; possible first-block counts {ok}")
    rho = [stats.spearmanr(np.r_[x.prof[x.first_block.notna()], gone.prof], np.r_[x.first_block.dropna(), c]) for c in product(*options)]
    print(f"test {t}, n = {len(x)}: rho {min(r.statistic for r in rho):.4f} to {max(r.statistic for r in rho):.4f} over the {len(rho)} possible fillings, largest p {max(r.pvalue for r in rho):.1e}")''')
rep('c042','five seeds:", np.round(ps, 4))','five seeds:", np.round(ps, 4), "; two-sided:", np.round(2 * np.array(ps), 4))')
rep('c042','clusters with p < 0.05 per tail:"','clusters with two-sided p < 0.05:"')
rep('c042','if c["p"] < 0.05]).round','if c["p_two_sided"] < 0.05]).round')
rep('c042','round(c["p"], 3)) for c in so','round(c["p_two_sided"], 3)) for c in so')
rep('c043','if c["p"] < 0.05]','if c["p_two_sided"] < 0.05]')
rep('c043','clusters with p < 0.05"','clusters with two-sided p < 0.05"')
rep('c046','smallest p per tail under the five seeds: {[round(o[2][0][\'p\'], 5) for o in out]}','smallest p under the five seeds: per tail {[round(o[2][0][\'p\'], 5) for o in out]}, two-sided {[round(o[2][0][\'p2\'], 5) for o in out]}')
rep('c049','''    print(f"    rho at C4 {runs[0][0][J.C4]:.3f}; p per tail of the cluster with C4, five seeds: {[round(c['p'], 4) if c else None for c in c4]}")''',
'''    print(f"    rho at C4 {runs[0][0][J.C4]:.3f}; cluster with C4 under the five seeds, two-sided p {[round(c['p2'], 4) if c else None for c in c4]}, per tail {[round(c['p'], 4) if c else None for c in c4]}")''')
rep('c049','def precise(X, y, claim, k=0, n=20000):','def precise(X, y, claim, k=0, n=20000, adjacency=NB, covariate=None):')
rep('c049','J.seed(claim) + k), NB)[1]))','J.seed(claim) + k), adjacency, covariate)[1]))')
rep('c049','precise(X, gain, cid)','precise(X, gain, cid)\nprint("no neighbours,", end=" "); precise(X, gain, cid, adjacency=J.NO_NEIGHBOURS)')
rep('c052','precise(X, curve, cid)','precise(X, curve, cid)\nprint("no neighbours,", end=" "); precise(X, curve, cid, adjacency=J.NO_NEIGHBOURS)')
rep('c057','''        k += 1''','''        print("  ", end=""); precise(X[m], y[m], cid, k)
        k += 1''')
rep('c060','''five(X[keep], y[keep], cid, k), sign)
''','''five(X[keep], y[keep], cid, k), sign)
        report("    no neighbours", five(X[keep], y[keep], cid, k, J.NO_NEIGHBOURS), sign)
''')
rep('c060','precise(X[keep], y[keep], cid, k)','precise(X[keep], y[keep], cid, k)\n    print("no neighbours,", end=" "); precise(X[keep], y[keep], cid, k, adjacency=J.NO_NEIGHBOURS)')
add('c069','''    report("    no neighbours", five(X, y, cid, k, J.NO_NEIGHBOURS, is_adult), sign)
    precise(X, y, cid, k, covariate=is_adult)''')
nbformat.write(nb,p)
E
cp entries/hahn-2022/reproduce_hahn_2022.ipynb $TMPDIR/orig.ipynb
python $TMPDIR/e1.py && git diff --stat -- entries && time python tools/entry.py all entries/hahn-2022 2>&1 | tail -30
cat > $TMPDIR/show.py <<'E'
import nbformat,sys
nb=nbformat.read('executed/hahn-2022/reproduce_hahn_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and (len(sys.argv)<2 or c.id in sys.argv[1:]):
        print('=====',c.id,c.metadata.get('tags')); 
        for o in c.outputs: print(o.get('text','') or o.get('traceback','[fig]'))
E
python $TMPDIR/show.py c004 c008 c021 c039 c042 c046 c049 c052 c053 c057 c060 c063 c069
```

```
entries/hahn-2022/reproduce_hahn_2022.ipynb | 76 +++++++++++++++++++++++------
 1 file changed, 62 insertions(+), 14 deletions(-)
Installed kernelspec registry-hahn-2022 in executed/hahn-2022/.venv/share/jupyter/kernels/registry-hahn-2022
0 error(s)
pass  reproduce_hahn_2022.ipynb  (17 s)

real	0m31.393s
user	0m36.650s
sys	0m4.072s
===== c004 ['sanity']
Figure2A adol sleepfirst: largest gap between my line fits and the deposited ones 2.1e-14
Figure2A adol wakefirst: largest gap between my line fits and the deposited ones 2.1e-14
Figure2B adult sleepfirst: largest gap between my line fits and the deposited ones 1.4e-14
Figure2B adult wakefirst: largest gap between my line fits and the deposited ones 1.1e-14
Figure2F adol: each participant of Figure2D/E found once: True, same order: False
Figure3D adol coupling: each row found once in Figure3C: True; rows [6, 7, 10, 11, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
Figure3E adol coupling: each row found once in Figure3C: True; rows [6, 7, 10, 11, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
Figure2F adult: each participant of Figure2D/E found once: True, same order: False
Figure3D adult coupling: each row found once in Figure3C: True; rows [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
Figure3E adult coupling: each row found once in Figure3C: True; rows [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import nbformat
p='entries/hahn-2022/reproduce_hahn_2022.ipynb'
nb=nbformat.read(p,4); C={c.id:c for c in nb.cells}
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a); C[i].source=C[i].source.replace(a,b)
rep('c000','''what their cluster p-values are: a p per tail, to be compared with 0.025 for a two-sided 0.05. Every cluster p below is given per tail (the paper's printed p) and two-sided (twice that).''',
'''what their cluster p-values are: a p per tail, to be compared with 0.025 for a two-sided 0.05.

**Which cluster p decides.** The criteria say "p < 0.05". The paper states a two-sided test (Methods, Statistical analyses: "critical alpha level 0.05 two-sided"; Figure 3 legend: "cluster-corrected two-sided p < 0.05"), so every outcome below is decided by the two-sided cluster p, which is twice the p per tail. The p values the paper prints are per tail, so each is shown beside it. The first version of this notebook decided by the p per tail; the change follows the first verification round and alters one outcome, fig3s2fg-outlier-removal. Results near 0.05 are also given with 20000 permutations, which vary less with the seed than the paper's 1000.''')
rep('c005','''the 17 sleep-first rows are recognised from Figure3D.mat.''','''the 17 sleep-first rows are recognised from Figure3D.mat. The electrode order is the same in every file, and the neighbour list is symmetric.''')
C['c041'].source=C['c041'].source.replace('The dataset has one electrode for this figure. The Readme says Cz, one of the criterion\'s two readings.','''The dataset has one electrode for this figure. The Readme says Cz, one of the criterion's two readings. The label and cfg of the deposited statistic, which was computed from these traces, say Fz, which is not one of them. The check under `finding-figure3b-electrode` supports Cz: the size of the SO component in a participant's trace follows the coupling strength at Cz (r = 0.55 over both groups, the highest of the 11 electrodes) and not at Fz (r = 0.10). The data are taken as Cz; C4, the other reading, cannot be run.''')
assert 'supports Cz' in C['c041'].source
i=[c.id for c in nb.cells].index('c008')
nb.cells.insert(i+1,nbformat.v4.new_markdown_cell('''The Readme and the statistics file name different electrodes, and the plotting script names none for Figure 3B. The traces themselves fit Cz. Three of the four measures of their size correlate best with the coupling strength at Cz, in adolescents and in adults separately, and none correlates best with Fz. The fourth, the value at 0 s, points to other electrodes (O2 and C3). The pooled test uses the measure with the clearest pattern, chosen after seeing all four. This is consistent with Cz and speaks against Fz, but it is indirect.''',id='c008b'))
C['c022'].source='''**Result: reproduced.** Rho is 0.982 for test 1 and 0.969 for test 2, both p < 0.001, in 67 of the 69 participants. This departs from the criterion's sample of 69, because the block counts of the two adolescents without a third test are not in the files. Their deposited slopes and proficiencies leave few possible counts for the first block, and with any of them filled in rho over all 69 is 0.983 for test 1 and 0.968 to 0.970 for test 2, so the outcome is the same for the full sample.'''
rep('c040','''The correlation has a strong negative reference: both changes come from the same fitted lines, and blocks of pure noise give a median rho of -0.76 (central 95% -0.85 to -0.63). The observed value is inside that range, so it does not by itself show that consolidation flattens learning.''',
'''The number is reproduced, but it is not evidence of a learning process. Both changes come from the same fitted lines, whose errors are tied, and blocks of pure noise give a median rho of -0.76 (central 95% -0.85 to -0.63). The observed value is inside that range, so it is what shared fitting error alone would produce.''')
C['c044'].source='''**Result: reproduced.** No cluster covers the spindle peak (t = -0.87 at 0 s). Adolescents are lower from -1.41 to -0.77 s (d = -0.83, two-sided p = 0.040, 0.024 to 0.040 over the five seeds; 0.020 per tail) and higher from 0.41 to 1.62 s (d = 1.13, two-sided p = 0.002 under all five; 0.001 per tail), overlapping both reported windows with the reported signs. The late d is within 10% of the paper's 1.1; the early one is larger than the paper's -0.73 by more than 10%, and the criterion asks only that d is reported. The authors' own test had three adolescents in the adult group (see the data check); with the right groups the finding stands. The result is for Cz, as the Readme says; the statistics file says Fz, and the electrode is supported by the check above but not proven. In the SO-filtered signal no cluster covers 0 s either. That the difference is caused by coupling precision is the paper's interpretation and is not tested here.'''
C['c047'].source='''**Result: reproduced.** One cluster over C3, C4, all parietal and both occipital electrodes has adults higher. Two-sided, p is 0.0001 with 20000 permutations. The paper's 1000 permutations cannot decide a two-sided p < 0.001, since the smallest they allow is 0.002, and the test is at that floor under all five seeds (0.000999 per tail, the kind of p the paper prints). The C4 means are 0.071 and 0.133, as in the paper. The minimum number of neighbours, zero in the Methods and one in the authors' file, makes no difference. The mean Cohen's d over the cluster is 1.16, not the 0.88 the paper reports, and the criterion does not rest on it; the mean over all 11 electrodes is 0.86.'''
C['c050'].source='''**Result: reproduced, on the threshold and depending on the seed.** Cz and C4 form a positive cluster with mean rho 0.368 (paper 0.37). Its two-sided p is 0.034 under the claim's seed and 0.041 with 20000 permutations, both below 0.05. Over the five seeds it is 0.034 to 0.064, and three of the five exceed 0.05. Per tail, as the paper prints it, p is 0.017 under the claim's seed (the paper's deposited output has 0.017) and 0.017 to 0.032 over the five. The result also depends on the neighbourhood: with no neighbours, the other reading the claims file names, C4 alone has two-sided p = 0.094 (0.130 with 20000 permutations) and the claim would fail. The authors' neighbourhood is used because their deposited settings give it.'''
C['c055'].source='''**Result: partially reproduced.** The effect is there with the paper's size: rho at C4 is -0.449 (paper -0.45), and C4 is the only electrode in the cluster. Its corrected p misses the criterion. With the authors' neighbours the two-sided p is 0.108 under the claim's seed, 0.078 to 0.108 over the five seeds and 0.095 with 20000 permutations.

Two choices decide this. The first is the p-value convention. Two-sided is what the paper states. Per tail, as the paper prints it, p is 0.054 under the claim's seed, 0.039 to 0.046 under the other four and 0.047 with 20000 permutations, so on that reading the claim would sit on the threshold and pass with more permutations. The authors' own output has p = 0.039 against a limit of 0.025 per tail, and its significance mask is empty, so their cluster is not significant at the two-sided 0.05 they state. The second is the neighbourhood. With no neighbours, the other reading the claims file names, the two-sided p is 0.024 (0.018 to 0.042 over the five seeds, 0.032 with 20000 permutations) and the claim would be reproduced. Under that same reading fig3d-coupling-predicts-proficiency fails, so neither neighbourhood gives both findings two-sided. The authors' neighbourhood is used because their deposited settings show it is the test they ran.'''
C['c058'].source='''**Result: partially reproduced.** At C4 the signs are the same as in the pooled sample in both groups: proficiency rho 0.662 in adolescents and 0.392 in adults, learning curve -0.566 and -0.435. That is reading (a). Reading (b) fails: with the authors' neighbours no group has a cluster with C4 at two-sided p < 0.05 under any of the five seeds (under the claim's seed 0.118 and 0.192 in adolescents; 0.312 for the learning curve in adults, who have no cluster with C4 for proficiency). Per tail these are 0.059, 0.096 and 0.156 and also miss 0.05 under the claim's seed. With no neighbours adolescent proficiency comes closest (two-sided 0.062, 0.040 to 0.062 over the five seeds), and the other three still fail. In adults proficiency is not significant at C4 even uncorrected (p = 0.052).'''
C['c061'].source='''**Result: partially reproduced, resting on the two-sided p.** All three outlier rules remove the same two participants and give the paper's effect sizes: mean rho 0.348 over Cz and C4 (paper 0.35) and rho -0.436 at C4 (paper -0.44), with the stated signs. Neither cluster reaches a two-sided p < 0.05: 0.062 for proficiency (0.054 to 0.076 over the five seeds, 0.052 with 20000 permutations) and 0.094 for the learning curve (0.094 to 0.158, and 0.106).

Read per tail, as the paper prints its p values, they are 0.031 and 0.047 under the claim's seed and the claim would be reproduced, as the first version of this notebook had it. That pass was fragile: the learning-curve p is 0.054 to 0.079 per tail under the other four seeds and 0.053 with 20000 permutations. With no neighbours the learning curve has two-sided p = 0.046 under the claim's seed (0.054 with 20000 permutations) and proficiency fails (0.344 for C4), so that reading gives the same outcome.'''
rep('c062','As the claims file now has it,','The criterion was amended on 2026-12-28, after a first run of this attempt had judged the claim on 26 adolescents and asked a reader about the sample (`questions/hahn-2022.yaml`). As the claims file now has it,')
rep('c062','The 26 adolescents with a third test, on whom the first run of this attempt judged the claim, are','The 26 adolescents with a third test are')
rep('c064','so the result depends on including those two.','so the outcome depends on including those two, and on the amendment of the criterion, which was made after the result on the 26 was known. The reader based it on the paper\'s text: the legend compares the groups "after the sleep retention interval", and the paper describes no exclusion here.')
C['c070'].source='''**Result: blocked, data missing.** Two of the four correlations, those with the PVT, cannot be computed. With age group partialled out the clusters keep their signs, and rho is within tolerance for both. Proficiency has mean rho 0.410 over Cz and C4 (paper 0.40), two-sided p = 0.014 (0.018 with 20000 permutations), which meets the criterion for that part. The learning curve has -0.513 at C4 (paper -0.47), two-sided p = 0.074 (0.070 with 20000 permutations; 0.037 per tail), which does not. With no neighbours the clusters with C4 have two-sided p = 0.030 and 0.006.'''
rep('c074','| fig3d-coupling-predicts-proficiency | reproduced |','| fig3d-coupling-predicts-proficiency | reproduced, on the threshold, depends on the seed |')
rep('c074','| partially reproduced, depends on the seed |','| partially reproduced |')
rep('c074','| reproduced, on an assumption, depends on the seed |','| partially reproduced, on an assumption |')
rep('c074','with other random permutations.','with other random permutations. Cluster tests are judged by the two-sided p the paper states, not by the p per tail it prints. Read per tail under the claim\'s seed, fig3s2fg-outlier-removal would be reproduced and no other outcome would change. With no neighbouring electrodes, fig3d-coupling-predicts-proficiency would fail and fig3e-coupling-predicts-flatter-curve would be reproduced.')
rep('c074','is Cz in the Readme and Fz in the statistics file;','is Cz in the Readme and Fz in the statistics file (the traces fit Cz);')
nbformat.write(nb,p)

f='entries/hahn-2022/juggling.py'; s=open(f).read()
a='''independent-samples t statistic and the p-value convention (a p per tail, compared by the authors
  with 0.025) are read from the cfg of the authors' FieldTrip outputs in the dataset
  (Figure3C_stat.mat, Figure3D_stat.mat, Figure3E_stat.mat, Figure3B_stat.mat).
'''
assert a in s
s=s.replace(a,'''independent-samples t statistic are read from the cfg of the authors' FieldTrip outputs in the
  dataset (Figure3C_stat.mat, Figure3D_stat.mat, Figure3E_stat.mat, Figure3B_stat.mat).
- Cluster p: outcomes use the two-sided p (`p2`), as Methods, "Statistical analyses", say ("critical
  alpha level 0.05 two-sided"). The authors' outputs, and the p values the paper prints, hold a p per
  tail (`p`), to be compared with 0.025; `p2` is twice that.
''')
open(f,'w').write(s)
f='entries/hahn-2022/README.md'; s=open(f).read()
for a,b in (('| Coupling predicts proficiency gain (Figure 3D) | Reproduced |','| Coupling predicts proficiency gain (Figure 3D) | Reproduced, on the threshold, depends on the seed |'),
 ('| Partially reproduced, depends on the seed |','| Partially reproduced |'),
 ('| Reproduced, on an assumption, depends on the seed |','| Partially reproduced, on an assumption |'),
 ('A failure to reproduce here may','''Cluster tests are judged by the two-sided p that the paper's Methods and legends state. The p values
the paper prints are per tail, half as large. Both are shown in the notebook.

A failure to reproduce here may'''),
 ('adolescents counted as adults; it is run again here with the right groups.','''adolescents counted as adults; it is run again here with the right groups. The electrode of Figure 3B is
Cz in the Readme and Fz in the statistics file; the traces fit the coupling strength at Cz.''')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(f,'w').write(s)
E
python $TMPDIR/e2.py
cat > $TMPDIR/rec.py <<'E'
import re, textwrap, yaml
f='attempts/hahn-2022-01.yaml'; T=open(f).read()
head,rest=T.split('\noutcomes:\n'); outs,finds=rest.split('\nfindings:\n')
B=re.split(r'(?m)^(?=  - claim: )',outs); B=[b.rstrip('\n') for b in B if b.strip()]
def wrap(key,txt,ind,hang):
    assert ': ' not in txt and ' #' not in txt,txt
    return textwrap.fill(txt,103,initial_indent=ind+key,subsequent_indent=hang,break_long_words=False,break_on_hyphens=False)
PT=('The outcome is decided by the two-sided cluster p, as the paper states its test (Methods, Statistical analyses, "critical alpha level 0.05 two-sided"; Figure 3 legend, "cluster-corrected two-sided p < 0.05"). The p values the paper prints are per tail, as its FieldTrip outputs in the dataset show (correcttail \'no\', alpha 0.025); they are half as large and are shown beside it.')
NEW=dict(
 notes={
 'proficiency-matches-first-block':'Rho 0.982 (test 1) and 0.969 (test 2), both p < 0.001, n = 67. By age group 0.990 and 0.987 in adolescents, 0.978 and 0.957 in adults. With every first-block count that the two missing adolescents\' deposited slopes and proficiencies allow, rho over all 69 is 0.983 for test 1 and 0.968 to 0.970 for test 2.',
 'fig2f-proficiency-vs-learning-curve':'Reading (a), first retention interval, rho = -0.708, p = 1e-11, n = 69; reading (b), sleep interval, -0.757, also within tolerance. After outlier removal rho is -0.696, -0.696 and -0.695 under the three rules (3, 3 and 2 removed), p < 0.001. The number is reproduced but is not evidence of a learning process. Both changes come from the same fitted lines, so they are tied by estimation error alone; blocks of pure noise give a median rho of -0.76 (central 95% -0.85 to -0.63), and the observed value is inside that range.',
 'fig3b-spindle-locked-amplitude':"Adolescents minus adults. No cluster covers 0 s (t = -0.87). Clusters from -1.408 to -0.770 s (d = -0.83, two-sided p = 0.040, 0.024 to 0.040 over the five seeds; 0.020 per tail) and 0.414 to 1.622 s (d = 1.13, two-sided p = 0.002 under all five; 0.001 per tail). The late d is within tolerance, the early one is not; the criterion asks only that d is reported. The authors' deposited test had three adolescents in the adult group (see findings); with the right groups the finding holds. The electrode is Cz by the Readme and Fz by the statistics file. The traces fit Cz (their SO size against coupling strength, r = 0.55 at Cz, the highest of 11 electrodes, and 0.10 at Fz), which is indirect support and not proof. That coupling precision causes the difference is the paper's interpretation and is not tested.",
 'fig3c-coupling-stronger-adults':"One cluster (C3, C4, P3, Pz, P4, O1, O2), adults higher, two-sided p = 0.0001 with 20000 permutations. With 1000 permutations it is 0.000999 per tail and 0.002 two-sided under all five seeds, the smallest they allow. C4 means 0.0707 and 0.1334. The mean Cohen's d over the cluster is 1.16 against the paper's 0.88, outside tolerance; the criterion does not rest on it. The mean d over all 11 electrodes is 0.86. The cluster also takes in both occipital electrodes.",
 'fig3d-coupling-predicts-proficiency':"Cluster Cz and C4, mean rho 0.368, two-sided p = 0.034 under the claim's seed and 0.034, 0.056, 0.064, 0.038 and 0.064 over the five, so three exceed 0.05; 0.041 with 20000 permutations. The rho does not depend on the seed. Per tail p is 0.017 (0.017 to 0.032 over the five), always below 0.05. With no neighbours, the other reading of the claims file, C4 alone has two-sided p = 0.094 (0.130 with 20000 permutations) and the claim would fail; the authors' deposited settings show that they used neighbours.",
 'fig3e-coupling-predicts-flatter-curve':"Rho at C4 is -0.449, the paper's value, and C4 is the only electrode in the cluster, but the corrected p misses the criterion. Two-sided it is 0.108 under the claim's seed, 0.078 to 0.108 over the five, and 0.095 with 20000 permutations. Per tail, the kind of p the paper prints, it is 0.054 under the claim's seed, 0.039 to 0.046 under the other four and 0.047 with 20000 permutations, so on that reading the claim would sit on the threshold. The authors' deposited output has p = 0.039 with a limit of 0.025 per tail, and an empty significance mask. With no neighbours, the other reading of the claims file, two-sided p is 0.024 (0.018 to 0.042 over the five seeds) and the claim would be reproduced, while fig3d would fail; the authors' file shows this is not the test they ran. Uncorrected at C4, p = 0.003.",
 'fig3s2cd-effects-in-each-age-group':"Rho at C4 for proficiency is 0.662 in adolescents (p = 0.004 uncorrected) and 0.392 in adults (p = 0.052), and for the learning curve -0.566 (p = 0.018) and -0.435 (p = 0.030), so the signs hold in both groups (reading a). No group has a cluster with C4 at two-sided p < 0.05 (under the claim's seed 0.118 and 0.192 in adolescents; 0.312 for the learning curve in adults, no cluster with C4 for proficiency), so reading (b) fails. It fails under all five seeds, and also per tail and with no neighbours.",
 'fig3s2fg-outlier-removal':"All three outlier rules remove the same two participants. Mean rho 0.348 over Cz and C4 and rho at C4 of -0.436 for the learning curve are within tolerance, with the stated signs, but neither cluster has two-sided p < 0.05. Proficiency has 0.062 (0.054 to 0.076 over the five seeds, 0.052 with 20000 permutations), the learning curve 0.094 (0.094 to 0.158, and 0.106). Per tail they are 0.031 and 0.047 under the claim's seed, which would pass, but the learning curve is 0.054 to 0.079 under the other four seeds and 0.053 with 20000 permutations. With no neighbours proficiency fails (two-sided 0.344 at C4) and the learning curve has 0.046, the same outcome. First recorded as reproduced on the p per tail; changed after verification round 1. Question for the authors, whether the printed cluster p values are meant as p per tail or two-sided.",
 'partial-age-and-pvt':"No PVT times are in the dataset, so two of the four correlations cannot be computed. No ages are there either; with age group partialled out, proficiency gives mean rho 0.410 over Cz and C4 (two-sided p = 0.014, 0.012 to 0.024 over the five seeds, 0.018 with 20000 permutations), which would meet the criterion, and the learning curve -0.513 at C4 (two-sided p = 0.074, 0.044 to 0.074 over the five, 0.070 with 20000 permutations; 0.037 per tail), which would not. With no neighbours the clusters with C4 have two-sided p = 0.030 and 0.006.",
 'fig3s2a-adolescent-wake-first-proficiency':"On the 28 adolescents with a test after sleep the wake-first mean is higher (20.5 against 11.5 cascades), Student t(26) = -2.239, p = 0.034, the paper's t and p. Welch t(17.3) = -2.107, p = 0.04999, only just under 0.05. The variant on the 26 with a third test has the same direction and is not significant (Student t(24) = -1.872, p = 0.073; Welch p = 0.091), so the outcome depends on the two adolescents without a third test, both sleep-first. The printed 23 degrees of freedom fit neither set and stay unexplained. That the difference comes from the additional test is the paper's interpretation and is not tested. The criterion was amended on 2026-12-28, after this attempt had seen the result on the 26 and recorded the claim as partially reproduced, so the amendment changes the outcome. A reader made it from the paper's text in answer to this attempt's question (questions/hahn-2022.yaml); it now takes every adolescent with a test after sleep, and the 26 are a variant that does not decide the outcome."},
 dev={'proficiency-matches-first-block':['67 participants, where the criterion\'s reading is 69. The block counts of the two adolescents without a third test are not in Figure2A.mat. The 69 are run with their possible first-block counts, worked out from the deposited fits, and give the same outcome.'],
 'fig3b-spindle-locked-amplitude':['One electrode is deposited. It is taken as Cz, as the Readme says, one of the criterion\'s readings; the statistics file is labelled Fz, and a check of the traces against coupling strength supports Cz. C4 could not be run.',PT],
 'fig3s2fg-outlier-removal':['Assumed that the criterion\'s p < 0.05 means the two-sided p, because the Methods ("critical alpha level 0.05 two-sided") and the Figure 3 legend ("cluster-corrected two-sided p < 0.05") say so. The printed 0.029 and 0.047 are of the kind the deposited outputs hold, p per tail; under that reading both halves pass under the claim\'s seed.']})
def setblock(b,cid):
    if cid in NEW['notes']:
        b,n=re.subn(r'(?ms)^    notes: .*?(?=^    \w|\Z)',lambda m:wrap('notes: ',NEW['notes'][cid],'    ','      ')+'\n',b+'\n'); assert n==1,cid; b=b.rstrip('\n')
    if '    deviations:\n' in b:
        h,d=b.split('    deviations:\n'); items=[' '.join(x.split()) for x in re.split(r'(?m)^      - ',d) if x.strip()]
        if cid in NEW['dev'] and cid!='fig3s2fg-outlier-removal': items=NEW['dev'][cid]
        items=[NEW['dev'][cid][0] if x.startswith('Assumed that the criterion') else PT if x.startswith('The cluster p is read per tail') else x for x in items]
        if cid=='fig3c-coupling-stronger-adults': items.append('The 1000 permutations of the Methods cannot give a two-sided p below 0.002, so they cannot decide the criterion\'s p < 0.001; the outcome uses 20000 permutations.')
        b=h+'    deviations:\n'+'\n'.join(wrap('- ',x,'      ','        ') for x in items)
    return b
for i,b in enumerate(B):
    cid=re.match(r'  - claim: (\S+)',b)[1]
    if cid=='fig3s2fg-outlier-removal': b=b.replace('outcome: reproduced','outcome: partially_reproduced').replace('    seed_sensitive: true\n','')
    if cid=='fig3e-coupling-predicts-flatter-curve': b=b.replace('    seed_sensitive: true\n','')
    if cid=='fig3d-coupling-predicts-proficiency': b=b.replace('    notes:','    seed_sensitive: true\n    notes:')
    B[i]=setblock(b,cid)
F=re.split(r'(?m)^(?=  - kind: )',finds); F=[x.rstrip('\n') for x in F if x.strip()]
def fs(i,start,txt):
    assert start in F[i]; F[i],n=re.subn(r'(?ms)^    statement: .*?(?=^    \w|\Z)',lambda m:wrap('statement: ',txt,'    ','      ')+'\n',F[i]+'\n'); assert n==1; F[i]=F[i].rstrip('\n')
fs(1,'contradictory','The electrode of the Figure 3B data is contradictory. The Readme says Cz, while the channel label and cfg.channel in Figure3B_stat.mat, which was computed from the same traces, say Fz. The paper does not name the electrode, and PlotFigure3.m names none for this figure. The traces fit Cz. The peak-to-peak size of their SO component correlates with the coupling strength in Figure3C.mat at Cz (r = 0.48 in adolescents, 0.62 in adults, the highest of the 11 electrodes in both) and not at Fz (0.13 and 0.06). So the Fz label is probably the wrong one, which the data owner can confirm.')
# verification
V=[]
def v(c,o,r,resp='No change.',ag=True): V.append((c,ag,o,r,resp))
R,P_,X='reproduced','partially_reproduced','blocked'
AN='Outcome unchanged. '
v('sample',R,'The counts are 17/11 adolescents and 25/16 adults, 28 and 41 in total. Coupling data exist for 28 adolescents and the 25 sleep-first adults (cell 12).')
v('fig2a-adolescents-improve',R,'Block F(3.957, 94.962) = 6.948, p_GG = 0.00006, eta² 0.225. Group p = 0.327 and interaction p = 0.339 (cell 14).')
v('fig2b-adults-improve',R,'Block F(4.673, 182.241) = 11.967, p < 0.001, eta² 0.235. Group p = 0.244 and interaction p = 0.742 (cell 16).')
v('proficiency-matches-first-block',R,"Rho is 0.982 and 0.969, both p < 0.001. This uses n = 67, not the 69 the criterion names (cell 18). (B8) Two sleep-first adolescents have no block counts, so the criterion's n of 69 cannot be met; the conclusion should state the deviation. (C) Printing their slope and proficiency for tests 1 and 2 would allow bounding their first-block counts and testing the n = 69 reading.",'The conclusion states the deviation. The two adolescents\' slopes and proficiencies are printed, with every first-block count they allow; over all 69, rho is 0.983 for test 1 and 0.968 to 0.970 for test 2. '+AN.strip())
v('fig2d-learning-curve-steeper-after-sleep',R,'F(1, 65) = 4.868, p = 0.031 (type III), and p = 0.032 (type II). The direction holds under both readings (cell 20).')
v('fig2d-no-other-effects',R,'All six other effects have p >= 0.05 under both types. The smallest is 0.068, performance test, type II (cell 22).')
v('fig2e-proficiency-condition-by-age',R,'Interaction F = 5.210, p = 0.026, with the stated directions (24.16 > 16.86 and 12.16 < 19.23). Test by condition has p = 0.175 or 0.158 (cell 24).')
v('table5-morning-steeper-learning-curve',R,'The evening coefficient is -1.129 (p = 0.0043) over all tests and -1.294 (p = 0.028) on the first test (cell 26).')
v('pvt-no-circadian-effect',X,'Blocked (data_missing). No PVT data.')
v('table6-time-of-day-and-sleep',R,'Proficiency, evening 5.751, p = 0.011; sleep 3.795, p = 0.096. Learning curve, p = 0.106 and 0.789 (cell 28).')
v('fig2f-proficiency-vs-learning-curve',R,'Rho = -0.708, p = 1e-11, n = 69. It stays near -0.70 under all three outlier rules (cell 30). (B5) Pure-noise blocks give a median rho of -0.76 (central 95% about -0.85 to -0.62). The observed -0.71 is therefore what shared fitting error alone would produce, and is not evidence of a learning process. The conclusion should say so.','The conclusion and the notes now say in these terms that the value is what shared fitting error alone would produce and is not evidence of a learning process. '+AN.strip())
NS='Blocked (data_missing). No EEG or spectra.'
for c in ('fig3s1a-power-higher-adolescents','fig3a-topography','fig3s1b-spindle-frequency-faster-adults'): v(c,X,NS)
NE='Blocked (data_missing). No event counts or sleep scores.'
v('fig3s1c-cooccurrence',X,NE)
v('fig3b-spindle-locked-amplitude',R,"No cluster covers 0 s. Clusters at -1.41 to -0.77 s (d = -0.83, two-sided p = 0.040) and 0.41 to 1.62 s (d = 1.13, p = 0.002) overlap both windows with the right signs (cell 32). The early d is outside its tolerance, but the criterion only asks for d to be reported. (B6) The Readme says Cz, but the deposited statistic's label and cfg say Fz. The electrode is unconfirmed, and Fz is not a reading the criterion allows. The markdown in cell 31 cites only the Readme. (B7) The authors' statistic groups 25 adults plus 3 adolescents against 25 adolescents; the notebook demonstrates this and reruns the test with correct groups. (C) Every channel reference in PlotFigure3.m and the full Readme entry for Figure 3B might settle the electrode.","The text above the test now names both labels. The channel lines of PlotFigure3.m and the Readme entry are printed; the script names no electrode for Figure 3B. A new check compares the size of the SO component in each participant's trace with coupling strength at each electrode; it is highest at Cz (r = 0.55) and low at Fz (0.10), which supports the Readme without proving it. Finding 2 says so. The test is now judged two-sided. "+AN.strip())
v('fig3s1ef-so-modulates-spindles',X,'Blocked (data_missing). There are no SO-locked epochs. The spindle-locked half shows an SO cycle in both groups (cell 53).')
v('fig3c-coupling-stronger-adults',R,'The cluster C3, C4, P3, Pz, P4, O1, O2 has two-sided p = 0.0001 with 20,000 permutations. C4 means are 0.071 and 0.133 (cell 35). The cluster d of 1.158 misses 0.88 +- 0.088, but the criterion does not make d decisive. (C) Printing the deposited neighbour list and the 11 chans labels would confirm the electrode order and adjacency.','The electrode order of every file, checked against the order used, and the neighbour list are now printed in the data check. The outcome is now decided by the two-sided p with 20000 permutations, since 1000 cannot give a two-sided p below 0.002; a deviation says so. '+AN.strip())
v('fig3d-coupling-predicts-proficiency',R,'Reproduced, borderline. The Cz+C4 cluster has mean rho 0.368 and two-sided p = 0.034, or 0.041 with 20,000 permutations (cell 37). Three of the five 1,000-permutation seeds exceed 0.05 two-sided. (B1) The conclusions must say which p-value convention decides. (B2) With no neighbours fig3d fails (0.094). (B4) The 20,000-permutation values are the better basis.','The two-sided p now decides, as the Methods and legends state, and the conclusion says so. The outcome is marked seed_sensitive and described as on the threshold. The conclusion gives the 20000-permutation value and says that the claim would fail with no neighbours. '+AN.strip())
v('fig3e-coupling-predicts-flatter-curve',P_,"Rho at C4 is -0.449, within tolerance. With the authors' neighbourhood, the cluster p is 0.108 two-sided, or 0.095 with 20,000 permutations (cell 39). (B1) Read per tail with 20,000 permutations, fig3e would pass (0.047). The deposited stat.mask for 3E is empty. The conclusions must say which convention decides. (B2) With no neighbours, which the claims file lists as an open reading, fig3e has two-sided p = 0.024 and would be reproduced; under that same reading fig3d fails (0.094). The conclusion should disclose this sensitivity.",'The conclusion now says that the two-sided p decides, what the per-tail reading would give, and that with no neighbours the claim would be reproduced while fig3d fails. The outcome is no longer marked seed_sensitive, because the two-sided p misses 0.05 under all five seeds. '+AN.strip())
v('fig3s2cd-effects-in-each-age-group',P_,'All four signs match (0.662, 0.392, -0.566, -0.435), which is reading (a). Reading (b) fails: adults have no C4 cluster for proficiency, and the learning-curve clusters have per-tail p of about 0.08 or more (cell 43).'.replace(': ','; '),'The two-sided p values are now given in the conclusion, with the per-tail ones beside them, and 20000 permutations were added. '+AN.strip())
v('fig3s2e-nrem2-included',X,'Blocked (data_missing). No NREM2 coupling.')
v('fig3s2fg-outlier-removal',P_,"Mean rho 0.348 and C4 rho -0.436 are within tolerance. With 20,000 permutations the two-sided p values are 0.052 and 0.106 (cell 45). (B1) Read per tail with 20,000 permutations, the fig3s2fg learning curve still would not pass (0.053). (B9) The no-neighbour variant is missing. (B10) Applying the rules to C4 coupling and the behavioural change is the author's choice, and it is stated; all three rules, with or without Cz, remove the same two subjects.",'Outcome changed from reproduced to partially_reproduced. The first version read the criterion on the p per tail, although the Methods and legends state a two-sided test; two-sided, neither cluster reaches 0.05 under any of the five seeds. The outcome stays marked as resting on this choice, and the per-tail result is shown. The no-neighbour variant was added and gives the same outcome.',False)
v('partial-age-and-pvt',X,'Blocked (data_missing). There are no PVT times or ages. Only the age-group half can be tested. Proficiency has mean rho 0.410, two-sided p = 0.014, which meets the criterion; the learning curve has rho -0.513, within tolerance, but two-sided p = 0.074. (B9) The no-neighbour variant is missing.','The conclusion now says which part of the age half meets the criterion two-sided. The no-neighbour variant (two-sided 0.030 and 0.006) and 20000 permutations were added. '+AN.strip())
v('fig3s3-s4a-other-covariates',X,NE)
v('fig3s4b-coupling-not-event-number',X,'Blocked (data_missing). No event-level phases.')
NA='Blocked (data_missing). No adaptation-night data.'
v('fig3s2h-coupling-trait',X,NA); v('fig3s2i-no-state-effect',X,NA)
v('fig3s2a-adolescent-wake-first-proficiency',R,"Student t(26) = -2.239, p = 0.034; Welch p = 0.04999. Wake-first is higher, 20.52 against 11.50 (cell 47). This rests on the amended criterion. (B3) The criterion was changed on 2026-12-28, after a first run had judged the claim on 26 adolescents; that sample gives p = 0.074 (Student) and 0.091 (Welch), so the amendment changes the outcome. It looks justified; n = 28 gives the printed t = -2.24 and p = 0.034, and the paper describes no exclusion here. The printed df of 23 stays unexplained. The claims file's checks list has no entry for the amendment.","The section and the conclusion now say that the criterion was amended after the result on the 26 was known and that this changes the outcome. The reason for the amendment is the reader's answer in questions/hahn-2022.yaml, which the verifier could not see. The missing entry in the claims file's checks list is not added, since only a reader writes that file; its opening comment records the amendment. "+AN.strip())
v('fig3s2b-adolescent-groups-same-coupling',R,'There is no cluster under either neighbourhood. At C4, p = 0.515, with means 0.067 and 0.077 (cell 49).')
v('table1-learning-night-architecture',X,NA)
v('table2-age-architecture',X,NE)
ids=[re.match(r'  - claim: (\S+)',b)[1] for b in B]
assert [x[0] for x in V]==ids,(set(ids)^{x[0] for x in V})
cl=lambda s:s.replace('fails: ','fails; ')
out=['verifications:',"  - date: '2026-12-28'",'    kind: agent','    by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 wrap('reviewed: ',"The first executed notebook with the conclusions and the summary removed, the helper module and the claims file, with the paper's full text. It gave its own outcome for each claim without seeing the recorded one; `agrees` compares the two. It tested the helper functions on synthetic data and found no errors, and checked Dryad's file list for the blocked claims. Cell numbers are those of the notebook it was given, and (B1) to (B10) and (C) are the points of its report, transcripts/hahn-2022/verifier-1-report.md.",'    ','      '),'    results:']
for c,ag,o,r,resp in V:
    out+=[f'      - claim: {c}',f'        agrees: {str(ag).lower()}',f'        outcome: {o}',wrap('reason: ',cl(r),'        ','          '),wrap('response: ',resp,'        ','          ')]
T2=head+'\noutcomes:\n'+'\n'.join(B)+'\nfindings:\n'+'\n'.join(F)+'\n'+'\n'.join(out)+'\n'
yaml.safe_load(T2); open(f,'w').write(T2)
E
cp attempts/hahn-2022-01.yaml $TMPDIR/att.orig; python $TMPDIR/rec.py && git diff attempts | grep "^[-+]" | cut -c1-170 | head -150
python tools/entry.py all entries/hahn-2022 2>&1 | tail; python tools/entry.py check entries/hahn-2022
grep -n "—\|–\|\brather\b" entries/hahn-2022/{README.md,juggling.py,reproduce_hahn_2022.ipynb} attempts/hahn-2022-01.yaml; date -u; git status --short
```

```
--- a/attempts/hahn-2022-01.yaml
+++ b/attempts/hahn-2022-01.yaml
-      - The sphericity correction is not named in the paper. Greenhouse-Geisser and Huynh-Feldt are both
-        run and give the same outcome; Greenhouse-Geisser gives the paper's degrees of freedom.
+      - The sphericity correction is not named in the paper. Greenhouse-Geisser and Huynh-Feldt are
+        both run and give the same outcome; Greenhouse-Geisser gives the paper's degrees of freedom.
-      - The sphericity correction is not named in the paper. Greenhouse-Geisser and Huynh-Feldt are both
-        run and give the same outcome; Greenhouse-Geisser gives the paper's degrees of freedom.
+      - The sphericity correction is not named in the paper. Greenhouse-Geisser and Huynh-Feldt are
+        both run and give the same outcome; Greenhouse-Geisser gives the paper's degrees of freedom.
-    notes: Rho 0.982 (test 1) and 0.969 (test 2), both p < 0.001. By age group 0.990 and 0.987 in adolescents,
-      0.978 and 0.957 in adults.
+    notes: Rho 0.982 (test 1) and 0.969 (test 2), both p < 0.001, n = 67. By age group 0.990 and 0.987
+      in adolescents, 0.978 and 0.957 in adults. With every first-block count that the two missing
+      adolescents' deposited slopes and proficiencies allow, rho over all 69 is 0.983 for test 1 and
+      0.968 to 0.970 for test 2.
-        without a third test are not in Figure2A.mat.
+        without a third test are not in Figure2A.mat. The 69 are run with their possible first-block
+        counts, worked out from the deposited fits, and give the same outcome.
-      - The time of day of each test is not in the files and is taken from the Methods, Experimental design
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py c008 c021 c049 c060 | grep -E "20000|two-sided p|both groups, seed \+ 0|n = 69" | head -30; sed -n 71p paper/10.7554-elife.66761.txt | grep -o "cluster-corrected two-sided p < 0.05" | wc -l
python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/hahn-2022-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']),len(d['findings']))
o={x['claim']:x for x in d['outcomes']}
for r in d['verifications'][0]['results']:
    assert r['agrees']==(r['claim']!='fig3s2fg-outlier-removal') and r['outcome']==o[r['claim']]['outcome']
print([(k,v.get('seed_sensitive'),v.get('assumed')) for k,v in o.items() if v.get('seed_sensitive') or v.get('assumed')])
print(o['fig3s2fg-outlier-removal'])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The round 1 revision of `hahn-2022-01` is finished: one outcome changed, and the verifier's round is recorded under `verifications`. The entry re-ran cleanly with 0 errors in the checks. The record now has 15 claims reproduced, 3 partially reproduced and 14 blocked. Nothing is committed.

## Outcomes
- **`fig3s2fg-outlier-removal`** goes from reproduced to partially reproduced, as the verifier judged.
  - The effect sizes match the paper (0.348 and -0.436), but neither cluster reaches a two-sided p < 0.05 (0.062 and 0.094).
  - I had judged it on the p per tail. The paper's Methods and legends state a two-sided test, so all cluster tests are now judged that way.
  - It stays marked as resting on this choice, because it would pass per tail.
- **`fig3d-coupling-predicts-proficiency`** stays reproduced (two-sided p = 0.034, or 0.041 with 20,000 permutations). It is now marked as depending on the seed, since three of the five seeds exceed 0.05.
- **`fig3e-coupling-predicts-flatter-curve`** stays partially reproduced. It is no longer marked as depending on the seed, because it misses 0.05 two-sided under all five.

The verifier agreed with the other 31 outcomes.

## Added or corrected
- **Sensitivity:** the conclusions now say which p-value decides and what the other readings give. With no neighbouring electrodes, `fig3e` would be reproduced and `fig3d` would fail.
- **Missing variants:** the no-neighbour runs for `fig3s2fg` and the age-group partial correlations were added.
- **Figure 3B electrode:** the traces follow coupling strength at Cz (r = 0.55) and not at Fz (0.10). This supports the Readme's Cz but does not prove it, and finding 2 now says so.
- **Two adolescents without block counts:** their deposited fits allow only a few first-block counts. With any of them, `proficiency-matches-first-block` also holds for all 69 participants.
- **`fig3c-coupling-stronger-adults`:** it is now decided with 20,000 permutations, because 1,000 cannot give a two-sided p below 0.002.
- **Wording:**
  - The Figure 2F correlation is described as what fitting error alone would produce.
  - The `fig3s2a` text says its criterion was amended after a result had been seen.
- **Requested printouts:** the electrode order, the neighbour list and the plotting script's channel lines are now printed.

## Not done
- **Claims file:** its `checks` list still has no entry for the `fig3s2a` amendment. Only a reader may write that file, though its opening comment records the change.
- **Questions for a reader:** I added none, as the verifier reported no misreading of the paper.
- **Still open:** the printed 23 degrees of freedom in `fig3s2a` remain unexplained. Whether the paper's cluster p values are meant per tail is a question for its authors, recorded as a finding.

## End of run

21 turns, 5 minutes, $2.07 at API prices, result: success.
