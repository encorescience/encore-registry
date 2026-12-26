# zhang-2022 · author-revise-3 · run 51918694191

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -la . entries/zhang-2022 transcripts/zhang-2022; wc docs/protocol.md entries/zhang-2022/*; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/zhang-2022/verifier-3-report.md"
}
```

```
1	# Verifier report, round 3: Zhang et al. 2022, Figshare 21647423 v1
2	
3	The record has 41 outcomes: 22 reproduced, 9 partially reproduced, 2 not reproduced and 8 blocked. One has a `proposed` entry. "Cell n" is the zero-based notebook cell index. I read the printed outputs and did not re-run the notebook. I recomputed the means, V, p and counts within 45° from the angles printed in cell 71.
4	
5	| Claim | Proposed outcome | Agree | My outcome if different | Reason |
6	|---|---|---|---|---|
7	| `fig4c-wc-bd-rotates-180` | not_reproduced | Yes, narrowly; keep `assumed: true` | | With the largest peaks of the boxcar curve (M1), the mean is 168.6°, below the accepted 169.2 to 206.8. Reading (b) fails both its V-test and the mean (cell 71). The result depends on the direction of subtraction, which neither the criterion nor the record names as open. |
8	
9	## Checks
10	
11	**The numbers derive from the data.**
12	- The M1 directions are the peaks of the boxcar-smoothed curves. Those curves are built from the recovered spike counts and dwell samples (cells 5, 62 and 71).
13	- My recomputation from the printed angles agrees with cell 71:
14	
15	| Directions | Mean | V | p | Within 45° of 180° |
16	|---|---|---|---|---|
17	| Boxcar curve (M1) | 168.6° | 8.34 | 0.0034 | 14/19 |
18	| Deposited, unsmoothed | 180.4° | 8.52 | 0.003 | 11/19 |
19	| Cross-correlogram peaks (b) | 162.2° | 3.11 | 0.16 | 11/19 |
20	
[... 44 more lines not kept]
```

```
<persisted-output>
Output too large (54.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d28d41f7-bc2d-464a-aa24-ab3539ca92e0/tool-results/b49x7x8gs.txt

Preview (first 2KB):
Sat Dec 26 08:09:33 UTC 2026
.:
total 584
drwxr-xr-x  21 runner runner    4096 Dec 26 08:09 .
drwxr-xr-x   4 runner runner    4096 Dec 26 08:09 ..
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 26 07:58 .bash_profile
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 26 07:58 .bashrc
drwxr-xr-x   5 runner runner    4096 Dec 26 08:09 .claude
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env.development
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env.development.local
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env.local
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env.production
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env.production.local
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env.test
-rw-r--r--   1 runner runner       0 Dec 26 08:09 .env.test.local
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/zhang-2022 entries/zhang-2022/* transcripts/zhang-2022; wc -c docs/protocol.md; cat docs/protocol.md | head -c 24000
```

**Agent calls Bash**

```bash
tail -c +24001 docs/protocol.md
```

```
sessions, decoding the annotations with the labels shifted in time), and name any
session where this could not be established. A description that a check
supports but does not prove is reported as consistent with the data, not as
shown. Where they disagree, trust the data, say so in the notebook,
and record it as a finding. A check that passed is not a finding: the
notebook shows it, and the entry's README says which checks were made.

Show each problem in the data with code. Give it a cell of its own, tagged
`finding-<short-name>`, that loads only what it needs and prints the values
that show the problem (the two recordings' correlation, the timestamps that
are not seconds, the counts that differ), in a few lines that a reader could
copy and run. The finding in the attempt record names that cell, and the
dataset's page links to it, as a claim's outcome links to the cell that
tests it.

### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.
[... 417 more lines not kept]
```

```
-rw-r--r-- 1 runner runner   9287 Dec 26 07:59 entries/zhang-2022/README.md
-rw-r--r-- 1 runner runner   1113 Dec 26 07:59 entries/zhang-2022/entry.yaml
-rw-r--r-- 1 runner runner 139376 Dec 26 07:59 entries/zhang-2022/reproduce_zhang_2022.ipynb
-rw-r--r-- 1 runner runner     63 Dec 26 07:59 entries/zhang-2022/requirements.in
-rw-r--r-- 1 runner runner 103766 Dec 26 07:59 entries/zhang-2022/requirements.lock.txt
-rw-r--r-- 1 runner runner  11003 Dec 26 07:59 entries/zhang-2022/rsc.py

entries/zhang-2022:
total 300
drwxr-xr-x   2 runner runner   4096 Dec 26 07:59 .
drwxr-xr-x 565 runner runner  20480 Dec 26 07:59 ..
-rw-r--r--   1 runner runner   9287 Dec 26 07:59 README.md
-rw-r--r--   1 runner runner   1113 Dec 26 07:59 entry.yaml
-rw-r--r--   1 runner runner 139376 Dec 26 07:59 reproduce_zhang_2022.ipynb
-rw-r--r--   1 runner runner     63 Dec 26 07:59 requirements.in
-rw-r--r--   1 runner runner 103766 Dec 26 07:59 requirements.lock.txt
-rw-r--r--   1 runner runner  11003 Dec 26 07:59 rsc.py

transcripts/zhang-2022:
total 772
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rnE "wc-bd-rotates|180\.4|168\.6|proposed|22 reprod|not reproduced|WC-BD" entries/zhang-2022 --include=*.md --include=*.yaml --include=*.yml --include=*.py --include=*.json | cut -c1-400
```

```
entries/zhang-2022/README.md:31:| Twenty-two of the 48 BD cells (46%) are within-compartment bidirectional (WC-BD). | Partially reproduced, assumed |
entries/zhang-2022/README.md:32:| Within single compartments WC-BD cells have BD scores above the shuffle control (means 0.80 in lemon and 0.68 in vanilla) and autocorrelograms that differ from shuffle. | Partially reproduced, assumed |
entries/zhang-2022/README.md:33:| Where the two peaks of WC-BD cells are asymmetric within a compartment, the direction of the larger one rotates by about 180 degrees between the compartments (mean change in preferred direction 188 degrees). | Reproduced, assumed (a change to not reproduced is proposed) |
entries/zhang-2022/README.md:59:The second verification disagreed with one outcome, the rotation of the larger peak of WC-BD cells. With preferred directions
entries/zhang-2022/README.md:60:from the smoothed curve, as the criterion asks, the mean change is 168.6 degrees, just outside the accepted 169.2 to 206.8. The
entries/zhang-2022/README.md:61:recorded outcome used the deposited directions (180.4 degrees). A change to not reproduced is proposed and awaits a third round.
```

**Agent calls Bash**

```bash
cat entries/zhang-2022/README.md entries/zhang-2022/entry.yaml; cat attempts/zhang-2022-01.yaml; cat transcripts/zhang-2022/author-revise-2-report.md; ls executed/zhang-2022 questions/zhang-2022.yaml; ls attempts | head -3; grep -rln zhang-2022 --include=* . --exclude-dir=.git | head -30
```

```
<persisted-output>
Output too large (130.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d28d41f7-bc2d-464a-aa24-ab3539ca92e0/tool-results/bs69wwzl9.txt

Preview (first 2KB):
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
| The preferred direction of BC-TD cells rotates by about 90 degrees between adjacent compartments, following the compartment layout. | Reproduced, assumed |
| BC-TD cells show no bidirectional pattern in single compartments, with BD scores not different from zero. | Reproduced, assumed |
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/zhang-2022/reproduce_zhang_2022.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    if i in (0,1,2,3,4,62,63,66,67,68,69,70,71,72,73) or i>=130 or any(k in s for k in ('proposed','180.4','168.6','third round')):
        print('=====',i,c['cell_type'],c['metadata'].get('tags'));print(s)
E
```

```
===== 0 markdown None
# Reproducing Zhang et al. (2022) from Figshare 21647423

Paper. Environment Symmetry Drives a Multidirectional Code in Rat Retrosplenial Cortex. *Journal of Neuroscience* (2022).
[doi:10.1523/jneurosci.0619-22.2022](https://doi.org/10.1523/jneurosci.0619-22.2022). The claims were written from the
version of record in PubMed Central (PMC9761682). The figures were not seen.

Dataset. [Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1. The paper cites the item
without a version, and version 1 is the only one.

What it holds. One zip with three MATLAB tables (67 TD, 48 BD and 102 HD cells, one row per cell and trial) and the authors' code.
The tables have spike times, tuning curves, dwell maps and derived measures. There are no positions, no head direction samples, no LFP,
no subregions and no cells outside the three classes.

Outside inputs. None. The deposited code is used where the paper leaves a definition open.

Claims that depend on a blocked claim. The four claims about shares of all recorded cells are blocked, as the unselected cells are
missing. The cells those claims select are deposited, so the claims that use only the selected cells are tested.

TD, BD and HD stand for tetradirectional, bidirectional and head direction cells, MD for TD and BD together. BC and WC stand for
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A45 "fig4c-wc-bd-rotates-180" claims/zhang-2022.yaml; grep -ln "round: 3" attempts/*.yaml | head -4; python tools/entry.py --help | head -30; git status --short | head
```

```
720:- id: fig4c-wc-bd-rotates-180
721-  statement: Where the two peaks of WC-BD cells are asymmetric within a compartment, the direction of the
722-    larger one rotates by about 180 degrees between the compartments (mean change in preferred direction
723-    188 degrees).
724-  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 3;
725-    Figure 4Cii and 4Ciii
726-  quote: Where the two peaks of the within-compartment tuning curves were asymmetric, the direction of the
727-    large/small peaks rotated by ∼180° between the two subcompartments (Fig.
728-    4C ii, iii); between-compartment correlations were significantly different from shuffle,
729-    Kolmogorov–Smirnov test, D = 0.51, p < 0.001; mean ΔPFD = 188°, circular V-test against 180°, V =
730-    6.54, p = 0.024
731-  statistics:
732-  - about: cross-correlogram against shuffle
733-    test: Kolmogorov-Smirnov test
734-    statistic: D = 0.51
735-    p: 0.001
736-    p_relation: "<"
737-  - about: change in preferred direction against 180 degrees
738-    test: circular V-test
739-    statistic: V = 6.54
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; sed -n 45,75p ../entries/zhang-2022/README.md; wc zhang-2022-01.yaml; grep -nE "^[a-z]|^- |^  - claim|proposed|^  [a-z_]+:" zhang-2022-01.yaml | cut -c1-160 | head -150; grep -nE "180\.4|168\.6|188|proposed|WC-BD|wc-bd-rot|stored (preferred )?direction" zhang-2022-01.yaml | cut -c1-220
```

```
| A two-component Gaussian mixture on the waveform features separates the classes. Of 102 HD cells 77 (75.5%) fall in the short-latency cluster 1, against 6 of 115 MD cells (94.8% of MD cells are in cluster 2), and the clusters differ in latency and amplitude. | Reproduced |
| HD cells fire at shorter intervals than MD cells, which the paper takes as a higher firing rate, their latency to the interspike interval half-peak being about half (42 ms against 88 ms for TD and 90 ms for BD). | Partially reproduced |
| HD cells are burstier than MD cells (burst index 0.23 against 0.10 for both TD and BD). | Partially reproduced |
| The strength of theta phase modulation does not differ between TD, BD and HD cells. | Reproduced |
| In single compartments HD cells have narrower tuning curves (109 degrees) than MD cells that are unidirectional there (134 degrees for TD and 139 degrees for BD). | Not reproduced, assumed |
| Isolation distance, L ratio and refractory period contamination do not differ between the directional cells and the recorded population as a whole, so cluster quality does not explain the findings. | Blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

"Assumed" marks an outcome that rests on a choice of method the paper leaves open or describes
differently from its code. The reasons are in the attempt record,
[`attempts/zhang-2022-01.yaml`](../../attempts/zhang-2022-01.yaml).

The second verification disagreed with one outcome, the rotation of the larger peak of WC-BD cells. With preferred directions
from the smoothed curve, as the criterion asks, the mean change is 168.6 degrees, just outside the accepted 169.2 to 206.8. The
recorded outcome used the deposited directions (180.4 degrees). A change to not reproduced is proposed and awaits a third round.

Checks made on the data: cells per rat against Table 2, trial lengths, mean firing rates, t
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zhang-2022/author-revise-2-report.md; ls -la executed 2>&1 | head; ls questions | grep zhang-2022; grep -lE "^- round: 3|^  round: 3|round: 3" attempts/*.yaml | wc -l; grep -rn '"round"' -A12 schema* tools/*.json 2>/dev/null | head -40; ls; nproc
```

```
cat: transcripts/zhang-2022/author-revise-2-report.md: No such file or directory
ls: cannot access 'executed': No such file or directory
ls: cannot access 'questions': No such file or directory
grep: attempts/*.yaml: No such file or directory
0
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
anderson-2025-01.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
armstrong-2026-01.yaml
arsenault-2019-01.yaml
[... 620 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; f=attempts/zhang-2022-01.yaml; sed -n 1,23p $f; sed -n 473,505p $f; sed -n 556,617p $f; sed -n 1120,1175p $f; sed -n 1470,1500p $f; sed -n 1605,1741p $f; cat transcripts/zhang-2022/author-revise-2-report.md; ls executed questions 2>&1| grep -i zhang
```

```
Sat Dec 26 08:09:48 UTC 2026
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
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for g in $(grep -lE "round: 3" attempts/*.yaml | head -4); do echo "#### $g"; python3 - $g <<'E'
import sys,yaml
d=yaml.safe_load(open(sys.argv[1]))
for v in d['verifications']:
    if v.get('round')==3: print(yaml.safe_dump(v,sort_keys=False,width=120)[:3500])
E
done; grep -rn "def rotation_claim" -A32 entries/zhang-2022/reproduce_zhang_2022.ipynb | cut -c1-260; grep -n -i "clockwise" attempts/zhang-2022-01.yaml entries/zhang-2022/rsc.py claims/zhang-2022.yaml entries/zhang-2022/*.ipynb | cut -c1-330
```

```
800:    "def rotation_claim(group, mu, claim_id):\n",
801-    "    f = np.array([tuning(u) for u in G[group]])\n",
802-    "    x = cross_measure(f, f[:, :, None])[0][1]\n",
803-    "    ang = x.argmax(-1) * 6\n",
804-    "    v, p = rsc.v_test(ang, mu)\n",
805-    "    m = x.mean(0)\n",
806-    "    print(f\"{group}, n = {len(ang)}: peak angles, clockwise: {sorted(ang.tolist())}\")\n",
807-    "    print(f\"  V-test against {mu}: V = {v:.2f}, p = {p:.2g}; circular mean {rsc.circ_mean(ang):.1f}; mean correlogram peaks at {m.argmax() * 6}, all peaks {peaks(m)}\")\n",
808-    "    print(\"  cells within 45 degrees, by rat:\", by_rat(G[group], away(ang, mu) < 45))\n",
809-    "    return ang, v, p, ks_seeds(claim_id, G[group], cross_measure)\n",
810-    "\n",
811-    "for group in (\"BC-TD\", \"loose BC-TD\"):\n",
812-    "    res = rotation_claim(group, 90, \"fig2a-bc-td-rotates-90\")"
813-   ]
814-  },
815-  {
816-   "cell_type": "markdown",
817-   "id": "c022",
818-   "metadata": {},
819-   "source": [
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
grep -lE "reviewed: .?Round 3" attempts/*.yaml | tail -4; f=$(grep -lE "reviewed: .?Round 3" attempts/*.yaml | tail -1); [ -n "$f" ] && grep -nE -A40 "reviewed: .?Round 3" $f; ls paper; grep -rnoiE ".{200}(ΔPFD|clockwise adjacent|PFD).{200}" paper --include=*.txt --include=*.md | head -20; grep -n "PFD" entries/zhang-2022/rsc.py; python3 - <<'E'
import json
n=json.load(open('entries/zhang-2022/reproduce_zhang_2022.ipynb'))
for i in (5,6,7,8,9,10,11,12,90,91): 
    c=n['cells'][i]; print('=====',i); print(''.join(c['source'])[:2500])
E
```

```
attempts/yang-2019-01.yaml
attempts/yemini-2021-02.yaml
attempts/zhu-2023-02.yaml
attempts/zhuang-2025-01.yaml
1446:  reviewed: Round 3. Only the proposed change of outcome for figs2ijk-ppx-washout and the analysis behind it in
1447-    the full executed notebook of the author-revise-2 run (commit 558a65705), cells 32 to 36, with the helper
1448-    module, the claims file and the attempt record. Nothing else was reviewed. Report in transcripts/001177/verifier-3-report.md.
1449-  results:
1450-  - claim: figs2ijk-ppx-washout
1451-    agrees: true
1452-    outcome: reproduced
1453-    reason: Cell 32 prints the p-values from the fits made by friedman_block, with the four PPX sessions and every
1454-      washout session, n = 30 and no failed fits; cell 35 builds its tables from the same objects. Baseline against
1455-      PPX OFF gives A p = 1, K p = 0.0278 and AUC p = 0.00717 on the pooled error, and icd.rm_oneway computes the
1456-      pooled comparison in the standard way (standard error sqrt(2 MSE/n), (k-1)(n-1) degrees of freedom, p times
1457-      3), as Prism does when sphericity is assumed. K (baseline 0.258, PPX 0.321, washout 0.419) and AUC (3.95, 2.90,
1458-      3.38) after washout sit on the PPX side of baseline; these are medians and the means compared by the ANOVA are
1459-      not printed, but Dunn's test on K is significant in the same direction (p = 0.020), so there is no sign the
1460-      direction reverses. The pooled error is chosen because it fits the paper's own printed p-values better (all
1461-      six comparisons against five for paired t tests, and AUC p < 0.01), not because it gives the outcome, and the
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import json,re
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
p='entries/zhang-2022/reproduce_zhang_2022.ipynb'
raw=open(p).read(); n=json.loads(raw); C=n['cells']
def setc(i,s): C[i]['source']=s.splitlines(keepends=True)
s=''.join(C[71]['source'])
s=sub(s,'''    print("     changes", sorted(d.round(1)''','''    r = rsc.circ_mean(-d % 360)
    print(f"     counted the other way (vanilla to lemon, or anticlockwise): circular mean {r:.1f}, within tolerance {169.2 <= r <= 206.8}; V = {rsc.v_test(-d % 360, 180)[0]:.2f}")
    print("     changes", sorted(d.round(1)''')
s+='''
r = rsc.circ_mean(-res[0] % 360)
print(f"  counted the other way: circular mean {r:.1f}, within tolerance {169.2 <= r <= 206.8}; V = {rsc.v_test(-res[0] % 360, 180)[0]:.2f}")'''
setc(71,s)
setc(72,'''**Result: not reproduced, on an assumption.** The criterion takes the largest peaks as M1 defines them, on the boxcar curve. The change between compartments then has a circular mean of 168.6 degrees, 0.6 below the accepted 169.2 to 206.8, while the V-test holds (V = 8.34, p = 0.0034) and the cross-correlogram differs from the substitute shuffle. By cross-correlogram peaks (b) the V-test is not significant (V = 3.11, p = 0.16) and the mean of 162.2 degrees is outside too, with seven of 19 cells peaking within 6 degrees of 0. A mean outside tolerance under both readings is "not reproduced otherwise". What fails is the match with the printed mean. The V-test under (a) supports a rotation of about 180 degrees.

The outcome depends on the direction in which the change is counted, which the paper does not give. Here it runs from lemon to vanilla, clockwise, as for the other rotation claims. Counted the other way the mean is 191.4 degrees, inside the range and closer to the paper's 188, the V-test and the KS test do not change, and the claim would be reproduced. The convention is kept, since reversing it for this claim alone after seeing the result would be choosing by outcome.

The miss is small and depends on other details too. Numbering the same bins in steps of exactly 6 degrees gives 169.3, just inside, and the 21 cells chosen with boxcar scores give 173.0. The code's bin centres are used, as they are the directions the deposited curves were made with. The stored preferred directions, the peaks of the unsmoothed curve, give 180.4 (V = 8.52, p = 0.0028). The outcome was reproduced on these until the third verification. For BC-BD cells the stored directions give V = 4.78 where the paper prints 4.76, and the boxcar ones 6.38, so the paper's own test may have used the unsmoothed curve.''')
s=''.join(C[134]['source'])
s=sub(s,'| fig4c-wc-bd-rotates-180 | Reproduced, assumed (a change to not reproduced is proposed) |','| fig4c-wc-bd-rotates-180 | Not reproduced, assumed |')
s=sub(s,'- The recorded outcome of `fig4c-wc-bd-rotates-180` uses the stored preferred directions, from the unsmoothed curve, where the criterion asks for the boxcar curve. The proposed change follows the criterion.',
'- `fig4c-wc-bd-rotates-180` takes preferred directions from the boxcar curve, as the criterion asks, and counts the change from lemon to vanilla, clockwise. The paper does not give the direction of subtraction, and it decides the outcome. The mean is 168.6 degrees this way and 191.4 the other way, with 169.2 to 206.8 accepted.')
setc(134,s)
ind=1; out=json.dumps(n,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else '')
open(p,'w').write(out)

p='entries/zhang-2022/README.md'; s=open(p).read()
s=sub(s,'Reproduced, assumed (a change to not reproduced is proposed)','Not reproduced, assumed')
i=s.index('The second verification disagreed'); j=s.index('Checks made on the data')
s=s[:i]+'''The rotation of the larger peak of WC-BD cells was recorded as reproduced until the third verification, from the deposited
directions (mean change 180.4 degrees). With directions from the smoothed curve, as the criterion asks, the mean is 168.6 degrees,
just outside the accepted 169.2 to 206.8, and the outcome is now not reproduced. It depends on the direction in which the change is
counted, which the paper does not give. Counted from vanilla to lemon the mean is 191.4 degrees, inside the range. The test against
180 degrees is significant either way, so the outcome does not count against a rotation of about 180 degrees.

'''+s[j:]
open(p,'w').write(s)

p='attempts/zhang-2022-01.yaml'; s=open(p).read()
i=s.index('  - claim: fig4c-wc-bd-rotates-180\n    outcome'); j=s.index('  - claim: bd-unclassified-share\n    outcome')
o=s[i:j]
o=sub(o,'    outcome: reproduced\n','    outcome: not_reproduced\n'); o=sub(o,'measured: 180.4','measured: 168.6')
a=o.index("    notes: '"); b=o.index('    deviations:')
o=o[:a]+'''    notes: "With the largest peaks of the boxcar curve (M1), reading (a), the change between compartments
      has a circular mean of 168.6 degrees, 0.6 below the accepted 169.2 to 206.8. The V-test holds (V =
      8.34, p = 0.0034) and the cross-correlogram differs from the substitute shuffle. By cross-correlogram
      peaks (b) the V-test is not significant (V = 3.11, p = 0.16) and the mean, 162.2 degrees, is outside
      too, with seven of 19 cells peaking within 6 degrees of 0. The mean is outside tolerance under both
      readings, so the criterion gives not reproduced. What fails is the match with the printed mean. The
      V-test under (a) supports a rotation of about 180 degrees. The outcome depends on the direction of
      subtraction, which the paper does not give. Counted from vanilla to lemon, or anticlockwise, the
      mean is 191.4 degrees, inside the range, with the same V-test and KS test, and the claim would be
      reproduced. The result is also close to the limit. The same bins numbered in steps of exactly 6 degrees
      give 169.3, just inside, the curve smoothed as in the deposited code gives 165.1, and the 21 cells
      chosen with boxcar scores give 173.0. The deposited directions, the peaks of the unsmoothed curve,
      give 180.4 (V = 8.52, p = 0.0028), and the outcome rested on them until the third verification. The
      paper prints V = 6.54, p = 0.024 for 22 cells. The mean cross-correlogram has peaks of nearly equal
      height at 0 and 180 degrees (0.56 and 0.55), so for a twofold pattern reading (b) is close to a tie.
      With the boxcar directions five of the 19 changes are more than 45 degrees from 180, and with the
      deposited ones eight. Open for the paper's authors: is the change in preferred direction taken from
      the smoothed or the unsmoothed curve, and from which compartment to which, in which sense?"
'''+o[b:]
a=o.index('      - The angle per cell is reading'); b=o.index('      - Directions from the boxcar curve')
o=o[:a]+'''      - Both readings of the angle per cell, (a) and (b), are run, and both give not reproduced. The measured
        value is that of (a), the first the criterion lists.
      - The direction of subtraction is not given in the paper, and the criterion does not name it as open.
        With two compartments 'the one clockwise adjacent' (Figure 2 legend) does not fix an order. The
        change is taken from lemon to vanilla, clockwise. Assumed, because it is the convention of the
        other rotation claims, and kept because reversing it for this claim alone after seeing the result
        would be choosing by outcome. It decides the outcome, as the reverse gives 191.4 degrees, inside
        the range.
      - Preferred directions are the peaks of the boxcar curve, as Methods (HD polar plot) and M1 say and
        as in fig6a-preferred-directions-uniform. The deposited directions are the peaks of the unsmoothed
        curve (mapHD.m, line 54) and are shown as a variant.
'''+o[b:]
o=o[:o.index('    proposed:')]
s=s[:i]+o+s[j:]
s=sub(s,'''      of the unsmoothed curve, as in the deposited code and the deposited directions? The mean change
      is 168.6 degrees with the first and 180.4 with the second, and the paper gives 188. For BC-BD cells
      the printed V of 4.76 is close to the second (4.78) and not to the first (6.38).
''','''      of the unsmoothed curve, as in the deposited code and the deposited directions? The mean change
      is 168.6 degrees with the first and 180.4 with the second, and the paper gives 188. For BC-BD cells
      the printed V of 4.76 is close to the second (4.78) and not to the first (6.38). From which compartment
      to which, and in which sense, is the change counted? The 168.6 degrees run from lemon to vanilla,
      clockwise. The other way they are 191.4, which is within the accepted range, so the answer decides
      the outcome.
''')
if not s.endswith('\n'): s+='\n'
s+='''  - date: '2026-12-26'
    kind: agent
    by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
    reviewed: Round 3. Only the proposed change of outcome for fig4c-wc-bd-rotates-180 and the analysis
      behind it, in the full executed notebook, with the claims file and the attempt record. The verifier
      read the printed outputs and did not re-run the notebook. It recomputed the means, V, p and the counts
      within 45 degrees from the angles printed in cell 71, and they agree. It could not determine which
      direction of subtraction, or which curve, the paper's authors used. Its report is transcripts/zhang-2022/verifier-3-report.md.
    results:
      - claim: fig4c-wc-bd-rotates-180
        agrees: true
        outcome: not_reproduced
        reason: 'Yes, narrowly; keep `assumed: true`. With the largest peaks of the boxcar curve (M1),
          the mean is 168.6°, below the accepted 169.2 to 206.8. Reading (b) fails both its V-test and
          the mean (cell 71). The result depends on the direction of subtraction, which neither the criterion
          nor the record names as open. Reversing the order or the sense turns 168.6° into 191.4°, which
          is inside the range and closer to the paper''s 188°. Reading (a) with M1 would then meet every
          condition for "reproduced". I missed this in rounds 1 and 2. I still agree with the proposal.
          The convention is the one used for the other rotation claims, and head direction sense is supported
          by the cylinder rotations (cell 11). Reversing it for this claim alone, after seeing the result,
          would be choosing by outcome. The outcome means that the printed mean was not matched within
          the set tolerance. It does not count against a rotation of about 180°, which the V-test under
          (a) supports.'
        response: Outcome changed to not reproduced, measured value changed to 168.6 and the proposal removed.
          The direction of subtraction is now a stated assumption in the deviations and part of the question
          to the paper's authors, and cell 71 prints the result counted the other way for every variant
          of (a) and for (b). The result text, the summary and the README say that it decides the outcome.
'''
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && git diff --stat && git diff entries/zhang-2022/*.ipynb | head -90; date -u; time python tools/entry.py all entries/zhang-2022 2>&1 | tail -30
```

```
attempts/zhang-2022-01.yaml                   | 97 +++++++++++++++++----------
 entries/zhang-2022/README.md                  | 10 +--
 entries/zhang-2022/reproduce_zhang_2022.ipynb | 16 +++--
 3 files changed, 77 insertions(+), 46 deletions(-)
diff --git a/entries/zhang-2022/reproduce_zhang_2022.ipynb b/entries/zhang-2022/reproduce_zhang_2022.ipynb
index 97165260..c9fae819 100644
--- a/entries/zhang-2022/reproduce_zhang_2022.ipynb
+++ b/entries/zhang-2022/reproduce_zhang_2022.ipynb
@@ -1494,12 +1494,16 @@
     "    v, p = rsc.v_test(d, 180)\n",
     "    m = rsc.circ_mean(d)\n",
     "    print(f\"  {name}: circular mean {m:.1f}, within tolerance {169.2 <= m <= 206.8}; V = {v:.2f}, p = {p:.4f}; within 45 degrees of 180: {int((away(d, 180) < 45).sum())}/{len(d)}\")\n",
+    "    r = rsc.circ_mean(-d % 360)\n",
+    "    print(f\"     counted the other way (vanilla to lemon, or anticlockwise): circular mean {r:.1f}, within tolerance {169.2 <= r <= 206.8}; V = {rsc.v_test(-d % 360, 180)[0]:.2f}\")\n",
     "    print(\"     changes\", sorted(d.round(1).tolist()), \"| within 45 degrees, by rat\", by_rat(G[\"WC-BD\"], away(d, 180) < 45))\n",
     "G[\"WC-BD, boxcar scores\"] = [u for u, m in zip(cells[\"BD\"], readings[\"boxcar scores (troughs both), deposited r\"][\"WC-BD\"]) if m]\n",
     "e = pfd_change_curve(\"WC-BD, boxcar scores\", BOX)\n",
     "print(f\"  boxcar curve (M1), the {len(e)} cells chosen with boxcar scores: circular mean {rsc.circ_mean(e):.1f}, V = {rsc.v_test(e, 180)[0]:.2f}, p = {rsc.v_test(e, 180)[1]:.4f}\")\n",
     "print(\"(b) cross-correlogram peaks:\")\n",
-    "res = rotation_claim(\"WC-BD\", 180, \"fig4c-wc-bd-rotates-180\")"
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob,yaml,collections
f=[x for x in glob.glob('executed/zhang-2022/*.ipynb')]; print(f)
n=json.load(open(f[0])); 
for i in (62,71): print(''.join(''.join(o.get('text','')) for o in n['cells'][i]['outputs']))
print([i for i,c in enumerate(n['cells']) for o in c.get('outputs',[]) if o['output_type']=='error'])
d=yaml.safe_load(open('attempts/zhang-2022-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']), [o['claim'] for o in d['outcomes'] if 'proposed' in o], len(d['verifications']))
import subprocess
old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/zhang-2022-01.yaml']))
print([a['claim'] for a,b in zip(d['outcomes'],old['outcomes']) if a!=b], d['verifications'][:2]==old['verifications'], len(d['findings'])==len(old['findings']))
E
git diff | grep '^+' | grep -nE "—|\brather\b"; grep -rn "is proposed\|awaits" entries/zhang-2022 attempts/zhang-2022-01.yaml; git status --short | grep -v '^??'; date -u
```

```
['executed/zhang-2022/reproduce_zhang_2022.ipynb']
BC-BD, n = 9: peak angles, clockwise: [156, 162, 168, 168, 180, 180, 180, 180, 192]
  V-test against 180: V = 8.80, p = 1.7e-05; circular mean 174.0; mean correlogram peaks at 180, all peaks [(18, -0.2, 0.08), (180, 0.59, 0.88)]
  cells within 45 degrees, by rat: {'890': '5/5', '891': '1/1', '892': '1/1', '912': '1/1', '975': '1/1'}
  KS, 0.5 s segments, cross-correlogram: (a) pooled D 0.23 to 0.23, p <= 4.4e-25; (b) mean curves D 0.55 to 0.58, p <= 1.1e-08
  KS, Poisson, cross-correlogram: (a) pooled D 0.24 to 0.25, p <= 1.3e-28; (b) mean curves D 0.58 to 0.58, p <= 8.6e-10
  from the stored preferred directions (unsmoothed curve): mean 169.0, V = 4.78, p = 0.012 (paper V = 4.76, p = 0.012)
  from the preferred directions of boxcar curves (M1): mean 157.7, V = 6.38, p = 0.0013

(a) change in preferred direction, 19 cells (paper 188, accepted 169.2 to 206.8; V = 6.54, p = 0.024)
  boxcar curve (M1), the code's bin centres: circular mean 168.6, within tolerance False; V = 8.34, p = 0.0034; within 45 degrees of 180: 14/19
     counted the other way (vanilla to lemon, or anticlockwise): circular mean 191.4, within tolerance True; V = 8.34
     changes [0.0, 6.1, 6.1, 12.2, 36.5, 139.9, 147.0, 153.1, 164.3, 171.4, 171.4, 176.5, 176.5, 183.5, 188.6, 189.6, 201.8, 206.9, 207.9] | within 45 degrees, by rat {'863': '1/1', '887': '2/2', '889': '0/1', '891': '1/1', '892': '1/2', '910': '2/3', '912': '3/3', '974': '3/4', '975': '1/1', '976': '0/1'}
  boxcar curve (M1), bins numbered in steps of 6 degrees: circular mean 169.3, within tolerance True; V = 8.34, p = 0.0034; within 45 degrees of 180: 14/19
     counted the other way (vanilla to lemon, or anticlockwise): circular mean 190.7, within tolerance True; V = 8.34
     changes [0.0, 6.0, 6.0, 12.0, 36.0, 138.0, 150.0, 156.0, 162.0, 174.0, 174.0, 174.0, 174.0, 186.0, 186.0, 192.0, 204.0, 204.0, 210.0] | within 45 degrees, by rat {'863': '1/1', '887': '2/2', '889': '0/1', '89
[... 23 more lines not kept]
```

**Agent**

Round 3 is recorded for `zhang-2022-01`. One outcome changed and no proposals stand. `python tools/entry.py all entries/zhang-2022` finished with 0 errors, and the revised conclusions match the new outputs. Nothing is committed.

**Changed outcome:** `fig4c-wc-bd-rotates-180` goes from reproduced to **not reproduced**, still marked `assumed: true`. The verifier agreed, narrowly.
- **Reading (a), the difference of preferred directions:** the mean change is 168.6°, just below the accepted 169.2° to 206.8°. The V-test and KS test both hold.
- **Reading (b), the cross-correlogram peaks:** it fails both its V-test (p = 0.16) and the mean (162.2°).
- **Record:** `measured` is now 168.6 instead of 180.4, and `proposed` is removed.

**The outcome depends on the direction of subtraction.** The verifier raised this in round 3, and the paper does not say how the change is signed.
- **Effect:** the analysis counts from lemon to vanilla, clockwise, as the other rotation claims do. Counted the other way, the mean is 191.4°, which would make the claim reproduced.
- **Why I kept the convention:** reversing it for this claim alone, after seeing the result, would be choosing by outcome.
- **What the result means:** the printed mean was not matched. It does not count against a rotation of about 180°, which the V-test under (a) supports.

**Other updates**
- The notebook cell for this claim now also prints the means counted the other way, for each version of (a) on the main 19 cells and for (b).
- The direction of subtraction is now a stated assumption and part of the question to the paper's authors.
- The claim's result text, the notebook summary, the README and the attempt notes match the new outcome.

The record now has 21 reproduced, 9 partially reproduced, 3 not reproduced and 8 blocked, the counts the verifier expected. No other outcome changed.

## End of run

16 turns, 3 minutes, $0.99 at API prices, result: success.
