# jeong-2026 · verifier-2 · run 52520145123

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | xargs ls -la; cat round-1-report.md; for f in $(find . -name '*.y*ml' -o -name 'README*'); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (163.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d7031829-5e1e-4175-94f1-b25a7a4b20bd/tool-results/bqyser41s.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 12:27 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 12:27 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 12:27 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 12:27 ./.github
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 12:27 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 12:27 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 29 14:34 ./.npmrc
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' -size +0 | xargs wc -c; cat round-1-report.md README.md; python3 -c "
import yaml
c=yaml.safe_load(open('jeong-2026.yaml'));a=yaml.safe_load(open('jeong-2026-01.yaml'))
def s(o,d=0):
  if isinstance(o,dict):
    for k,v in o.items(): print(' '*d+str(k),type(v).__name__,len(v) if hasattr(v,'__len__') else v); 
s(c);print();s(a)"
```

```
5637 ./README.md
 14746 ./paper/10.7554-elife.93994.supp-elife-93994-supp1.docx
105518 ./paper/10.7554-elife.93994.txt
 78264 ./jeong-2026.yaml
 34241 ./training_schedule_and_unit_checks.ipynb
 24475 ./equalised_data_and_other_decoders.ipynb
 10584 ./ann.py
 13250 ./round-1-report.md
 72197 ./distance_regressor.ipynb
485053 ./behaviour_and_events.ipynb
 18102 ./lobster.py
 67514 ./jeong-2026-01.yaml
  3014 ./prism.py
932595 total
**Verifier report, round 1: doi:10.7554/elife.93994 on DRYAD:v9s4mw78c (version 418976)**

The claims file holds 43 claims. The notebooks test 33 and block 10. My outcomes for the 33 are 20 reproduced, 10 partially_reproduced and 3 not_reproduced. I agree with all 10 blocks.

Cell indices are 0-based. BE = `behaviour_and_events`, DR = `distance_regressor`, EQ = `equalised_data_and_other_decoders`. "Code" is the paper's linked repository at commit 2b74d2c.

[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 jeong-2026-01.yaml
```

**Agent calls Bash**

```bash
tail -c +24001 jeong-2026-01.yaml | head -c 24000
```

**Agent calls Bash**

```bash
tail -c +48001 jeong-2026-01.yaml
```

```
t with the first lick, Type 1 has 330 units (79.71% of HW1) and Type 2 has
    39 (32.50% of HW2), fewer than the 45 HW2 units in the third head-entry cluster, so Type 2 is not
    the largest overlap. The outcome rests on the reading. Unweighted, 182 (63.19%) and 58 (40.56%), both
    the largest overlaps, would be partial, as would the beam break with weighting, 316 (76.33%) and 80
    (66.67%). The code's linkage gives exactly 299 (78.68%) and 94 (63.95%) and would make the claim reproduced.
    Without the 47 units below 0.5 Hz the main reading would be partial too (288 and 43, both the largest
    overlaps); without the units that share spikes it would not (265 and 48). This is a mismatch between
    the Methods' text and the code, not a failure of the data. The verifier would give partially reproduced.
    Question for the paper's authors. The Methods say merged units take the average response, and groupUnits.m
    uses average linkage on correlation distance; which one gave the figure? The printed counts come exactly
    from the code.
  deviations:
  - Assumed the weighted average, since a pseudo-unit's average response is then that of its units and
    the code's linkage also weights by number of units, and the first lick as head entry.
  - The Methods' clustering is followed, with the pseudo-unit's response averaged over its units (weighted);
    the average over the two merged members (unweighted) and the code's average linkage (groupUnits.m)
    are shown.
  - Head entry is the first lick, the claims file's main reading; the beam break is shown.
  assumed: true
- claim: fig5s2-type1-type2-dynamics
[... 345 more lines not kept]
```

```
schema_version: 3
id: jeong-2026-01
datasets:
- archive: dryad
  id: v9s4mw78c
  version: '418976'
  doi: 10.5061/dryad.v9s4mw78c
  relation: primary
paper: doi:10.7554/elife.93994
date: 2026-12-29
entry: jeong-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 383 more lines not kept]
```

```
trials and the 65.11% of avoidance
    trials come from. The recording sessions give 74.37% and 49.63%.
- kind: methods_unavailable
  about: paper
  statement: The paper says that few units had a cohesive place field and gives no measure, test or count.
- kind: code_mismatch
  about: paper
  statement: The code stops training and picks the network's weights by the loss on the test fold, and
    restores the control network from the epoch chosen for the original. The Methods do not mention this.
    Here the last step's weights give 16.84 cm against 16.85, so the choice hardly matters.
- kind: paper_inconsistency
  about: paper
  statement: The chi-square values printed for Type 1 and Type 2 are exchanged. The printed percentages
    give 34.85 for Type 1 and 18.07 for Type 2.
- kind: code_mismatch
  about: paper
  statement: The error of 17.35 cm printed for the regressor without its top 20% of units may be that
    of its control. LocationRegressor_FI.py saves the network with random other units removed in column
    5 of WholeTestResult and the network without the top units in column 6. review_program.m reads column
    5 as err_noace and column 6 as err_control. Here removing random units gives 17.50 cm and removing
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
for n in sys.argv[1:]:
  nb=json.load(open(n+'.ipynb'));o=open(__import__('os').environ['TMPDIR']+'/'+n+'.txt','w')
  for i,c in enumerate(nb['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']} {c.get('id','')} {c['metadata']}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
      t=''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))
      o.write('--- out '+str(list(x.get('data',{}))or'')+'\n'+t+'\n'+''.join(x.get('traceback',[])))
