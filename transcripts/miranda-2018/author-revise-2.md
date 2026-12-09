# miranda-2018 · author-revise-2 · run 48084953091

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/miranda-2018/verifier-2-report.md; ls entries/miranda-2018 transcripts/miranda-2018 questions/ | head -50
```

```
Tue Dec  8 14:51:28 UTC 2026
**Verifier report, round 2: Miranda et al. 2018 on PhysioNet culm 1.0.0**

The claims file has 19 claims. The attempt record has 19 outcomes: 7 reproduced, 11 partially reproduced and 1 not reproduced. Five rest on an assumption: purefreq-shape, threed-shape, fig6a-friedman, fig6a-tables1-conover and figs1-noise-robustness. Cell indices below are for the re-executed notebook; they differ from my round-1 numbering.

### 1. Outcomes

I agree with all 19 outcomes.

- **fig1b-one-third-power-law, not reproduced:** agree (cell 20). All four readings give it, and no subject has 4 of its 5 ellipses in range.
- **fig1c-two-elements-per-repetition, reproduced:** agree (cell 23). The median is 2.0 under every reading, and the files'-X variant (2.2) is now correctly inside.
- **ellipse-group, partially reproduced:** agree (cell 26).
- **purefreq-scaling, handwriting-shape, handwriting-scaling, threed-scaling, oned-with-targets, oned-without-targets, partially reproduced:** agree (cells 32, 35, 38, 44, 47, 50). K is now judged in m only, which is right.
- **purefreq-shape and threed-shape, reproduced (assumed: per-subject mean, O6a):** agree. The assumption is stated, and the medians are shown as a variant that gives a different outcome. It is reasonable, since the paper reports every group value as a mean.
- **fig6a-friedman, partially reproduced (assumed: main reading):** agree (cell 53). p < 0.05 under all 10 readings. χ² is 64.30, 0.20 below the bound. The assumption is stated and reasonable. Order 2 with the peak rule and per-subject means misses by only 0.006.
- **fig6a-tables1-conover, reproduced (assumed: main reading):** agree (cell 56). The assumption is reasonable, but see 2(a).
- **fig6bc-scaling-range, tables4-exponent-ttests, tables3-xyz-profiles, reproduced:** agree (cells 59, 62, 71).
- **table1-k-varies-across-subjects, partially reproduced:** agree (cell 65).
- **tables2-x-y-profiles, partially reproduced:** agree (cell 68). With t
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; ls attempts 2>/dev/null | grep miranda; git ls-files | grep -i miranda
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
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 503,676p docs/protocol.md
```

```
### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/miranda-2018-01.yaml | wc -l; grep -n "verifications" -A3 attempts/miranda-2018-01.yaml | head; grep -n "^[a-z_]*:" attempts/miranda-2018-01.yaml
```

```
704
531:verifications:
532-- date: '2026-12-08'
533-  kind: agent
534-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
1:schema_version: 3
2:id: miranda-2018-01
3:datasets:
9:paper: doi:10.1038/s41598-018-29470-y
10:date: 2026-12-08
11:entry: miranda-2018
12:provenance:
23:inputs:
28:outcomes:
450:findings:
531:verifications:
```

**Agent calls Read**

```json
{
 "file_path": "attempts/miranda-2018-01.yaml"
}
```

```
1	schema_version: 3
2	id: miranda-2018-01
3	datasets:
4	- archive: physionet
5	  id: culm
6	  version: 1.0.0
7	  doi: 10.13026/c24t0m
8	  relation: primary
9	paper: doi:10.1038/s41598-018-29470-y
10	date: 2026-12-08
11	entry: miranda-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 685 more lines not kept]
```

**Agent calls Bash**

```bash
git log --oneline -8 -- attempts/miranda-2018-01.yaml; ls attempts | head -400 | xargs -I{} grep -l "round: 2" attempts/{} 2>/dev/null | head -3
```

```
7bbe7ee Agent run on miranda-2018: verifier-2 (success)
```

**Agent calls Bash**

```bash
grep -ln "round: 2\|^  findings:" attempts/*.yaml | head; grep -n "findings\|round" tools/entry.py | head -60
```

```
attempts/allen-2026-01.yaml
attempts/amjad-2025-01.yaml
attempts/amjad-2025-02.yaml
attempts/andrews-2024-01.yaml
attempts/armstrong-2026-01.yaml
attempts/asari-2009-02.yaml
attempts/ashworth-2025-01.yaml
attempts/athalye-2023-01.yaml
attempts/azcorra-2023-01.yaml
attempts/bakalar-2023-01.yaml
35:`handover` builds what a verifier is given in its first round
281:        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
288:                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
289:                numbers = [f.get("finding") for f in rec.get("findings") or []]
291:                    report.error(where, f"reconciliation: give each of the {n_then} findings of "
293:                for f in rec.get("findings") or []:
306:            kinds = {f.get("kind") for f in attempt.get("findings") or []}
352:        for n, f in enumerate(attempt.get("findings") or [], 1):
372:                                    f"to the notebook and the README, and remove it from `findings`")
402:        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
ls schema* docs 2>/dev/null; grep -rn "agrees" schemas/*attempt* 2>/dev/null | head; grep -l "severity: critical" attempts/*.yaml | head -3
```

```
docs:
agents
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md

schemas:
attempt.schema.json
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 300,520p schemas/attempt.schema.json
```

```
},
          "deviations": {
            "description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.",
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "assumed": {
            "description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).",
            "type": "boolean"
          },
          "seed_sensitive": {
            "type": "boolean",
            "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."
          },
          "proposed": {
            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
            "type": "object",
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 340,450p tools/entry.py
```

```
import author_notes
            import paper_records
            key = paper_records.key_of_doi(attempt["paper"])
            there = [n["issue"] for n in (author_notes.load(key) if key else []) if str(n["date"]) <= str(attempt.get("date"))]
            named = (attempt.get("provenance") or {}).get("author_notes") or []
            for issue in named:
                if issue not in there:
                    report.error(where, f"`provenance: author_notes` names {issue}, which is not a note in "
                                        f"papers/author-notes/{key}.yaml")
            if there and not named:
                report.error(where, f"the paper's authors had sent notes (papers/author-notes/{key}.yaml) when this "
                                    "attempt was made; list those it used under `provenance: author_notes`")
        for n, f in enumerate(attempt.get("findings") or [], 1):
            if told and f.get("kind") in ("other", "selection_undocumented") and not f.get("about"):
                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
            about = f.get("about") or ("paper" if f.get("kind") in ("methods_unavailable", "code_mismatch",
                                                                   "paper_inconsistency") else "data")
            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
                                    f"(`datasets:`, from {', '.join(used)})")
[... 91 more lines not kept]
```

**Agent**

Now the notebook text to correct.

**Agent calls Bash**

```bash
cd entries/miranda-2018 && python - <<'EOF'
import nbformat
nb=nbformat.read('reproduce_miranda_2018.ipynb',4)
for i,c in enumerate(nb.cells):
    s=c.source
    for k in ['One named reading','24 combinations','five or four','58.9','210 minus','Nine of ten','eight','forward-difference variant with medians','finding-axes','opposite sign']:
        if k in s: print(i,c.cell_type,c.metadata.get('tags'),k)
EOF
```

```
54 markdown None 58.9
57 markdown None One named reading
69 markdown None 210 minus
69 markdown None opposite sign
77 markdown None finding-axes
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('reproduce_miranda_2018.ipynb',4)
for i in [8,9,10,54,57,69,76,77]:
    c=nb.cells[i]; print('=====',i,c.cell_type,c.metadata.get('tags')); print(c.source[:3000])
EOF
grep -n "Summary\|24\|named reading\|five or four" README.md | head -20
```

```
===== 8 markdown None
The element displacements of the 1D task with targets cluster at multiples of 2.5 cm at a scale
factor of 1 and at no other scale tried, so the positions are in true metres along the paper's x.
The ellipses' 1.3 to 1.4 times larger extents are then in the drawings, not in the data's scale.
===== 9 code ['finding-axes-swapped']
print("extent (m) of the files' X and Y columns, median over trials")
print(ext[ext.task.isin(["oned_targets", "oned_no_targets", "boston_cu", "harvard_ca"])]
      .groupby("task")[["X", "Y"]].median().round(3).to_string())
===== 10 markdown None
The paper's x axis is medio-lateral and its y axis antero-posterior (Methods, Experimental
Procedures), and the ruler movements are "in the x-direction" (Results, One-Dimensional
Movements). In the files the ruler movements run along Y (about 1.2 m) and barely along X
(about 3 cm), and the words are written along Y. The files' Y is the paper's x and the files' X is
the paper's y; the project page does not define the axes. The analysis uses the paper's axes
(`culm.PAPER_X = "y"`). This matters for the 1D tasks, which use x alone, and for
fig1c-two-elements-per-repetition, which counts x elements.
===== 54 markdown None
**Result: partially reproduced, resting on the main reading.** Chi-squared is 64.30 with 12 degrees of freedom (p = 3.7E-9), 0.20 below the lower bound of 64.50, so the difference across tasks is reproduced (p < 0.05) but chi-squared is just outside its tolerance. Across the readings chi-squared runs from 58.9 to 64.6 and p < 0.05 holds in all of them; one reading (order 4, peak rule, per-subject means) gives 64.63, inside, and nine are partial. The paper's p (3.95E-10) is the 13-degree tail of 71.67, where 13 tasks give 12 degrees.
===== 57 markdown None
**Result: reproduced, resting on the main reading.** 1D without targets differs from all 12 other tasks (p from 8.8E-14 to 0.040, the largest against Harvard capitals), and the other tasks' mean correlations lie i
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; ls executed/miranda-2018/; python - <<'EOF'
import nbformat
nb=nbformat.read('executed/miranda-2018/reproduce_miranda_2018.ipynb',4)
for i in [53,56,68,75]:
    c=nb.cells[i]; print('=====',i,c.metadata.get('tags'))
    for o in c.outputs:
        print(o.get('text','')[:4000])
EOF
```

```
reproduce_miranda_2018.ipynb
result.json
===== 53 ['claim:fig6a-friedman']
 order velocity min_v_rule per_subject_r   chi2  df            p  p_below_005  chi2_within_10pct  below_lower_bound_by              outcome
     4  central       mean        r_mean 64.299  12 3.673317e-09         True              False                 0.204 partially_reproduced
     4  central       mean      r_median 61.741  12 1.085119e-08         True              False                 2.762 partially_reproduced
     4  central       peak        r_mean 64.629  12 3.193007e-09         True               True                -0.126           reproduced
     4  central       peak      r_median 62.716  12 7.185088e-09         True              False                 1.787 partially_reproduced
     2  central       mean        r_mean 63.310  12 5.588740e-09         True              False                 1.193 partially_reproduced
     2  central       mean      r_median 62.585  12 7.597247e-09         True              False                 1.918 partially_reproduced
     2  central       peak        r_mean 64.497  12 3.377144e-09         True              False                 0.006 partially_reproduced
     2  central       peak      r_median 63.059  12 6.214523e-09         True              False                 1.444 partially_reproduced
     4  forward       mean        r_mean 64.035  12 4.108726e-09         True              False                 0.468 partially_reproduced
     4  forward       mean      r_median 58.945  12 3.512237e-08         True              False                 5.558 partially_reproduced

chi-squared of the main reading at 13 degrees of freedom would give p = 8.84e-09
printed chi-squared 71.67: p at 12 df 1.56e-10 at 13 df 3.95e-10
variant without S07 (9 subjects): chi2 = 63.36, p = 5.48e-09

===== 56 ['claim:fig6a-tables1-conover']
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/miranda-2018; grep -n "named reading\|combination\|five or four\|58.9\|Nine of ten\|opposite sign\|critical\|Bostonca" README.md; grep -n "miranda\|id:" ../../questions/miranda-2018.yaml | head
```

```
1:# Questions from attempt miranda-2018-01 (author-revise-1, 2026-12-08) about the claims file
2:# claims/miranda-2018.yaml. Each is asked under docs/protocol.md, Author, step 1.6. The attempt applied
```

**Agent calls Bash**

```bash
cat ../../executed/miranda-2018/result.json | head -c 600; echo; python tools/entry.py 2>/dev/null; cd ../.. && python tools/entry.py --help | head -30
```

```
{
 "entry": "miranda-2018",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_miranda_2018.ipynb",
   "ok": true,
   "seconds": 509,
   "error": null
  }
 ]
}

usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.
[... 22 more lines not kept]
```

**Agent**

Run takes about 9 minutes. Editing the notebook text first.

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=nbformat.read(p,4)
def rep(i,a,b):
    assert a in nb.cells[i].source,(i,a); nb.cells[i].source=nb.cells[i].source.replace(a,b)
rep(57,"One named reading (order 2, peak rule, per-subject medians) gives 11 of 12, partially reproduced.",
 "Two readings with per-subject medians, order 2 with the peak rule (named in claims O2 and O6) and the forward-difference variant, give 11 of 12, partially reproduced; the other eight give 12 of 12.")
rep(10,"fig1c-two-elements-per-repetition, which counts x elements.",
 "fig1c-two-elements-per-repetition, which counts x elements. One output points the other way: in\nthe Table S2 test (tables2-x-y-profiles) the sums of positive ranks of x - y are close to 210\nminus the paper's W, so the paper's x - y differences have the opposite sign to those found here,\nas they would if the paper's x were the files' X. The extents above, which put the ruler and the\nwriting along Y, are the stronger evidence.")
nbformat.write(nb,p)
EOF
git diff --stat entries/
```

```
entries/miranda-2018/reproduce_miranda_2018.ipynb | 20 ++++++++++++--------
 1 file changed, 12 insertions(+), 8 deletions(-)
```

**Agent calls Bash**

```bash
git diff entries/ | head -60
```

```
diff --git a/entries/miranda-2018/reproduce_miranda_2018.ipynb b/entries/miranda-2018/reproduce_miranda_2018.ipynb
index e32a77a..13f8309 100644
--- a/entries/miranda-2018/reproduce_miranda_2018.ipynb
+++ b/entries/miranda-2018/reproduce_miranda_2018.ipynb
@@ -208,6 +208,7 @@
   {
    "cell_type": "code",
    "execution_count": null,
+   "id": "ruler-scale-check",
    "metadata": {
     "tags": [
      "sanity",
@@ -229,18 +230,17 @@
     "print(f\"median over all scale factors {R.median():.3f}; at s = 1.30 (the ellipse ratio) {R[1.3]:.3f}\")\n",
     "print(\"D / 2.5 cm, elements per bin of 0.25 (first 40 bins):\",\n",
     "      np.histogram(d1 / 0.025, bins=np.arange(0, 10.01, 0.25))[0].tolist())"
-   ],
-   "id": "ruler-scale-check"
+   ]
   },
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/miranda-2018 2>&1 | tail -15; date -u
```

```
Tue Dec  8 14:52:15 UTC 2026
Installed kernelspec registry-miranda-2018 in executed/miranda-2018/.venv/share/jupyter/kernels/registry-miranda-2018
0 error(s)
pass  reproduce_miranda_2018.ipynb  (541 s)
Tue Dec  8 15:01:32 UTC 2026
```

**Agent**

Confirm the numbers are unchanged after the re-run.

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('executed/miranda-2018/reproduce_miranda_2018.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if any(x.startswith('claim:') for x in t) and c.cell_type=='code':
        out=''.join(o.get('text','') for o in c.outputs)
        lines=[l for l in out.splitlines() if 'outcome' in l.lower() or 'measured' in l.lower()]
        print(t, lines[-3:] if lines else out[-300:])
EOF
```

```
['claim:fig1b-one-third-power-law'] ['speed_axes  order  median   min   max  best_subject_in_range  subjects_4of5        outcome']
['claim:fig1c-two-elements-per-repetition'] [' order velocity min_v_rule               axis  median  min  max    outcome']
['claim:ellipse-group'] [' order velocity min_v_rule per_subject_r K_unit  r Ellipse  alpha Ellipse  reg r Ellipse  K Ellipse matches              outcome                              missed']
['claim:purefreq-shape'] [' order velocity min_v_rule per_subject_r K_unit  r Pure freq nu=3  r Pure freq nu=4/3  r Pure freq nu=4/5  r Pure freq nu=0 matches              outcome                             missed']
['claim:purefreq-scaling'] [' order velocity min_v_rule per_subject_r K_unit  alpha Pure freq nu=3  reg r Pure freq nu=3  K Pure freq nu=3  alpha Pure freq nu=4/3  reg r Pure freq nu=4/3  K Pure freq nu=4/3  alpha Pure freq nu=4/5  reg r Pure freq nu=4/5  K Pure freq nu=4/5  alpha Pure freq nu=0  reg r Pure freq nu=0  K Pure freq nu=0 matches              outcome                                                                                                                           missed']
['claim:handwriting-shape'] [' order velocity min_v_rule per_subject_r K_unit  r Boston cursive  r Boston capitals  r Harvard cursive  r Harvard capitals matches              outcome                                                 missed']
['claim:handwriting-scaling'] [' order velocity min_v_rule per_subject_r K_unit  alpha Boston cursive  reg r Boston cursive  K Boston cursive  alpha Boston capitals  reg r Boston capitals  K Boston capitals  alpha Harvard cursive  reg r Harvard cursive  K Harvard cursive  alpha Harvard capitals  reg r Harvard capitals  K Harvard capitals matches              outcome                                                                                            missed']
['claim:threed-shape'] [' order velocity min_v_rule per_subject_r K_unit  r 3D can of soda  r 3D random matches        outcome    
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read('executed/miranda-2018/reproduce_miranda_2018.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if c.cell_type=='code' and any(x in t for x in ['claim:fig6a-friedman','claim:fig6a-tables1-conover','claim:ellipse-group']):
        print(''.join(o.get('text','') for o in c.outputs)[:1800])
EOF
```

```
expected: {'r Ellipse': (0.77, 0.07), 'alpha Ellipse': (0.56, 0.12), 'reg r Ellipse': (0.89, 0.05), 'K Ellipse': (0.43, 0.38)}
 order velocity min_v_rule per_subject_r K_unit  r Ellipse  alpha Ellipse  reg r Ellipse  K Ellipse matches              outcome                              missed
     4  central       mean        r_mean      m     0.8047         0.6401         0.9386   1.203000     3/4 partially_reproduced                           K Ellipse
     4  central       mean        r_mean     cm     0.8047         0.6401         0.9386   0.000120     3/4 partially_reproduced                           K Ellipse
     4  central       mean        r_mean     mm     0.8047         0.6401         0.9386   0.000001     3/4 partially_reproduced                           K Ellipse
     4  central       mean      r_median      m     0.8502         0.6401         0.9386   1.203000     2/4 partially_reproduced                r Ellipse, K Ellipse
     4  central       mean      r_median     cm     0.8502         0.6401         0.9386   0.000120     2/4 partially_reproduced                r Ellipse, K Ellipse
     4  central       mean      r_median     mm     0.8502         0.6401         0.9386   0.000001     2/4 partially_reproduced                r Ellipse, K Ellipse
     4  central       peak        r_mean      m     0.8014         0.6453         0.9409   1.244000     2/4 partially_reproduced            reg r Ellipse, K Ellipse
     4  central       peak        r_mean     cm     0.8014         0.6453         0.9409   0.000124     2/4 partially_reproduced            reg r Ellipse, K Ellipse
     4  central       peak        r_mean     mm     0.8014         0.6453         0.9409   0.000001     2/4 partially_reproduced            reg r Ellipse, K Ellipse
     4  central       p
 order velocity min_v_rule per_subject_r   chi2  df            p  p_below_005  chi2_within_10pct  below_lower_bound_by              outcome
     4  central       mean        r_mean 64.299  12 3.67331
[... 41 more lines not kept]
```

**Agent**

Numbers are identical. Now the record.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/miranda-2018-01.yaml",
 "old_string": "    are 0.732 to 0.871, inside 0.69 to 0.98. Nine of ten readings give 12 of 12; order 2 with the peak\n    rule and per-subject medians, and the forward-difference variant with medians, give 11. Two parts of",
 "new_string": "    are 0.732 to 0.871, inside 0.69 to 0.98. Eight of ten readings give 12 of 12; order 2 with the peak\n    rule and per-subject medians, and the forward-difference variant with medians, give 11. Two parts of"
}
```

```
The file attempts/miranda-2018-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/miranda-2018-01.yaml",
 "old_string": "    correlations and K with D in m. The readings disagree (one named reading gives partially reproduced);\n    the main reading is adopted (finding 9).",
 "new_string": "    correlations and K with D in m. The readings disagree (two readings with per-subject medians, order\n    2 with the peak rule and the forward-difference variant, give partially reproduced); the main reading\n    is adopted (finding 9)."
}
```

```
The file attempts/miranda-2018-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/miranda-2018-01.yaml",
 "old_string": "rule; with 1 s elements and 0.1 to 1 s gaps the slope part fails too (0.890). The element count holds\n    in all 24 combinations.",
 "new_string": "rule; with 1 s elements and 0.1 to 1 s gaps the slope part fails too (0.890). The element count holds\n    in all 6 combinations of duration and gap (18 with Dmax)."
}
```

```
The file attempts/miranda-2018-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/miranda-2018-01.yaml",
 "old_string": "    Y. The project page does not define the axes. Analysing the 1D tasks on the X column, as the paper's\n    description would suggest, leaves elements in only 5 of 10 subjects.",
 "new_string": "    Y. The project page does not define the axes. Analysing the 1D tasks on the X column, as the paper's\n    description would suggest, leaves elements in only 5 of 10 subjects. One output points the other way.\n    In the Table S2 test the sums of positive ranks of x - y found here are close to 210 minus the paper's\n    W, so the paper's x - y differences have the opposite sign, as they would if its x were the files'\n    X. The extents of the ruler movements and the writing are the stronger evidence."
}
```

```
The file attempts/miranda-2018-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/miranda-2018-01.yaml",
 "old_string": "- kind: metadata_error\n  about: data\n  severity: major\n  statement: S07 has six",
 "new_string": "- kind: metadata_error\n  about: data\n  severity: critical\n  statement: S07 has six"
}
```

```
The file attempts/miranda-2018-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/miranda-2018-01.yaml",
 "old_string": "applied to the mean or the peak velocity of an element, and what filter (order, type) was used? These\n    move the Friedman chi-squared from 58.9 to 64.6, across the lower tolerance bound of 64.5.",
 "new_string": "applied to the mean or the peak velocity of an element, and what filter (order, type) was used? With\n    per-subject means these move the Friedman chi-squared from 63.3 to 64.6, across the lower tolerance\n    bound of 64.5; with medians and the forward-difference velocity it falls to 58.9."
}
```

```
The file attempts/miranda-2018-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/miranda-2018-01.yaml",
 "old_string": "difference defined? Comparing mean profiles at 20 points finds five or four significant tasks, not\n    two, and",
 "new_string": "difference defined? Comparing mean profiles at 20 points with the normal approximation finds three\n    significant tasks, not two (five or four with the exact test), and"
}
```

```
The file attempts/miranda-2018-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -n "major\|critical" entries/miranda-2018/README.md; python - <<'EOF'
import nbformat
nb=nbformat.read('entries/miranda-2018/reproduce_miranda_2018.ipynb',4)
for i,c in enumerate(nb.cells):
    if 'major' in c.source or 'critical' in c.source: print(i)
EOF
```

```
5
6
```

**Agent calls Bash**

```bash
python -c "
import nbformat;nb=nbformat.read('entries/miranda-2018/reproduce_miranda_2018.ipynb',4)
import re
for i in (5,6):
  for l in nb.cells[i].source.splitlines():
    if 'major' in l or 'critical' in l: print(i,l)"
```

```
5       "stated major axis (1.5, 3, 6, 12, 24 cm)")
5 major = {1: 0.015, 2: 0.03, 3: 0.06, 4: 0.12, 5: 0.24}
5 ell["ratio"] = ell.extent / ell["index"].map(major)
5 print("ratio to stated major axis, median over subjects:",
6 not say. Their extents along Y are 1.3 to 1.4 times the major axes the Methods give, in every
```

**Agent**

Now the round-2 verification entry.

**Agent calls Bash**

```bash
cat >> attempts/miranda-2018-01.yaml <<'EOF'
- date: '2026-12-08'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The full executed notebook after the first revision, with its conclusions and summary, the helper
    module, the claims file, the attempt record and the README, with the paper's full text. Its report is
    transcripts/miranda-2018/verifier-2-report.md.
  results:
  - claim: fig1b-one-third-power-law
    agrees: true
    outcome: not_reproduced
    reason: All four readings give it, and no subject has 4 of its 5 ellipses in range (cell 20).
    response: No change.
  - claim: fig1c-two-elements-per-repetition
    agrees: true
    outcome: reproduced
    reason: The median is 2.0 under every reading, and the files' X variant (2.2) is now correctly inside
      (cell 23).
    response: No change.
  - claim: ellipse-group
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 26).
    response: No change.
  - claim: purefreq-shape
    agrees: true
    outcome: reproduced
    reason: The assumption (per-subject mean, O6a) is stated, and the medians are shown as a variant that
      gives a different outcome. It is reasonable, since the paper reports every group value as a mean.
    response: No change.
  - claim: purefreq-scaling
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 32). K is now judged in m only, which is right.
    response: No change.
  - claim: handwriting-shape
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 35). K is now judged in m only, which is right.
    response: No change.
  - claim: handwriting-scaling
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 38). K is now judged in m only, which is right.
    response: No change.
  - claim: threed-shape
    agrees: true
    outcome: reproduced
    reason: The assumption (per-subject mean, O6a) is stated, and the medians are shown as a variant that
      gives a different outcome. It is reasonable, since the paper reports every group value as a mean.
    response: No change.
  - claim: threed-scaling
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 44). K is now judged in m only, which is right.
    response: No change.
  - claim: oned-with-targets
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 47). K is now judged in m only, which is right.
    response: No change.
  - claim: oned-without-targets
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 50).
    response: No change.
  - claim: fig6a-friedman
    agrees: true
    outcome: partially_reproduced
    reason: p < 0.05 under all 10 readings. Chi-squared is 64.30, 0.20 below the bound. The assumption is
      stated and reasonable. Order 2 with the peak rule and per-subject means misses by only 0.006 (cell
      53). Finding 9, question (2), attributes the chi-squared range 58.9 to 64.6 to the velocity rule and
      the filter; the 58.9 comes from the forward-difference variant with medians (O2 and O6).
    response: Finding 9, question (2), now says that with per-subject means the filter and velocity rule
      move chi-squared from 63.3 to 64.6, and that 58.9 comes from medians with the forward-difference velocity.
      Outcome unchanged.
  - claim: fig6a-tables1-conover
    agrees: true
    outcome: reproduced
    reason: The assumption is reasonable (cell 56). The record says nine of ten readings give 12 of 12, but
      cell 56 shows two readings at 11, so eight give 12. Cell 57 names only order 2 with the peak rule and
      per-subject medians and leaves out the forward-difference variant with medians, which also gives 11;
      the record's deviation has the same omission.
    response: The notes now say eight of ten; cell 57 and the deviation name both readings that give 11
      of 12. Outcome unchanged.
  - claim: fig6bc-scaling-range
    agrees: true
    outcome: reproduced
    reason: Agrees (cell 59).
    response: No change.
  - claim: tables4-exponent-ttests
    agrees: true
    outcome: reproduced
    reason: Agrees (cell 62).
    response: No change.
  - claim: table1-k-varies-across-subjects
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (cell 65).
    response: No change.
  - claim: tables2-x-y-profiles
    agrees: true
    outcome: partially_reproduced
    reason: With the normal approximation, all four readings give ellipse, nu = 4/3 and Boston capitals (cell
      68). Finding 10 says comparing mean profiles finds five or four significant tasks; that is the exact
      test, now only a variant, and under the adopted approximation cell 68 gives three. The sums of positive
      ranks of about 210 minus the paper's W fit the paper's x being the files' X; finding 1 rests on strong
      evidence, but the tension should be mentioned in it.
    response: Finding 10 now gives three significant tasks under the normal approximation and five or four
      under the exact test. Finding 1 and the axes text in the notebook now state the opposite sign of the
      paper's differences and that the extents are the stronger evidence. Outcome unchanged.
  - claim: tables3-xyz-profiles
    agrees: true
    outcome: reproduced
    reason: Agrees (cell 71).
    response: No change.
  - claim: figs1-noise-robustness
    agrees: true
    outcome: partially_reproduced
    reason: The assumption (0.5 and 1 s elements, every local maximum counted as a peak, after MATLAB's findpeaks
      default) is stated with a reason. The sweep in cell 75 shows the outcome depends on it; 0.25 s elements
      with any prominence rule reproduce every part. Acceptable because disclosed, but the outcome is weakly
      founded. The notes' "all 24 combinations" appears nowhere in the output, which judges 6 duration and
      gap combinations (18 with Dmax); the claim itself holds.
    response: The notes now say 6 combinations of duration and gap (18 with Dmax). The dependence on the simulation
      details was already stated in the notes, the deviation and finding 10; nothing more can be settled
      without the authors' code. Outcome unchanged, still assumed.
  findings:
  - finding: 2
    agrees: false
    severity: critical
    reason: Rated major; it would rate it critical. Cell 11 shows what it states. Bostonca04 to 06 have 2,
      1 and 2 pen lifts, below every capitals file in the other subjects (5 to 11), and are cursive trials
      filed under the capitals label, with nothing in the files to mark which ones. An analysis that takes
      the file names as given puts three cursive trials into S07's Boston capitals. The missing cursive files
      are visible in the listing, but the mislabelled capitals are not. The effect on the results here is
      small (Boston capitals 0.792 without S07 against 0.796).
    response: Rating changed to critical, the verifier's. Data filed under the wrong label, not shown in
      the files, is the protocol's example of a critical finding.
EOF
python tools/entry.py check entries/miranda-2018 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
python -c "import yaml;yaml.safe_load(open('attempts/miranda-2018-01.yaml'))" && sed -n '/^- date/,$p' attempts/miranda-2018-01.yaml | tail -n +180 | grep -n "[^:]: " | grep -v "^\s*[0-9]*:\s*-\? *[a-z_]*: " | head; grep -c "—\|rather" attempts/miranda-2018-01.yaml; date -u
```

```
0
Tue Dec  8 15:02:27 UTC 2026
```

**Agent**

No outcome changed in this round, and the verifier agreed with all 19. Nothing was moved to `proposed`.

**What I corrected or added**
- **fig6a-tables1-conover:** two of the ten readings give 11 of 12, so eight give 12 of 12, not nine. The notes now say eight. Cell 57 and the record's deviation now name both readings that give 11: order 2 with the peak rule and per-subject medians, and the forward-difference variant with medians.
- **figs1-noise-robustness:** the notes said "all 24 combinations". They now say 6 combinations of duration and gap (18 with Dmax), which is what cell 75 judges.
- **Finding 9, question (2):** with per-subject means, the filter and the velocity rule move chi-squared from 63.3 to 64.6. The 58.9 comes from per-subject medians with the forward-difference velocity. The finding now says this.
- **Finding 10:** with the normal approximation, the test the attempt uses, three tasks are significant. The exact test, now only a variant, gives five or four. The finding gave only the exact-test counts and now gives both.
- **Finding 1 and the axes text in the notebook:** both now mention the conflicting evidence the verifier pointed out. In the Table S2 test, the paper's x − y differences have the opposite sign to those found here, as they would if the paper's x were the files' X. Both say the extents of the ruler movements and the writing are the stronger evidence.
- **Finding 2 (S07's Boston files mislabelled): raised from `major` to `critical`.** The verifier did not agree with `major` and gave `critical`. This matches the protocol's example of data filed under the wrong label with nothing in the files to show it.
- **Round 2 recorded under `verifications`:** all 19 claims with the verifier's reasons and my responses, plus its review of finding 2 (`agrees: false`, severity `critical`).

**Checks:** `python tools/entry.py all entries/miranda-2018` passed with 0 errors, and the notebook ran in 541 s. Every number in the claim cells is the same as before, so every conclusion still matches the outputs.

**Not done:**
- The figs1-noise-robustness outcome still depends on the element duration and peak rule I assumed. The verifier accepted this because it is disclosed, and it cannot be settled without the authors' code. It stays as a question to the authors in finding 10.
- The verifier reported no place where the claims file misreads the paper, so I added nothing to `questions/miranda-2018.yaml`.
- Nothing is committed, as instructed.

## End of run

32 turns, 11 minutes, $1.03 at API prices, result: success.
