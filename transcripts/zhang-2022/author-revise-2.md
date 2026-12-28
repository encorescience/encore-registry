# zhang-2022 · author-revise-2 · run 51913821500

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/zhang-2022 entries/zhang-2022/* paper transcripts/zhang-2022 questions | head -100; wc docs/protocol.md transcripts/zhang-2022/verifier-2-report.md entries/zhang-2022/*
```

**Agent calls Bash**

```bash
cat transcripts/zhang-2022/verifier-2-report.md
```

```
Sat Dec 26 07:18:45 UTC 2026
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
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
# Verifier report, round 2: Zhang et al. 2022, Figshare 21647423 v1

The claims file has 41 claims. The attempt record gives 22 reproduced, 9 partially reproduced, 2 not reproduced and 8 blocked, and 26 outcomes carry `assumed: true`. The outcomes in the README and in the notebook's summary table match the record. "Cell n" is the zero-based notebook cell index. I read the printed outputs and did not re-run the notebook.

## 1. Outcomes and assumptions

I agree with 40 of the 41 outcomes. I disagree with one.

**Disagree: `fig4c-wc-bd-rotates-180`, recorded as reproduced.**
- Reading (a) of the criterion is the difference of preferred directions "(largest peaks, M1)". M1 takes the peak of the boxcar-smoothed curve.
- The outcome uses the stored directions, which come from the unsmoothed curve: 180.4°, V = 8.52, p = 0.0028.
- Cell 71 also prints the M1 version: mean 168.6°, V = 8.34, p = 0.0034. The accepted range is 169.2 to 206.8, so the mean misses by 0.6°.
- Reading (b) fails its V-test (p = 0.16), and its mean of 162.2° is also outside the range.
- By the criterion as written this is "not reproduced otherwise". The miss is very small, and the V-test and KS test hold.
- Neither cell 72 nor the record mentions the 168.6° result or states the choice of stored directions as an assumption.
- `fig6a` makes the opposite choice. It uses the boxcar direction "since Methods define it so" and sets the stored one aside.
- I agreed with this outcome in round 1 and missed the point.

**The four outcomes changed after round 1. I agree with all four.**

[... 93 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
sed -n 1,420p docs/protocol.md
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,819p docs/protocol.md
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep -i zhang; ls -d claims/zhang* targets/zhang* questions/zhang* papers/zhang* executed/zhang* 2>/dev/null; cat questions/zhang-2022.yaml; cat entries/zhang-2022/{README.md,entry.yaml,rsc.py}
```

```
zhang-2021-01.yaml
zhang-2022-01.yaml
claims/zhang-2021.yaml
claims/zhang-2022.yaml
executed/zhang-2022
cat: questions/zhang-2022.yaml: No such file or directory
# Zhang et al. (2022) from Figshare 21647423

Tests the findings of [Zhang et al. (2022)](https://doi.org/10.1523/jneurosci.0619-22.2022) on
[Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1, which holds spike
times, directional tuning curves and derived measures of the 217 retrosplenial cells the paper
classes as tetradirectional (TD), bidirectional (BD) or head direction (HD) cells.

| Claim | Outcome |
|---|---|
| In the fourfold-symmetric 4-box, 67 of 743 retrosplenial cells (9%) are tetradirectional, with four tuning peaks 90 degrees apart (mean firing rate 5.0 Hz). | Blocked, data missing |
| In the 4-box, 75 of 743 cells (10.1%) are classic unidirectional head direction cells. | Blocked, data missing |
| The fourfold pattern also occurs in rats with earlier 2-box experience (15 cells, in three of the four such rats), while the twofold pattern does not carry over to the 4-box, where one cell from one of these rats was bidirectional in both baselines. | Blocked, data missing |
| Nine of the 67 TD cells (13%) are between-compartment tetradirectional (BC-TD), being unidirectional in single compartments and fourfold only across compartments. | Partially reproduced, assumed |
| Within single compartments BC-TD cells have TD scores near zero, Rayleigh vector lengths of 0.22 to 0.32, and single-peaked autocorrelograms that differ from shuffle in every compartment. | Not reproduced, assumed |
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/zhang-2022-01.yaml
```

```
<persisted-output>
Output too large (90.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/09993da6-b020-4fbc-a7c0-bb2f725c9d68/tool-results/bp05a2scs.txt

Preview (first 2KB):
schema_version: 3
id: zhang-2022-01
datasets:
  - archive: figshare
    id: '21647423'
    version: '1'
    doi: 10.6084/m9.figshare.21647423.v1
    relation: primary
paper: doi:10.1523/jneurosci.0619-22.2022
date: 2026-12-26
entry: zhang-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/zhang-2022.yaml | head -1100
```

```
<persisted-output>
Output too large (58.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/09993da6-b020-4fbc-a7c0-bb2f725c9d68/tool-results/bgrqojsxd.txt

Preview (first 2KB):
# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
# figures were not seen and every claim rests on the text, the tables and the legends.
#
# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
# reader does not open. The author should read it first. It may settle the details named as open.
#
# Data the paper used.
# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; python3 - <<'E'
import json,glob
print(glob.glob('executed/zhang-2022/**',recursive=True))
nb=json.load(open('executed/zhang-2022/reproduce_zhang_2022.ipynb'))
out=[]
for i,c in enumerate(nb['cells']):
    out.append(f"#### CELL {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        out.append("---- OUT\n"+''.join(t))
s='\n'.join(out)
open('/tmp/claude/nb.txt','w').write(s) if False else open(__import__('os').environ['TMPDIR']+'/nb.txt','w').write(s)
print(len(s), s.count('\n'))
E
echo $TMPDIR
```

```
['executed/zhang-2022/', 'executed/zhang-2022/result.json', 'executed/zhang-2022/reproduce_zhang_2022.ipynb']
172889 2172
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zhang-2022-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: zhang-2022-01
3	datasets:
4	  - archive: figshare
5	    id: '21647423'
6	    version: '1'
7	    doi: 10.6084/m9.figshare.21647423.v1
8	    relation: primary
9	paper: doi:10.1523/jneurosci.0619-22.2022
10	date: 2026-12-26
11	entry: zhang-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1360 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt > $TMPDIR/a.txt; head -c 120000 $TMPDIR/nb.txt | tail -c 60000 > $TMPDIR/b.txt; tail -c +120001 $TMPDIR/nb.txt > $TMPDIR/c.txt
```

```
172901 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.txt",
 "allow_large": true
}
```

```
1	#### CELL 0 markdown  id=c000
2	# Reproducing Zhang et al. (2022) from Figshare 21647423
3	
4	Paper. Environment Symmetry Drives a Multidirectional Code in Rat Retrosplenial Cortex. *Journal of Neuroscience* (2022).
5	[doi:10.1523/jneurosci.0619-22.2022](https://doi.org/10.1523/jneurosci.0619-22.2022). The claims were written from the
6	version of record in PubMed Central (PMC9761682). The figures were not seen.
7	
8	Dataset. [Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1. The paper cites the item
9	without a version, and version 1 is the only one.
10	
11	What it holds. One zip with three MATLAB tables (67 TD, 48 BD and 102 HD cells, one row per cell and trial) and the authors' code.
12	The tables have spike times, tuning curves, dwell maps and derived measures. There are no positions, no head direction samples, no LFP,
13	no subregions and no cells outside the three classes.
14	
15	Outside inputs. None. The deposited code is used where the paper leaves a definition open.
16	
17	Claims that depend on a blocked claim. The four claims about shares of all recorded cells are blocked, as the unselected cells are
18	missing. The cells those claims select are deposited, so the claims that use only the selected cells are tested.
19	
20	TD, BD and HD stand for tetradirectional, bidirectional and head direction cells, MD for TD and BD together. BC and WC stand for
[... 856 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "allow_large": true
}
```

```
1	3.8e-21; (b) mean curves D 0.47 to 0.47, p <= 2.8e-06
2	  KS, 0.5 s segments, vanilla 2: (a) pooled D 0.15 to 0.15, p <= 3.4e-33; (b) mean curves D 0.47 to 0.47, p <= 2.8e-06
3	  KS, Poisson, vanilla 1: (a) pooled D 0.16 to 0.16, p <= 3.6e-36; (b) mean curves D 0.50 to 0.50, p <= 3.5e-07
4	  KS, Poisson, lemon 1: (a) pooled D 0.13 to 0.13, p <= 1.2e-24; (b) mean curves D 0.50 to 0.53, p <= 3.5e-07
5	  KS, Poisson, lemon 2: (a) pooled D 0.12 to 0.13, p <= 7.2e-23; (b) mean curves D 0.50 to 0.50, p <= 3.5e-07
6	  KS, Poisson, vanilla 2: (a) pooled D 0.15 to 0.16, p <= 1.2e-33; (b) mean curves D 0.50 to 0.50, p <= 3.5e-07
7	  reading (a) of the selection, 19 cells: means {'vanilla 1': np.float64(0.409), 'lemon 1': np.float64(0.337), 'lemon 2': np.float64(0.314), 'vanilla 2': np.float64(0.376)}
8	
9	#### CELL 36 markdown  id=c031
10	**Result: reproduced, on an assumption.** The mean TD scores are 0.39, 0.35, 0.25 and 0.37 (vanilla 1, lemon 1, lemon 2, vanilla 2), all within tolerance and above both zero and the substitute shuffle in every compartment. The autocorrelograms differ from the substitute shuffle in all four.
11	#### CELL 37 markdown  id=c032
12	## Figure 2B: the largest peak of WC-TD cells turns by 90 degrees
13	
14	> The largest of the four peaks of WC-TD cells usually rotates by 90 degrees between adjacent compartments.
15	>
16	> Claim `fig2b-wc-td-rotates-90`
17	#### CELL 38 code ['claim:fig2b-wc-td-rotates-90'] id=c033
18	res = rotation_claim("WC-TD", 90, "fig2b-wc-td-rotates-90")
19	print("  cells within 45 degrees of 90:", int((away(res[0], 90) < 45).sum()), "of", len(res[0]))
20	---- OUT
[... 719 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.txt",
 "allow_large": true
}
```

```
1	ither environment {int((o | x).sum())}, (b) of the 1-box {int(o.sum())}, (c) of the multicompartment box {int(x.sum())} {t.grp[x].value_counts().to_dict()}")
2	t = eb["first half"]
3	print("(c), cells:", t.index[t.box1 & t.box2].tolist(), "| 5% of 217 cells is", round(0.05 * 217, 1))
4	---- OUT
5	distance shift relative to the first half: (a) both baselines of either environment 5, (b) of the 1-box 1, (c) of the multicompartment box 4 {'BD': 3, 'HD': 1}
6	distance shift relative to the whole trial: (a) both baselines of either environment 3, (b) of the 1-box 0, (c) of the multicompartment box 3 {'BD': 2, 'TD': 1}
7	distance shift relative to the mean of halves: (a) both baselines of either environment 4, (b) of the 1-box 0, (c) of the multicompartment box 4 {'BD': 3, 'HD': 1}
8	(c), cells: ['889.21012018.3.2', '890.22092017.4.1', '890.28092017.4.2', '889.23012018.4.1'] | 5% of 217 cells is 10.9
9	
10	#### CELL 99 markdown  id=c094
11	**Result: reproduced, on an assumption.** Four of 217 cells pass the criterion in both multicompartment baselines (c), the paper's count. Five pass in both baselines of either environment (a) and one in both 1-box baselines (b), all below 5% of the cells.
12	#### CELL 100 markdown  id=c095
13	## Figure 7: egocentric passes in single trials
14	
15	> In a single trial, more MD cells than HD cells pass the egocentric boundary criterion by chance, and TD and BD cells do not differ.
16	>
17	> Claim `fig7-single-trial-eb-md-over-hd`
18	#### CELL 101 code ['claim:fig7-single-trial-eb-md-over-hd'] id=c096
19	def chi(t, x, g1, g2):
20	    k = [[int(x[t.grp == g].sum()), int((~x[t.grp == g]).sum())] for g in (g1, g2)]
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 20,175p claims/zhang-2022.yaml
```

```
Sat Dec 26 07:19:01 UTC 2026
#   910, 911, 912, 973, 974, 975, 976.
# - Environments. 4-box, 120 x 120 cm, four square compartments (lemon 1, lemon 2, vanilla 1,
#   vanilla 2) turned by 90 degrees from one to the next. 2-box, two 120 x 60 cm rectangles (lemon,
#   vanilla) turned by 180 degrees. 1-box, an open arena of 100 cm diameter (2-box experiment) or a
#   cylinder of 80 cm with a cue card (all 4-box sessions and a few 2-box sessions).
# - A session has seven trials (Table 1). 1 1-box, 2 box baseline, 3 box rotated, 4 and 5 door closed
#   (one half each), 6 final box baseline, 7 1-box. Box trials last 16 min (4-box) or 10 min (2-box),
#   door-closed trials 8 or 5 min, 1-box trials 8 or 10 min. Two dark trials follow in some 4-box
#   sessions (n = 28), and extra trials with a rotated cylinder in 8 2-box and 43 4-box sessions.
# - Variables. Spike times of sorted units, head direction and position at 50 Hz from two LEDs, LFP,
#   waveforms, and the recording depth with histology.
# - The paper says "Summarized datasets are available on Figshare" (Data availability).
#
# Groups. HD, classic head direction cell. TD, tetradirectional (4-box). BD, bidirectional (2-box).
# MD, TD and BD together. BC, between-compartment (the pattern appears only across compartments). WC,
# within-compartment (the pattern appears inside single compartments).
#
# Shared methods, cited by number in the criteria. All are from Materials and Methods, Electrophysiological
# data analyses, in the subsection named.
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
for c in fig2a-bc-td-share fig2a-bc-td-single fig4b-bc-bd-rot fig4c-wc-bd-rot fig6b fig10a-isi fig10c no-hier fig3b fig3c fig2b-wc-td-rot; do awk -v c="  - id: $c" 'index($0,c)==1{p=1;print;next} /^  - id: /{p=0} p' claims/zhang-2022.yaml; done; tail -40 claims/zhang-2022.yaml
```

```
directional cells and the recorded population as a whole, so cluster quality does not explain the
    findings.
  source: Materials and Methods, Electrophysiological data analyses, Cell identification
  quote: None of these measures differed between directional cells and the recording population as a whole.
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  criterion: A claim of absence for which the paper names the three measures but no test and no values.
    Isolation distance and L ratio use the Mahalanobis distance (Schmitzer-Torbert et al., 2005), and
    contamination is the share of a trial's spikes inside the 2 ms refractory period. The spike features
    behind the Mahalanobis distance are not named. The test is open. The Statistical analysis section
    allows (a) a parametric test (t-test or ANOVA) and (b) a nonparametric one, two-tailed at 0.05. The
    groups are directional cells against all recorded cells, or unidirectional against multidirectional
    cells, as the section also puts it. Reproduced when no measure differs under any reading, not
    reproduced when one differs under all; otherwise the test is not specified enough to decide.
checks:
- date: 2026-12-26
  kind: agent
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "shuffle control|per cell|0\.15|0\.26|threshold|preferred firing direction|PFD|interspike|half-peak|half peak|kernel|asymmetr" paper/*.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/zhang-2022.yaml'))
for c in d['claims']:
    if c['id'] in ('fig2a-bc-td-share','fig2a-bc-td-single-compartments','fig2a-bc-td-rotates-90','bc-td-not-bidirectional','td-unclassified-share','fig2b-wc-td-rotates-90','fig4b-bc-bd-rotates-180','fig4c-wc-bd-rotates-180','fig6a-preferred-directions-uniform','fig10a-isi-latency','fig10c-tuning-width','fig2b-wc-td-share'): print('##',c['id'],'\nEXP',c.get('expected'),'\n',c['criterion'],'\n')
E
python3 -c "import numpy,scipy,pandas" ; ls tools; sed -n 1,60p tools/entry.py; which uv; cat entries/zhang-2022/requirements.in; grep -n -A40 '"proposed"' schemas/*.json | head -80; grep -rl "proposed:" attempts | head
```

**Agent calls Bash**

```bash
grep -n -A60 'verifications' schemas/attempt*.json | head -200; grep -rln "severity" attempts | xargs grep -ln "^    findings:" | head -4
```

```
## fig2a-bc-td-share 
EXP {'quantity': 'BC-TD cells as a share of TD cells', 'value': 13, 'tolerance': 1.3, 'unit': '%'} 
 BC-TD cells by M6 in the first box baseline, over all TD cells. The paper does not say in how many compartments the TD score must stay within the shuffle. The readings are (a) all four compartments and (b) the three or more compartments that pass the Rayleigh criterion. 

## fig2a-bc-td-single-compartments 
EXP [{'quantity': 'median Rayleigh vector length, vanilla 1', 'value': 0.27, 'tolerance': 0.027}, {'quantity': 'median Rayleigh vector length, vanilla 2', 'value': 0.22, 'tolerance': 0.022}, {'quantity': 'median Rayleigh vector length, lemon 1', 'value': 0.25, 'tolerance': 0.025}, {'quantity': 'median Rayleigh vector length, lemon 2', 'value': 0.32, 'tolerance': 0.032}] 
 BC-TD cells, first box baseline, per compartment, with M2, M3, M7 and M8. The TD score is tested two-tailed at 0.05. The paper names no test for it. The readings are (a) a one-sample t-test against zero, the test it reports for the BD scores of the same cells (paragraph 4) and the one "near zero" best supports, and (b) a paired t-test against each cell's mean shuffled score, after the shuffle comparison it reports for WC-TD cells (paragraph 5). Reproduced when no compartment's TD score differs under (a), with (b) shown, the mean autocorrelogram has a single peak at 0 degrees and differs from shuffle (KS, p < 0.05) in all four compartments, and the four medians are within tolerance. Partially reproduced when all but the medians hold. Which samples the KS test compares is open (M8). 

## fig2a-bc-td-rotates-90 
EXP None 
 BC-TD cells, first box baseline, each compartment against the one clockwise adjacent (Figure 2 legend), averaged over the four pairs (M7), one peak angle per cell (M9). Reproduced when the V-test against 90 degrees and the KS test against shuffle (M8, readings there) both have p < 0.05. Partially reproduced when only the V-test does. Not reproduced otherwise.
[... 194 more lines not kept]
```

```
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
415-          },
416-          "kind": {
417-            "enum": [
418-              "agent",
419-              "person",
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/zhang-2022.yaml'))
for c in d['claims']:
    if c['id'] in ('td-unclassified-share','fig4b-bc-bd-rotates-180','fig4c-wc-bd-rotates-180','fig6a-preferred-directions-uniform','fig6b-dwell-times-uniform','fig10a-isi-latency','fig10c-tuning-width','fig4b-bc-bd-share','fig3b-dark-weaker-tuning','fig3c-crosscorrelation-stable'): print('##',c['id'],c['statement'],'\nEXP',c.get('expected'),'\n',c.get('criterion'),'\n')
E
grep -n -i "proposed\|agrees\|latest" tools/entry.py | head -40; grep -n '"findings"' -A45 schemas/attempt.schema.json | sed -n 100,220p
sed -n 460,520p schemas/attempt.schema.json; grep -n -A12 "proposed:" attempts/wimmer-2023-01.yaml attempts/prakash-2022-01.yaml | head -50
```

```
## td-unclassified-share The remaining 29 of 67 TD cells (43%) are not directional in single compartments and stay unclassified. 
EXP {'quantity': 'TD cells that are neither BC-TD nor WC-TD, as a share of TD cells', 'value': 43, 'tolerance': 4.3, 'unit': '%'} 
 None 

## fig3b-dark-weaker-tuning TD scores and Rayleigh vector lengths of TD cells fall from light to the first dark trial and do not differ between the two dark trials. 
EXP None 
 TD cells with dark trials (28, of which 25 have a second one). Light is the first box baseline (Figure 3 legend). Paired t-tests, as the degrees of freedom show, two-tailed at 0.05. The ANOVA is called repeated-measures but its degrees of freedom are those of independent groups, so both forms are readings. The paper does not say whether the Rayleigh vector length is angle-quadrupled here; the readings are quadrupled, as in the TD definition, and plain. Reproduced when, for both measures under one reading, the ANOVA and the light against dark 1 test have p < 0.05 with lower values in the dark, and dark 1 against dark 2 has p > 0.05. Partially reproduced when that holds for one measure. 

## fig3c-crosscorrelation-stable The average cross-correlogram of TD tuning curves between light and dark 1 does not differ from that between dark 1 and dark 2. 
EXP None 
 A claim of absence, judged on the paper's test, a two-sample KS test at 0.05. Cross-correlograms as in M7, between the whole-box tuning curves of the two trials. The samples are open. The legend supports (a) the two average cross-correlograms, one value per lag; the other reading is (b) the coefficients of all cells and lags pooled. The printed D and p imply an effective sample of about 49 (asymptotic p), which is neither two curves of 60 bins (30) nor all cells and bins pooled (about 790), so neither reading is confirmed. The 4-box "was randomly rotated before the second darkness trial" (Methods, Electrophysiological recording procedures), and the paper does not say whether h
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/zhang-2022/result.json | head -40; sed -n 415,455p tools/entry.py; cd $TMPDIR && uv venv -q --python 3.13 zenv 2>&1 | tail -2; uv pip install -q --python zenv/bin/python -r entries/zhang-2022/requirements.lock.txt ipykernel 2>&1 | tail -3; zenv/bin/python -c "import matio,scipy;print(scipy.__version__)"
```

```
{
 "entry": "zhang-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_zhang_2022.ipynb",
   "ok": true,
   "seconds": 87,
   "error": null
  }
 ]
}
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
E=entries/zhang-2022; W=$TMPDIR/dev; mkdir -p $W
cat > $W/base.py <<E2
import sys,json; sys.path.insert(0,"$E")
nb=json.load(open("$E/reproduce_zhang_2022.ipynb"))
def run(ids):
    for c in nb['cells']:
        if c.get('id') in ids: exec(compile(''.join(c['source']),c['id'],'exec'),globals())
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    run(['c001','c003','c005','c011','c013'])
E2
cat > $W/x1.py <<'E2'
from base import *
import base; globals().update({k:v for k,v in vars(base).items() if not k.startswith('__')})
# BC-TD with population threshold
bd, r1b, r2b, td, r1t, r4t = dep
pas=r1t>.15; low=td<=.15
for n,m in (("a",(pas.sum(1)>=3)&low.all(1)),("b",(pas.sum(1)>=3)&(low|~pas).all(1)),("loose",(pas&low).sum(1)>=3)):
    print(n,m.sum(),[(cells["TD"][i],td[i].round(3),r1t[i].round(2),round(ht[i,0],3)) for i in np.flatnonzero(m)])
print("pop thr on shuf_TDscore: mean, median", b.shuf_TDscore[b.exp=="4box"].describe())
# PFD
def pf(u,kind):
    M=raw[u]; r=rsc.rate(M["c"],M["n"])[1:]
    if kind=="box": r=rsc.smooth(r,BOX)
    if kind=="gauss": r=rsc.smooth(r)
    return r.argmax(1), r
away=lambda x,y: np.abs((x-y+180)%360-180)
for g in ("WC-BD","BC-BD"):
    for kind in ("box","gauss","raw"):
        i=np.array([pf(u,kind)[0] for u in G[g]])
        for nm,ang in (("code grid",CENTRES),("6deg",np.arange(60)*6.)):
            d=(ang[i[:,1]]-ang[i[:,0]])%360
            print(g,kind,nm,round(rsc.circ_mean(d),2),[round(float(x),4) for x in rsc.v_test(d,180)],(away(d,180)<45).sum())
    p=of(g,"PFD"); d=(p[:,1]-p[:,0])%360
    print(g,"stored",rsc.circ_mean(d),rsc.v_test(d,180),(away(d,180)<45).sum(),sorted(d.round(2)))
# ties in boxcar peaks
for u in G["WC-BD"]:
    r=pf(u,"box")[1]
    for k in (0,1):
        s=np.sort(r[k]); 
        if s[-1]-s[-2]<1e-9: print("tie",u,k)
bx=[u for u,m in zip(cells["BD"],readings["boxcar scores (troughs both), deposited r"]["WC-BD"]) if m]
i=np.array([pf(u,"box")[0] for u in bx]); d=(CENTRES[i[:,1]]-CENTRES[i[:,0]])%360
print("boxcar selection",len(bx),rsc.circ_mean(d),rsc.v_test(d,180))
i=np.array([pf(u,"raw")[0] for u in bx]); d=(CENTRES[i[:,1]]-CENTRES[i[:,0]])%360
print("boxcar selection raw",len(bx),rsc.circ_mean(d),rsc.v_test(d,180))
# ISI
q=D[D.part=="b"]; n=q.isi_fdist.map(np.size)
def w(f,interp=False):
    f=f.ravel().astype(float); k=int(f.argmax()); h=f.max()/2
    ab=np.flatnonzero(f>=h); hi=k
    while hi<len(f)-1 and f[hi+1]>=h: hi+=1
    lo=k
    while lo>0 and f[lo-1]>=h: lo-=1
    return lo,hi,k,ab[0],ab[-1]
W=np.array([w(f) for f in q.isi_fdist]); x=q.isi_fwhmx.values
print("isi_fwhmx sample", list(zip(n[:12],x[:12])), "integers",(x==x.round()).mean(),"halves",(x*2==(x*2).round()).mean())
for m in (101,1001):
    s=(n==m).values
    print(m,"max fwhmx",x[s].max(),"min",x[s].min(),"n>50",(x[s]>50).sum(),"n>100",(x[s]>100).sum(), pd.Series(q.grp.values[s]).value_counts().to_dict(), pd.Series(x[s]).groupby(q.grp.values[s]).mean().to_dict())
    for nm,v in (("hi-lo bins",W[:,1]-W[:,0]),("hi-lo+1",W[:,1]-W[:,0]+1),("hi",W[:,1]),("last-first",W[:,4]-W[:,3]),("last",W[:,4]),("hi-k",W[:,1]-W[:,2]),("last-k",W[:,4]-W[:,2])):
        d=v[s]-x[s]; e=v[s]*.5-x[s]
        print("  ",nm,"bins: med|d|",np.median(abs(d)),"exact",(abs(d)<=1).mean().round(2),"| ms: med",np.median(abs(e)),"exact",(abs(e)<=.5).mean().round(2))
print(q.isi_dist.map(np.shape).value_counts(), q.isi_fdist.map(np.shape).value_counts())
for c in ("isi_half_width_1","isi_half_width_2","isi_half_width_3","isi_half_width_4"): print(c,q[c].head(8).tolist())
print(q[["isi_fwhmx"]].head(8).T, W[:8])
E2
cd $W && time ../zenv/bin/python x1.py
```

```
a 6 [('006.26042019.2.1', array([-0.052, -0.098, -0.027, -0.067]), array([0.77, 0.67, 0.41, 0.68]), np.float64(0.153)), ('006.26042019.6.1', array([-0.185,  0.097,  0.015,  0.01 ]), array([0.42, 0.38, 0.43, 0.3 ]), np.float64(0.14)), ('006.08052019.2.1', array([-0.171, -0.2  , -0.018, -0.076]), array([0.2 , 0.14, 0.17, 0.21]), np.float64(0.107)), ('006.14052019.2.1', array([-0.265, -0.29 , -0.281, -0.29 ]), array([0.64, 0.44, 0.72, 0.52]), np.float64(0.091)), ('027.08112019.4.1', array([-0.257, -0.223,  0.087, -0.222]), array([0.15, 0.17, 0.16, 0.18]), np.float64(0.175)), ('975.13122018.4.3', array([-0.063, -0.251, -0.257, -0.019]), array([0.28, 0.25, 0.2 , 0.16]), np.float64(0.12))]
b 6 [('006.26042019.2.1', array([-0.052, -0.098, -0.027, -0.067]), array([0.77, 0.67, 0.41, 0.68]), np.float64(0.153)), ('006.26042019.6.1', array([-0.185,  0.097,  0.015,  0.01 ]), array([0.42, 0.38, 0.43, 0.3 ]), np.float64(0.14)), ('006.08052019.2.1', array([-0.171, -0.2  , -0.018, -0.076]), array([0.2 , 0.14, 0.17, 0.21]), np.float64(0.107)), ('006.14052019.2.1', array([-0.265, -0.29 , -0.281, -0.29 ]), array([0.64, 0.44, 0.72, 0.52]), np.float64(0.091)), ('027.08112019.4.1', array([-0.257, -0.223,  0.087, -0.222]), array([0.15, 0.17, 0.16, 0.18]), np.float64(0.175)), ('975.13122018.4.3', array([-0.063, -0.251, -0.257, -0.019]), array([0.28, 0.25, 0.2 , 0.16]), np.float64(0.12))]
loose 10 [('006.22042019.6.1', array([ 0.057,  0.434,  0.14 , -0.035]), array([0.22, 0.2 , 0.29, 0.21]), np.float64(0.085)), ('006.26042019.2.1', array([-0.052, -0.098, -0.027, -0.067]), array([0.77, 0.67, 0.41, 0.68]), np.float64(0.153)), ('006.26042019.6.1', array([-0.185,  0.097,  0.015,  0.01 ]), array([0.42, 0.38, 0.43, 0.3 ]), np.float64(0.14)), ('006.05052019.7.1', array([ 0.286,  0.005,  0.095, -0.065]), array([0.26, 0.31, 0.32, 0.39]), np.float64(0.1)), ('006.08052019.2.1', array([-0.171, -0.2  , -0.018, -0.076]), array([0.2 , 0.14, 0.17, 0.21]), np.float64(0.107)), ('006.14052019.2.1', array([-0.2
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
W=$TMPDIR/dev; cat > $W/x2.py <<'E2'
from base import *
import base; globals().update({k:v for k,v in vars(base).items() if not k.startswith('__')})
q=D[D.part=="b"].set_index("uci"); n=q.isi_fdist.map(np.size)
lo,hi=q.isi_half_width_3.values.astype(float),q.isi_half_width_4.values.astype(float)
print("fwhmx == hw4-hw3:", np.abs(hi-lo-q.isi_fwhmx.values).max(), "| upper >50 by size", {m:int((hi[(n==m)]>50).sum()) for m in (101,1001)}, "max upper", {m:hi[(n==m)].max() for m in (101,1001)})
def cross(t,reach,window,step=.5):
    x=np.diff(t.ravel())*1000
    h=np.histogram(x,np.arange(-step/2,window+step,step))[0].astype(float)
    u=np.arange(-int(reach/step),int(reach/step)+1)*step/reach
    f=np.convolve(h,1-u**2)[len(u)//2:][:len(h)]
    k=int(f.argmax()); a=c=k
    while a>0 and f[a-1]>=f.max()/2: a-=1
    while c<len(f)-1 and f[c+1]>=f.max()/2: c+=1
    return a*step,c*step
for m in (101,1001):
    s=(n==m).values
    for window in (50,500):
        for reach in (5,5.5,6,6.7,13.4,13.5):
            z=np.array([cross(t,reach,window) for t in q.spike_times[s]])
            e=np.abs(z-np.c_[lo[s],hi[s]])
            print(m,"window",window,"reach",reach,"median |d| lower, upper",np.median(e,0),"both within 1 ms",(e.max(1)<=1).mean().round(3),"largest",e.max(0))
print(q.groupby("grp")[["isi_fwhmx"]].mean().T)
w=pd.Series({u:np.subtract(*cross(q.spike_times[u],13.4,500)[::-1]) for u in q.index}); print("one setting 13.4/500", w.groupby(q.grp).agg(["mean","sem"]))
E2
cat > $W/x3.py <<'E2'
from base import *
import base; globals().update({k:v for k,v in vars(base).items() if not k.startswith('__')})
Z=rsc.open_zip()
p=next(x for x in Z.namelist() if x.endswith("/mapHD.m") and "contest_v2_packed" in x)
print("\n".join(f"{i} {l}" for i,l in enumerate(Z.read(p).decode("latin-1").splitlines(),1)))
E2
cd $W; (../zenv/bin/python x2.py > x2.out 2>&1 & ../zenv/bin/python x3.py > x3.out 2>&1 & wait); cat x2.out x3.out
```

```
fwhmx == hw4-hw3: 0.0 | upper >50 by size {101: 51, 1001: 73} max upper {101: np.float64(320.5), 1001: np.float64(271.5)}
101 window 50 reach 5 median |d| lower, upper [0.5 5. ] both within 1 ms 0.425 largest [ 38.5 271. ]
101 window 50 reach 5.5 median |d| lower, upper [0.5  5.25] both within 1 ms 0.425 largest [ 38. 271.]
101 window 50 reach 6 median |d| lower, upper [0.5  5.25] both within 1 ms 0.358 largest [ 37.5 271. ]
101 window 50 reach 6.7 median |d| lower, upper [0.5 6.5] both within 1 ms 0.198 largest [ 36.5 270.5]
101 window 50 reach 13.4 median |d| lower, upper [ 1.5  10.25] both within 1 ms 0.019 largest [ 19.  270.5]
101 window 50 reach 13.5 median |d| lower, upper [ 1.5  10.25] both within 1 ms 0.019 largest [ 19.  270.5]
101 window 500 reach 5 median |d| lower, upper [0.5  0.75] both within 1 ms 0.594 largest [134.5 210. ]
101 window 500 reach 5.5 median |d| lower, upper [0.5 0.5] both within 1 ms 0.604 largest [130. 210.]
101 window 500 reach 6 median |d| lower, upper [0.5 1. ] both within 1 ms 0.509 largest [129.5 210. ]
101 window 500 reach 6.7 median |d| lower, upper [0.5 2. ] both within 1 ms 0.302 largest [130.  205.5]
101 window 500 reach 13.4 median |d| lower, upper [1.5 7.5] both within 1 ms 0.028 largest [126.5 187.5]
101 window 500 reach 13.5 median |d| lower, upper [1.5 7.5] both within 1 ms 0.028 largest [126.  187.5]
1001 window 50 reach 5 median |d| lower, upper [ 1.5 22. ] both within 1 ms 0.0 largest [ 27.5 221.5]
1001 window 50 reach 5.5 median |d| lower, upper [ 1.5 22. ] both within 1 ms 0.0 largest [ 28.  221.5]
1001 window 50 reach 6 median |d| lower, upper [ 1.5 22. ] both within 1 ms 0.0 largest [ 27.5 221.5]
1001 window 50 reach 6.7 median |d| lower, upper [ 1.5 21.5] both within 1 ms 0.0 largest [ 22.5 221.5]
1001 window 50 reach 13.4 median |d| lower, upper [ 0.5 21.5] both within 1 ms 0.243 largest [ 20. 222.]
1001 window 50 reach 13.5 median |d| lower, upper [ 0.5 21.5] both within 1 ms 0.243 largest [ 20. 222.]
1001 win
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
W=$TMPDIR/dev; cat > $W/x4.py <<'E2'
from base import *
import base; globals().update({k:v for k,v in vars(base).items() if not k.startswith('__')})
q=D[D.part=="b"].set_index("uci"); n=q.isi_fdist.map(np.size); s=(n==101).values
lo,hi=q.isi_half_width_3.values.astype(float)[s],q.isi_half_width_4.values.astype(float)[s]
T=[t.ravel() for t in q.spike_times[s]]; late=hi>50
def dens(t,reach,window,step=.5):
    x=np.diff(t)*1000; h=np.histogram(x,np.arange(-step/2,window+step,step))[0].astype(float)
    u=np.arange(-int(reach/step),int(reach/step)+1)*step/reach
    return np.convolve(h,1-u**2)[len(u)//2:][:len(h)]
def rule(f,r):
    k=int(f.argmax()); ab=f>=f.max()/2
    if r=="outer": i=np.flatnonzero(ab); return i[0]*.5,i[-1]*.5
    if r=="contig":
        a=c=k
        while a>0 and ab[a-1]: a-=1
        while c<len(f)-1 and ab[c+1]: c+=1
        return a*.5,c*.5
    if r=="first-last-right":   # contiguous left, outermost right
        i=np.flatnonzero(ab); return i[0]*.5, i[-1]*.5
print("late",late.sum(),"of",len(T))
for w in (100,200,500,1000):
  for reach in (5,5.5,6,13.4):
    F=[dens(t,reach,w) for t in T]
    for r in ("contig","outer"):
        z=np.array([rule(f,r) for f in F]); e=np.abs(z-np.c_[lo,hi]).max(1)
        print(w,reach,r,"within 1 ms: all",(e<=1).mean().round(2),"late",(e[late]<=1).mean().round(2),"within 10% of upper, late",(np.abs(z[late,1]-hi[late])<=.1*hi[late]).mean().round(2),"median late",np.median(e[late]))
E2
cat > $W/x5.py <<'E2'
from base import *
import base; globals().update({k:v for k,v in vars(base).items() if not k.startswith('__')})
rng=np.random.default_rng(zlib.crc32(b"zhang-2022/folded-headings"))
edge=np.r_[0,(CENTRES[1:]+CENTRES[:-1])/2,360]
for fold in (2,4):
    ins=[];dm=[]
    for u in ALL:
        for k in range(len(raw[u]["n"])):
            n,c=raw[u]["n"][k],raw[u]["c"][k]; bins=np.repeat(np.arange(60),c)
            a=edge[bins]+rng.random((100,len(bins)))*(edge[bins+1]-edge[bins])
            j=np.clip(np.round(((a*fold)%360-1)/(359/59)).astype(int),0,59)
            h=np.array([np.bincount(x,minlength=60) for x in j])
            r=rsc.smooth(rsc.rate(h,n)); v=np.abs((r*np.exp(1j*THETA)).sum(-1))/r.sum(-1)
            s=b.loc[u,f"compartment_r{fold}_{k+1}"]
            ins.append(v.min()<=s<=v.max()); dm.append(max(v.min()-s,s-v.max(),0))
    print(fold,len(ins),np.mean(ins),max(dm))
E2
cd $W; (time ../zenv/bin/python x4.py > x4.out 2>&1 & time ../zenv/bin/python x5.py > x5.out 2>&1 & wait); cat x4.out x5.out
```

```
real	0m15.691s
user	0m11.218s
sys	0m1.443s

real	0m22.496s
user	0m18.426s
sys	0m1.664s
late 51 of 106
100 5 contig within 1 ms: all 0.58 late 0.37 within 10% of upper, late 0.51 median late 9.0
100 5 outer within 1 ms: all 0.44 late 0.27 within 10% of upper, late 0.49 median late 10.0
100 5.5 contig within 1 ms: all 0.57 late 0.31 within 10% of upper, late 0.53 median late 6.5
100 5.5 outer within 1 ms: all 0.42 late 0.24 within 10% of upper, late 0.47 median late 9.5
100 6 contig within 1 ms: all 0.49 late 0.33 within 10% of upper, late 0.49 median late 9.5
100 6 outer within 1 ms: all 0.39 late 0.25 within 10% of upper, late 0.47 median late 9.5
100 13.4 contig within 1 ms: all 0.04 late 0.08 within 10% of upper, late 0.37 median late 11.0
100 13.4 outer within 1 ms: all 0.04 late 0.08 within 10% of upper, late 0.37 median late 12.0
200 5 contig within 1 ms: all 0.59 late 0.41 within 10% of upper, late 0.53 median late 3.5
200 5 outer within 1 ms: all 0.45 late 0.29 within 10% of upper, late 0.49 median late 14.5
200 5.5 contig within 1 ms: all 0.6 late 0.39 within 10% of upper, late 0.57 median late 3.5
200 5.5 outer within 1 ms: all 0.43 late 0.25 within 10% of upper, late 0.47 median late 15.5
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -rn -i "proposed" entries/*/README.md | cut -c1-260 | head -12; grep -n -i "credible\|hierarchy\|wrap" transcripts/zhang-2022/verifier-1-report.md | cut -c1-900; git status --short | head; grep -n "readme\|README" tools/entry.py tools/readme_row.py | head -20
python3 - <<'E'
import yaml
s=open('attempts/zhang-2022-01.yaml').read(); d=yaml.safe_load(s)
for w in (98,99,100,101,102,110):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
    class D(yaml.SafeDumper):
        def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
    o2=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=w)
    print(w,o==s,o2==s)
