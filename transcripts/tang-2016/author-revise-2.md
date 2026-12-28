# tang-2016 · author-revise-2 · run 52040633640

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/tang-2016 paper questions transcripts/tang-2016 attempts 2>/dev/null | head -80; cat transcripts/tang-2016/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c6c618d5-fabc-46a0-b965-122a4b0856b0/tool-results/bbzk4z7dd.txt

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
Sun Dec 27 01:59:05 UTC 2026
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
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '45,330p' docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '331,900p' docs/protocol.md
```

```
the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
     (`claim`, `question`, the passage of the paper, and why the misreading
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR entries/tang-2016 paper | head -60; ls questions transcripts/tang-2016 executed/tang* ; wc attempts/tang-2016-01.yaml claims/tang-2016.yaml; cat tools/entry.py | head -80; git status --short | head
```

```
entries/tang-2016:
total 224
drwxr-xr-x   2 runner runner   4096 Dec 27 01:52 .
drwxr-xr-x 558 runner runner  20480 Dec 27 01:52 ..
-rw-r--r--   1 runner runner   7713 Dec 27 01:52 README.md
-rw-r--r--   1 runner runner    915 Dec 27 01:52 entry.yaml
-rw-r--r--   1 runner runner  16317 Dec 27 01:52 lgn.py
-rw-r--r--   1 runner runner 115350 Dec 27 01:52 reproduce_tang_2016.ipynb
-rw-r--r--   1 runner runner     36 Dec 27 01:52 requirements.in
-rw-r--r--   1 runner runner  52592 Dec 27 01:52 requirements.lock.txt

paper:
total 100
drwxr-xr-x  2 runner runner  4096 Dec 27 01:58 .
drwxr-xr-x 21 runner runner  4096 Dec 27 01:59 ..
-rw-r--r--  1 runner runner 91872 Dec 27 01:58 10.1371-journal.pone.0146017.txt
executed/tang-2016:
reproduce_tang_2016.ipynb
result.json

[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,520p' attempts/tang-2016-01.yaml
```

```
schema_version: 3
id: tang-2016-01
datasets:
- archive: dryad
  id: b2t22
  version: '2614'
  doi: 10.5061/dryad.b2t22
  relation: primary
paper: doi:10.1371/journal.pone.0146017
date: 2026-12-26
entry: tang-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '521,1000p' attempts/tang-2016-01.yaml
```

```
its median. The Methods say only that polarity comes from the receptive field; the sign at the stored
    centre, which differs in 7 units, is shown as a variant.'
- claim: fig10f-on-higher-low50
  outcome: not_reproduced
  notebook: reproduce_tang_2016.ipynb
  output: claim:fig10f-on-higher-low50
  measured:
  - 0.785
  - 0.937
  notes: The low50 does not differ significantly under any reading (p from 0.095 to 0.98), and with the
    amplitude as the fitted rate it is lower in ON units (0.79 against 0.98 Hz over all fitted units),
    the opposite of the paper. With the polarity read at the stored centre that opposite difference has
    p = 0.033 over all fitted units and 0.046 over those band-pass by the peak.
  deviations:
  - 'Assumed: ON or OFF is the sign of the largest deviation of the stored spike-triggered average from
    its median. The Methods say only that polarity comes from the receptive field; the sign at the stored
    centre, which differs in 7 units, is shown as a variant.'
- claim: on-off-overlap-size-rates
  outcome: reproduced
  notebook: reproduce_tang_2016.ipynb
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/tang-2016/result.json; ls -la executed/tang-2016; cat entries/tang-2016/README.md entries/tang-2016/entry.yaml; cat entries/tang-2016/lgn.py; cat transcripts/tang-2016/author-revise-1-report.md
```

```
{
 "entry": "tang-2016",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_tang_2016.ipynb",
   "ok": true,
   "seconds": 28,
   "error": null
  }
 ]
}
total 340
drwxr-xr-x 3 runner runner   4096 Dec 27 01:41 .
drwxr-xr-x 3 runner runner   4096 Dec 27 01:58 ..
-rw-r--r-- 1 runner runner    311 Dec 27 01:41 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 01:41 .venv
-rw-r--r-- 1 runner runner 324448 Dec 27 01:41 reproduce_tang_2016.ipynb
-rw-r--r-- 1 runner runner    165 Dec 27 01:41 result.json
# Tang, Ardila Jimenez, Chakraborty & Schultz (2016) from Dryad b2t22
[... 496 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad/b2t22/2614; python3 - <<'E'
import nbformat
nb=nbformat.read('executed/tang-2016/reproduce_tang_2016.ipynb',4)
import sys
o=open('/tmp/claude/nb.txt','w') if __import__('os').path.isdir('/tmp/claude') else open('nbdump.txt','w')
for i,c in enumerate(nb.cells):
    print(f"\n##### [{i}] {c.cell_type} {c.metadata.get('tags','')} {c.get('id')}",file=o)
    print(c.source,file=o)
    for x in c.get('outputs',[]):
        t=x.get('text') or x.get('data',{}).get('text/plain','')
        print('--- OUT\n'+t,file=o)
print(o.name)
E
wc /tmp/claude/nb.txt nbdump.txt; grep -n -A45 'id: fig1e-circular' claims/tang-2016.yaml
```

```
total 58308
drwxr-xr-x 2 runner runner     4096 Dec 27 01:41 .
drwxr-xr-x 3 runner runner     4096 Dec 27 01:53 ..
-rw-r--r-- 1 runner runner    36444 Dec 27 01:41 README_for_cells.pdf
-rw-r--r-- 1 runner runner 59656499 Dec 27 01:41 cells.mat
-rw-r--r-- 1 runner runner     1882 Dec 27 01:41 samplePlots.m
nbdump.txt
wc: /tmp/claude/nb.txt: No such file or directory
  2585  26787 173422 nbdump.txt
  2585  26787 173422 total
119:- id: fig1e-circular-fields
120-  statement: Receptive fields are mostly circular; 139 of 185 units (75.1%) have a horizontal to vertical
121-    radius ratio between 0.7 and 1.3.
122-  source: Figure 1E; Results, paragraph 7
123-  quote: Based on this criterion, 75.1% (139/185) of the units in the data set displayed circular receptive
124-    fields.
125-  expected:
126-    quantity: units with circular receptive fields
127-    value: 75.1
128-    tolerance: 7.51
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,900p' nbdump.txt | cut -c1-1500 | head -c 60000
```

```
<persisted-output>
Output too large (51.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c6c618d5-fabc-46a0-b965-122a4b0856b0/tool-results/bdb9azrq7.txt

Preview (first 2KB):
##### [0] markdown  c000
# Reproducing Tang et al. (2016) from Dryad b2t22

Paper: Tang J, Ardila Jimenez SC, Chakraborty S, Schultz SR (2016). Visual Receptive Field Properties of Neurons in
the Mouse Lateral Geniculate Nucleus. *PLOS ONE*. [doi:10.1371/journal.pone.0146017](https://doi.org/10.1371/journal.pone.0146017).
The claims file was written from the full text of the version of record (PMC4712148).

Dataset: [DRYAD:b2t22](https://doi.org/10.5061/dryad.b2t22), version id 2614. It is the only version Dryad lists
(version number 1), so there was no other to choose, and the paper cites none. Files, with the MD5 of Dryad's file list, which
the staged copies match:

| File | MD5 | SHA-256 of the copy read |
|---|---|---|
| cells.mat | 097ca093b6b4ec21489cb21e2212769b | 476c79ae62508423fb757236213f33e3334f9ba0569e497d9cfc8a8ff10a2ae2 |
| README_for_cells.pdf | 5a22d591e5447b49fbeab4a0b947f9f4 | e4a7ee9ee1efb06840f6787727d4b24a77421954b2b07a272d0f2aa39c4905ef |
| samplePlots.m | a069755d50a4d69c3afe5123e4904e28 | cfa04530643c5b96a100bb6c758f97631e4c176147ee20218155476674f4e490 |
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '901,1750p' nbdump.txt | cut -c1-2500
```

**Agent calls Bash**

```bash
sed -n '1751,2585p' nbdump.txt | cut -c1-3500
```

```
<persisted-output>
Output too large (60.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c6c618d5-fabc-46a0-b965-122a4b0856b0/tool-results/bz7obdzvb.txt

Preview (first 2KB):
which does not match either. The nearest variant is the contrast set alone less the spontaneous rate (131 units), with
6.77 (3.46, 13.0), but its maximum is 28.2. The spatial frequency set alone less the spontaneous rate has a median of
6.67 and a maximum of 34.5, both within the tolerances. It is not the paper's measure: the paper takes the maximum
over any grating and calls a line of 2.25x "125% higher than the baseline", which describes a rate that is not
subtracted. It also fails the paper's other two numbers: its slope on the spontaneous rate is 1.56, and it exceeds the
spontaneous rate in 158 units, not 183 (cell of fig2b-evoked-slope).

##### [38] markdown  c037
### evoked-above-spontaneous

> The evoked rate exceeds the spontaneous rate in 183 of 185 units (98.9%).

##### [39] code ['claim:evoked-above-spontaneous'] c038
for name, v in SPONT.items():
    k = evoked > v
    print(f"{name}: {k.sum()} of {N} ({100 * k.mean():.1f}%, {within(100 * k.mean(), 98.9, 9.89)}); smallest difference {(evoked - v).min():.2f} spikes/s")
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (57.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c6c618d5-fabc-46a0-b965-122a4b0856b0/tool-results/bu1ht7lcs.txt

Preview (first 2KB):
    for a in "ab":
        g = CM[k]["c50_" + a][w]
        print(f"{k}, amplitude ({a}): {msem(g)} ({within(g.mean(), .51, .02)}); no such point in {g.isna().sum()}")
    h = Pc[k][w, 3]
    print(f"   variant, parameter h: {msem(h)}, median {np.median(h):.3f}")
print("stored c_c50 (h), those of the 128 inside the printed range 0.10 to 0.98:", msem(c50_s[in_range]), "of", w.sum())
g = CM["constrained"].c50_b[c_ok["constrained"]]
print("  per mouse, median (constrained, b):", g.groupby(units.mouse[g.index]).median().round(2).to_dict())
fig, ax = plt.subplots(figsize=(6.2, 3))
ax.hist(g, np.arange(0, 1.01, .1), color=BLUE, edgecolor="white", lw=2)
ax.axvline(.51, color=MUTED, ls="--")
ax.set(xlabel="contrast at 50% of the response at full contrast", ylabel="cells", title="C50, amplitude above b; dashed, the paper's mean")
plt.show()
print("C50 below the lowest contrast tested (0.10):", {f"{k}, ({a})": int((CM[k]["c50_" + a][c_ok[k]] < .1).sum()) for k in ("constrained", "stored") for a in "ab"})
--- OUT
constrained, amplitude (a): 0.362 +/- 0.016 (n = 100, range 0.0333 to 0.808) (OUTSIDE); no such point in 4
[... 10 more lines not kept]
```

**Agent**

The report's points are mostly about wording, plus a few added outputs. I'm reading the executed notebook in full before I edit it.

**Agent calls Read**

```json
{
 "file_path": "nbdump.txt",
 "offset": 1,
 "limit": 640
}
```

```
1	
2	##### [0] markdown  c000
3	# Reproducing Tang et al. (2016) from Dryad b2t22
4	
5	Paper: Tang J, Ardila Jimenez SC, Chakraborty S, Schultz SR (2016). Visual Receptive Field Properties of Neurons in
6	the Mouse Lateral Geniculate Nucleus. *PLOS ONE*. [doi:10.1371/journal.pone.0146017](https://doi.org/10.1371/journal.pone.0146017).
7	The claims file was written from the full text of the version of record (PMC4712148).
8	
9	Dataset: [DRYAD:b2t22](https://doi.org/10.5061/dryad.b2t22), version id 2614. It is the only version Dryad lists
10	(version number 1), so there was no other to choose, and the paper cites none. Files, with the MD5 of Dryad's file list, which
11	the staged copies match:
12	
13	| File | MD5 | SHA-256 of the copy read |
14	|---|---|---|
15	| cells.mat | 097ca093b6b4ec21489cb21e2212769b | 476c79ae62508423fb757236213f33e3334f9ba0569e497d9cfc8a8ff10a2ae2 |
16	| README_for_cells.pdf | 5a22d591e5447b49fbeab4a0b947f9f4 | e4a7ee9ee1efb06840f6787727d4b24a77421954b2b07a272d0f2aa39c4905ef |
17	| samplePlots.m | a069755d50a4d69c3afe5123e4904e28 | cfa04530643c5b96a100bb6c758f97631e4c176147ee20218155476674f4e490 |
18	
19	What it holds: For 185 units: spike times of every grating and flicker trial, mean tuning curves, the authors' fitted
20	curves for spatial frequency and contrast, receptive field maps with fitted centres and radii, and derived values. It holds
[... 620 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nbdump.txt",
 "offset": 640,
 "limit": 560
}
```

```
640	Stored curve better than the free fit by more than 0.005 in variance explained: sf 0 , c 0
641	Stored curve better than the constrained fit by more than 0.005: sf 44
642	
643	
644	##### [15] code ['finding-fit-criterion'] c014
645	import numpy as np
646	import lgn
647	cells = lgn.load()
648	for s, printed in (("sf", 92), ("c", 128)):
649	    v, e = [], []
650	    for c in cells:
651	        if lgn.has(c, s):
652	            x, y = c[s + "_tuning"][:, 0], c[s + "_tuning"][:, 1]
653	            fit = np.interp(x, *c[s + "_curvefit"].T)
654	            v.append(1 - ((y - fit) ** 2).sum() / ((y - y.mean()) ** 2).sum())
655	            e.append(((y - fit) ** 2).sum() / y.max() ** 2)
656	    v, e = np.array(v), np.array(e)
657	    print(f"{s}: stored curves that explain at least 95% of the variance {(v >= .95).sum()}; with a summed squared error "
658	          f"of the peak-normalised rates below 0.05 {(e < .05).sum()}; printed {printed}. "
659	          f"Lowest variance explained among the latter {v[e < .05].min():.3f}")
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nbdump.txt",
 "offset": 1200,
 "limit": 700
}
```

```
1200	   (b) by the 50% points, amplitude (b): {'low': 30, 'band': 16, 'neither': 14, 'high': 1}; units whose type changes: 0
1201	   largest change of a measure in a well fitted unit (Hz): {'p': '0.0005', 'low_a': '4e-05', 'high_a': '3e-05', 'low_b': '1e-05', 'high_b': '0.0008'} ; measures defined in one fit only: 0
1202	
1203	
1204	##### [61] markdown  c060
1205	**Result: not reproduced.** No reading matches. By the fitted peak, 57 of 61 units (93.4%) are band-pass, 3 low-pass
1206	and 1 high-pass, so band-pass is just above the tolerance (up to 92.95%). By the 50% points, 42 (68.9%) or 16 (26.2%)
1207	are band-pass. Band-pass tuning is the commonest type under the first two readings, and all three types occur under
1208	each. With the peak free in the fit no unit changes its type, and no measure of a well fitted unit changes by more
1209	than 0.001 Hz, so this and the following temporal frequency claims do not depend on that choice.
1210	
1211	##### [62] markdown  c061
1212	### fig4-bandpass-cutoffs
1213	
1214	> In band-pass cells the median high50 is 6.0 Hz (quartiles 5.3 and 7.0), the median low50 1.40 Hz (1.07 and 1.60) and
1215	> the median bandwidth 4.70 Hz (4.07 and 5.60).
1216	
1217	##### [63] code ['claim:fig4-bandpass-cutoffs'] c062
1218	for amp in "ab":
1219	    TFM["bw_" + amp] = TFM["high_" + amp] - TFM["low_" + amp]
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nbdump.txt",
 "offset": 1900,
 "limit": 690
}
```

```
1900	rank correlation of the stored index with each reading: {'(a) (i)': np.float64(0.1), '(a) (ii': np.float64(0.03), '(b) (i)': np.float64(0.27), '(b) (ii': np.float64(0.17)}
1901	  per mouse, transient (b, i): m0696 8/8, m0697 1/1, m0703 5/5, m0704 22/22, m0706 6/6, m0709 9/9, m0710 11/11, m0711 12/12, m0712 18/19, m0713 19/20, m0717 5/5, m0718 2/2, m0719 5/5, m0720 6/6
1902	
1903	response onset found (s), stimulus with more spikes, units: {0.0: 69, 0.05: 42, 0.1: 12, 0.15: 6, 0.2: 1, 0.25: 1}
1904	Onset from one half of the presentations, index from the other half (each half in turn), which removes the bias of the largest rise:
1905	   (i) stimulus with more spikes: transient [125, 129] of 131 (95.4% and 98.5%, within and within); in both halves 124
1906	   (i) stimulus of the unit's sign: transient [128, 129] of 131 (97.7% and 98.5%, within and within); in both halves 127
1907	
1908	--- OUT
1909	   (ii) both pooled: transient [129, 129] of 131 (98.5% and 98.5%, within and within); in both halves 128
1910	Null: each unit's spikes placed at random in the phase (no response), stimulus with more spikes, percent transient, mean of 20 draws:
1911	
1912	--- OUT
1913	   seed + 0: from stimulus onset 48.5, from the largest rise 92.0 (range 87.8 to 97.7), from the largest rise of the other half 48.0
1914	
1915	--- OUT
1916	   seed + 1000: from stimulus onset 49.2, from the largest rise 90.6 (range 85.5 to 94.7), from the largest rise of the other half 49.2
1917	
1918	--- OUT
1919	   seed + 2000: from stimulus onset 48.8, from the largest rise 91.0 (range 87.0 to 95.4), from the largest rise of the other half 47.9
[... 667 more lines not kept]
```

**Agent calls Bash**

```bash
for c in sf-low-pass-half fig3b-preferred-sf fig3c-cutoff-sf fig5-low-high-pass-values table2-linearity-index on-off-other-properties-comparable dsos-noncircular fig2b-evoked-slope; do awk -v c="- id: $c" '$0==c{p=1;print;next} /^- id: /{p=0} p' claims/tang-2016.yaml; done; grep -n -i -E 'penetration|low-pass|lowpass|band-pass|cut-?off|preferred spatial' paper/*.txt | cut -c1-900; cat questions/README.md | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d,indent=1))" | grep -n -A90 '"verifications"' | head -200; rm nbdump.txt; ls schemas; grep -n "ENCORE_LOCAL_DATA" -r tools docs | head
```

```
400:  "verifications": {
401-   "type": "array",
402-   "items": {
403-    "type": "object",
404-    "additionalProperties": false,
405-    "required": [
406-     "date",
407-     "kind",
408-     "by",
409-     "results"
410-    ],
411-    "properties": {
412-     "date": {
413-      "type": "string",
414-      "format": "date"
415-     },
416-     "kind": {
417-      "enum": [
418-       "agent",
419-       "person",
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/tang-2016; cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import lgn, numpy as np
from collections import Counter
cells=lgn.load()
w=[c for c in cells if c["f_spikes"].size]
print(Counter(c["f_spikes"].dtype.names for c in w))
for c in w[:3]+w[-2:]:
    print({k:(c["f_spikes"][k][0,0].shape, round(float(np.concatenate([a.ravel() for a in c["f_spikes"][k][0,0].ravel()]).max()),3), sum(a.size for a in c["f_spikes"][k][0,0].ravel())) for k in c["f_spikes"].dtype.names})
print(sorted({n for n in lgn.session_table(cells).session if n.startswith('m0679')}))
E
../../executed/tang-2016/.venv/bin/python $TMPDIR/t.py; python3 -c "
import json;n=json.load(open('reproduce_tang_2016.ipynb'));print(type(n['cells'][7]['source']),n['cells'][7]['id'],[c['id'] for c in n['cells']][:12])"; head -c 300 reproduce_tang_2016.ipynb; cd ../..; tail -c 200 entries/tang-2016/reproduce_tang_2016.ipynb; git status --short executed | head -3
```

```
Counter({('spk_on', 'spk_off', 'spk_onoff', 'spk_offon'): 131})
{'spk_on': ((400, 1), 0.601, 3627), 'spk_off': ((400, 1), 0.6, 4150), 'spk_onoff': ((400, 1), 1.202, 7777), 'spk_offon': ((399, 1), 1.202, 7764)}
{'spk_on': ((400, 1), 0.601, 4655), 'spk_off': ((400, 1), 0.601, 908), 'spk_onoff': ((400, 1), 1.202, 5563), 'spk_offon': ((399, 1), 1.202, 5555)}
{'spk_on': ((400, 1), 0.601, 1407), 'spk_off': ((400, 1), 0.567, 889), 'spk_onoff': ((400, 1), 1.168, 2296), 'spk_offon': ((399, 1), 1.202, 2289)}
{'spk_on': ((10, 20), 0.969, 2000), 'spk_off': ((10, 20), 1.002, 2090), 'spk_onoff': ((10, 20), 1.996, 4157), 'spk_offon': ((10, 20), 1.971, 3384)}
{'spk_on': ((10, 20), 0.949, 735), 'spk_off': ((10, 20), 0.997, 1514), 'spk_onoff': ((10, 20), 1.981, 2321), 'spk_offon': ((10, 20), 1.951, 1672)}
['m0679_mea1', 'm0679_mea2', 'm0679_mea3', 'm0679_mea4']
<class 'list'> c007 ['c000', 'c001', 'c002', 'c003', 'c004', 'c005', 'c006', 'c007', 'c008', 'c009', 'c010', 'c011']
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Tang et al. (2016) from Dryad b2t22\n",
    "\n",
    "Paper: Tang J, Ardila Jimenez SC, Chakraborty S, Schultz SR (2016). Visual Receptive Field Properties of Neurons in\n",
    "the w from the stored responses."
   ]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json
P='entries/tang-2016/reproduce_tang_2016.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def get(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=get(i); assert s.count(a)==1,(i,s.count(a),a[:60]); put(i,s.replace(a,b))
def app(i,s): put(i,get(i)+"\n"+s)
rep('c007','import lgn\n','import numpy as np\nimport lgn\n')
rep('c007','                              expected_by_chance=by_chance))','                              expected_by_chance=by_chance, expected_percent=100 * by_chance / len(trains[small][0])))')
rep('c007','print(pairs[pairs.percent >= 20].round(1).to_string(index=False))','print(pairs[pairs.percent >= 20].round(2).to_string(index=False))')
app('c007','''print("Lag of the pairs above 40%: spike time differences (larger less smaller), the 0.1 ms bin with most of them, and the share of the")
print("coincidences within 10 ms that lie in the 0.5 ms around it (2.5% if flat):")
for _, p in pairs[pairs.percent >= 40].iterrows():
    A, B = trains[p.i][0], trains[p.j][0]
    d = np.concatenate([B[np.searchsorted(B, t - .01):np.searchsorted(B, t + .01)] - t for t in A]) * 1000
    h, e = np.histogram(d, np.arange(-10.05, 10.1, 0.1))
    m = e[h.argmax()] + 0.05
    print(f"  {p.smaller} / {p.larger}: lag {m:.1f} ms, {100 * (np.abs(d - m) < 0.25).mean():.0f}%")''')
put('c008','''print("Correlation of the two receptive fields in the pairs above 40%:")
for _, p in pairs[pairs.percent >= 40].iterrows():
    r = np.corrcoef(cells[p.i]["rf_sta_lat"].ravel(), cells[p.j]["rf_sta_lat"].ravel())[0, 1]
    print(f"  {p.smaller} / {p.larger}: r = {r:.2f}")
drop = np.zeros(N, bool)
drop[pairs[pairs.percent >= 40].i.values] = True
print("Units left out in the check 'without shared units' below:", drop.sum(), "of", N)''')
app('c010','''sig_fixed = sig.copy()
for i in np.where(bad)[0]:
    sig_fixed[i] = lgn.fit_rf(cells[i])[2:4]
for name, q in (("stored radii", sig), ("with these fits replaced by a refit of the stored average", sig_fixed)):
    print(f"circular fields (ratio 0.7 to 1.3), {name}: {((q[:, 0] / q[:, 1] >= .7) & (q[:, 0] / q[:, 1] <= 1.3)).sum()} of {len(q)}")''')
app('c011','''kinds = {tuple(c["f_spikes"].dtype.names) for c in cells if c["f_spikes"].size}
print("fields of the structure f_spikes in all", has_f.sum(), "units that have it:", kinds)
print("cells of trials in each, and last spike (s), in one unit of each kind of session:")
for d in (0.6, 1.0):
    s = cells[np.where(dur == d)[0][0]]["f_spikes"]
    print(f"   {d} s:", {k: (s[k][0, 0].shape, round(max(float(a.max()) for a in s[k][0, 0].ravel() if a.size), 2)) for k in s.dtype.names})''')
app('c012','''per = units.groupby("mouse").session.unique()
print("mouse numbers with more than three penetrations (the paper: limited to three per animal):", {m: sorted(s) for m, s in per.items() if len(s) > 3})''')
app('c068','''print("Chance: how often at least 5 of the 9 printed values are paired when 8 high50 and 10 low50 values are drawn at random from 0.3 to 9.6 Hz (4000 draws):")
seed = zlib.crc32(b"tang-2016/fig5-low-high-pass-values")
for extra in (0, 1000, 2000, 3000, 4000):
    rng, out = np.random.default_rng(seed + extra), []
    for name, draw in (("even in log frequency", lambda n: np.exp(rng.uniform(np.log(.3), np.log(9.6), n))), ("even in frequency", lambda n: rng.uniform(.3, 9.6, n))):
        k = np.array([pairs_within(draw(8), [1.1, 6.2, 6.2, 6.8]) + pairs_within(draw(10), [1.4, 1.7, 2.3, 4.1, 5.4]) for _ in range(4000)])
        out.append(f"{name} {100 * (k >= 5).mean():.1f}% (mean {k.mean():.1f} paired)")
    print(f"   seed + {extra}: " + "; ".join(out))''')
app('c083','''q = lin(np.where(w, near["free"], best), spont)
r9 = np.abs(q[:, 0] / q[:, 1])
print(f"Mann-Whitney, all nine DS/OS ({np.median(r9[sel]):.2f}) against the {(w & ~sel).sum()} other well fitted units ({np.median(r[w & ~sel]):.2f}) (not in the paper): "
      f"p = {stats.mannwhitneyu(r9[sel], r[w & ~sel]).pvalue:.3g}")''')
app('c130','''print("\\nWithout the units that share spikes with another (the five smaller units of the pairs above 40%), the six measures:")
for name, v, w in tests:
    p1, p2 = pair(v, w & ~drop)
    print(f"   {name}: n = {(w & ~drop & np.isfinite(v)).sum()}, p = {p1:.4f} (polarity at the centre {p2:.4f})")
NOSH = pd.DataFrame([(m, k, *pair(v, w & ~drop)) for m, k, v, w in ROWS], columns=["measure", "reading", "p_main", "p_centre"])
print("   every reading, without those units:")
print(NOSH.groupby("measure").agg(readings=("p_main", "size"), min_p_main=("p_main", "min"), below_05_main=("p_main", lambda x: int((x < .05).sum())),
                                  min_p_centre=("p_centre", "min"), below_05_centre=("p_centre", lambda x: int((x < .05).sum()))).round(4).to_string())
print("   readings below 0.05 with the main polarity:", [(m, k, round(p, 4)) for m, k, p, _ in NOSH.itertuples(index=False) if p < .05])''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
tail -c1 entries/tang-2016/reproduce_tang_2016.ipynb | xxd; cp entries/tang-2016/reproduce_tang_2016.ipynb $TMPDIR/orig.ipynb
python3 $TMPDIR/edit1.py; git diff --stat
export ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614; date -u; time python3 tools/entry.py all entries/tang-2016 2>&1 | tail -20
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open('executed/tang-2016/reproduce_tang_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['id'] in sys.argv[1:]:
        print('=====',i,c['id']); print(''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs']))
E
python3 $TMPDIR/show.py c007 c008 c010 c011 c012 c068 c083 c130 | cut -c1-420
```

```
00000000: 0a                                       .
 entries/tang-2016/reproduce_tang_2016.ipynb | 72 ++++++++++++++++++++++-------
 1 file changed, 55 insertions(+), 17 deletions(-)
Sun Dec 27 02:00:39 UTC 2026
Installed kernelspec registry-tang-2016 in executed/tang-2016/.venv/share/jupyter/kernels/registry-tang-2016
0 error(s)
pass  reproduce_tang_2016.ipynb  (43 s)

real	1m0.151s
user	1m57.297s
sys	0m4.830s
===== 7 c007
Pairs of units in one session, spikes of the smaller unit that coincide within 0.5 ms with the larger's
(all spikes of the four grating sets):
                   smaller                     larger   i   j  spikes  shared  percent  expected_by_chance  expected_percent
 ID:13. ch6-3 - m0711_mea1  ID:10. ch5-4 - m0711_mea1  63  61    8917    6991    78.40               45.20              0.51
 ID:21. ch9-9 - m0713_mea2 ID:24. ch10-6 - m0713_mea2  23  24   11786    7767    65.90              148.43              1.26
ID:30. ch13-3 - m0712_mea1  ID:18. ch7-3 - m0712_mea1  54  50   15395    8160    53.00              169.18              1.10
  ID:6. ch4-2 - m0704_mea2   ID:5. ch3-5 - m0704_mea2  96  95   10544    4888    46.36               88.73              0.84
 ID:8. ch2-10 - m0679_mea2  ID:10. ch3-7 - m0679_mea2 169 170    4096    1876    45.80               29.66              0.72
[... 252 more lines not kept]
```

**Agent**

The added outputs are in, and none of them changes an outcome. Without the shared units, no ON/OFF measure crosses 0.05. Next I'm correcting the text in the notebook and the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json, textwrap, re
P='entries/tang-2016/reproduce_tang_2016.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def get(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def res(i,outcome,body): put(i,textwrap.fill(f"**Result: {outcome}.** "+' '.join(body.split()),118,break_long_words=False,break_on_hyphens=False))
def sub(i,a,b):
    """Replace inside a one-paragraph result, whatever its line breaks."""
    s=' '.join(get(i).split()); a=' '.join(a.split()); assert s.count(a)==1,(i,s.count(a),a)
    put(i,textwrap.fill(s.replace(a,' '.join(b.split())),118,break_long_words=False,break_on_hyphens=False))
def rep(i,a,b):
    s=get(i); assert s.count(a)==1,(i,a); put(i,s.replace(a,b))
rep('c000',"Random numbers are drawn only for the null of the flicker index (`fig9c-mostly-transient`), with\nthe claim's seed.",
 "Random numbers are drawn only for the null of the flicker index (`fig9c-mostly-transient`) and the\nchance level of the matches in `fig5-low-high-pass-values`, each with the claim's seed.")
sub('c027',"within the tolerance, so failed fits in the file account for the miss.",
 "within the tolerance. The failed fits alone do not explain the miss, since a refit of every unit misses too; the percentage is within the tolerance only when those 11 fits, and no others, are replaced or left out.")
sub('c036',"The nearest variant is the contrast set alone less the spontaneous rate (131 units), with 6.77 (3.46, 13.0), but its maximum is 28.2. The spatial frequency set alone less the spontaneous rate has a median of 6.67 and a maximum of 34.5, both within the tolerances. It is not the paper's measure:",
 "Of the single grating sets less the spontaneous rate, the spatial frequency set has a median of 6.67 and a maximum of 34.5, both within the tolerances. The temporal frequency set has a closer median (6.91) but a maximum of 38.7, and the contrast set (131 units) is nearest in its quartiles only (3.46 and 13.0), with a median of 6.77 and a maximum of 28.2. The spatial frequency set less the spontaneous rate is not the paper's measure:")
sub('c042',"Taking one grating set alone gives no match either: without subtraction the direction set has a slope of 2.26, but its R2 values are 0.28, 0.76 and 0.53, and it was given to 139 units only.",
 "Taking one grating set alone gives no match either, but the direction set without subtraction comes very close: its slope is 2.26, within the tolerance, and its R2 about the mean is 0.278, against a lower bound of 0.279. It exceeds the spontaneous rate in all but two of its units (137 of 139), where the paper has all but two of 185. It is not the paper's measure, since it was given to 139 units only, the paper takes the maximum over any grating, and its median of 8.98 spikes/s is outside the tolerance of fig2a-evoked-rate.")
sub('c048',"so the outcome rests on the free fit.",
 "so the outcome rests on the free fit and on reading (a), both assumptions. Reading (a) is preferred because the paper takes the preferred frequency as the peak of the fitted function and leaves the low-pass units out of it. Under reading (b) units whose fitted curve peaks at 0 c/deg count as band-pass (next section).")
sub('c051',"Reading (b) gives 0.030, just outside the tolerance.",
 "Reading (b) gives 0.030, just outside the tolerance, so with the free fit the outcome also rests on reading (a), an assumption (see sf-low-pass-half).")
sub('c054',"With band-pass defined by the measured means (reading b) the median is 0.184, outside the tolerance.",
 "With band-pass defined by the measured means (reading b) the median is 0.184, outside the tolerance. The outcome therefore rests on two assumptions, band-pass by the fitted peak and the amplitude above b. It does not rest on leaving kc and ks free: the constrained fits give 0.149 and 0.157, both within. The amplitude above b is supported by the stored cut-offs, which follow a rule close to it in 177 of 185 units.")
sub('c069',"With twice as many values as printed, some of these matches are expected by chance.",
 "This is little evidence. With twice as many values as printed, matches are expected by chance: when 8 and 10 values are drawn at random over the band presented, at least 5 of the 9 printed values are paired in 17% to 18% of draws (even in log frequency) or 33% to 34% (even in frequency), over five seeds.")
sub('c078',"With only that fit replaced, 3 of 9 are non-circular, the paper's number.",
 "With only that fit replaced, 3 of 9 are non-circular, the paper's number, but a refit of every unit misses it from the other side.")
sub('c084',"The difference is not significant (p = 0.88 for the 3 against the rest).",
 "Neither difference is significant: p = 0.19 for all nine against the other 82 well-fitted units (median 0.88), and p = 0.88 for the 3 against the rest.")
sub('c096',"The 87 units were found from the printed range, so this match suggests what was done and is not independent evidence.",
 "The 87 units were found from the printed range, so this match suggests what was done and is not independent evidence. One thing speaks against it: the largest c_c50 among them is 0.919 (next section), where the printed range ends at 0.98.")
sub('c099',"As for the gain, those units were picked by the printed range.",
 "As for the gain, those units were picked by the printed range. Their values run from 0.102 to 0.919, so they do not reach the printed upper end of 0.98.")
sub('c104',"though it still rests on counting from the response onset.",
 "though it still rests on counting from the response onset. The rule stays lenient even so: the window starts at the largest rise and earlier bins are dropped, so nearly any repeatable peak counts as transient.")
sub('c112',"The stored h, limited to 0.10 to 0.98, gives 0.47 and 0.57 (p = 0.017), the printed values.",
 "The stored h, limited to 0.10 to 0.98, gives 0.47 and 0.57 (p = 0.017), both within tolerance of the printed 0.47 and 0.56.")
sub('c131',"The same holds for every other reading of each measure, 52 in all, over the fits, the spontaneous period, the treatment of negative responses and the flicker window (smallest p 0.051 for OSI, 0.060 for the cut-off, 0.061 for the preferred frequency).",
 "None of the 52 rows of the table of readings is below 0.05 either (smallest p 0.051 for OSI, 0.060 for the cut-off, 0.061 for the preferred frequency). They vary the fits, the spontaneous period, the treatment of negative responses and the flicker window; they include the six main readings, and the stored DSI and OSI repeat the main ones. Without the five units that share spikes with a larger one, no reading is below 0.05 (OSI p = 0.066, smallest 0.057, for F1/F0).")
sub('c131',"which would make the outcome partial.","which would make the outcome partial; without the five units only OSI does (p = 0.035), which would be partial too.")
s=get('c135'); i=s.index("### Differences from the paper's method")
put('c135',s[:i]+"""### Differences from the paper's method

The tuning curves were fitted again, since the paper gives no starting values or bounds, and units were kept by the
variance explained, as the paper words it. The authors' stored curves suggest that two of their three counts came from
another rule. The contrast gain and C50 follow the Methods' definitions, which the stored values do not. ON and OFF come
from the sign of the stored average, as the file has no label. The choices the paper leaves open were run under each
reading.

### Findings about the dataset

- In six pairs of units from one session, 45% to 78% of the smaller unit's spikes coincide within 0.5 ms with the larger
  unit's, at one fixed lag of at most 0.2 ms. Fifteen of 698 pairs share at least 20%. The overlap is partial. Leaving out
  the five smaller units of the six pairs changed no outcome where this was checked.
- `c_gain` and `c_c50` are the fit parameters Rmax - b and h, of a fit to peak-normalised rates, not the contrast gain and
  C50 of the Methods. `c_c50` is above 1, beyond full contrast, in 41 of 131 units.
- No unit has a location, a polarity label or a temporal frequency fit.
- 42 units from six sessions have flicker phases of 1.0 s with 200 presentations each, where the paper describes 0.6 s and
  400.
- Eleven units have a degenerate stored receptive field fit. With only those fits replaced, fig1e-circular-fields and
  dsos-noncircular are within tolerance. With every unit refitted both still miss, so these fits do not fully account for
  the misses.
- 137 units have direction indices, not 129. The unit names hold 17 mouse numbers, not 20, and one of them (m0679) has four
  penetrations, where the paper says at most three per animal.

### Findings about the paper

- The printed numbers of well-fitted units for spatial frequency and contrast (92 and 128) are those of the stored curves
  with a summed squared error below 0.05, not of the 95% of the variance the paper states. That this was the rule used is an
  inference, and it does not explain the count for temporal frequency.
- The printed contrast gain and mean C50 match the stored fit parameters over 87 of the 128 units, not the quantities the
  Methods define. The 87 units were chosen here from the printed range, so this too is an inference.
- The scale of F1/F0 is not given, and no reading gives the printed values.
- The printed evoked rates do not follow from the largest stored response to any grating.
""".rstrip('\n'))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/tang-2016/reproduce_tang_2016.ipynb $TMPDIR/after1.ipynb
python3 $TMPDIR/edit2.py && git diff --stat
python3 - <<'E'
import yaml
t=open('attempts/tang-2016-01.yaml').read(); d=yaml.safe_load(t)
for w in (100,99,101,98,102):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
E
grep -rn "assumed" claims/tang-2016.yaml | head; sed -n 480,520p <(python3 -c "
import json;print(json.dumps(json.load(open('schemas/attempt.schema.json')),indent=1))")
```

```
entries/tang-2016/reproduce_tang_2016.ipynb | 214 ++++++++++++++++++----------
 1 file changed, 140 insertions(+), 74 deletions(-)
100 True
99 False
101 False
98 False
102 False
         "minimum": 1
        },
        "agrees": {
         "description": "Whether the verifier agreed that the outputs show the finding and that it is critical.",
         "type": "boolean"
        },
        "severity": {
         "description": "The severity the verifier would give, where it differs.",
         "enum": [
          "critical",
          "major",
          "minor",
          "none"
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/tang-2016-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def n(c,a,b):
    a=' '.join(a.split()); b=' '.join(b.split()); s=O[c]['notes']; assert s.count(a)==1,(c,s.count(a),a); O[c]['notes']=s.replace(a,b)
n('fig1e-circular-fields',"within the tolerance, so failed fits in the file account for the miss.","within the tolerance. The failed fits alone do not explain the miss, since a refit of every unit misses too; the percentage is within the tolerance only when those 11 fits, and no others, are replaced or left out.")
n('fig1e-circular-fields',"while the percentage does not hold on the stored radii the criterion names.","while the percentage does not hold on the stored radii the criterion names. The verifier would call this not reproduced in both rounds.")
n('fig2a-evoked-rate',"The nearest variant is the contrast set alone less the spontaneous rate (131 units), with 6.77 (3.46, 13.0), but its maximum is 28.2. The spatial frequency set alone less the spontaneous rate has a median of 6.67 and a maximum of 34.5, both within the tolerances. It is not the paper's measure:","Of the single grating sets less the spontaneous rate, the spatial frequency set has a median of 6.67 and a maximum of 34.5, both within the tolerances. The temporal frequency set has a closer median (6.91) but a maximum of 38.7, and the contrast set (131 units) is nearest in its quartiles only (3.46 and 13.0), with a median of 6.77 and a maximum of 28.2. The spatial frequency set less the spontaneous rate is not the paper's measure:")
n('fig2b-evoked-slope',"Taking one grating set alone gives no match either: without subtraction the direction set has a slope of 2.26, but its R2 values are 0.28, 0.76 and 0.53, and it was given to 139 units only.","Taking one grating set alone gives no match either, but the direction set without subtraction comes very close: its slope is 2.26, within the tolerance, and its R2 about the mean is 0.278, against a lower bound of 0.279. It exceeds the spontaneous rate in 137 of its 139 units. It is not the paper's measure, since it was given to 139 units only, the paper takes the maximum over any grating, and its median of 8.98 spikes/s is outside the tolerance of fig2a-evoked-rate.")
n('sf-low-pass-half',"so the outcome rests on the free fit.","so the outcome rests on the free fit and on reading (a), both assumptions.")
n('fig3b-preferred-sf',"Reading (b) gives 0.030, just outside the tolerance.","Reading (b) gives 0.030, just outside the tolerance, so with the free fit the outcome also rests on reading (a), an assumption.")
n('fig3c-cutoff-sf',"the median is 0.184, outside the tolerance.","the median is 0.184, outside the tolerance. The outcome therefore rests on two assumptions, band-pass by the fitted peak and the amplitude above b. It does not rest on leaving kc and ks free: the constrained fits give 0.149 and 0.157, both within. The stored cut-offs follow a rule close to the amplitude above b in 177 of 185 units.")
low=("Assumed: low-pass is reading (a), the fitted peak at or below 0.02 c/deg. The paper gives no numerical rule. It takes the preferred frequency as \"the frequency where the fitted function reached its peak amplitude\" (Methods, Data analysis) and leaves low-pass units out of it, and under reading (b), the largest measured mean at 0.02, units whose fitted curve peaks at 0 c/deg count as band-pass. ")
for c,t in (('sf-low-pass-half',"The claim matches under (a) and not (b)."),('fig3b-preferred-sf',"With the free fit the claim matches under (a) and not (b).")):
    D=O[c]['deviations']; assert D[1].startswith('The two readings of low-pass'); D[1]=low+t
O['fig3c-cutoff-sf']['deviations']=[low+"With the free fit the claim matches under (a) and not (b).",
 "Assumed: the amplitude is the fitted rate above b (reading b of the amplitude). Under the fitted rate itself no cell has a cut-off, and the stored cut-offs follow a rule close to reading (b).",
 "kc and ks of Eq. 2 are not held non-negative, as in sf-well-fitted. The outcome does not depend on this, since the constrained fits are within the tolerance too."]
n('fig5-low-high-pass-values',"With twice as many values as printed, some of these matches are expected by chance.","This is little evidence. With twice as many values as printed, matches are expected by chance: when 8 and 10 values are drawn at random over the band presented, at least 5 of the 9 printed values are paired in 17% to 18% of draws (even in log frequency) or 33% to 34% (even in frequency), over five seeds.")
n('table2-linearity-index',"The difference is not significant (p = 0.88 for the 3 against the rest).","Neither difference is significant: p = 0.19 for all nine against the other 82 well-fitted units (median 0.88), and p = 0.88 for the 3 against the rest.")
n('fig7e-contrast-gain',"and is not independent evidence.","and is not independent evidence. One thing speaks against it: the largest c_c50 among them is 0.919, where the printed range ends at 0.98.")
n('fig7f-c50',"those units were picked by the printed range.","those units were picked by the printed range. Their values run from 0.102 to 0.919, so they do not reach the printed upper end of 0.98.")
n('dsos-noncircular',"3 of 9 are non-circular, the paper's number.","3 of 9 are non-circular, the paper's number, but a refit of every unit misses it from the other side.")
n('fig9c-mostly-transient',"though it still rests on counting from the response onset.","though it still rests on counting from the response onset. The rule stays lenient even so: the window starts at the largest rise and earlier bins are dropped, so nearly any repeatable peak counts as transient.")
n('fig10b-on-lower-c50',"gives 0.47 and 0.57 (p = 0.017), the printed values.","gives 0.47 and 0.57 (p = 0.017), both within tolerance of the printed 0.47 and 0.56.")
n('on-off-other-properties-comparable',"The same holds for every other reading of each measure, 52 in all, over the fits, the spontaneous period, the treatment of negative responses and the flicker window (smallest p 0.051 for OSI, 0.060 for the cut-off, 0.061 for the preferred frequency).","None of the 52 rows of the table of readings is below 0.05 either (smallest p 0.051 for OSI, 0.060 for the cut-off, 0.061 for the preferred frequency). They include the six main readings, and the stored DSI and OSI repeat the main ones. Without the five units that share spikes with a larger one, no reading is below 0.05 (OSI p = 0.066, smallest 0.057, for F1/F0).")
n('on-off-other-properties-comparable',"which would make the outcome partial.","which would make the outcome partial; without the five units only OSI does (p = 0.035), which would be partial too.")
def f(i,a,b):
    s=F[i-1]['statement']; assert s.count(a)==1,(i,a); F[i-1]['statement']=s.replace(a,b)
f(1,"15 of 698 pairs share at least 20%.","15 of 698 pairs share at least 20%. The overlap is partial, as 22% to 55% of the smaller unit's spikes are not shared.")
f(4,"which are not described.","which its list of fields does not describe; its sample code for Figure 9A uses spk_onoff.")
f(6,"and the unit names hold 17 mouse numbers, where the paper has 20 mice.","and the unit names hold 17 mouse numbers, where the paper has 20 mice. One of them, m0679, has four penetrations (mea1 to mea4), where the paper says that penetrations were limited to three per animal.")
f(8,"The 87 units were found from the printed range, so the match suggests what was done and does not prove it.","The 87 units were found from the printed range, so the match suggests what was done and does not prove it. Their largest h is 0.919, below the 0.98 at which the printed C50 range ends.")

AG="I agree with 42 of 43 outcomes; this is one of them."
AS="I agree with 42 of 43 outcomes; this is one of them. The outcome is marked as resting on an assumption, which is stated and reasonable."
NC="No change."
S={
'fig1d-rf-centres':("Changed since round 1 (now partial): I agree.",NC),
'fig1e-circular-fields':("66.5% stored and 65.9% refit are both below 67.6% (cell 27), and the criterion gives no partial condition. The author used that same argument to move dsos-noncircular to not reproduced, so the two are treated differently. The case for partial is that \"mostly circular\" holds in every variant. This is a difference of judgement, and the text states the miss openly. The sentence \"so failed fits in the file account for the miss\" is too strong: refitting every unit still misses, at 65.9%, and only the selective replacement passes.",
 "Kept as partially reproduced, and no change is proposed; the disagreement stands. The two claims are treated differently because they say different things. dsos-noncircular is one count that must match exactly, with nothing else in it to hold. This claim says that fields are mostly circular and gives a percentage. The first part holds in every variant (65.9% to 70.7%) and the percentage misses the tolerance by about one point, which is the protocol's description of a partial result, an effect that is present but weaker. The sentence on failed fits was corrected here and in the summary: they do not explain the miss alone, since a refit of every unit misses too."),
'fig2a-evoked-rate':(AG+" \"The nearest variant is the contrast set alone less the spontaneous rate\" is not supported by cell 36. The temporal frequency set less spontaneous has a closer median (6.91 against 6.77) and a closer maximum (38.7 against 28.2), the spatial frequency set meets both tolerances, and the contrast set is nearest only in its quartiles.","No change of outcome. The sentence was replaced by one that compares the three sets as the verifier does."),
'fig2b-evoked-slope':(AG+" \"Taking one grating set alone gives no match either\" is true but very close, and the text does not say so. The direction set has a slope of 2.261 (within) and R2 (a) of 0.278, against a lower bound of 0.279 (cell 42).","No change of outcome. The text now says how close the direction set comes, and why it is not the paper's measure: 139 units only, one set where the paper takes any grating, and a median evoked rate outside the tolerance."),
'sf-low-pass-half':(AS+" It also needs reading (a) under the free fit. This is stated, but not marked \"Assumed\".","No change of outcome. Reading (a) is now marked as an assumption, with the passage of the Methods that supports it."),
'fig3b-preferred-sf':(AS+" It also needs reading (a) under the free fit. This is stated, but not marked \"Assumed\".","No change of outcome. Reading (a) is now marked as an assumption, with the passage of the Methods that supports it."),
'fig3c-cutoff-sf':("I agree with 42 of 43 outcomes; this is one of them. It names the wrong assumption. It says the outcome rests on free kc and ks, but the constrained fits also pass (0.149 and 0.157, cell 54). With the free fit it rests on low-pass reading (a) and amplitude (b), which are listed but not marked \"Assumed\".","No change of outcome. Low-pass reading (a) and amplitude (b) are now the two assumptions, each with its reason, and the text says that the outcome does not depend on leaving kc and ks free."),
'fig5-low-high-pass-values':("The text says some matches are expected by chance but gives no figure. I drew 8 and 10 random values over 0.3 to 9.6 Hz. At least 5 of 9 pairs occurred in 17% of draws (log-uniform) or 34% (uniform). The partial outcome meets the criterion but is little evidence.","No change of outcome. The same draw was added to the notebook under the claim's seed and four more, and gives 17% to 18% and 33% to 34%. The text now gives these figures and calls the match little evidence."),
'table2-linearity-index':(AG+" \"The difference is not significant (p = 0.88 for the 3 against the rest)\" tests the three units whose median is not higher. No test is printed for all nine (1.37 against 0.86).","No change of outcome. Added the test for all nine against the other 82 well-fitted units, p = 0.19, and the text gives both."),
'fig7e-contrast-gain':(AG+" The 87-unit match leaves out one piece of contrary evidence. The largest h in that subset is 0.919 (cell 99), while the printed C50 range ends at 0.98.","No change of outcome. The text and finding 8 now say so."),
'fig7f-c50':(AG+" The 87-unit match leaves out one piece of contrary evidence. The largest h in that subset is 0.919 (cell 99), while the printed C50 range ends at 0.98.","No change of outcome. The text and finding 8 now say so."),
'dsos-noncircular':("Changed since round 1 (now not reproduced): I agree. \"They account for the misses of fig1e-circular-fields and dsos-noncircular\" is too strong. Refitting every unit still misses, at 2 of 9 (cell 78). Only the selective replacement passes.","No change of outcome. The summary and this conclusion now say that a refit of every unit misses too."),
'fig9c-mostly-transient':("I now accept reproduced, resting on an assumption. With the onset taken from the other half of the presentations, 95.4% to 98.5% of units are transient, against 48% to 50% for random spikes (cell 104). The outcome still depends on counting from response onset. Stimulus onset gives at most 84.7%. The rule remains lenient. The window starts at the largest rise and earlier bins are dropped, so nearly any repeatable peak counts as transient.","No change of outcome. The conclusion now says that the rule stays lenient, and why."),
'fig10b-on-lower-c50':(AS+" The stored h \"gives 0.47 and 0.57 (p = 0.017), the printed values\", but the paper prints 0.56 for OFF, and cell 112 gives 0.569. That is within tolerance, not equal.","No change of outcome. The text now says within tolerance of the printed 0.47 and 0.56."),
'on-off-other-properties-comparable':(AS+" This is fragile, as the text says. OSI has p = 0.0512, and polarity at the centre gives 2 of 6 measures that differ, which would be partial. It was not repeated without the five shared units, although that could move OSI across 0.05. The 52 rows in cell 131 include the six main readings, and the stored DSI and OSI rows repeat the main ones, so they are not 52 other readings.","No change of outcome. Added all six measures and all 52 rows without the five units. None is below 0.05 with the main polarity, and OSI moves to p = 0.066; with the polarity at the centre only OSI differs (p = 0.035). The count of readings was corrected."),
}
assumed={c for c,o in O.items() if o.get('assumed')}; assert len(assumed)==10,assumed
R=[]
for o in d['outcomes']:
    c=o['claim']; bad=c=='fig1e-circular-fields'
    r,resp=S.get(c,(AS if c in assumed else AG,NC))
    R.append(dict(claim=c,agrees=not bad,outcome='not_reproduced' if bad else o['outcome'],reason=r,response=resp))
assert len(d['verifications'])==1
d['verifications'].append(dict(date='2026-12-27',kind='agent',by=d['verifications'][0]['by'],
 reviewed="The full executed notebook after the first revision, with its conclusions and summary, the helper module, the claims file, the README and the attempt record (transcripts/tang-2016/verifier-2-report.md). Cell numbers in the reasons are those of that notebook.",
 results=R,
 findings=[dict(finding=1,agrees=True,
  reason="Do the outputs show it? Yes, but the named cell does not show all of it. \"At one fixed lag of at most 0.2 ms\" is not in cell 7; it is in cell 8. Is critical right? Yes. These are spike trains that hold another unit's spikes, and probably one neuron partly split into two units. Nothing in the file shows it, and a correlation or independence analysis within a session would come out wrong. Two limits should be read with it. Overlap is partial: between 22% and 55% of the smaller unit's spikes are not shared, so \"consistent with\" is the right wording. Scale is small: three of the six pairs are one trio in m0711_mea1, and only five of 185 units were left out. No outcome changed where the notebook repeated the test without them.",
  response="Severity kept. The lags and the percentage expected by chance are now printed in the named cell, so that it shows the whole finding, and the statement says that the overlap is partial. On the trio, two of the six pairs above 40% are in m0711_mea1; the third pair of that trio shares 37% and is among the 15 pairs above 20%.")]))
yaml.safe_dump(d,open(P,'w'),sort_keys=False,allow_unicode=True,width=100)
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']))
E
python3 $TMPDIR/rec.py
git diff attempts | grep '^[-+]' | grep -n -i -E '—|\brather\b'; grep -n -i -E '—|\brather\b' entries/tang-2016/*.ipynb entries/tang-2016/README.md attempts/tang-2016-01.yaml | head
(ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614 python3 tools/entry.py check entries/tang-2016) & 
(python3 - <<'E'
import json
a,b=[{c['id']:''.join(c['source']) for c in json.load(open(p))['cells']} for p in ('entries/tang-2016/reproduce_tang_2016.ipynb','executed/tang-2016/reproduce_tang_2016.ipynb')]
print('text cells changed since the run:',[k for k in a if a[k]!=b[k]])
E
) & wait
```

```
Counter({'reproduced': 14, 'not_reproduced': 12, 'partially_reproduced': 11, 'blocked': 6})
text cells changed since the run: ['c000', 'c027', 'c036', 'c042', 'c048', 'c051', 'c054', 'c069', 'c078', 'c084', 'c096', 'c099', 'c104', 'c112', 'c131', 'c135']
0 error(s)
```

**Agent**

Only markdown changed since the last run, so one final clean run remains. I'll compare its outputs with the run I took the numbers from.

**Agent calls Bash**

```bash
sed -i 's/repeat the main ones, so they are not 52 other readings\./repeat the main ones./' $TMPDIR/rec.py
git checkout -q attempts/tang-2016-01.yaml && python3 $TMPDIR/rec.py
cp executed/tang-2016/reproduce_tang_2016.ipynb $TMPDIR/prev.ipynb
ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614 python3 tools/entry.py all entries/tang-2016 2>&1 | tail -3
python3 - <<'E'
import json,os,re
def outs(p): return {c['id']:''.join(''.join(o.get('text',[])) for o in c.get('outputs',[])) for c in json.load(open(p))['cells']}
n=outs('executed/tang-2016/reproduce_tang_2016.ipynb');p=outs(os.environ['TMPDIR']+'/prev.ipynb')
print('outputs that differ:',[k for k in n if n[k]!=p[k]])
import yaml
d=yaml.safe_load(open('attempts/tang-2016-01.yaml'))
nb=json.load(open('entries/tang-2016/reproduce_tang_2016.ipynb'))
s=''.join(nb['cells'][-1]['source'])
t=dict(re.findall(r'^\| ([\w-]+) \| (\w[^|:]*?)(?::[^|]*)? \|$',s,re.M))
print('summary mismatches:',[o['claim'] for o in d['outcomes'] if t.get(o['claim'])!=o['outcome'].replace('_',' ')])
r=d['verifications'][1]; print(len(r['results']),[x['claim'] for x in r['results'] if not x['agrees']],r['findings'][0]['finding'])
E
git diff HEAD --stat; git status --short | grep -v '^??'; date -u
```

```
Counter({'reproduced': 14, 'not_reproduced': 12, 'partially_reproduced': 11, 'blocked': 6})
Installed kernelspec registry-tang-2016 in executed/tang-2016/.venv/share/jupyter/kernels/registry-tang-2016
0 error(s)
pass  reproduce_tang_2016.ipynb  (43 s)
outputs that differ: []
summary mismatches: []
43 ['fig1e-circular-fields'] 1
 attempts/tang-2016-01.yaml                  | 439 ++++++++++++++++++++++++----
 entries/tang-2016/reproduce_tang_2016.ipynb | 214 +++++++++-----
 2 files changed, 525 insertions(+), 128 deletions(-)
 M attempts/tang-2016-01.yaml
 M entries/tang-2016/reproduce_tang_2016.ipynb
Sun Dec 27 02:04:36 UTC 2026
[This command modified 1 file you've previously read: attempts/tang-2016-01.yaml. Call Read before editing.]
```

**Agent**

The round 2 revision of `tang-2016-01` is finished. No outcome changed and none is proposed, so there is nothing for a third round to review. The 43 claims stay at 14 reproduced, 11 partially reproduced, 12 not reproduced and 6 blocked. The entry re-ran cleanly with 0 errors, and I updated the conclusions to match the new numbers.

**The one disagreement: `fig1e-circular-fields`**
- The verifier would call it not reproduced; I kept partially reproduced and recorded the disagreement.
- "Mostly circular" holds in every variant (65.9% to 70.7%), while the stored 66.5% misses the 67.6% lower bound by about one point.
- The verifier compared it with `dsos-noncircular`, but that claim is only an exact count.
- The verifier was right that failed fits alone do not explain the miss, so I corrected that sentence.

**Outputs added**

| Claim or finding | Result |
|---|---|
| `fig5-low-high-pass-values` | Random values match at least 5 of 9 in 17% to 18% or 33% to 34% of draws, so the text now calls the partial match little evidence. |
| `table2-linearity-index` | All nine selective units against the rest gives p = 0.19. |
| `on-off-other-properties-comparable` | Without the five shared units, no reading falls below 0.05; orientation selectivity moves from p = 0.051 to 0.066. |
| Finding 1 (critical, verifier agreed) | The cited cell now shows the lags and chance percentages. The statement says the overlap is partial. |
| Findings 4, 5 and 6 | The flicker field names, the change from 123 to 130 circular fields, and the four penetrations in mouse m0679 are now printed. |

**Text corrected**
- **Verifier's wording points:** all ten are addressed. For example, the text now says how close the direction set comes to the printed slope and R2, and that the 87-unit match does not reach the printed C50 maximum.
- **Assumptions:** `fig3c-cutoff-sf` now names the right ones, and `fig3b-preferred-sf` and `sf-low-pass-half` mark theirs.
- **Slip in the report:** it says three of the six highest pairs are one trio. Only two are, because the third shares 37%. I noted this in the response.

**Not done**
- I added no question for a reader, because the verifier found no misreading that changes an outcome.
- `tools/entry.py` was run with `ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614` set, as in earlier rounds. The round 1 report says the check gives one error without it, because it rejects the `/tmp/dryad` path the Dryad guide prescribes. The tool or the guide still needs fixing.

Nothing was committed or pushed.

## End of run

24 turns, 6 minutes, $2.54 at API prices, result: success.
