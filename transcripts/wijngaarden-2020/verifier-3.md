# wijngaarden-2020 · verifier-3 · run 51870998681

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; python3 - <<'E'
import json,glob
for f in glob.glob('*.json')+glob.glob('*.y*ml'):
    print(f, open(f).read()[:600])
E
```

**Agent calls Bash**

```bash
cat round-2-report.md
```

```
.:
total 520
drwxr-xr-x 6 runner runner    4096 Dec 26 00:42 .
drwxr-xr-x 8 runner runner    4096 Dec 26 00:42 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 00:29 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 00:29 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 26 00:42 .claude
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env.development
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env.local
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env.production
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env.test
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .env.test.local
drwx------ 2 runner runner    4096 Dec 26 00:42 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 00:29 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 00:29 .github
-rw-r--r-- 1 runner runner       0 Dec 26 00:42 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 00:29 .idea
[... 79 more lines not kept]
```

```
## Verification, round 2: doi:10.7554/elife.59816 (Dryad 8cz8w9gnj, version 89894)

The claims file has 71 claims. The attempt record has 71 outcomes with matching ids: 11 tested and 60 blocked (43 data missing, 17 metadata insufficient). I read the printed outputs and the paper. I did not open the data or re-run the notebook. Cell numbers are indices in the round-2 notebook.

### 1. Outcomes

| Claim | Stated | Agree? | Basis |
|---|---|---|---|
| fig1e-border-cell-fraction | partially reproduced, assumed | Yes, conditionally | Cell 17: 8.70% (a) and 8.31% (b), with both counts too high. The seven-day assumption decides it (1A). |
| figs1-2d-emd-independent-of-rate | reproduced | Yes | Cell 20: r = 0.029, p = 0.488. Every border-cell variant has p > 0.28. |
| figs1-2e-emd-against-distance | partially reproduced | Yes | Cell 23: 0.273 and 0.215, outside 0.153 to 0.187. |
| figs1-2c-border-score-misses-cells | reproduced | Yes | Cell 26: 41.8% either, 26.3% both. The highest reading run is 48.9%. |
| fig1g-rate-not-different | reproduced, assumed | **No** | Cell 29: p = 0.065 under (a) and 0.003 under (b). The Methods favour (b) (1B). |
| fig1h-spatial-correlation-higher | partially reproduced | Yes | Cell 32: 0.519 is within tolerance and 0.192 is not. p = 3.5e-150. |
| figs4-1a-egocentric-fraction | reproduced | Yes | Cell 35: 39.4%, and 37.9 to 40.7% over the seven-day readings. |
| figs4-1a-tuned-cells-with-distance | not reproduced | Yes | Cell 38: 23.2 and 23.6%, with 1008 and 993 cells. |
| fig4j-distance-tuning | reproduced | Yes | Cell 41: all maps and both distance steps meet the criterion. |
| fig4i-hemispheric-bias | partially reproduced, assumed | **No, as argued** | Cell 44: the literal criterion fails on the adopted map, and the adopted axis is poorly supported (1C). |
| fig4g-border-cells-keep-direction | reproduced, assumed | Yes, conditionally | Cell 47: p = 0.077 against alpha 0.013. The session assumption is stated and reasonable. The test is weak
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,json
r=yaml.safe_load(open('wijngaarden-2020-01.yaml'))
c=yaml.safe_load(open('wijngaarden-2020.yaml'))
print(r.keys(),c.keys())
cl={x['id']:x for x in c['claims']}
for o in r['outcomes']:
    if 'proposed' in o:
        print('=====',yaml.dump(o,width=150,sort_keys=False)); print('--CLAIM',yaml.dump(cl[o['claim']],width=150,sort_keys=False))