E
```

```
Sat Dec 26 07:22:15 UTC 2026
entries/brinke-2017/README.md:72:The outcomes above are those after the first verification round, which changed seven of them; the second round agreed with all of them, and no change of outcome is proposed. The record gives the verifier's reasons and the repli
entries/chantranupong-2023/README.md:20:The counts by claim are in the attempt record. After the second verification round a change to not reproduced was proposed
entries/cogno-2023/README.md:26:agreed with the one change proposed after the second: fig1-primary-frequency-below-0p1 is now not
entries/grosmark-2016/README.md:28:| More ripples in POST; coactivity preservation | Partially reproduced (2 claims; not reproduced still proposed for the first) |
entries/grosmark-2016/README.md:38:them. Two changes of outcome, to not reproduced, were proposed for a third verification round. It agreed with the one for the high-gain cells, which is now not reproduced; the one for more ripples in POST stays proposed, sinc
entries/guo-2017/README.md:38:reproduced was proposed, and the third verification round agreed with all nine, so they are now
entries/jercog-2019/README.md:17:| Preferred headings not explained by motion (Fig. 1f) | Reproduced (assumption); a change to blocked, methods underspecified, was proposed and not agreed by the verifier |
entries/lesica-2007/README.md:10:proposed after the second, and they are applied. The attempt record, with the reasons and the differences from the paper's method, is
entries/liao-2023/README.md:69:After the second verification two changes of outcome were proposed, and a third verification round
entries/liu-2024/README.md:15:| Behaviour GLMs explain 8 to 15% of variance (Figure 2e) | Not reproduced (a change to partially reproduced is proposed, not verified) |
entries/nagelhus-2023/README.md:16:attempt proposed one change, and the third round agreed with it: figs4-object-traces is now not
entries/neyhart-2026/README.md:35:| Deconvolved peak timing, dil
[... 24 more lines not kept]
```

**Agent**

The record round-trips exactly through a YAML dump, so I can edit it safely with a script. Now the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_nb.py <<'E2'
import json
P="entries/zhang-2022/reproduce_zhang_2022.ipynb"
raw=open(P).read(); nb=json.loads(raw)
rt=json.dumps(nb,indent=1,ensure_ascii=False)
print("roundtrip",rt==raw,rt+"\n"==raw)
C={c["id"]:c for c in nb["cells"]}
def sub(i,old,new):
    s="".join(C[i]["source"]); assert s.count(old)==1,(i,s.count(old),old[:60]); C[i]["source"]=s.replace(old,new).splitlines(True)
def add(i,txt):
    s="".join(C[i]["source"]).rstrip("\n")+"\n"+txt.strip("\n"); C[i]["source"]=s.splitlines(True)

# --- doubled and quadrupled lengths
add("c005",'''
# mapHD.m doubles each spike's heading before binning (lines 60 to 63 and 72 to 75); the recovered counts know a heading only to its bin.
rng = np.random.default_rng(zlib.crc32(b"zhang-2022/folded-headings"))
edges = np.r_[0, (CENTRES[1:] + CENTRES[:-1]) / 2, 360]
for fold, name in ((2, "r2"), (4, "r4")):
    gap = sorted(((abs(rsc.vector_length(v["c"][k], v["n"][k], fold) - b.loc[u, f"compartment_{name}_{k + 1}"]), u, k) for u, v in raw.items() for k in range(len(v["n"]))), reverse=True)[:20]
    inside = []
    for _, u, k in gap:
        n, i = raw[u]["n"][k], np.repeat(np.arange(60), raw[u]["c"][k])
        a = edges[i] + rng.random((1000, len(i))) * np.diff(edges)[i]                       # headings drawn anywhere inside their bins
        j = np.clip(np.round(((a * fold) % 360 - 1) / (359 / 59)).astype(int), 0, 59)
        r = rsc.smooth(rsc.rate(np.array([np.bincount(x, minlength=60) for x in j]), n))
        v = np.abs((r * np.exp(1j * THETA)).sum(-1)) / r.sum(-1)
        inside.append(v.min() <= b.loc[u, f"compartment_{name}_{k + 1}"] <= v.max())
    print(f"{name}: of the 20 curves with the largest difference, {sum(inside)} have the stored length within the range of 1000 draws of headings inside their bins")
''')
sub("depcode",'"HDTuning2 = hist", "HDTuning4 = hist"','"dualhd = psph*2", "dualhd2 = psph2*2", "HDTuning2 = hist", "HDTuning4 = hist"')

# --- BC-TD thresholds
sub("thrmd",'The rules compare single compartments with the cell\'s shuffle. The paper words it "not exceeding the shuffle control per cell" (Methods,\nSelection criteria), which fits the one deposited threshold per cell. A single compartment',
 'The rules compare single compartments with the cell\'s shuffle. For BC-BD cells the paper says "not exceeding the shuffle control per cell", which\nfits the one deposited threshold per cell. For BC-TD cells it says only "not exceeding the shuffle control" (both Methods, Selection criteria), so\nthe population threshold of the TD score, 0.15, is another reading, and it is run first below. A single compartment')
sub("thrcode",'def substitute_thresholds(seed):','''def bc_td(td, r1t, limit):
    """The BC-TD masks for one limit of the TD score: the criterion's (a) and (b), and the looser rule."""
    pas, low = r1t > 0.15, td <= limit
    return {"BC-TD (a)": (pas.sum(1) >= 3) & low.all(1), "BC-TD (b)": (pas.sum(1) >= 3) & (low | ~pas).all(1), "BC-TD (loose)": (pas & low).sum(1) >= 3}


population = bc_td(dep[3], dep[4], 0.15)
for r, m in population.items():
    print(f"population threshold 0.15 for the TD score, {r}: {int(m.sum())} cells; the same cells as with the threshold per cell: {bool((m == main[r]).all())}")


def substitute_thresholds(seed):''')
sub("thrres","With scaled thresholds,","With the population threshold of 0.15, BC-TD is the same six cells under (a) and (b), so every result on these cells is unchanged. The looser rule\ngives ten. With scaled thresholds,")
add("c015",'''print("with the population threshold of 0.15 for the TD score:", {r: f"{int(m.sum())}/67" for r, m in population.items()})''')
sub("c016","The subgroup is present and smaller than in the paper.","The population threshold of 0.15 for the TD score picks the same six cells. With the full wording of the Methods, boxcar scores and the vector length of spike headings, 11 (a) or 13 (b) cells are BC-TD (16.4 or 19.4%), above the accepted range. The subgroup is present, and its size depends on the measures.")
sub("c028","19 cells (28.4%) are.","19 cells (28.4%) are. The variants with boxcar scores give 14 to 24 cells under (b), below the accepted range.")

# --- hierarchy
sub("c039",'''    for f, z in (("camera", d), ("box", dbox)):''','''    row["door_r"] = [round(float(K.loc[(u, where[k])][f"compartment_r_{k + 2}"]), 2) for k in sorted(d)]
    row["door_directional"] = len(d) == 4 and sum(x > 0.15 for x in row["door_r"]) >= 3
    for f, z in (("camera", d), ("box", dbox)):''')
sub("c039",'''print("cells with the pattern in (a):"''','''    d_ = q.door_directional
    print(f"      relative to the box, only cells with r > 0.15 in at least 3 compartments of these trials, {int(d_.sum())} cells: (a) {int(q.pfd_box[d_].sum())}, (b) {int(q.cross_box[d_].sum())}")
q = h[(h.grp == "TD") & h.doors & (h.pfd_box.astype(bool) | h.cross_box.astype(bool))]
print("TD cells with the pattern in the door-closed trials:", [(r.uci, "(a)" * bool(r.pfd_box) + "(b)" * bool(r.cross_box), "each odour in its own trial" if r.same_odour_halves else "both odours in each trial", "r", r.door_r) for r in q.itertuples()])
print("cells with the pattern in (a):"''')

# --- WC-BD rotation
sub("c057",'''    return (p[:, 1] - p[:, 0]) % 360           # lemon to vanilla, clockwise
''','''    return (p[:, 1] - p[:, 0]) % 360           # lemon to vanilla, clockwise


def pfd_change_curve(group, w=None, angles=CENTRES):
    """The same from the largest peak of the rate curve smoothed with w (None for unsmoothed)."""
    f = [rsc.rate(raw[u]["c"], raw[u]["n"])[1:] for u in G[group]]
    k = np.array([(x if w is None else rsc.smooth(x, w)).argmax(1) for x in f])
    return (angles[k[:, 1]] - angles[k[:, 0]]) % 360
''')
sub("c057",'print(f"  from the preferred directions: mean','print(f"  from the stored preferred directions (unsmoothed curve): mean')
add("c057",'''e = pfd_change_curve("BC-BD", BOX)
print(f"  from the preferred directions of boxcar curves (M1): mean {rsc.circ_mean(e):.1f}, V = {rsc.v_test(e, 180)[0]:.2f}, p = {rsc.v_test(e, 180)[1]:.4f}")''')
C["c066"]["source"]='''NOMINAL = np.arange(60) * 6.0                 # bins of exactly 6 degrees, where the deposited code spaces their centres by 6.08
pfd_rows = [("boxcar curve (M1), the code's bin centres", pfd_change_curve("WC-BD", BOX)),
            ("boxcar curve (M1), bins numbered in steps of 6 degrees", pfd_change_curve("WC-BD", BOX, NOMINAL)),
            ("stored direction, the peak of the unsmoothed curve", pfd_change("WC-BD")),
            ("curve smoothed as in mapHD.m", pfd_change_curve("WC-BD", GAUSS))]
print("(a) change in preferred direction, 19 cells (paper 188, accepted 169.2 to 206.8; V = 6.54, p = 0.024)")
for name, d in pfd_rows:
    v, p = rsc.v_test(d, 180)
    m = rsc.circ_mean(d)
    print(f"  {name}: circular mean {m:.1f}, within tolerance {169.2 <= m <= 206.8}; V = {v:.2f}, p = {p:.4f}; within 45 degrees of 180: {int((away(d, 180) < 45).sum())}/{len(d)}")
    print("     changes", sorted(d.round(1).tolist()), "| within 45 degrees, by rat", by_rat(G["WC-BD"], away(d, 180) < 45))
G["WC-BD, boxcar scores"] = [u for u, m in zip(cells["BD"], readings["boxcar scores (troughs both), deposited r"]["WC-BD"]) if m]
e = pfd_change_curve("WC-BD, boxcar scores", BOX)
print(f"  boxcar curve (M1), the {len(e)} cells chosen with boxcar scores: circular mean {rsc.circ_mean(e):.1f}, V = {rsc.v_test(e, 180)[0]:.2f}, p = {rsc.v_test(e, 180)[1]:.4f}")
print("(b) cross-correlogram peaks:")
res = rotation_claim("WC-BD", 180, "fig4c-wc-bd-rotates-180")'''.splitlines(True)
C["c067"]["source"]='''**Result: reproduced as recorded before the second verification, a change to not reproduced proposed; on an assumption.** The criterion takes the largest peaks as M1 defines them, on the boxcar curve. The change between compartments then has a circular mean of 168.6 degrees, 0.6 below the accepted 169.2 to 206.8, while the V-test holds (V = 8.34, p = 0.0034) and the cross-correlogram differs from the substitute shuffle. By cross-correlogram peaks (b) the V-test is not significant (V = 3.11, p = 0.16) and the mean of 162.2 degrees is outside too, with seven of 19 cells peaking within 6 degrees of 0. A mean outside tolerance under both readings is "not reproduced otherwise".

The recorded outcome rests on the stored preferred directions, the peaks of the unsmoothed curve (mean 180.4 degrees, V = 8.52, p = 0.0028). That choice was not stated before, and it is the opposite of the one made for `fig6a-preferred-directions-uniform`.

The miss is small and depends on details. Numbering the same bins in steps of exactly 6 degrees gives 169.3, just inside, and the 21 cells chosen with boxcar scores give 173.0. The code's bin centres are used, as they are the directions the deposited curves were made with. For BC-BD cells the stored directions give V = 4.78 where the paper prints 4.76, and the boxcar ones 6.38, so the paper's own test may have used the unsmoothed curve.'''.splitlines(True)

# --- 1-box
sub("c071",'''    x = np.array([rsc.crosscorr(turned(u, "a", frame)''','''    o1, o2 = (pd.Series([K.compartment_r_1[(u, p)] if v == v else np.nan for u, p, v in zip(us, q, s)]) for q, s in ((["a"] * len(us), s1), ([final[u] for u in us], s2)))
    print(f"  stored measure inside the same outline, same cells: (a) {o1.median():.3f}, {o2.median():.3f}; (b) {o1[t.uni].median():.3f}, {o2[t.uni].median():.3f}")
    x = np.array([rsc.crosscorr(turned(u, "a", frame)''')
sub("c074","or 0.144 and 0.171 (a), all outside.","or 0.144 and 0.171 (a), all outside. These cover only the spikes inside the arena outline, a median of 82% of the trial, and the first baseline lacks two cells.")

# --- egocentric
sub("c097","The 1-box baselines alone (c) show no difference.","In the 1-box baselines alone (c) neither exceeds HD with the first-half distance rule, while with the whole-trial rule both do (TD p = 0.036, BD p = 0.022) and with the mean of the halves BD does (p = 0.019).")

# --- intervals
sub("c107","but those values were made with a longer window. That match shows only which column Table 3 was made from. It is not separate support for the claim, as the column mixes two settings over the groups.","which shows which column Table 3 was made from and is not separate support for the claim. How the column was made is not resolved. It is the distance between two stored crossings, and for 51 of the 106 cells whose stored density covers 50 ms the later crossing lies beyond 50 ms (cell `finding-isi-width`).")
add("c124",'''
lo, hi = q.isi_half_width_3.astype(float), q.isi_half_width_4.astype(float)
print("isi_fwhmx against isi_half_width_4 - isi_half_width_3, the stored half-maximum crossings: largest difference", (hi - lo - q.isi_fwhmx).abs().max())
for n in (101, 1001):
    print(f"{n} points: later crossing beyond 50 ms in {int((hi[size == n] > 50).sum())} of {int((size == n).sum())} cells, largest {hi[size == n].max()}; isi_fwhmx above 50 in {int((q.isi_fwhmx[size == n] > 50).sum())}")


def crossings(times, reach, window):
    """The two crossings of half of the maximum on either side of the peak, in ms."""
    h = np.histogram(np.diff(times.ravel()) * 1000, np.arange(-0.25, window + 0.5, 0.5))[0].astype(float)
    u = np.arange(-int(reach / 0.5), int(reach / 0.5) + 1) * 0.5 / reach
    f = np.convolve(h, 1 - u**2)[len(u) // 2:][:len(h)]
    i = j = int(f.argmax())
    while i > 0 and f[i - 1] >= f.max() / 2:
        i -= 1
    while j < len(f) - 1 and f[j + 1] >= f.max() / 2:
        j += 1
    return i * 0.5, j * 0.5


for n, reach in ((101, 5), (1001, 13.4)):
    s = q[size == n]
    for window in (50, 500):
        z = np.array([crossings(t, reach, window) for t in s.spike_times])
        d = np.abs(z - np.c_[lo[s.index], hi[s.index]]).max(1)
        late = (hi[s.index] > 50).values
        print(f"{n} points, both crossings recomputed in ms within 1 ms, kernel reaching {reach} ms, window {window} ms: later crossing up to 50 ms {(d[~late] <= 1).sum()}/{(~late).sum()}, beyond {(d[late] <= 1).sum()}/{late.sum()}")
''')
# --- arena
sub("c125",'''q = D[(D.exp == "4box") & D.part.isin(["a"]) & (D.compartment_dwell_1 > 0)]
print("cylinder trials, 4-box experiment: median", round((q.compartment_dwell_1 / q.duration).median(), 2))''','''q = D[(D.exp == "4box") & D.part.isin(["a"]) & (D.compartment_dwell_1 > 0)]
s = q.compartment_dwell_1 / q.duration
print("cylinder, first trial of the 4-box sessions:", len(q), "trials | median", round(s.median(), 3), "range", round(s.min(), 3), "to", round(s.max(), 3))''')
# --- summary
sub("c128","| fig4c-wc-bd-rotates-180 | Reproduced, assumed |","| fig4c-wc-bd-rotates-180 | Reproduced, assumed (a change to not reproduced is proposed) |")
sub("c128","Substitute thresholds per compartment change the BC-TD count from six to between five and nine.","Substitute thresholds per compartment change the BC-TD count from six to between five and nine. The population threshold of 0.15 leaves it at the same six cells.")
sub("c128","- Trial types are not labelled","- The recorded outcome of `fig4c-wc-bd-rotates-180` uses the stored preferred directions, from the unsmoothed curve, where the criterion asks for the boxcar curve. The proposed change follows the criterion.\n- Trial types are not labelled")
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); 
if raw.endswith("\n"): open(P,"a").write("\n")
E2
python3 $TMPDIR/dev/edit_nb.py && git diff --stat && time python tools/entry.py run entries/zhang-2022 2>&1 | tail -15
```