E
python3 $TMPDIR/d.py behaviour_and_events distance_regressor equalised_data_and_other_decoders training_schedule_and_unit_checks; wc -c $TMPDIR/*.txt; head -c 28000 $TMPDIR/behaviour_and_events.txt
```

```
116691 /tmp/claude-1001/behaviour_and_events.txt
 57871 /tmp/claude-1001/distance_regressor.txt
 18696 /tmp/claude-1001/equalised_data_and_other_decoders.txt
 27974 /tmp/claude-1001/training_schedule_and_unit_checks.txt
221232 total

##### [0] markdown 82c89047 {}
# Jeong & Choi: behaviour, event responses and the avoidance classifier
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/behaviour_and_events.txt | head -c 29000
```

```
tion': {'iopub.execute_input': '2026-12-29T12:29:33.466237Z', 'iopub.status.busy': '2026-12-29T12:29:33.466092Z', 'iopub.status.idle': '2026-12-29T12:29:33.475064Z', 'shell.execute_reply': '2026-12-29T12:29:33.474526Z'}, 'tags': ['finding-control-recordings']}
with L._zip("BehaviorData.zip") as a, L._zip("raw.zip") as b, L._zip("FineDistanceDataset.zip") as c, L._zip("EventClassificationData_4C.zip") as d:
    names = [{f.split("/")[0].replace(".mat", "").replace("_eventClassificationData", "") for f in z.namelist()} for z in (a, b, c, d)]
behaviour_only = sorted(names[0] - names[1] - names[2] - names[3])
print("sessions in BehaviorData, raw, FineDistanceDataset, EventClassificationData:", [len(x) for x in names])
print("sessions with behaviour only (no spikes, no tracking):", behaviour_only)
print("robot attacks in them:", sum(len(behav[n]["Attacks"]) for n in behaviour_only), "; rats:", sorted({L.rat(n) for n in behaviour_only}))
--- out 
sessions in BehaviorData, raw, FineDistanceDataset, EventClassificationData: [49, 40, 40, 40]
sessions with behaviour only (no spikes, no tracking): ['#22JAN2-220511-162112', '#22JAN2-220512-172920', '#22JAN2-220516-173024', '#22JAN2-220517-170157', '#22JAN2-220525-180033', '#22JAN3-220517-173925', '#22JAN3-220519-163554', '#22JAN3-220520-175040', '#22JAN4-220512-180735']
robot attacks in them: 0 ; rats: ['22JAN2', '22JAN3', '22JAN4']


##### [13] code bbf0674a {'execution': {'iopub.execute_input': '2026-12-29T12:29:33.476519Z', 'iopub.status.busy': '2026-12-29T12:29:33.476395Z', 'iopub.status.idle': '2026-12-29T12:29:33.488072Z', 'shell.execute_reply': '2026-12-29T12:29:33.487495Z'}, 'tags': ['finding-presurgery-sessions']}
t = pd.DataFrame([dict(rat=L.rat(n), date=n.split("-")[1], units=len(spikes.get(n, [])), robot=len(behav[n]["Attacks"]) > 0) for n in lob + control])
print(t.groupby(["rat", "robot"]).agg(sessions=("date", "size"), first=("date", "min"), last=("date", "max"), fewest_units=("units", "min")).to_string())
print(
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/behaviour_and_events.txt | head -c 29000
```

```
ion between bin centres."""
    p = int(m.argmax())
    i = p
    while i > 0 and m[i - 1] > level:
        i -= 1
    j = p
    while j < 79 and m[j + 1] > level:
        j += 1
    left = tb[i] - 50 * (m[i] - level) / (m[i] - m[i - 1]) if i > 0 else tb[0]
    right = tb[j] + 50 * (m[j] - level) / (m[j] - m[j + 1]) if j < 79 else tb[79]
    return right - left

def peak(v, sigma=3):
    m = v[(np.abs(v) > sigma).any(1)].mean(0)
    return m, dict(units=int((np.abs(v) > sigma).any(1).sum()), peak_ms=int(tb[m.argmax()]), z=round(float(m.max()), 2),
                   fwhm_zero=round(width(m, m.max() / 2)), fwhm_min=round(width(m, (m.max() + m.min()) / 2)))
LABEL = dict(lick="head entry, first lick", valid_ir="head entry, beam break", hw="head withdrawal")

##### [44] markdown 0a420ba4 {}
## fig5a-head-entry-anticipation
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86001 $TMPDIR/behaviour_and_events.txt | head -c 29000
```

```
groups[method, k] == g].mean(0) for g in (1, 2)]
        fails, rows = [], []
        for c in (6, 8, 10, 12):
            lab = f(V[k], c)
            for cut in (25, 50, 75):
                g = L.valid_groups(lab, cut)
                if g.max() < 2:
                    fails.append((c, cut)); rows.append(f"{c}/{cut}: fewer than two groups"); continue
                r = np.corrcoef([V[k][g == 1].mean(0), V[k][g == 2].mean(0)] + main)[:2, 2:]
                ok = r[0, 0] > max(0.8, r[0, 1]) and r[1, 1] > max(0.8, r[1, 0])
                if not ok:
                    fails.append((c, cut))
                rows.append(f"{c}/{cut}: {g.max()} groups, r {r[0, 0]:.2f} (other {r[0, 1]:.2f}) and {r[1, 1]:.2f} (other {r[1, 0]:.2f})")
        print(f"{method} | {LABEL[k]}: settings that fail {fails or 'none'}")
        print("    " + "\n    ".join(rows))
--- out 
methods, weighted | head entry, first lick: settings that fail [(10, 25), (10, 50), (10, 75), (12, 25), (12, 50), (12, 75)]
    6/25: 2 groups, r 1.00 (other -0.01) and 0.96 (other -0.22)
    6/50: 2 groups, r 1.00 (other -0.01) and 0.96 (other -0.22)
    6/75: 2 groups, r 1.00 (other -0.01) and 0.96 (other -0.22)
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +115001 $TMPDIR/behaviour_and_events.txt | head -c 29500
```

```
nce-event | Reproduced |
| fig6c-prediction-6s-ahead | Reproduced |
| fig6d-type2-discriminates-aw | Reproduced (rests on an assumption) |
| fig7b-distance-importance-small | Partially reproduced |
| fig7c-distance-without-top-units | Partially reproduced (at the edge of the tolerance) |
| fig7d-event-importance-small | Reproduced (under the claim's seed only) |
| fig7e-event-without-top-units | Reproduced |
| fig7f-importance-scores-uncorrelated | Not reproduced (rests on an assumption) |
| type-no-difference-distance-importance | Reproduced |
| distance-units-modulated-in-e-zone | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

How the analysis differs from the paper's. The regressor is trained on batches with a shorter schedule. Clustering follows the Methods' text, while the paper's numbers come from its code, which
clusters differently; the code's result is shown beside every clustering claim. The shortfalls in fig5b, fig5d, fig5s2-type1-type2-overlap, type-proportions-pl-il and fig5s4 are that mismatch, not a failure of the data. With the code's clusters
type-no-difference-distance-importance would not be reproduced. Run-and-stop events need choices the paper does not state.

About the dataset. The Lobsterbot recordings are complete and agree with the paper: unit counts, zone distances and, with the paper's code, cluster sizes are matched exactly. The
control recordings, the sessions before surgery and 20 of 21 label files are not deposited, which blocks most of the blocked claims. 37 pairs of units share over half of the smaller unit's spikes.
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/distance_regressor.txt
```

```
##### [0] markdown 6c4def74 {}
# Jeong & Choi: decoding distance from prefrontal ensembles
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

This notebook trains the paper's distance regressor on the 40 Lobsterbot sessions and tests the claims that rest
on it. `behaviour_and_events.ipynb` holds the data check, the behaviour, the event responses, the classifier and the
table of all claims; `equalised_data_and_other_decoders.ipynb`
retrains on data equalised over distance and compares algorithms.
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/distance_regressor.txt
```

```
, p_sidak 2.947e-12
      N-E diff 2.401, t 1.958, df 39, p 0.05743, p_sidak 0.1626
      F-E diff -6.391, t -6.588, df 39, p 7.914e-08, p_sidak 2.374e-07
+3000: N, F, E [22.84 14.12 20.48]; F(1.66, 64.92) = 38.61, p = 1.1e-10
      N-F diff 8.727, t 10.33, df 39, p 1.01e-12, p_sidak 3.03e-12
      N-E diff 2.36, t 1.92, df 39, p 0.06218, p_sidak 0.1752
      F-E diff -6.367, t -6.558, df 39, p 8.711e-08, p_sidak 2.613e-07
+4000: N, F, E [22.87 14.1  20.5 ]; F(1.67, 64.98) = 38.72, p = 1.03e-10
      N-F diff 8.764, t 10.31, df 39, p 1.069e-12, p_sidak 3.206e-12
      N-E diff 2.364, t 1.918, df 39, p 0.06248, p_sidak 0.176
      F-E diff -6.4, t -6.59, df 39, p 7.876e-08, p_sidak 2.363e-07
shuffled control, N, F, E: [31.93 17.02 32.05]


##### [23] markdown 21c2b4f1 {}
**Result: reproduced.** N 22.90, F 14.07 and E 20.41 cm, with F below both others. The shuffled regressor also errs least in the F-zone (17.02 against 31.93 and 32.05), as it holds the middle distances.

##### [24] markdown fb4c7b32 {}
### fig3b-n-and-e-zones-equal

[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/equalised_data_and_other_decoders.txt
```

```
##### [0] markdown 51098053 {}
# Jeong & Choi: distance decoding from equalised data, and with other algorithms
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

This notebook tests two claims. `behaviour_and_events.ipynb` has the full data check and the table of all claims, and
`distance_regressor.ipynb` the main regressor.

| Claim | Status |
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/training_schedule_and_unit_checks.txt
```

```
##### [0] markdown 7fab2e2c {}
# Jeong & Choi: checks of the training schedule, one session's clock and doubtful units
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

This notebook decides no claim. It holds checks an independent verifier asked for on claims of `distance_regressor.ipynb` and
`behaviour_and_events.ipynb`: whether the shorter training schedule gives the errors of the code's own, whether the spikes and the tracking of
#21JAN5-210723-180401_IL share a clock, and whether units that share spikes or fire below 0.5 Hz change what is found.

[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 jeong-2026.yaml
```

```
# Claims for Jeong & Choi, "Population analyses reveal heterogenous encoding in the medial prefrontal
# cortex during naturalistic foraging", eLife, doi:10.7554/elife.93994, tested on DRYAD:v9s4mw78c.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, JATS XML from PubMed Central (PMC12768408), in
# paper/10.7554-elife.93994.txt: Results, all figure and figure supplement legends, Discussion,
# Materials and methods. Supplementary file 1 (a Word table of the tests of Figure 6C) was read too.
# No PDF or image was supplied, so values that only a figure shows were not read. The dataset is known
# here by its title and its entry in the paper alone; no data file and no archive file list was opened.
#
# Code read. github.com/knowblesse/Lobster at commit 2b74d2c (2025-12-31), the repository the paper
# links. It holds the ANN regressor (PythonCode/LocationRegression), the naive Bayes classifier
# (PythonCode/EventClassification), the PCA distances (PythonCode/Switching) and the MATLAB scripts for
# events, event vectors, clustering and feature importance (MatlabCode). Three functions that these
# scripts call were deleted from the repository in commit aae953e and were read from its parent
# (analyticValueExtractor.m, getTimepointFromParsedData.m, generateWholeSessionUnitdata.m);
# ConcatAllBehaviors.m was also read at 2e792ed. Statistics were run in Prism and are not in the code.
# The repository also holds derived data (MatlabCode/AllUnitData.mat, is6SecAttackData.mat), not opened.
#
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 jeong-2026.yaml | head -c 29000
```

```
en after
    accounting for the number of recorded cells
  statistics:
  - about: whole model
    test: generalized linear model, overall F test
    statistic: F(3,45) = 14.06
    p: 0.001
    p_relation: <
    n: 49 sessions
  - about: presence of the Lobsterbot (0 Lobsterbot, 1 control)
    test: generalized linear model, coefficient
    statistic: b = 2.76, SE = 1.11, t = 2.49
    p: 0.016
    n: 49 sessions
  - about: number of units
    test: generalized linear model, coefficient
    statistic: b = -0.43, SE = 0.08, t = 5.29
    p: 0.001
    p_relation: <
    n: 49 sessions
[... 539 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 jeong-2026.yaml
```

```
iginal against shuffled, two-tailed paired t-test over 40
    sessions. Reproduced when the original is higher at p < 0.05 and both means are within
    tolerance; partially reproduced when only the test holds. The paper prints no test against 50%;
    the mean accuracy is compared with it.
- id: fig6b-no-pl-il-difference-event
  statement: Classification of avoidance and escape did not differ between PL and IL sessions.
  source: Results, Population activities in the E-zone encode success and failure of avoidance with
    high accuracy, paragraph 1
  quote: A repeated two-way ANOVA revealed no significant difference between recorded regions, nor any
    interaction
  statistics:
  - about: region, PL against IL
    test: repeated two-way ANOVA
    statistic: F(1, 38) = 0.1828
    p: 0.671
    n: 40 Lobsterbot recording sessions
  - about: region by data type interaction
    test: repeated two-way ANOVA
    statistic: F(1, 38) = 0.1614
    p: 0.69
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
cat ann.py; mkdir -p $TMPDIR/repo; for f in PythonCode/LocationRegression/LocationRegressor_FI.py PythonCode/LocationRegression/LocationRegressor.py MatlabCode/review_program.m; do curl -s -m 40 -o "$TMPDIR/repo/$(basename $f)" -w "%{http_code} $f\n" "https://raw.githubusercontent.com/knowblesse/Lobster/2b74d2c/$f"; done
curl -s -m 40 "https://api.github.com/repos/knowblesse/Lobster/git/trees/2b74d2c?recursive=1" | grep -E '"path".*(review_program|LocationRegressor)'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re,collections
c=yaml.safe_load(open('jeong-2026.yaml'));a=yaml.safe_load(open('jeong-2026-01.yaml'))
o={x['claim']:x for x in a['outcomes']}
print(len(c['claims']),len(o),[x['id'] for x in c['claims']]==[x['claim'] for x in a['outcomes']],collections.Counter(x['outcome'] for x in a['outcomes']))
print('assumed',[k for k,x in o.items() if x.get('assumed')],'seed',[k for k,x in o.items() if x.get('seed_sensitive')])
print(collections.Counter(f.get('severity') for f in a['findings']))
v=a['verifications'][0]['results'];print(len(v),[x['claim'] for x in v if not x['agrees']],collections.Counter(x['outcome'] for x in v))
# compare reasons with round 1
r=open('round-1-report.md').read()
norm=lambda s:re.sub(r'\s+',' ',s.replace('**',''))
R=norm(r)
for x in v:
  miss=[s for s in re.split(r'(?<=[.;:]) ',norm(x['reason'])) if s.rstrip('.;:') not in R]
  if miss: print(x['claim'],miss)
rd=[l for l in open('README.md') if l.startswith('| ')][1:]
print(len(rd),collections.Counter(re.split(r'[ (]*\(|,',l.split('|')[2])[0].strip() for l in rd))
for l,x in zip(rd,a['outcomes']): print(x['outcome'],'<>',l.split('|')[2].strip()) if x['outcome'].split('_')[0] not in l.split('|')[2].lower() else 0
E
```

```
43 43 True Counter({'reproduced': 21, 'blocked': 10, 'partially_reproduced': 8, 'not_reproduced': 4})
assumed ['fig5s1-run-and-stop-no-modulation', 'fig5s2-type1-type2-overlap', 'fig6d-type2-discriminates-aw', 'fig7f-importance-scores-uncorrelated'] seed ['fig7d-event-importance-small']
Counter({None: 10, 'minor': 5, 'major': 4})
43 ['fig5s2-type1-type2-overlap', 'fig7d-event-importance-small'] Counter({'reproduced': 20, 'blocked': 10, 'partially_reproduced': 10, 'not_reproduced': 3})
fig1s2-licks-drop-and-recover ['Same reason as for the claim before it in the report.']
fig2d-distance-decoded-above-shuffle ['The errors quoted for the code\'s own stopping point are typed in as "not run here".']
fig2f-control-less-accurate ['Same reason as for the claim before it in the report.']
fig3e-excluding-non-navigational-improves ['Same reason as for the claim before it in the report.']
fig5b-head-entry-clusters ['The shortfall should be reported as a mismatch between the Methods and the code, not as a failure of the data.']
fig5d-head-withdrawal-clusters ['The shortfall should be reported as a mismatch between the Methods and the code, not as a failure of the data.']
fig5s2-type1-type2-overlap ['The shortfall should be reported as a mismatch between the Methods and the code, not as a failure of the data.']
type-proportions-pl-il ['The shortfall should be reported as a mismatch between the Methods and the code, not as a failure of the data.']
fig5s4-clusters-robust-to-hyperparameters ['The shortfall should be reported as a mismatch between the Methods and the code, not as a failure of the data.']
fig7c-distance-without-top-units ["It misses its tolerance by 0.12 cm under a substitute training schedule, which was not compared with the code's on reduced inputs."]
type-no-difference-distance-importance ["With the authors' actual groups it reverses:"]
43 Counter({'Reproduced': 21, 'Blocked': 10, 'Partially reproduced': 8, 'Not reproduced': 4})
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo; B=https://raw.githubusercontent.com/knowblesse/Lobster/2b74d2c; for f in PythonCode/LocationRegression/LocationRegressor/LocationRegressor_FI.py PythonCode/LocationRegression/LocationRegressor/LocationRegressor.py MatlabCode/FeatureImportance/review_program.m; do curl -s -m 40 -o "$(basename $f)" -w "%{http_code} $f\n" "$B/$f"; done; cat LocationRegressor_FI.py; grep -n -i -B2 -A2 'noace\|control\|WholeTest' review_program.m | head -60
```

```
200 PythonCode/LocationRegression/LocationRegressor/LocationRegressor_FI.py
200 PythonCode/LocationRegression/LocationRegressor/LocationRegressor.py
200 MatlabCode/FeatureImportance/review_program.m
import re
from scipy.io import savemat
from sklearn.model_selection import StratifiedKFold
from tqdm import tqdm
from LocationRegressionHelper import *
import time
from numpy.random import default_rng
import argparse
import platform
import numpy as np
from pathlib import Path

import requests


print("Code is running on : " + ("cuda" if torch.cuda.is_available else "cpu"))
time.sleep(1)
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "1500\|STEPS_CONTROL\|shorter\|control network\|control regressor" $TMPDIR/*.txt jeong-2026-01.yaml README.md round-1-report.md | cut -c1-300; grep -n -i "17.35\|Wilcoxon\|shuffled dataset\|0.73 cm" paper/*.txt | cut -c1-1200; sed -n 1,60p lobster.py | head -80; grep -n "trials\|ParsedData" lobster.py
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 2: doi:10.7554/elife.93994 on DRYAD:v9s4mw78c (version 418976)**

Cell indices are 0-based. BE = `behaviour_and_events`, DR = `distance_regressor`, EQ = `equalised_data_and_other_decoders`, TS = `training_schedule_and_unit_checks`.

The claims file and the attempt record both hold 43 claims, in the same order. The record has 21 reproduced, 8 partially_reproduced, 4 not_reproduced and 10 blocked. The README table matches it row by row.

## 1. Outcomes and assumptions

**I agree with all 43 outcomes.** Two of these are changes from round 1:

- **fig5s2-type1-type2-overlap, not_reproduced (I gave partially_reproduced).**
  - The claims file names the first lick as the main reading, and the weighted average is used for every clustering claim.
  - Under that reading HW2 overlaps cluster 3 (45 units) more than HE2 (39), so the partial rule fails (BE 61).
  - Taking the beam break for this claim alone would choose the reading by its result.
- **fig7d-event-importance-small, reproduced and `seed_sensitive` (I gave partially_reproduced).**
  - Both values pass under the claim's seed (0.0053 and 0.0643) and under none of the other four (BE 87).
  - I accept this because the record says the protocol takes the claim's own seed. `docs/protocol.md` was not supplied, so I could not check that rule.
  - The seed dependence is stated in the conclusion, notes, summary and README.

The notes of both claims still say "The verifier would give partially reproduced". That should be updated.

**The ten blocks hold.** BE 11 now lists every file by kind. There are 40 sessions with spikes and tracking, nine with behaviour only, one label file and no pre-surgery session.

**Assumptions (`assumed: true`)**

| Claim | Stated | Reasonable |
|---|---|---|
| fig5s1-run-and-stop-no-modulation | yes | Yes, but one reason given is wrong (section 2, item 1) |
| fig5s2-type1-type2-overlap | yes | yes |
| fig6d-type2-discriminates-aw | yes | Yes. The code's clusters agree (p = 5.7e-06); the unweighted average does not (p = 0.44) (BE 84) |
| fig7f-importance-scores-uncorrelated | yes | Yes. The claims file directs it |

I found no other outcome that needs the flag. I found no misreading of the paper in the claims file that changes an outcome.

## 2. Sentences the outputs do not support

**Bearing on a stated reason or a conclusion**

1. **Record, fig5s1 deviation:** "since only definitions that allow this find events in every session".
   - BE 58 shows the code's displacement rule finding 2536 events in all 40 sessions, and that rule has no 0.5 s gap.
   - The outcome is unaffected, since that rule also passes.
2. **TS 17:** "only the tolerance of fig7c-distance-without-top-units is that close".
   - This was not tested for fig7b. Its median (0.626 cm) misses the 0.657 limit by 0.031 cm, and no importance was computed under the code's schedule (see section 3).
3. **Record, `code_mismatch` finding on clustering:** "Seven claims are affected."
   - The outputs show six outcomes that change under the code's clusters: fig5b, fig5d, fig5s2-overlap, type-proportions, fig5s4 and type-no-difference (BE 51, 61, 67, 70; DR 38).
   - Name the seventh or write six.
4. **DR 0:** "Network, loss, optimiser, gradient clipping, folds, control and the choice of weights … follow the paper's code" and "each fit here takes 4500 steps".
   - In `ann.py` the shuffled control takes 1500 steps (`STEPS_CONTROL`) and keeps its last weights.
   - The code trains the control alongside the original and restores it from the original's best epoch.
   - No notebook, record deviation or README line says this, and I missed it in round 1.

**Wording only**

5. **DR 5:** "Distance is decoded best with no shift in 39 of 40 sessions". DR 4 compares zero only with shifts of 30 s or more. The per-session comparison with 2 and 10 s is not printed.
6. **TS 7:** "The entry's errors are therefore slightly too high."
   - TS 6 gives p = 0.054 and an interval printed as "-0.00 to 0.46", so the reduced-unit difference is not significant.
   - The record prints the lower end as 0.00.
7. **DR 48:** "which costs about 0.2 cm", and TS 17, "about 0.2 cm above the code's".
   - That figure is for networks without the top 20% of units.
   - With all units, as in most regressor claims, the two sessions run give 0.42 and 0.35 cm (TS 5). The record's repeated deviation quotes only 0.23.
8. **TS 12:** "The optimum at 6 s comes from pooling a session in which the relation between activity and distance changes". This is an interpretation. The first third alone has a second peak at 6 s (r = 0.28, TS 10). The conclusion of no offset rests on the hardware stamps and stands.
9. **Findings that name a cell showing only part of the statement:**
   - Labels: the 9401 and 7179 bins are in DR 47, not DR 46.
   - Coincident units: r = 0.100 to 0.229 is in TS 14, not BE 18.
   - ParsedData: the reason trials are left out is not printed in BE 17.
10. **README run times** (3, 45, 36 and 38 minutes) are above the printed ones (2.1, 41, 30 and 33). This is trivial.

Every other sentence in the "**Result:" cells, summaries, README and notes agrees with the outputs.

**My round-1 reasons** are given faithfully. The text is mine, with points from my section B merged in and a few linking phrases added ("Same reason as for the claim before it in the report"). The count "41 of 43 agree" was correct for round 1.

**Column exchange behind 17.35 cm.** I checked this in the paper's public code at commit 2b74d2c. `LocationRegressor_FI.py` writes the random-removal network to column 5 and the network without the top units to column 6. `review_program.m` reads column 5 as `err_noace` and column 6 as `err_control`. The finding is correct, and its caution that this proves nothing is right.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 Clustering algorithm | Resolved. The mismatch and the reversal of type-no-difference are stated everywhere |
| B2 Tie-break between averages | Resolved, stated |
| B3 fig7d and the seed | Resolved, stated |
| B4 Run-and-stop gap | Resolved, apart from item 1 above |
| B5 fig7c and the schedule | Resolved as far as possible. The estimate of 18.95 cm (18.72 to 19.18) spans the limit of 19.085, and the record says the miss is not settled |
| B6 Schedule validation | Resolved for reduced inputs (ten sessions, one fold); thin for all units (two sessions) |
| B7 False positives of the 3 sigma rule | Resolved. 41.3% pass around random times (DR 41) |
| B8 One fold of five | Disclosed, accepted |
| B9 Weak fig1s1 rule | Resolved, stated |
| B10 Clock of #21JAN5-210723-180401_IL | Resolved. Spike lag is 1 to 3 ms in every session; events and frames are within 0.001 ms of the stamps (TS 11) |
| B11 Label file | Resolved, discussed (DR 45, 47) |
| B12 Shared and low-rate units | Resolved (TS 14–15). fig7b and fig7f keep their outcomes; effects on fig7d and the overlap are stated |
| B13 Units ranked on the scoring folds | Resolved, stated as a deviation |

**What remains that bears on a conclusion**

- **fig7b-distance-importance-small.**
  - The low median may come from the training schedule, as with fig7c. The code's schedule fits all-unit networks better by about 0.4 cm, against a gain over shuffled of 5.75 cm.
  - If importance scaled with that gain, the median would rise by about 7%, and 5% would bring it inside the limit. This is a rough argument, not a result.
  - The conclusion should say the miss is not settled, or the importance should be run under the code's schedule on a few sessions.
- **The control's 1500 steps.**
  - This should be declared as a deviation for every claim tested against the shuffled regressor.
  - I do not expect it to change an outcome. The main error (16.85 cm) and the reduced one (19.20 cm) are also below guessing the median (21.93 cm).

## 4. Critical findings

**No finding is rated `critical`.** Of the 19 findings, four are `major`, five are `minor` and ten, about the paper, have no severity.

I would not raise any of them. The closest is number 4, the 37 pairs of units that share spikes:

- BE 18 shows the 37 pairs, 62 units, 20 sessions, the maximum of 93% and the median of 0.16%.
- It does not show that a pair is one cell deposited twice. BE 7 finds no identical spike trains, and the finding says the files do not settle it.
- Leaving out the smaller units changes the size of one correlation but not its outcome. `major` is right. It would be `critical` only if the pairs were shown to be duplicates.

No finding gives `versions` or `fixed_in`.

## End of run

22 turns, 3 minutes, $2.12 at API prices, result: success.