print([ (o['claim'],o['outcome']) for o in r['outcomes'] if o['outcome']!='blocked'])
E
cat README.md
```

```
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications']) dict_keys(['schema_version', 'paper', 'claims', 'checks'])
===== claim: fig4i-hemispheric-bias
outcome: partially_reproduced
assumed: true
notebook: reproduce_wijngaarden_2020.ipynb
output: claim:fig4i-hemispheric-bias
measured:
- -154
- 41
notes: What does not depend on the axis of the boundary maps holds under the adopted reading of the seven days without a spatialCorr. Both hemispheres are
  non-uniform (mean of the regular maps, left z = 5.53, p = 0.0037, n = 66; right z = 39.2, p = 8e-19, n = 168) and they differ (Kuiper k = 5838, p = 9.8e-11;
  0.0001 by permutation under all five seeds), with means 165 degrees apart (paper 155). With these days left out the hemispheres do not differ on the last
  map (Kuiper p = 0.13, left Rayleigh p = 0.51). Which angle a row stands for is not documented, and the means and the contralateral share depend on it.
  With row 8 straight ahead, assumed so far, the means are -154 and 41 degrees and the left has 33 of 66 cells on the contralateral side, 23 on the other
  and 10 on the midline. Exactly half is not "more than half", so the criterion as written gives not reproduced on the mean and last maps and partially
  reproduced on the first. The recorded outcome rested on splitting the midline cells evenly (58%), which the criterion does not provide for. With both
  recordings of the seven days regular the mean and first maps meet every part of the criterion and the last does not. With row 12 ahead and angles reversed
  the means are -116 and 49 degrees with 59 and 67% contralateral, reproduced on the mean and first maps and partially on the last. The Methods ("shifted
  by 90 degrees to align the front of the animal with the 'north' part in border maps") support row 12 as ahead if rows start at -180, or row 4 if they
  start at 0, and do not give the sense of the angles. With row 12 as stored the bias 
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('reproduce_wijngaarden_2020.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    print(f'##### {i} {c["cell_type"]} len {len(s)} :: {s[:90]!r}')
E
cat rsc_border.py; ls paper; ls -la paper
```

```
##### 0 markdown len 5054 :: '# van Wijngaarden, Babl & Ito (2020): border cells in rat retrosplenial cortex\n\nPaper: "En'
##### 1 code len 837 :: 'import hashlib\nimport warnings\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport p'
##### 2 markdown len 397 :: '## Data check\n\nOne row per neuron. A day has 2 to 5 recordings; the arrays of a rat are pa'
##### 3 code len 1989 :: 'rows = []\nfor rat, d in data.items():\n    days = np.unique(d["day"])\n    pairs = [rb.regul'
##### 4 markdown len 1689 :: '### Which recordings are regular on the seven days without a `spatialCorr`\n\nThe archive de'
##### 5 code len 1849 :: 'two = {(r, int(u)): d["spatialCorr"][d["day"] == u, 0] for r, d in data.items() for u in n'
##### 6 markdown len 61 :: '### Problems in the files\n\nEach cell below shows one problem.'
##### 7 code len 1089 :: 'fig1 = T.groupby("rat").size()\nprint("neurons in the file:", len(T), " in the paper: 5415 '
##### 8 code len 313 :: 'print("fields:", [k for k in data["rat50"] if k != "day"])\nprint("rats:", list(data))\nprin'
##### 9 code len 408 :: 'n = {rat: {int(u): len(rb.recordings(d, u)) for u in np.unique(d["day"])} for rat, d in da'
##### 10 code len 1624 :: "# Can the conditions be narrowed down? Every manipulation is A-B-B-A' but the drop edge, A"
##### 11 markdown len 718 :: "The conditions cannot be identified. The A-B-A' design of the drop edge fits 21 days. Toge"
##### 12 code len 2102 :: '# Rat 167: maps of recordings 1 and 2 match the first regular map best after a 90 degree t'
##### 13 code len 2351 :: 'B = {r: d["borderMap"][:, 0] for r, d in data.items()}\nprint("shape (angle, distance):", B'
##### 14 code len 1253 :: 'pad = {}\nfor rat, d in data.items():\n    off = np.array([[k not in rb.recordings(d, u) for'
##### 15 code len 1145 :: '# Which ground distance gives the deposited scores? 15 neurons per rat, first recording.\nr'
##### 16 markdown len 1117 :: '## fig1e-border-cell-fraction\n\n> 485 of 5415 recorded RSC cells (9.
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('reproduce_wijngaarden_2020.ipynb'))
def show(i):
    c=n['cells'][i]; print(f'\n##### {i} {c["cell_type"]} exec {c.get("execution_count")}\n'+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--OUT--\n'+''.join(t))
for i in (0,1,4,5,12,13,43,44,45,46,47,48,53): show(i)
E
```

```
<persisted-output>
Output too large (56.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/51b2d3dd-a7db-40be-a7f0-f669ee243f19/tool-results/bl1rbjmli.txt

Preview (first 2KB):
##### 0 markdown exec None
# van Wijngaarden, Babl & Ito (2020): border cells in rat retrosplenial cortex

Paper: "Entorhinal-retrosplenial circuits for allocentric-egocentric transformation of boundary coding", eLife 9:e59816, [doi:10.7554/eLife.59816](https://doi.org/10.7554/eLife.59816).

Dataset: Dryad [doi:10.5061/dryad.8cz8w9gnj](https://doi.org/10.5061/dryad.8cz8w9gnj), version id 89894. It is the only version the archive lists, and the paper cites the DOI without a version. It holds one file, `data_share.mat`, SHA-256 `b3d3fbc670c3179c64e9df070f978d948f8733253f0ad591fbf703da2e39014b`, read in place where the registry stages it.

The claims are in `claims/wijngaarden-2020.yaml`, written from the version of record (PubMed Central full text). 11 of 71 claims are tested and 60 are blocked. The file has summary measures per neuron only. No tested outcome depends on random draws; one permutation test is run under five seeds as a check.

| Claim | Status |
|---|---|
| fig1e-null-cutoff | blocked, data missing |
| fig1e-border-cell-fraction | tested |
| figs1-2d-emd-independent-of-rate | tested |
| figs1-2e-emd-against-distance | tested |
| figs1-2c-border-score-misses-cells | tested |
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "north|clockwise|contralateral|border rate map|egocentric.*(left|right)|shifted by|polar|preferred direction|180|hemispher" paper/*.txt | cut -c1-1800; grep -n -i -E "archive description|borderMap|counterclock" wijngaarden-2020.yaml | head -30; cat round-1-report.md | grep -n -i -E "axis|row|4i"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
r=yaml.safe_load(open('wijngaarden-2020-01.yaml'))
print(yaml.dump(r['verifications'],width=160,sort_keys=False)[:14000])
print(yaml.dump(r['findings'],width=160,sort_keys=False)[:9000])
for o in r['outcomes']:
    if o.get('blocked_by')=='metadata_insufficient': print(o['claim'],'|',o.get('notes','')[:300])
E
```

```
- date: '2026-12-25'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module rsc_border.py and the claims file, with the
    paper's full text. The verifier ran helper functions on synthetic inputs and queried the Dryad API. It did not open the data or re-run the notebook. Its report
    is transcripts/wijngaarden-2020/verifier-1-report.md.
  results:
  - claim: fig1e-null-cutoff
    agrees: true
    outcome: blocked
    reason: Agreed. The usage notes name only per-neuron summary variables. They mention no session labels, spike times, trajectories, MEC cells, S1 cells or inactivation
      data.
    response: No change.
  - claim: fig1e-border-cell-fraction
    agrees: true
    outcome: not_reproduced
    reason: 'Provisional (B1). Cell 13: 543 of 6827 = 7.95%, below the 8.1% bound. The total (limit 5956.5) and the count (limit 533.5) are also too high. Every reading
      run is below 8.1%, but B1 describes one not run that could move this to partial: seven two-recording days (434 neurons) have no spatialCorr, a missing value
      suggests that only one session was regular, and "only the first recording is regular" was not run. Only 10 more (553) would bring the percentage to 8.1% and
      change fig1e to partially reproduced.'
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/51b2d3dd-a7db-40be-a7f0-f669ee243f19/tool-results/bl1rbjmli.txt
awk '/^##### (12|13|43|44) /{p=1} /^##### (1|45) /{p=0} p' $F | cut -c1-2500 | head -c 28000
```

```
##### 12 code exec 8
# Rat 167: maps of recordings 1 and 2 match the first regular map best after a 90 degree turn. Border cells are left out.
d = data["rat167"]; t = T[T.rat == "rat167"]; use = (~t.border & (t.rate >= .5)).values
turned = lambda sel, k: [round(float(np.nanmedian(rb.map_corr(d["spatialMap"][sel, 0], np.rot90(d["spatialMap"][sel, k], h, axes=(1, 2))))), 3) for h in range(4)]
print("median map correlation with recording 0 after turning by 0, 90, 180, 270 degrees; non-border cells n =", use.sum())
for k in (1, 2, 3): print("  recording", k, turned(use, k))
best90 = [int(u) for u in np.unique(d["day"]) if np.argmax(turned(use & (d["day"] == u), 1)) == 1]
print("days on which recording 1 fits best at 90 degrees:", best90)
both90 = [int(u) for u in np.unique(d["day"]) if all(np.argmax(turned(use & (d["day"] == u), k)) == 1 for k in (1, 2))]
print("days on which recordings 1 and 2 both fit best at 90 degrees:", both90)
c0 = [np.nanmedian(rb.map_corr(d["spatialMap"][use, i], np.rot90(d["spatialMap"][use, j], h, axes=(1, 2)))) for i, j, h in ((0, 3, 0), (0, 1, 0), (0, 1, 1))]
print("all non-border cells, unselected: A-A' %.2f, A-B1 %.2f, A-B1 turned back %.2f" % tuple(c0))
print("every day with four or more recordings: median correlation with recording 0 after 0, 90, 180, 270 degrees")
for (rat, day), q in T[(T.n_rec >= 4) & (T.rate >= .5) & ~T.border].groupby(["rat", "day"]):
    M = data[rat]["spatialMap"][q.i]; c = lambda k: [round(float(np.nanmedian(rb.map_corr(M[:, 0], np.rot90(M[:, k], h, axes=(1, 2))))), 3) for h in range(4)]
    x = [c(k) for k in range(1, q.n_rec.iloc[0])]; print(f"   {rat} day {day:2d} n = {len(q):3d}", "  ".join(f"rec {k + 1} {v}{'*' if np.argmax(v) == 1 else ' '}" for k, v in enumerate(x)))
print("   * best after a 90 degree turn")
for rat in ("rat97", "rat224", "rat246", "rat247", "rat293", "rat294"):
    q = T[(T.rat == rat) & (T.n_rec > 2) & (T.rate >= .5)]; M = data[rat]["spatialMap"][q.i]
    print(rat, "recording 1 against 
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/51b2d3dd-a7db-40be-a7f0-f669ee243f19/tool-results/bl1rbjmli.txt
awk '/^##### 45 /{p=1} p' $F | head -c 28000
```

```
##### 45 markdown exec None
**Result: Partially reproduced, resting on an assumption (the outcome of the last verified round; the change to blocked, metadata insufficient, is proposed).**

What does not depend on the axis holds. Both hemispheres are non-uniform (Rayleigh, left z = 5.53, p = 0.0037, n = 66; right z = 39.2, p = 8e-19, n = 168) and they differ (Kuiper k = 5838, p = 9.8e-11; 0.0001 by permutation under all five seeds), with means 165 degrees apart (paper 155). This holds for all three maps under the adopted reading of the seven days without a `spatialCorr`. Under the others there are exceptions. With these days left out the hemispheres do not differ on the last map (Kuiper p = 0.13, left Rayleigh p = 0.51) and the left is not significant on the mean map (p = 0.079); with both recordings regular the left is not significant on the last map (p = 0.059).

Whether the bias is contralateral, the point of the claim, depends on the axis, and the criterion then gives every outcome:

- **Row 8 ahead (assumed so far).** Means -154 and 41 degrees. On the left 33 of 66 cells are contralateral, exactly half, so the criterion as written gives not reproduced on the mean map, partially reproduced on the first (53 and 58%) and not reproduced on the last (45 and 55%). "Partially reproduced" on the mean map rested on splitting the 10 midline cells (58%), which the criterion does not provide for. With both recordings of the seven days regular the mean and the first map meet every part of the criterion (-127 and 40, -134 and 40) and the last does not.
- **Row 12 ahead, angles reversed.** Means -116 and 49 degrees, 59 and 67% contralateral, reproduced on the mean and the first map and partially on the last (right mean 65). The Methods sentence on north supports row 12 as ahead, if rows start at -180, and the empty bins fit it better than row 8. Nothing but the result supports the reversal.
- **Row 12 ahead, as stored.** Means 116 and -49 degrees, 24 and 19% contralateral, an 
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -o -i -E ".{0,900}(align the front|contralateral side of the recorded|egocentric boundary (rate )?map|boundary rate map|clockwise|to the (left|right) (side )?of the animal|animal's (left|right)).{0,700}" paper/*.txt | sort -u | head -c 24000; echo; grep -n -i "axis\|row \|angle" round-1-report.md | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/51b2d3dd-a7db-40be-a7f0-f669ee243f19/tool-results/bl1rbjmli.txt
awk '/row 12 ahead, as stored; gap/{p=1} /^##### 45 /{p=0} p' $F
grep -n -i "north\|straight ahead\|4 cm\|20 degree\|animal's left" wijngaarden-2020.yaml
sed -n '255,267p' paper/*.txt
sed -n 44,52p round-1-report.md
grep -n -i "blocked\|metadata_insuff" wijngaarden-2020.yaml | head
python3 - <<'E'
import yaml
r=yaml.safe_load(open('wijngaarden-2020-01.yaml'))
from collections import Counter
print(Counter((o['outcome'],o.get('blocked_by')) for o in r['outcomes']),sum('proposed' in o for o in r['outcomes']))
print(len(yaml.safe_load(open('wijngaarden-2020.yaml'))['claims']))
for v in r['verifications']:
    print(v['reviewed'][:200])
    for x in v['results']:
        if 'fig4i' in x['claim']: print(yaml.dump(x,width=150))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

## Verification, round 3: doi:10.7554/elife.59816 (Dryad 8cz8w9gnj, version 89894)

The claims file has 71 claims and the attempt record has 71 outcomes. One outcome carries a `proposed` change, so this report covers only that one. I read the notebook's code and printed outputs, the record, the claims file and the paper. I did not open the data or re-run the notebook. Cell numbers are indices in the notebook.

| Claim | Proposed outcome | Agree? | Different outcome | Reason |
|---|---|---|---|---|
| fig4i-hemispheric-bias | blocked, metadata insufficient (now partially reproduced, assumed) | **Yes** | None | Cell 44: the criterion needs a contralateral majority, which depends on which angle each `borderMap` row stands for. Neither the file nor the paper settles that. Plausible layouts give all three outcomes. |

### Checks

**The numbers derive from the data.**
- Cell 44 takes each cell's preferred row from the maximal bin of `borderMap` and computes the means, tests and shares from it.
- Every figure in the proposal's reason matches the output.
- The sixteen readings on the mean map divide as stated: one reproduced, three partially reproduced and twelve not reproduced.
- The means and shares agree with each other under the shifts and reversals of the axis.

**The criterion is now applied as written.**
- `verdict` requires Kuiper p < 0.05 and more than 50% contralateral in both hemispheres for "partially reproduced". It adds both Rayleigh tests and both means for "reproduced".
- Midline cells count against the majority. The even split I objected to in round 2 no longer decides anything.
- On row 8 the left has 33 of 66 cells, which gives not reproduced.

**The outcome depends on the undocumented axis.** These are the mean-map results under the adopted reading of the seven days:

| Row straight ahead | As stored | Reversed |
|---|---|---|
| 8 | -154 and 41 degrees, 50 and 63% contralateral: not reproduced | 35 and 24%: not reproduced |
| 12 | 116 and -49 degrees, 24 and 19%: not reproduced | -116 and 49 degrees, 59 and 67%: reproduced |
| 4 | -64 and 131 degrees, 59 and 67%: partially reproduced | 24 and 19%: not reproduced |

**The change was not made to reach a result.**
- It does remove a likely "not reproduced", so I checked for that motive.
- The doubt about the axis dates from round 1, before the literal criterion was applied.
- The proposal also declines the one mean-map reading that gives "reproduced".
- My round-2 "not reproduced" was conditional on row 8, an axis I called poorly supported. It is not a sound verdict on the paper.
- I see no field in the file, as the notebook describes it, that would fix the axis. It has no positions, head directions or preferred head directions.

### Corrections to the reasoning

None of these changes my agreement.

1. **"Neither the paper nor the file gives the sense" is too strong.**
   - Methods, "Border rate maps", gives "0° for the east wall, 90° for the north wall", so allocentric angles grow counterclockwise.
   - The order of the subtraction between heading and wall is not stated, so the egocentric sense stays open.
   - The natural reading, wall minus heading, makes positive angles left. That favours the maps "as stored".
   - On that reading, rows 8 and 12 give not reproduced and row 4 gives partially reproduced. The outcome is still not determined.
   - It also counts against row 12 reversed, the only mean-map reading that gives "reproduced". Cell 45 and the record should cite this passage.
2. **"No passage behind it" for row 8 needs a qualification.**
   - The printed means and the paper's statement of a contralateral bias imply that the printed angles have 0 ahead and positive to the left.
   - Row 8 is right if the file uses that same frame. Its right-hemisphere mean of 41 degrees equals the printed 41.
   - This is not independent support, because it uses the result being tested. It should still be mentioned.
3. **"The parts that need no axis hold" is true only under the adopted reading of the seven days.** With those days left out, the last map gives Kuiper p = 0.13 and left Rayleigh p = 0.51. The notes and cell 45 say so, but the proposal's reason does not.
4. **The empty bins point to a row the text does not discuss.**
   - The gap centres on row 6.1 (cell 13). If it marks "behind", then row 14 is ahead.
   - Cell 44 gives partially reproduced for row 14 reversed and not reproduced as stored. The sense again decides the outcome.

### Claims file

- **Misreading:** I found none that affects this claim.
- **Omission:** the criterion derives its sign convention from the paper's statement that the bias is contralateral. It does not mention the Methods sentences on east, north and the 90 degree shift, which bear on how the deposited maps are laid out.

### If the change is accepted

- The record will have 10 tested and 61 blocked claims: 43 data missing and 18 metadata insufficient.
- The counts in cell 0, the summary in cell 53 and the README table need updating.
- The axis-free results should stay in the notes.
- The two questions to the authors, on the angle of each row and the sense of the angles, are the right ones. The answers would let the claim be tested without new data.

## End of run

12 turns, 2 minutes, $0.76 at API prices, result: success.