```
roundtrip False True
 entries/zhang-2022/reproduce_zhang_2022.ipynb | 135 +++++++++++++++++++++-----
 1 file changed, 109 insertions(+), 26 deletions(-)
Installed kernelspec registry-zhang-2022 in executed/zhang-2022/.venv/share/jupyter/kernels/registry-zhang-2022
pass  reproduce_zhang_2022.ipynb  (125 s)

real	2m9.612s
user	3m16.319s
sys	0m8.392s
```

**Agent**

The clean run passes. Here are the new outputs, before I finalise any text or numbers.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/zhang-2022/reproduce_zhang_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    if c.get('id') in ('c005','depcode','thrcode','c015','c039','c057','c066','c073','c076','c124','c125'):
        t=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs'])
        print('####',i,c['id']); print('\n'.join(l[:900] for l in t.splitlines() if 'box rotation in trials' not in l and not (c['id']=='depcode' and 'contest' in l)))
E
```

```
#### 5 c005
curves of the first box baseline 935 | without a unique whole-number solution 0
r recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0001 0.0004 0.0004] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.0004, '974.12052019.1.1', 3, 498), (0.0004, '976.30042019.2.1', 2, 675), (0.0004, '976.24042019.2.1', 1, 1231)]
r2 recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0069 0.0497 0.0931] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.0931, '006.15082019.6.1', 2, 113), (0.0771, '978.20062019.6.2', 1, 543), (0.0743, '006.18052019.6.3', 4, 218)]
r4 recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0121 0.0764 0.1412] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.1412, '978.20062019.4.1', 2, 89), (0.1048, '006.18052019.6.3', 4, 218), (0.1009, '006.05082019.7.1', 2, 85)]
BD and TD scores from the stored curves against the stored scores: median difference [0.0052 0.0039] largest [0.093 0.049]
r2: of the 20 curves with the largest difference, 18 have the stored length within the range of 1000 draws of headings inside their bins
r4: of the 20 curves with the largest difference, 18 have the stored length within the range of 1000 draws of headings inside their bins
#### 7 depcode
  mapHD.m:14: ai = linspace(0,359,config.hd_bins); % angles for binning
  mapHD.m:15: ai = ai + 1;
  mapHD.m:19: smoothkernel = gausswin(config.hd_boxcar);
  mapHD.m:47: HDTuning = hist(psph,ai)./rawdwellmap;
  mapHD.m:53: peakFR = max(HDTuning);
  mapHD.m:54: mxPFD = ai(HDTuning == peakFR);% cell's PFD
  mapHD.m:56: r = circ_r((ai*pi/180)',HDCurveSmooth',6*pi/180);% rayleigh vector length
  mapHD.m:57: width = 2*circ_std((ai*pi/180)',HDCurveSmooth',6*pi/180);
  mapHD.m:60: dualhd = psph*2;%double direction for each spike
  mapHD.m:63: HDTuning2 =
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E2'
import json,yaml,re
P="entries/zhang-2022/reproduce_zhang_2022.ipynb"
nb=json.load(open(P)); C={c["id"]:c for c in nb["cells"]}
def sub(i,old,new):
    s="".join(C[i]["source"]); assert s.count(old)==1,(i,s.count(old),old[:60]); C[i]["source"]=s.replace(old,new).splitlines(True)
sub("depcodemd","shift of k bins here.","shift of k bins here. It doubles or quadruples each spike's heading before binning. The recovered counts know a heading only to its 6 degree bin, which\nis enough to account for the difference between the recomputed and the stored `r2` and `r4` in 18 of the 20 worst curves of each (cell above).")
sub("c040","The first box baseline decides.","For TD cells the numbers are small. Four show the pattern under (a) or (b). Two of them have vector lengths above 0.15 in all four compartments, and both are from sessions where each odour had its own trial. The one from a session with both odours in each trial has vector lengths of 0.02 to 0.08, too weakly tuned for a preferred direction to mean much. The first box baseline decides.")
sub("c074","and the first baseline lacks two cells.","and the first baseline lacks two cells. The stored measure inside the same outline gives 0.121 and 0.127 (b), within tolerance, so the difference lies in the measure and not in the part of the trial.")
ISI="""`isi_fwhmx` is the distance between two stored half-maximum crossings (`isi_half_width_3` and `isi_half_width_4`), and nothing says which density they were taken from. The densities in `isi_fdist` come in two settings, unevenly over the cell groups and without a label. For 106 cells (58 TD, 48 HD) they cover 50 ms with a kernel reaching about 5 ms, and for 111 (9 TD, 48 BD, 54 HD) 500 ms with a kernel reaching about 13.4 ms. For 51 of the 106 cells the later crossing lies beyond the end of the stored density, at up to 320.5 ms, and only 21 of these are recovered within 1 ms from the spike times with that kernel over 500 ms. For 114 cells the width is longer than the 50 ms window the Methods give. How the column was made is not resolved."""
ARENA="In the open-arena trials the outline used for the `compartment_*` columns is smaller than the arena, so these columns cover a median of 82% of the trial (62 to 100%). In the cylinder, checked in the first trial of the 4-box sessions, they cover 99.6 to 100%."
s="".join(C["c128"]["source"]).split("\n")
for k,l in enumerate(s):
    if l.startswith("- `isi_fwhmx` and the densities"): s[k]="- "+ISI
    if l.startswith("- In the open-arena trials the outline"): s[k]="- "+ARENA
C["c128"]["source"]="\n".join(s).splitlines(True); assert ISI in "\n".join(s) and ARENA in "\n".join(s)
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")

P="entries/zhang-2022/README.md"; r=open(P).read()
a="(mean change in preferred direction 188 degrees). | Reproduced, assumed |"; assert r.count(a)==1
r=r.replace(a,"(mean change in preferred direction 188 degrees). | Reproduced, assumed (a change to not reproduced is proposed) |")
a="The reasons are in the attempt record,\n[`attempts/zhang-2022-01.yaml`](../../attempts/zhang-2022-01.yaml).\n"; assert r.count(a)==1
r=r.replace(a,a+"""
The second verification disagreed with one outcome, the rotation of the larger peak of WC-BD cells. With preferred directions
from the smoothed curve, as the criterion asks, the mean change is 168.6 degrees, just outside the accepted 169.2 to 206.8. The
recorded outcome used the deposited directions (180.4 degrees). A change to not reproduced is proposed and awaits a third round.
""")
open(P,"w").write(r)

A="attempts/zhang-2022-01.yaml"; d=yaml.safe_load(open(A)); O={o["claim"]:o for o in d["outcomes"]}
def n(c,old,new,f="notes"):
    assert O[c][f].count(old)==1,(c,O[c][f].count(old),old); O[c][f]=O[c][f].replace(old,new)
OLD="paper words the rule as 'not exceeding the shuffle control per cell' (Methods, Selection criteria) and the deposit has one threshold per cell."
TD="the deposit has one threshold per cell. For BC-TD cells the paper says only 'not exceeding the shuffle control' (Methods, Selection criteria), so the population threshold of 0.15 for the TD score is another reading. It was run and picks the same six cells under (a) and (b)."
BD="paper words the rule for BC-BD cells as 'not exceeding the shuffle control per cell' (Methods, Selection criteria) and the deposit has one threshold per cell."
cnt=0
for c,o in O.items():
    for k,v in enumerate(o.get("deviations",[])):
        if OLD in v:
            cnt+=1
            if c=="fig10c-tuning-width": new="deposit has one threshold per cell, and for BC-BD cells the paper words the rule as 'not exceeding the shuffle control per cell' (Methods, Selection criteria). For BC-TD cells it says only 'not exceeding the shuffle control', so the population threshold of 0.15 for the TD score is another reading. It was run and picks the same six cells under (a) and (b)."
            elif "bd" in c.split("-") and "td" not in c.split("-"): new=BD
            else: new=TD
            o["deviations"][k]=v.replace("the "+OLD, new if new.startswith("the ") else "the "+new)
print("threshold deviations",cnt)
n("fig2a-bc-td-share","both pick the same cells.","both pick the same cells. The population threshold of 0.15 for the TD score, which the paper's wording also allows, gives the same six. With the full wording of the Methods, boxcar scores and the vector length of spike headings, the count is 11 (a) or 13 (b), 16.4 or 19.4%, above the accepted range.")
n("fig2b-wc-td-share","Boxcar scores give 19 to 24 cells under (b),","The variants with boxcar scores give 14 to 24 cells under (b) (14 with spike headings as well),")
n("no-hierarchy-of-compartments","In HD cells the change therefore goes with the trial and not with the odour, and these trials cannot show a hierarchy by odour.","In HD cells the change therefore goes with the trial and not with the odour, and these trials cannot show a hierarchy by odour. This is shown for HD cells only. Four TD cells show the pattern under (a) or (b) relative to the box. One of them, under (a), is among the 14 from sessions with both odours in each trial, and its vector lengths of 0.02 to 0.08 point to weak tuning. Two have vector lengths above 0.15 in all four compartments (0.19 to 0.73), both in sessions where each odour had its own trial. Limiting the count to cells with a vector length above 0.15 in at least three compartments of these trials leaves 2 of 17 TD cells and 26 (a) or 27 (b) of 70 HD cells.")
DARK="Dark trials are not labelled. They are taken as the 16-minute box trials after the last box baseline (Methods, Electrophysiological recording procedures), as for fig3-td-kept-in-dark. This gives the paper's 28 and 25 cells"
O["fig3b-dark-weaker-tuning"]["deviations"].insert(0,DARK+", and five of the six printed statistics are matched, which supports it.")
O["fig3c-crosscorrelation-stable"]["deviations"].insert(0,DARK+".")
n("fig5b-bd-in-open-arena","all outside, so the match rests on the deposited measure.","all outside, so the match rests on the deposited measure. The spike headings cover only the part of the trial inside the arena outline, a median of 82%, and the first baseline lacks two cells, while the other medians are of whole trials. The deposited measure inside the same outline and for the same cells gives 0.121 and 0.127 (b) or 0.108 and 0.099 (a), so for (b) the difference lies in the measure and not in the part of the trial.")
n("fig7-single-trial-eb-md-over-hd","The 1-box baselines alone (c) show no difference.","In the 1-box baselines alone (c) neither exceeds HD with the first-half distance rule (p = 0.33 and 0.14). With the whole-trial rule both do (TD p = 0.036, BD p = 0.022), and with the mean of the halves BD does (p = 0.019; TD p = 0.061).")
n("fig4b-bc-bd-rotates-180","so the printed test seems to use preferred directions and the printed angle the cross-correlogram.","so the printed test seems to use preferred directions and the printed angle the cross-correlogram. These are the stored directions, from the unsmoothed curve. Those of the boxcar curve (M1) give V = 6.38, p = 0.0013, mean 157.7 degrees.")
n("fig10a-isi-latency","gives the printed means and F exactly, but those values were made with a longer window. That match shows only that the table was made from the column, and is not separate support.","gives the printed means and F exactly. That match shows only that the table was made from the column, and is not separate support. How the column was made is not resolved. It is the distance between two stored half-maximum crossings. For 51 of the 106 cells whose stored density covers 50 ms the later crossing lies beyond 50 ms, and 21 of these are recovered within 1 ms from the spike times over 500 ms. For the 111 cells with a 500 ms density, 96 are recovered within 1 ms when read in ms, so the unit there is ms and not a count of 0.5 ms bins.")
n("fig10a-isi-latency"," `isi_fwhmx` was made with two different smoothing settings (see the findings).","")
q=O["fig10a-isi-latency"]["deviations"]; assert q[1].startswith("Table 3's values are longer")
q[1]="Read in ms, as Table 3 prints them, the TD and BD means are longer than the 50 ms window of the Methods. The claims file already notes that the printed unit or window cannot both be right. Which density the authors measured is not known."
w=O["fig4c-wc-bd-rotates-180"]
w["notes"]="With the deposited preferred directions (a) the change between compartments has a circular mean of 180.4 degrees (V = 8.52, p = 0.0028), inside the accepted 169.2 to 206.8, and the cross-correlogram differs from the substitute shuffle. The recorded outcome rests on this. Those directions are the peaks of the unsmoothed curve, and the criterion asks for the largest peaks of M1, the boxcar curve. With these the mean is 168.6 degrees, 0.6 below the range (V = 8.34, p = 0.0034). By cross-correlogram peaks (b) the V-test is not significant (V = 3.11, p = 0.16) and the mean, 162.2 degrees, is outside too, with seven of 19 cells peaking within 6 degrees of 0. By the criterion as written the claim is then not reproduced, and that change is proposed. The result is close to the limit. The same bins numbered in steps of exactly 6 degrees give 169.3, just inside, the curve smoothed as in the deposited code gives 165.1, and the 21 cells chosen with boxcar scores give 173.0. The paper prints V = 6.54, p = 0.024 for 22 cells. The mean cross-correlogram has peaks of nearly equal height at 0 and 180 degrees (0.56 and 0.55), so for a twofold pattern reading (b) is close to a tie. With the deposited directions eight of the 19 changes are more than 45 degrees from 180, and with the boxcar ones five. Open for the paper's authors, is the change in preferred direction taken from the smoothed or the unsmoothed curve?"
w["notes"]=w["notes"].replace("Open for the paper's authors, is","Open for the paper's authors: is")
w["deviations"][0]="The angle per cell is reading (a) or (b) of the criterion. (a) holds with the deposited directions and (b) does not. (a) is used because the claim is about the change in preferred direction."
w["deviations"].insert(1,"The recorded outcome takes the deposited preferred directions, the peaks of the unsmoothed curve (mapHD.m, line 54), where Methods (HD polar plot) and M1 take the peak of the boxcar curve. Assumed without being stated until the second verification. The proposed outcome follows M1, as fig6a-preferred-directions-uniform does.")
w["deviations"].insert(2,"Directions from the boxcar curve are given at the bin centres of the deposited code (60 centres from 1 to 360 degrees, 6.08 degrees apart), with which the curves were made. Bins of exactly 6 degrees are shown as a variant and move the mean from 168.6 to 169.3, across the limit of 169.2.")
w["proposed"]={"outcome":"not_reproduced","reason":"The criterion takes the difference of the preferred directions as the largest peaks of M1, the boxcar-smoothed curve. With these the circular mean over the 19 cells is 168.6 degrees, below the accepted 169.2 to 206.8, though the V-test (V = 8.34, p = 0.0034) and the KS test hold. Reading (b) fails its V-test (p = 0.16) and its mean of 162.2 degrees is outside as well. The criterion asks for the mean within tolerance even for a partial result, so as written it gives not reproduced. The recorded outcome used the deposited directions, from the unsmoothed curve (180.4 degrees), a choice that was not stated and is the opposite of the one made for fig6a. Three results speak for the recorded outcome and are shown in the notebook. The miss is 0.6 degrees, numbering the bins in steps of exactly 6 degrees gives 169.3, and for BC-BD cells the paper's printed V of 4.76 is matched by the deposited directions (4.78) and not by the boxcar ones (6.38). They do not change what the criterion asks. The analysis is in the cell claim:fig4c-wc-bd-rotates-180."}
# key order: keep `proposed` last
F=d["findings"]
def f(i,start): assert F[i]["statement"].startswith(start),(i,F[i]["statement"][:60]); return F[i]
f(3,"`isi_fwhmx`")["statement"]=ISI+" If the widths follow the two settings, which is not shown, a comparison of the groups by this column mixes the settings with the effect."
f(4,"In the open-arena")["statement"]=ARENA
f(7,"The deposited code (mapHD.m)")["statement"]+=" The cell shows the counts; the lines of the code are in the cell tagged deposited-code."
f(8,"Table 3's burst index")["statement"]=F[8]["statement"].replace("the interval widths of 88 and 90 ms are longer","the interval widths of 88 and 90 ms, read in ms, are longer")+" The burst index is in the cell named here, the interval widths in claim:fig10a-isi-latency."
f(10,"Two F values")["statement"]+=" The tuning width is in the cell named here, the burst index in claim:fig10a-burst-index."
g=f(11,"Question for the paper's authors on the subgroups"); a="Which shuffle was used for single compartments?"; assert a in g["statement"]
g["statement"]=g["statement"].replace(a,"Which shuffle was used for single compartments, and is the limit of the TD score for BC-TD cells the cell's own or the population threshold? (Both give the same six cells here.)")
F.append({"kind":"methods_unavailable","about":"paper","statement":"Question for the paper's authors on the change in preferred direction of WC-BD cells (Results; Figure 4C). Is it taken from the peak of the smoothed curve, as Methods (HD polar plot) say, or of the unsmoothed curve, as in the deposited code and the deposited directions? The mean change is 168.6 degrees with the first and 180.4 with the second, and the paper gives 188. For BC-BD cells the printed V of 4.76 is close to the second (4.78) and not to the first (6.38).","notebook":"reproduce_zhang_2022.ipynb","output":"claim:fig4c-wc-bd-rotates-180"})
V=d["verifications"]; r1={x["claim"]:x for x in V[0]["results"]}
a="a corrected vector length helper (problem 10, a heading bin that wrapped to the wrong end, used only in variants)"; assert a in V[0]["reviewed"]
V[0]["reviewed"]=V[0]["reviewed"].replace(a,"a corrected vector length helper (problem 10, a difference between recomputed and stored lengths; the author traced it to a heading bin that wrapped to the wrong end, used only in variants)")
x=r1["no-hierarchy-of-compartments"]; a="The reading should be rerun relative to the box"; assert a in x["reason"]
x["reason"]=x["reason"].replace(a,"The result is not credible: 37 or 38 of 71 HD cells appear hierarchical, against 0 of 75 in the baseline. The 3 TD cells found this way are equally uninterpretable. "+a)
G="I agree with 40 of the 41 outcomes."
R={
"fig2a-bc-td-share":("I agree with this outcome, changed after round 1: 6/67 = 9.0% under both readings (cell 20). The whole-box threshold for BC-TD is justified by quoting the paper as \"not exceeding the shuffle control per cell\". The paper uses \"per cell\" for BC-BD only. For BC-TD it says \"not exceeding the shuffle control\". The population threshold of 0.15 is therefore another possible reading, and it was not run. The notes and cell 21 do not say that the full Methods wording gives 11 (a) or 13 (b) cells, which is above the accepted range (cell 20). The outcome is the same either way.","The population threshold was run. It picks the same six cells under (a) and (b), so the share and every claim that uses the subgroup are unchanged (the looser rule gives ten). The quotation is corrected in every deviation that used it, and the 11 and 13 cells of the full Methods wording are in the notes and the result text."),
"fig2a-bc-td-single-compartments":("I agree with this outcome, changed after round 1: TD scores differ from zero in vanilla 1 (p = 0.0068) and lemon 1 (p = 0.039), and the criterion requires no difference even for a partial result (cell 23).","No change in the result. The population threshold gives the same six cells."),
"td-unclassified-share":("I agree with this outcome, changed after round 1: 33/67 = 49.3% (cell 41).","No change in the result. The population threshold gives the same BC-TD cells."),
"fig10c-tuning-width":("I agree with this outcome, changed after round 1: BC-TD against HD p = 0.21 (cell 120).","No change in the result. The population threshold gives the same BC-TD cells."),
"fig2a-bc-td-rotates-90":(G+" BC-TD subgroup: the population-threshold reading is untested. It could change the share and the claims that use the subgroup.","The population threshold gives the same six cells, so the result is unchanged."),
"bc-td-not-bidirectional":(G+" BC-TD subgroup: the population-threshold reading is untested. It could change the share and the claims that use the subgroup.","The population threshold gives the same six cells, so the result is unchanged."),
"fig2b-wc-td-share":(G+" The notes' \"Boxcar scores give 19 to 24 cells under (b)\" is not supported. The set with boxcar scores and spike headings gives 14 (cell 32).","The notes and the result text now give 14 to 24."),
"no-hierarchy-of-compartments":(G+" Letting the first box baseline decide is reasonable and is disclosed. My confidence stays low. The explanation that direction changes with the trial is shown for HD cells only. One TD cell shows the pattern under (a) in sessions with both odours in each trial (1 of 14, cell 44). The door-closed counts have no filter for directional cells, so this may be weak tuning. The record should mention it.","The TD cells with the pattern are now printed with their vector lengths, and the door-closed counts are also given for directional cells only. The cell in question has vector lengths of 0.02 to 0.08, and the two directional TD cells with the pattern are from sessions where each odour had its own trial. The notes and the result text say so, and that the explanation is shown for HD cells only. The statement that the door-closed result was not credible is added to the round 1 reason."),
"fig3b-dark-weaker-tuning":(G+" It depends on the inferred dark trials, which fig3-td-kept-in-dark lists as a deviation, and does not list it. The match with the paper's 28 and 25 cells, and with five of the six printed statistics, supports the inference.","The deviation is listed."),
"fig3c-crosscorrelation-stable":(G+" It depends on the inferred dark trials, which fig3-td-kept-in-dark lists as a deviation, and does not list it. The match with the paper's 28 and 25 cells, and with five of the six printed statistics, supports the inference.","The deviation is listed."),
"fig4c-wc-bd-rotates-180":("Reading (a) of the criterion is the difference of preferred directions \"(largest peaks, M1)\". M1 takes the peak of the boxcar-smoothed curve. The outcome uses the stored directions, which come from the unsmoothed curve: 180.4°, V = 8.52, p = 0.0028. Cell 71 also prints the M1 version: mean 168.6°, V = 8.34, p = 0.0034. The accepted range is 169.2 to 206.8, so the mean misses by 0.6°. Reading (b) fails its V-test (p = 0.16), and its mean of 162.2° is also outside the range. By the criterion as written this is \"not reproduced otherwise\". The miss is very small, and the V-test and KS test hold. Neither cell 72 nor the record mentions the 168.6° result or states the choice of stored directions as an assumption. fig6a makes the opposite choice. I agreed with this outcome in round 1 and missed the point. The notes' \"Seven of the 19 changes in (a) are more than 45 degrees from 180\" should be eight.","The verifier is right that the criterion names M1. As no outcome may change in this round, the recorded one is kept and a change to not reproduced is proposed. The notebook now leads with the M1 directions and shows the deposited ones, the curve smoothed as in the code, bins of exactly 6 degrees (169.3, just inside) and the cells chosen with boxcar scores (173.0). The choice of deposited directions is stated as an assumption, the count is corrected to eight, and a question to the paper's authors is added."),
"fig5b-bd-in-open-arena":(G+" The spike-heading medians cover only spikes inside the arena outline, a median of 82% of the trial. The first baseline lacks two cells (cells 76, 78, 131). The stored medians beside them are whole-trial values.","The notes and the result text say so. The stored measure inside the same outline was added (0.121 and 0.127 over the passing cells, within tolerance)."),
"fig5c-md-in-cylinder":(G+" The record is right that I was wrong about rat 911's cell. Without it, both medians are within tolerance (0.159 and 0.167, cell 81).","No change."),
"fig6b-dwell-times-uniform":(G+" The claims file does not name the reference frame as open for fig6b, a gap and not a misreading.","No change. The frame stays a stated assumption and a question for the paper's authors."),
"fig7-single-trial-eb-md-over-hd":(G+" \"The 1-box baselines alone (c) show no difference\" holds only for the first-half distance rule. With the whole-trial rule, TD (p = 0.036) and BD (p = 0.022) both exceed HD. With the mean of halves, BD does (p = 0.019) (cell 101).","The notes and the result text now give (c) for all three rules."),
"fig10a-isi-latency":(G+" The sentence \"those values were made with a longer window\" is not supported. Cell 130 shows that 58 of 67 TD and 48 of 102 HD cells have a density covering only 50 ms. If those 58 TD widths were at most 50 ms, a mean of 88.17 would need a standard deviation of at least 97.6. The printed standard error of 7.277 implies 59.6. Many of these cells therefore hold values above 50 without a longer stored window. The unit or the source of isi_fwhmx is unresolved. A width counted in 0.5 ms bins is one possibility, which I did not test. The outcome does not change.","The sentences are withdrawn. The notebook now shows that the column is the distance between two stored crossings, and that for 51 of the 106 cells with a 50 ms density the later crossing lies beyond 50 ms. Recomputed from the spike times in ms, both crossings are recovered for 96 of the 111 cells with a 500 ms density, which speaks against a count of bins, and for 21 of the 51. The record says that the source of the column is unresolved, and the finding is reworded. Outcome unchanged."),
"fig10a-burst-index":(G+" The burst_index finding comes closest to critical, because nothing in the files says that it uses 12 ms. major is right: the spike times expose the difference, and HD cells remain the highest at 6 ms (cells 114 and 129).","No change."),
}
res=[]
for o in d["outcomes"]:
    c=o["claim"]; e=c!="fig4c-wc-bd-rotates-180"
    rs,rp=R.get(c,(G,"No change."))
    res.append({"claim":c,"agrees":e,"outcome":o["outcome"] if e else "not_reproduced","reason":rs,"response":rp})
assert not set(R)-{o["claim"] for o in d["outcomes"]}
V.append({"date":"2026-12-26","kind":"agent","by":V[0]["by"],
"reviewed":"Round 2. The full executed notebook with its conclusions, the attempt record, the README and the claims file, without a re-run. The verifier agreed with 40 of the 41 outcomes and gave single reasons only where it had a point; for the others the reason quotes its overall statement. No finding was rated critical and it would raise none, so there is no review of a finding to record. It agreed with the four major and three minor ratings and asked for the isi_fwhmx finding to be reworded, which was done, along with the cells named by three findings and the sentence on the cylinder outline. It noted that the doubled and quadrupled vector lengths still differed from the stored ones, unexplained. The deposited code doubles each heading before binning, and headings drawn inside their bins account for 18 of the 20 largest differences of each. It found no misreading of the paper in the claims file, so no question was put to a reader. Its report is transcripts/zhang-2022/verifier-2-report.md.",
"results":res})
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
open(A,"w").write(yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
t=open(A).read()+open("entries/zhang-2022/README.md").read()+open("entries/zhang-2022/reproduce_zhang_2022.ipynb").read()
print("em dash",t.count("—"),"rather",len(re.findall(r"\brather\b",t)))
E2
python3 $TMPDIR/dev/edit2.py && git diff --stat && python tools/entry.py all entries/zhang-2022 2>&1 | tail -15
```

```
threshold deviations 11
em dash 0 rather 0
 attempts/zhang-2022-01.yaml                   | 576 +++++++++++++++++++++-----
 entries/zhang-2022/README.md                  |   6 +-
 entries/zhang-2022/reproduce_zhang_2022.ipynb | 144 +++++--
 3 files changed, 588 insertions(+), 138 deletions(-)
Installed kernelspec registry-zhang-2022 in executed/zhang-2022/.venv/share/jupyter/kernels/registry-zhang-2022
0 error(s)
pass  reproduce_zhang_2022.ipynb  (126 s)
```

**Agent calls Bash**

```bash
date -u; git status --short | grep -v '^??'; git status --short | grep '^??' | grep -i -E "zhang|executed"
python3 - <<'E'
import yaml,json,subprocess
d=yaml.safe_load(open('attempts/zhang-2022-01.yaml')); old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/zhang-2022-01.yaml']))
O={o['claim']:o for o in d['outcomes']}; Q={o['claim']:o for o in old['outcomes']}
print("outcome changes",[c for c in O if O[c]['outcome']!=Q[c]['outcome']],"proposed",[c for c in O if 'proposed' in O[c]],"measured changes",[c for c in O if O[c].get('measured')!=Q[c].get('measured')])
for c in ('fig2a-bc-td-share','fig4b-bc-bd-share','fig10c-tuning-width'): print(c,[x for x in O[c]['deviations'] if x.startswith('Single')],'\n')
print(len(old['findings']),len(d['findings']),[i+1 for i,(a,b) in enumerate(zip(old['findings'],d['findings'])) if a['kind']!=b['kind'] or a.get('severity')!=b.get('severity')])
v=d['verifications'][1]['results']; print(len(v),sum(x['agrees'] for x in v))
nb=json.load(open('executed/zhang-2022/reproduce_zhang_2022.ipynb')); C={c['id']:c for c in nb['cells']}
out=lambda i:''.join(''.join(o.get('text','')) for o in C[i]['outputs'])
for i,ss in {'c066':['168.6','169.3','180.4','165.1','173.0','162.2','V = 8.34, p = 0.0034'],'c057':['V = 6.38, p = 0.0013','157.7','4.78'],'c073':['0.121, 0.127','0.108, 0.099'],'c124':['51 of 106','320.5','21/51','38/38','58/73'],'c125':['0.996 to 1.0'],'thrcode':['(a): 6 cells','(b): 6 cells','(loose): 10'],'c096':['p = 0.33','p = 0.14','p = 0.036','p = 0.022','p = 0.019','p = 0.061'],'c039':['17 cells: (a) 2, (b) 2','70 cells: (a) 26, (b) 27','[0.06, 0.05, 0.02, 0.08]','[0.19, 0.22'],'c005':['r2: of the 20 curves with the largest difference, 18','r4: of the 20 curves with the largest difference, 18']}.items():
    print(i,[s for s in ss if s not in out(i)] or 'ok')
E
git diff entries/zhang-2022/README.md | grep '^[+-]'
```

```
Sat Dec 26 07:29:17 UTC 2026
 M attempts/zhang-2022-01.yaml
 M entries/zhang-2022/README.md
 M entries/zhang-2022/reproduce_zhang_2022.ipynb
outcome changes [] proposed ['fig4c-wc-bd-rotates-180'] measured changes []
fig2a-bc-td-share ["Single-compartment shuffles are not deposited, so the deposited whole-box 95% thresholds stand in for them where a rule compares a single compartment with its shuffle. Assumed, because the deposit has one threshold per cell. For BC-TD cells the paper says only 'not exceeding the shuffle control' (Methods, Selection criteria), so the population threshold of 0.15 for the TD score is another reading. It was run and picks the same six cells under (a) and (b). Substitute thresholds per compartment, scaled to the deposited ones, give 5 or 6 BC-TD and 8 or 9 BC-BD cells over five seeds; unscaled they give 7 to 9 and 11 to 13."] 

fig4b-bc-bd-share ["Single-compartment shuffles are not deposited, so the deposited whole-box 95% thresholds stand in for them where a rule compares a single compartment with its shuffle. Assumed, because the paper words the rule for BC-BD cells as 'not exceeding the shuffle control per cell' (Methods, Selection criteria) and the deposit has one threshold per cell. Substitute thresholds per compartment, scaled to the deposited ones, give 5 or 6 BC-TD and 8 or 9 BC-BD cells over five seeds; unscaled they give 7 to 9 and 11 to 13."] 

fig10c-tuning-width ["Single-compartment shuffles are not deposited, so the deposited whole-box 95% thresholds stand in for them where a rule compares a single compartment with its shuffle. Assumed, because the deposit has one threshold per cell, and for BC-BD cells the paper words the rule as 'not exceeding the shuffle control per cell' (Methods, Selection criteria). For BC-TD cells it says only 'not exceeding the shuffle control', so the population threshold of 0.15 for the TD score is another reading. It was run and picks the same six cells under (a) and (b). Substitute thresholds pe
[... 20 more lines not kept]
```

**Agent**

The round-2 revision of `zhang-2022-01` is finished. No recorded outcome changed; I propose one change for a third verification round. `python tools/entry.py all entries/zhang-2022` passes with 0 errors, and the conclusions I edited match the new outputs. Nothing is committed.

## Outcomes
The verifier agreed with 40 of the 41 outcomes. The exception is `fig4c-wc-bd-rotates-180`, recorded as reproduced, and **I propose changing it to not reproduced**.

- **Why:** the criterion takes preferred directions from the smoothed curve. That gives a mean change of 168.6°, just below the accepted 169.2 to 206.8°. The recorded outcome used the deposited, unsmoothed directions (180.4°) without saying so.
- **How close it is:** numbering the same bins in exact 6° steps gives 169.3°, just inside the range. For the related BC-BD cells, the paper's own statistic matches the unsmoothed directions. Both points are in the proposal for the third round to weigh.

## Added
- **BC-TD threshold:** the untested population threshold (0.15) picks the same six cells, so no claim that uses them changes.
- **`isi_fwhmx`:** I withdrew the "longer window" explanation. The column is the distance between two stored crossings, and for 51 of the 106 cells with a 50 ms density the later crossing lies beyond 50 ms. How the column was made is still unresolved.
- **Compartment hierarchy:** the one TD cell showing the pattern with both odours in each trial is weakly tuned (vector lengths 0.02 to 0.08).
- **Figure 5B:** the arena outline does not explain why the spike-heading medians miss. The deposited measure inside the same outline is within tolerance.
- **Doubled and quadrupled vector lengths:** binning headings before multiplying them accounts for 18 of the 20 largest differences in each.

## Corrected
- I fixed all five unsupported statements, the misapplied "per cell" quotation, the missing dark-trial deviations for Figures 3B and 3C, and the cell pointers in three findings.
- Two round-1 details now follow the verifier's account.
- I added one finding, a question for the paper's authors about which curve the preferred directions come from.

## Not done
- **Questions file:** I made none, because the verifier found no misreading of the paper in the claims file.
- **Review of critical findings:** there is none to record, because no finding is rated critical.
- **Running time in the README:** I left "about two minutes" as it is. The last run took 126 s, but the notebook does not print its running time.

## End of run

30 turns, 11 minutes, $3.40 at API prices, result: success.
