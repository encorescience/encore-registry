# rioult-pedotti-2015 · author-revise-2 · run 51081536123

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/rioult-pedotti-2015/verifier-2-report.md; ls -la entries/rioult-pedotti-2015 transcripts/rioult-pedotti-2015 questions paper* docs; git status --short
```

**Agent calls Bash**

```bash
wc docs/protocol.md; cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/530bfd42-25c8-4ae3-a602-49c4b16cf881/tool-results/b4xns08yp.txt

Preview (first 2KB):
  819  8295 50016 docs/protocol.md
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
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/530bfd42-25c8-4ae3-a602-49c4b16cf881/tool-results/bb1fo1u67.txt

Preview (first 2KB):
Tue Dec 22 14:38:36 UTC 2026
# Verifier report, round 2: Rioult-Pedotti et al. 2015, DRYAD:mp5s3 v2823

The claims file has 26 claims. The attempt record has 26 outcomes with matching ids: 21 reproduced and 5 blocked. Cell indices count from 0 in the current notebook.

## 1. Outcomes and assumptions

**I agree with all 26 outcomes.** The 21 reproduced outcomes meet the claims file's criteria on the deposited data. The 5 blocked ones lack data the criteria need: fig2b-latency, text-pka-inhibitor-baseline, fig5a-d2-antagonist, fig5a-…-ltp-d1 and fig5b. Cell 7 now lists every sheet, table and cached link, which supports the blocks. I found no misreading of the paper in the claims file that changes a criterion.

Two outcomes carry `assumed: true`:

- **fig5a-plc-agonist-rescues-ltp-d2 (all 11 columns co-treated).** This is stated, and it is reasonable because the deposited mean, SEM and N equal the paper's. The alternative is run and gives partially reproduced (cell 89).
  - One argument for it is weak. The record and cell 18 say 9 of the 11 columns trace to the workbook captioned "3m3fbs+raclo". Dryad describes that workbook as holding two groups too (my round-1 B6), and neither text says so.
  - In cell 13 the first LTP block (H to K) traces only to that workbook's first block (J to M). The second block (O to S) traces only to its second (S to W). The same split in both files fits two groups as well as one.
- **fig5a-plc-agonist-alone-ltp-unchanged (42 responses before induction).** This is stated and reasonable. One of 8 variants falls outside tolerance and is disclosed. The outcome also holds for the rival group of columns (cell 92).

[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +1700 transcripts/rioult-pedotti-2015/verifier-2-report.md | head -c 15000
```

```
up labels. This is stated in the conclusions and notes, which is sufficient.

## 2. Sentences the outputs do not support

**Affecting how a conclusion reads**

1. **Fig 2A variants without the shared rats.**
   - Cell 27: "sessions 6 and 7 are significant, which would be partially reproduced" and "no session is significant, which would be not reproduced".
   - The record's note says the same "By the criterion", and so does the README ("would be partially reproduced without the 5 shared PLC agonist rats, and not reproduced without all 8").
   - The criterion accepts Dunnett's test "under one of the named readings", and cell 26 prints these variants with the pooled error only. I rebuilt the residual-error tests from the printed differences and F values. The method returns the printed half width of 8.40 and the printed p-values for the full data.

   | Controls dropped | Residual-error p, sessions 5, 6, 7, 9 | Outcome by the criterion's wording |
   |---|---|---|
   | 5 agonist rats | 0.008, <0.001, 0.001, 0.014 | reproduced |
   | All 8 shared rats | 0.27, 0.13, 0.040, 0.105 | partially reproduced |

   - The stated results hold only if the pooled error alone decides. My round-1 report made the same omission for the 5-rat case. The text should say "with the pooled error" and print the residual variant.

2. **Fig 2B, smallest p.** Cell 39: "the tests by session, where the smallest p is 0.253". The record has "smallest p 0.253". Cell 38 prints 0.240 for the PLC inhibitor in session 1.

[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +16700 transcripts/rioult-pedotti-2015/verifier-2-report.md
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 35,330p docs/protocol.md
```

```
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,600p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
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
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,819p docs/protocol.md; ls -la entries/rioult-pedotti-2015 transcripts/rioult-pedotti-2015 questions paper* docs; git status --short
```

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/530bfd42-25c8-4ae3-a602-49c4b16cf881/tool-results/bj0yx0bzq.txt

Preview (first 2KB):
  passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
  to the verifier's, or keeps it and says why under `response`. Findings keep
  their order from then on, and a new one goes at the end. The site presents
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 635,819p docs/protocol.md
```

```
`README.md` and the notebook's summary carry this sentence: "A failure to
reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method."

### 6. Hand over for verification

Do not verify your own attempt. Give the verifier:

- the executed notebook with the conclusion cells and the summary removed;
- the helper module;
- the claims file.

`python tools/entry.py handover entries/<name>` builds these in
`executed/<name>/handover/` from the executed copy. The verifier also gets the
paper, under `paper/`, but checks the analysis against the claims file, and a
method detail the author took from the paper against the passage the author
cites. A place where the claims file misreads the paper is reported; the
revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
step 1.6, and does not change the claim. A reader answers it after the
attempt, in an `answer` run started by hand; the claim's outcome stays as
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/rioult-pedotti-2015 transcripts/rioult-pedotti-2015 questions executed executed/* attempts/rioult*; git status --short; wc entries/rioult-pedotti-2015/* attempts/rioult*; cat entries/rioult-pedotti-2015/README.md
```

```
-rw-r--r-- 1 runner runner 44620 Dec 22 14:25 attempts/rioult-pedotti-2015-01.yaml

entries/rioult-pedotti-2015:
total 192
drwxr-xr-x   2 runner runner  4096 Dec 22 14:25 .
drwxr-xr-x 514 runner runner 20480 Dec 22 14:25 ..
-rw-r--r--   1 runner runner  2694 Dec 22 14:25 README.md
-rw-r--r--   1 runner runner   787 Dec 22 14:25 entry.yaml
-rw-r--r--   1 runner runner 14056 Dec 22 14:25 m1plc.py
-rw-r--r--   1 runner runner 89614 Dec 22 14:25 reproduce_rioult_pedotti_2015.ipynb
-rw-r--r--   1 runner runner    44 Dec 22 14:25 requirements.in
-rw-r--r--   1 runner runner 53013 Dec 22 14:25 requirements.lock.txt

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 22 14:38 .
drwxr-xr-x 21 runner runner 4096 Dec 22 14:38 ..
drwxr-xr-x  3 runner runner 4096 Dec 22 14:05 rioult-pedotti-2015

executed/rioult-pedotti-2015:
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 attempts/rioult-pedotti-2015-01.yaml
```

```
schema_version: 3
id: rioult-pedotti-2015-01
datasets:
- archive: dryad
  id: mp5s3
  version: '2823'
  doi: 10.5061/dryad.mp5s3
  relation: primary
paper: doi:10.1371/journal.pone.0124986
date: '2026-12-22'
entry: rioult-pedotti-2015
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/rioult-pedotti-2015-01.yaml | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +57001 attempts/rioult-pedotti-2015-01.yaml | head -c 29000
```

```
scription or the use of all 11 as one group is wrong,
    and no column says which.
- kind: identifier_missing
  severity: minor
  statement: The Prism files have no rat identifiers, so success and latency rows cannot be matched, and
    the rat without latencies in Fig 2A and in Fig 4B cannot be named. Most slice workbooks name neither
    rat nor slice.
- kind: metadata_insufficient
  severity: minor
  notebook: reproduce_rioult_pedotti_2015.ipynb
  output: finding-labels-and-formulas
  statement: There is no README. The files do not give the unit of the latencies, what the session columns
    are, or when the drug and theta burst stimulation were applied. PLCinh Ctrl(Fig2).xlsx has two further
    recordings (columns U and V, 146.9% and 171.8%) outside its average with no reason given.
- kind: metadata_error
  severity: minor
  notebook: reproduce_rioult_pedotti_2015.ipynb
  output: finding-labels-and-formulas
  statement: Averaging formulas in the slice workbooks do not cover the recordings beside them. In PLCag&Raclo-SynStrength(Fig5).xlsx
    the average is over columns J to S, 8 of 13 recordings. In PLCag&Raclo(Fig5).xlsx the average at the
[... 238 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent**

The record is clear. Next, the executed notebook and helper.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',''))
        print('--- out\n'+t)
E
python3 $TMPDIR/d.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 0 13 | head -c 29500
```

```
=== [0] markdown  id=20009630
# Reproducing Rioult-Pedotti et al. (2015) from Dryad mp5s3

**Paper.** Rioult-Pedotti MS, Pekanovic A, Atiemo CO, Marshall J, Luft AR (2015). Dopamine Promotes Motor Cortex
Plasticity and Motor Skill Learning via PLC Activation. *PLoS ONE*.
[doi:10.1371/journal.pone.0124986](https://doi.org/10.1371/journal.pone.0124986). The claims file was written from the
open access text of the version of record (Europe PMC, PMC4418826), without figure images.

**Dataset.** [DRYAD:mp5s3](https://doi.org/10.5061/dryad.mp5s3), version id 2823. The paper cites no version. This is the
only version Dryad lists, so it is the one pinned. It has 12 files and no README. Dryad lists an MD5 for each
file and no SHA-256; the digests are in `m1plc.py` and are checked in the first cell. Dryad needs a token for downloads, so the files are read from
the place where the registry stages them (docs/archives/dryad.md).

**What it holds.** Four GraphPad Prism files and one Excel file with a value per rat and session (Figures 2A, 2B, 3A,
4A, 4B), and seven Excel workbooks with slice field potentials per recording (Figures 2C to 2E, 3B, 5). No random
numbers are drawn in this notebook.

| Claim | Status |
|---|---|
| fig2a-plc-inhibitor-impairs-learning | tested |
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 13 22 | head -c 29500
```

```
=== [13] code ['finding-inhibitor-recordings-as-raclopride'] id=5f3c1aef
_, _, inh = m.AMPLITUDE["PLC inhibitor"][:3]
name, title, letters = m.AMPLITUDE["raclopride + agonist"][:3]
ws_inh, ws_rac = m.sheet(m.AMPLITUDE["PLC inhibitor"][0], "Tabelle1"), m.sheet(name, title)
for ci, cr in itertools.product(inh, letters):
    x, y = m.column(ws_inh, ci), m.column(ws_rac, cr)
    rows = [r for r in y if r in x and r >= 11]
    if np.allclose([x[r] for r in rows], [y[r] for r in rows], atol=1e-6):
        print(f"PLC inhibitor column {ci} = raclopride + agonist column {cr}: {len(rows)} of {len(y)} responses identical")

# Which group do the two belong to? The LTP workbooks hold the same responses in % of a baseline, so a baseline
# series there should follow (r = 1) 38 consecutive amplitudes of the recording it was made from.
amp = {(g, c): np.array([*m.amplitudes(g)[0][c].values(), *m.amplitudes(g)[1][c].values()])
       for g in ("PLC inhibitor", "raclopride + agonist") for c in m.AMPLITUDE[g][2]}
print("\nLTP recordings whose baseline follows an amplitude recording with r > 0.999 (start: response number in it):")
for g in ("PLC inhibitor", "raclopride + agonist"):
    for c, s in m.ltp(g)[0].items():
        x = np.array([s[r] for r in sorted(s) if r <= 48])
        for key, y in amp.items():
            starts = [k + 1 for k in range(len(y) - len(x) + 1) if np.corrcoef(x, y[k:k + len(x)])[0, 1] > 0.999]
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 22 43 | head -c 29900
```

```
=== [22] markdown  id=13d2af23
## Methods used in every behaviour claim

Repeated measures ANOVA with group between and session within rats, then Dunnett's tests against control in each session
(Statistical Analysis; claims file, notes ANOVA and DUNNETT). The paper does not give the error term, so both named readings
are computed. The table compares the half width of the 95% interval under each with the printed one.

=== [23] code ['dunnett-error-term'] id=b3b868df
printed = [("2A", hits, "PLC inhibitor", 5, -26.55, -1.977), ("2A", latency, "PLC inhibitor", 3, 2.891, 12.93),
           ("4A", hits, "D1 antagonist", 3, -23.41, -0.8420), ("4B", hits, "Racloprid + Saline", 3, -30.71, -3.286)]
rows = []
for fig, data, g, k, lo, hi in printed:
    a = m.rm_anova(data[fig])
    row = {"figure": fig, "measure": "success" if data is hits else "latency", "group": g, "session": k,
           "printed difference": (lo + hi) / 2, "printed half width": (hi - lo) / 2}
    for term, err in a["error"].items():
        d, half, p = m.dunnett(data[fig], err)[g]
        row["difference"], row[f"half width, {term}"] = d[k - 1], half
    rows.append(row)
print(pd.DataFrame(rows).round(3).to_string(index=False))
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 84 99 | head -c 29900
```

```
=== [84] markdown  id=ce8831d6
**Result: reproduced.** The interaction is F(21, 161) = 1.090, p = 0.364, as printed. The group effect, which the paper does not print, is F(3, 23) = 2.955, p = 0.054; the control group has the lowest mean latency in sessions 5 to 8.

=== [85] markdown  id=5b3acf18
## LTP with the PLC agonist alone

No LTP value is deposited for this group, so it is computed from the cached amplitudes. The paper gives a percentage of
baseline and does not say which baseline. It describes induction as "Following a 30-min stable baseline period" (LTP
induction), and says of Fig 5B that values are "relative to the baseline recordings before drug application" (Fig 5 legend).
The other workbooks normalise to 42 responses (38 for the PKA inhibitor), and the baselines traced above are all or mostly recorded in the drug. The choice adopted
is therefore the 42 responses before induction. The table shows the alternatives.

=== [86] code ['agonist-ltp'] id=e6ca3df9
def agonist_ltp(baseline, n):
    out = []
    for s in m.agonist_alone().values():
        rows = sorted(s)
        pre, post = [r for r in rows if r < 160], [r for r in rows if r > 160]
        if post:
            out.append(100 * m.last_mean(s, n) / np.mean([s[r] for r in baseline(pre)]))
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/rioult-pedotti-2015/m1plc.py; cat entries/rioult-pedotti-2015/entry.yaml; ls questions/rioult*; python3 tools/entry.py --help | head -30
```

```
"""Loading and measures for Dryad mp5s3 (Rioult-Pedotti et al. 2015), version 2823.

The files are read in place from the directory where the registry stages them (docs/archives/dryad.md).

Where each choice comes from:
- Repeated measures ANOVA, Dunnett's tests against control, 5% two-tailed: Statistical Analysis, and the criteria.
- Dunnett error term: the claims file's DUNNETT note names two readings, "pooled" (subject and residual sums of
  squares together) and "residual". Both are computed; the printed intervals show which one the paper used.
- LTP window: the claims file's LTP note. Reading (a), the value deposited per recording, is a formula in each
  workbook, the mean of the last 20 responses. Reading (b) is the mean of the last 10.
- Before and after a drug: the value deposited per recording, a formula in each workbook (the 60 responses before and
  the first 60 after for the PLC inhibitor, 60 and 59 for raclopride + agonist, 55 and 55 for the PLC agonist).
- LTP baseline of the PLC agonist alone (no percentages are deposited): the 42 responses before LTP induction, as in
  the control, PLC inhibitor and raclopride + agonist workbooks. This is an assumption; the notebook shows others.
- Groups of the slice recordings: "PLCag&Raclo(Fig5).xlsx" does not label its columns. All 11 are taken as raclopride +
  agonist. This is an assumption; the notebook shows what supports it and the result under the other reading.
- Copied responses: a run of 5 or more consecutive values that repeats an earlier stretch of the same recording. The
  notebook shows that no such run occurs between different recordings, apart from two entered in two workbooks.
- Quadrature sizes in dunnett_p: standard choices that do not change a result.
"""
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A22 "DUNNETT" claims/rioult-pedotti-2015.yaml | head -90; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/rioult-pedotti-2015.yaml'))
for x in c['claims']:
  if x['id'].startswith('fig2a') or x['id'].startswith('fig2b-no') or 'd2' in x['id'] and 'fig5' in x['id']: print(x['id'],'\n',x['criterion'],'\n')
E
ls -la /tmp/dryad/mp5s3/2823; ls executed/rioult-pedotti-2015/.venv/bin | head -30
```

```
39:# DUNNETT. The paper does not give the error term or the family. The equal width of the
40-#   printed intervals across sessions shows one standard error pooled over sessions. Readings
41-#   of the error term: (a) subject and residual sums of squares pooled; (b) the residual
42-#   (subject by session) mean square. Family: the comparisons with control within a session,
43-#   as the paper tests groups against control session by session. The printed intervals can
44-#   show which reading was used.
45-# SESSIONS. The number of sessions in each ANOVA follows from its degrees of freedom: 9 in
46-#   Fig 2A, 7 in Fig 2B, 8 in Fig 4A and 4B. The text says 8 successive days (Fig 2A) and 7
47-#   successive days (cannula groups), and does not say whether the forelimb preference session
48-#   is the extra one. Readings of "training session k" where there is an extra session:
49-#   (a) the k-th of the sessions analysed; (b) the k-th after the preference session. Only (a)
50-#   is possible for Fig 2A, where session 9 is reported and 9 sessions are analysed.
51-# FIGURE 1. Its legend assigns the acute injection timeline to Fig 2B, 3A and 3B, and the
52-#   timeline after acquisition to Fig 2. The Results and the Fig 3 and 4 legends show that
53-#   Fig 4A and 4B have the acute injections and Fig 3A the infusion after acquisition.
54-# LTP. The test for LTP comparisons is not named, and Statistical Analysis covers behaviour
55-#   only. The paper reports pairwise p-values with means, and the only two-sample test it
56-#   names is a t-test (Results, Fig 3A). Groups are separate recordings, so an unpaired
57-#   two-tailed t-test is used. Readings: (a) Student's, equal variances; (b) Welch's. From the
58-#   printed means, errors and N, (a) gives p = 0.31 for PKA inhibitor against control and
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import sys,itertools
sys.path.insert(0,'entries/rioult-pedotti-2015')
import numpy as np, m1plc as m, openpyxl
# marks in copied rows
for g,(name,title,letters,*_) in {**{('LTP',k):v for k,v in m.LTP.items()},**{('amp',k):v for k,v in m.AMPLITUDE.items()}}.items():
    f=m.sheet(name,title,formulas=True)
    print(name,'comments',[ (c.coordinate,c.comment.text) for r in f.iter_rows() for c in r if c.comment], 'hidden rows',[k for k,d in f.row_dimensions.items() if d.hidden][:5])
    for c in letters:
        s=m.column(m.sheet(name,title),c,last=(m.LTP[g[1]][3]-1) if g[0]=='LTP' else None)
        cp=m.copied(s)
        if not cp: continue
        def st(r):
            x=f[f"{c}{r}"]; return (x.fill.fill_type, x.fill.fgColor.rgb if x.fill.fill_type else None, x.fill.fgColor.theme if x.fill.fill_type and x.fill.fgColor.type=='theme' else None, x.font.color.rgb if x.font.color and x.font.color.type=='rgb' else (x.font.color.theme if x.font.color else None), x.font.b,x.font.i,x.number_format)
        kinds={}
        for r in s: 
            k=(st(r), isinstance(f[f"{c}{r}"].value,str)); kinds.setdefault(k,[0,0,[]]); kinds[k][r in cp]+=1; kinds[k][2].append(r)
        print(' ',c,len(cp),[(k,v[0],v[1],min(v[2]),max(v[2])) for k,v in kinds.items()], 'formula ex',[f[f"{c}{r}"].value for r in sorted(cp)[:2]])
E
executed/rioult-pedotti-2015/.venv/bin/python $TMPDIR/x.py
```

```
PLCinh Ctrl(Fig2).xlsx comments [] hidden rows []
  K 27 [(((None, None, None, None, False, False, 'General'), False), 125, 27, 11, 192)] formula ex [176.11907789542596, 165.8608533622068]
  M 24 [(((None, None, None, None, False, False, 'General'), False), 128, 24, 11, 192)] formula ex [161.48801029360158, 147.09591765118725]
PLCinh(Fig2).xlsx comments [] hidden rows []
  M 16 [(((None, None, None, None, False, False, 'General'), False), 137, 16, 11, 193)] formula ex [109.30036805888942, 104.9799967994879]
  O 33 [(((None, None, None, None, False, False, 'General'), False), 120, 33, 11, 193)] formula ex [133.8196026897429, 118.18638073003315]
PKAinhibitor(Fig2).xlsx comments [] hidden rows []
  I 23 [(((None, None, None, None, False, False, 'General'), False), 92, 23, 11, 159)] formula ex [98.65838937747887, 98.60967408173823]
  J 7 [(((None, None, None, None, False, False, 'General'), False), 108, 7, 11, 159)] formula ex [99.41102677295393, 104.40928002032585]
  K 6 [(((None, None, None, None, False, False, 'General'), False), 109, 6, 11, 159)] formula ex [101.76169306688537, 99.4719956263398]
  L 45 [(((None, None, None, None, False, False, 'General'), False), 70, 45, 11, 159)] formula ex [99.98283249522528, 100.6127845454307]
PLCag&Raclo(Fig5).xlsx comments [] hidden rows []
  H 29 [(((None, None, None, None, False, False, '0.00'), False), 123, 29, 11, 192)] formula ex [153.7242523238904, 144.8299335854336]
  I 50 [(((None, None, None, None, False, False, '0.00'), False), 42, 0, 11, 52), (((None, None, None, None, False, False, 'General'), False), 60, 50, 83, 192)] formula ex [134.61071987480437, 137.30803338549816]
  J 27 [(((None, None, None, None, False, False, '0.00'), False), 113, 27, 11, 192), (((None, None, None, None, False, False, 'General'), False), 12, 0, 93, 104)] formula ex [153.8754039146923, 151.44450017692435]
  K 29 [(((None, None, None, None, False, False, '0.00'), False), 123, 29, 11, 192)] formula ex [160.29921736706603, 155.65953081243697]
 
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 72,112p claims/rioult-pedotti-2015.yaml; grep -n "within_tol\|tolerance" claims/rioult-pedotti-2015.yaml | head -20
cat > $TMPDIR/y.py <<'E'
import sys,itertools,zipfile,re
sys.path.insert(0,'entries/rioult-pedotti-2015')
import numpy as np, m1plc as m
g=m.prism(m.MINIPUMP)
S=[0,4,5,6,8,9,10,11]; A=[0,8,9,10,11]
exp={5:-14.26,6:-19.3,7:-13.35,9:-13.43}
for t in ("hits_100","latencies"):
  for lab,drop,rep in (("all",[],0),("no5",A,0),("no8",S,0),("norep",[],1)):
    v={k:x[:,rep:] for k,x in g[t].items()}; v["control"]=np.delete(v["control"],[i for i in drop if i<len(v["control"])],axis=0)
    a=m.rm_anova(v)
    for term,e in a["error"].items():
      for k,(d,h,p) in m.dunnett(v,e).items():
        print(t,lab,term,k,'half',round(h,2),'p',np.round(p,4).tolist(),'sig',[i+1+rep for i in range(len(p)) if p[i]<=.05])
      if t=="hits_100":
        d=m.dunnett(v,e)["PLC inhibitor"][0]; print('   tol',{k:(round(d[k-1-rep],2),round(d[k-1-rep]/x,3)) for k,x in exp.items()})
for f in m.MD5:
  if f.endswith('xlsx'):
    z=zipfile.ZipFile(m.ROOT/f); print(f,[n for n in z.namelist() if 'omment' in n])
    import openpyxl
    for ws in openpyxl.load_workbook(m.ROOT/f):
      print('  ',ws.title,'CF',len(ws.conditional_formatting),'text rows>=11',[(c.coordinate,c.value) for r in ws.iter_rows(min_row=11) for c in r if isinstance(c.value,str) and not c.value.startswith('=')][:20])
E
executed/rioult-pedotti-2015/.venv/bin/python $TMPDIR/y.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import sys,itertools
sys.path.insert(0,'entries/rioult-pedotti-2015')
import numpy as np, m1plc as m
o=m.overtrained(); print({k:(v[0],v[2].shape) for k,v in o.items()})
dep={(g,c):{**m.amplitudes(g)[0][c],**m.amplitudes(g)[1][c]} for g in m.AMPLITUDE for c in m.AMPLITUDE[g][2]}
ca=m.agonist_alone()
r=[(m.longest_shared_run(s,t),k,c) for k,s in dep.items() for c,t in ca.items()]
print(len(r)); print(sorted(r,reverse=True)[:12])
print({(k,c):v for v,k,c in r if k[0]=='PLC agonist' and k[1]==c}, {(k):len(s) for k,s in dep.items() if k[0]=='PLC agonist'})
E
executed/rioult-pedotti-2015/.venv/bin/python $TMPDIR/z.py; python3 $TMPDIR/d.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 43 84 | grep -n -i "largest\|smallest\|every\|only\|no other\|Result" | cut -c1-400
```

```
paper: doi:10.1371/journal.pone.0124986
claims:
- id: fig2a-plc-inhibitor-impairs-learning
  statement: Continuous infusion of the PLC inhibitor U-73122 into M1 during training impairs
    acquisition of the reaching skill. Success rate shows a group by session interaction and is
    below control in training sessions 5, 6, 7 and 9.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2A left
  quote: Learning curves as illustrated in Fig 2 indicate a significant impairment of skill
    acquisition in animals that received intracortical infusion of the PLC inhibitor U73122
  statistics:
  - about: group by session interaction, success rate
    test: repeated measures ANOVA
    statistic: F (16, 168) = 2.557
    p: 0.0015
    n: 6 PLC inhibitor, 6 PKA inhibitor and 12 control rats
  - about: PLC inhibitor minus control, session 5
    test: Dunnett's test
    ci: {low: -26.55, high: -1.977}
  - about: PLC inhibitor minus control, session 6
[... 98 more lines not kept]
```

```
{'rep meas': (['0.0', '1_pre', '2_pre', '3_pre', '4_pre', '5_pre', '6_pre', '7_pre', '8_pre', '9_post', '10_post', '11_post', '12_post', '13_post', 'pre', 'post'], (5, 16)), 'rep meas lat': (['0.0', '1_pre', '2_pre', '3_pre', '4_pre', '5_pre', '6_pre', '7_pre', '8_pre', '9_post', '10_post', '11_post', '12_post', '13_post', 'pre', 'post'], (5, 16))}
203
[(145, ('PLC agonist', 'E'), 'E'), (145, ('PLC agonist', 'D'), 'D'), (145, ('PLC agonist', 'C'), 'C'), (145, ('PLC agonist', 'B'), 'B'), (141, ('PLC agonist', 'F'), 'F'), (136, ('PLC agonist', 'I'), 'I'), (136, ('PLC agonist', 'H'), 'H'), (1, ('raclopride + agonist', 'W'), 'H'), (1, ('raclopride + agonist', 'W'), 'D'), (1, ('raclopride + agonist', 'W'), 'B'), (1, ('raclopride + agonist', 'V'), 'H'), (1, ('raclopride + agonist', 'V'), 'E')]
{(('PLC agonist', 'B'), 'B'): 145, (('PLC agonist', 'C'), 'C'): 145, (('PLC agonist', 'D'), 'D'): 145, (('PLC agonist', 'E'), 'E'): 145, (('PLC agonist', 'F'), 'F'): 141, (('PLC agonist', 'H'), 'H'): 136, (('PLC agonist', 'I'), 'I'): 136} {('PLC agonist', 'B'): 145, ('PLC agonist', 'C'): 145, ('PLC agonist', 'D'): 145, ('PLC agonist', 'E'): 145, ('PLC agonist', 'F'): 141, ('PLC agonist', 'H'): 136, ('PLC agonist', 'I'): 136}
43:          f"largest change of a recording {np.abs(ltp_clean[20][g] - ltp20[g]).max():.2f}")
50:  control: copied among the last 20, per recording [0, 0, 0, 17, 0, 20, 0]; mean 160.13 as deposited, 159.88 +/- 8.37 from the last 20 not copied, largest change of a recording 1.46
53:  PLC inhibitor: copied among the last 20, per recording [0, 0, 0, 0, 0, 16, 0, 19]; mean 117.20 as deposited, 116.86 +/- 4.71 from the last 20 not copied, largest change of a recording 1.98
54:  PKA inhibitor: copied among the last 20, per recording [0, 16, 0, 0, 19]; mean 148.45 as deposited, 148.37 +/- 5.22 from the last 20 not copied, largest change of a recording 0.47
57:  raclopride + agonist: copied among the last 20, per recording [20, 20, 20, 20, 0, 18, 20, 0, 0, 0, 0]; mean 
[... 14 more lines not kept]
```

**Agent**

The claim's tolerance is 12.29 points, not 10%, so the verifier's table is right. Next I'll check Dryad's file descriptions for the grouping point, plus related text elsewhere.

**Agent calls Bash**

```bash
grep -n "B6\|B2" -A9 transcripts/rioult-pedotti-2015/verifier-1-report.md | cut -c1-900 | head -60; grep -rn "two groups\|PLCag+raclopride\|agonist and PLCag" transcripts/rioult-pedotti-2015/*.md claims/rioult-pedotti-2015.yaml papers/datasets/rioult* | cut -c1-700 | head -20; sed -n 1,60p docs/archives/dryad.md
```

```
32:| fig5a-plc-agonist-rescues-ltp-d2 | reproduced, with a serious caveat | All 11 columns give 162.85 ± 9.82. Student p = 0.849 against control and 0.494 against agonist alone (cell 60). This assumes all 11 are co-treated, which the archive contradicts (B2). |
33-| fig5a-plc-agonist-alone-ltp-unchanged | reproduced | 151.50 ± 9.87, in tolerance, p = 0.519 (cell 62). The group and baseline are inferred (B3). |
34-| fig5b-baseline-transmission-unchanged | blocked (data_missing) | The criterion needs five conditions and three are present. Those three have ratios 0.993, 0.995 and 1.029, all in tolerance, with no paired p ≤ 0.05 on deposited means (cell 64). |
35-
36-The paper states no chance level for any selection, so there is none to compare.
37-
38-**Archive check for the blocked claims.** I queried the Dryad API. Version 2823 is the only version. It lists 12 files, and all 12 MD5s equal those in `m1plc.py`. No file name or description mentions cannula latencies, PKA inhibitor amplitudes, raclopride alone in slices, or SCH23390 in slices. Only fig5b can be tested in part.
39-
40-## B. Problems
41-
--
67:   - The first 5 columns in B2 are a rival candidate for this group. They also meet the criterion (144.0, p = 0.18), so the outcome holds under either identity.
68-
69-4. **[does not affect a conclusion] "Unchanged" baseline transmission depends on the window (cells 42, 64).** With the last 10 responses, amplitude rises by about 5%: paired p = 0.034 for the PLC inhibitor and 0.024 for raclopride + agonist. The criterion makes the deposited value decide, so the outcome stands. The conclusion should report this. The criterion also asks for the window choice to be recorded as a deviation, and cell 41 does not call it one.
70-
71-5. **[does not affect a conclusion] The first two Fig 2A columns are identical in every rat (cell 7).**
72-   - This applies to success and latency, and it inflates the printed degrees of freedom. The notebook reruns only the ANOVA without the 
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 30 https://datadryad.org/api/v2/versions/2823/files | head -c 6000; grep -n "verifications" -A25 tools/entry.py | grep -n "findings\|round" | head; grep -ln "  findings:" attempts/*.yaml | head -3; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "10%\|0\.1 \* \|without_repeat\|other experiment\|no other pair" entries/rioult-pedotti-2015/*.ipynb entries/rioult-pedotti-2015/m1plc.py | cut -c1-260
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb'
raw=open(P).read(); nb=json.loads(raw); C={c['id']:c for c in nb['cells']}
def sub(i,old,new,n=1):
    s=''.join(C[i]['source']); assert s.count(old)==n,(i,old,s.count(old))
    C[i]['source']=s.replace(old,new).splitlines(keepends=True)
def setmd(i,s): C[i]['source']=s.splitlines(keepends=True)

# Fig 3A in the comparison of rats
sub('match001','rows = []\nfor measure, tables in (("success", hits), ("latency", latency)):',
'''pre_post = slice(1, 14)     # Fig 3A: sessions 1_pre to 13_post, without the repeated first session and the two averages
rows = []
for measure, tables in (("success", {**hits, "3A": {"rats": over["rep meas"][2][:, pre_post]}}), ("latency", {**latency, "3A": {"rats": over["rep meas lat"][2][:, pre_post]}})):''')
sub('match001','''            n = min(len(r[2]), len(s[2]))         # Fig 2B has 7 sessions; both alignments with 8 are tried
            for i, j in {(0, 0), (len(r[2]) - n, len(s[2]) - n)}:
                dist.append(np.abs(r[2][i:i + n] - s[2][j:j + n]).max())''',
'''            long, short = sorted((r[2], s[2]), key=len, reverse=True)     # 7 sessions in Fig 2B, 13 in Fig 3A, else 8
            for i in range(len(long) - len(short) + 1):                   # every alignment of the shorter row is tried
                dist.append(np.abs(long[i:i + len(short)] - short).max())''')
sub('match001','"pairs": len(d)','"comparisons": len(d)')
setmd('match002','''Rats are shared between Figs 2A and 4B only. No other pair of the experiments of Figs 2A, 2B, 3A, 4A and 4B, and no experiment with itself, has two identical rows.''')
sub('shared02','rates. The latencies are close and not equal, as if computed twice from the same rats. For the seventh (control 7) it is\nnot. This supports',
'rates, with a mean difference of 0.26 to 0.76 for five of them and 1.57 for control 1. None is equal. For the seventh (control 7) the same rat\'s row\nis only the sixth closest (r = 0.53). This supports')

# copied responses: all pairs, and marks
sub('copied01','''runs = {(x, y): m.longest_shared_run(recordings[x], recordings[y]) for x, y in itertools.combinations(recordings, 2)
        if not (x[0] == "amplitude" and y[0] == "cached amplitude")}''',
'''same = [(x, y) for x, y in itertools.combinations(recordings, 2) if x[0] == "amplitude" and y[0] == "cached amplitude" and x[1:] == y[1:]]
print("\\nThe 7 PLC agonist recordings are in the sheet and in the cache. Responses of the sheet that stand in one run in the cache:",
      {x[2]: f"{m.longest_shared_run(recordings[x], recordings[y])} of {len(recordings[x])}" for x, y in same})
runs = {(x, y): m.longest_shared_run(recordings[x], recordings[y]) for x, y in itertools.combinations(recordings, 2) if (x, y) not in same}
print("Pairs of a deposited and a cached amplitude recording among those compared below:", sum(x[0] == "amplitude" and y[0] == "cached amplitude" for x, y in runs))''')
sub('copied01','s = recordings["LTP", "raclopride + agonist", "H"]',
'''print("\\nDo the sheets mark the copied responses? (the cache holds values only)")
for name, title in dict.fromkeys((v[0], v[1]) for v in [*m.LTP.values(), *m.AMPLITUDE.values()]):
    cells = {c: m.copied(s) for (kind, g, c), s in recordings.items() if kind != "cached amplitude" and {"LTP": m.LTP, "amplitude": m.AMPLITUDE}[kind][g][0] == name}
    print(f"  {name}:", m.marks(name, title, cells))
s = recordings["LTP", "raclopride + agonist", "H"]''')
setmd('copied02','''In many recordings a run of consecutive responses repeats an earlier stretch of the same recording to the last decimal. Measured
field potentials do not repeat this way, and between different recordings no such run occurs, apart from the two recordings
entered in two workbooks. That comparison covers every pair, but an LTP series in percent and an amplitude in millivolts would not show a shared stretch as equal values.
The sheets do not mark the copied responses: the cells hold typed values with no fill, comment or font of their own and no number format that the other
responses of the column lack, and no text stands in their rows. They look like responses copied down to fill recordings that
were shorter than the others, which is a guess. In 12 of the 31 LTP recordings at least 16 of the 20 responses behind the deposited LTP value are copies, and in two PLC inhibitor
recordings responses from before the drug stand in rows after it. The LTP and amplitude sections below repeat each comparison without the copies.''')

# grouping of the raclopride + agonist workbooks
sub('ragroup1','\ndep, ctrl = m.ltp("raclopride + agonist")[1]','''before, after, _ = m.amplitudes("raclopride + agonist")
print("  recording columns:", " | ".join(["".join(c for c in before if c < "Q"), "".join(c for c in before if c > "Q")]), "(column Q is empty)")
trace = {}
for c, s in m.ltp("raclopride + agonist")[0].items():
    x = np.array([s[r] for r in sorted(s) if r <= 48])
    for a in before:
        y = np.array([*before[a].values(), *after[a].values()])
        if max(np.corrcoef(x, y[k:k + len(x)])[0, 1] for k in range(len(y) - len(x) + 1)) > 0.999:
            trace[c] = a
print("  LTP column and the amplitude column it was made from: first LTP block", {c: a for c, a in trace.items() if c < "M"}, "; second LTP block", {c: a for c, a in trace.items() if c > "M"})

dep, ctrl = m.ltp("raclopride + agonist")[1]''')
setmd('ragroup2','''Dryad describes this workbook as "LTP: PLC agonist and PLCag+raclopride groups", which would fit a block of 5 agonist recordings and a block of 6
co-treated ones. The workbook itself treats the 11 as one group. Its chart is captioned "PLCagonist & Raclopride" and "N =11", and its deposited mean and SEM are over all 11, the N, mean and SEM the paper
prints for raclopride + agonist. The first block has a mean of 143.98 and an SEM of 5.70, not the paper's 150.3 and 9.81 for the agonist, and none of the 11 matches a recording of the PLC agonist workbook.

The amplitude workbook does not help to decide. Nine of the 11 recordings trace to it, and its chart is captioned "3m3fbs+raclo" and "N =13", but Dryad describes it as holding two groups too
("Synaptic Strength: PLCagonist and PLCag+raclopride groups"). Its columns also stand in two blocks, of 7 and 6. The first LTP block traces only to its first block (J to M), and the
second LTP block only to its second (S to W). The same split in both files fits two groups as well as one. Captions can also be left over from another workbook (the PLC agonist workbook has charts captioned
"3m3fbs+raclo").

All 11 are taken as co-treated, as an assumption, because the deposited mean, SEM and N are the paper's for that group. No column is labelled, and only the paper's authors can settle it. The result under the other reading is shown with the claim.''')

# both error terms in the variants
s=''.join(C['b3b868df']['source']); i=s.index('def without_repeat')
C['b3b868df']['source']=(s[:i]+'''def variant(groups, only, first=1):
    for term, err in m.rm_anova(groups)["error"].items():
        d, half, p = m.dunnett(groups, err)[only]
        print(f"   {only}, {term} error, sessions {first} to {first + len(d) - 1}: differences {np.round(d, 1).tolist()} +/- {half:.2f}; p {np.round(p, 3).tolist()}; "
              f"smallest p {p.min():.3f}; sessions with p <= 0.05: {[i + first for i in range(len(p)) if p[i] <= 0.05]}")

def without_repeat(groups, only):
    print("Without the repeated first session:")
    variant({k: x[:, 1:] for k, x in groups.items()}, only, first=2)''').splitlines(keepends=True)

sub('69d6e64c','''for k, e in {5: -14.26, 6: -19.30, 7: -13.35, 9: -13.43}.items():
    print(f"session {k}: difference {d[k-1]:.2f}, printed {e}, within 10%: {abs(d[k-1] - e) <= 0.1 * abs(e)}")''',
'''PRINTED, TOLERANCE = {5: -14.26, 6: -19.30, 7: -13.35, 9: -13.43}, 12.29     # the claim's expected values
for k, e in PRINTED.items():
    print(f"session {k}: difference {d[k-1]:.2f}, printed {e}, within the tolerance of {TOLERANCE}: {abs(d[k-1] - e) <= TOLERANCE}")

def by_criterion(groups):
    """The claim's criterion on a set of rats, with Dunnett's tests under each error term."""
    a = m.rm_anova(groups)
    out = {}
    for term, err in a["error"].items():
        dd, _, p = m.dunnett(groups, err)["PLC inhibitor"]
        below = [k for k in PRINTED if p[k - 1] <= 0.05 and dd[k - 1] < 0]
        near = all(abs(dd[k - 1] - e) <= TOLERANCE for k, e in PRINTED.items())
        significant = a["interaction"][3] <= 0.05
        out[term] = "reproduced" if significant and near and len(below) == 4 else "partially reproduced" if significant and below else "not reproduced"
    return out
print("the criterion by error term:", by_criterion(g))''')
sub('69d6e64c','''    a = m.rm_anova(v)
    dd, half, p = m.dunnett(v, a["error"]["pooled"])["PLC inhibitor"]
    print(f"{label} (n = {len(v['control'])}): {anova_line(v)}")
    print("   pooled error, sessions 1 to 9: differences", np.round(dd, 1).tolist(), f"+/- {half:.1f}; p", np.round(p, 3).tolist())''',
'''    print(f"{label} (n = {len(v['control'])}): {anova_line(v)}")
    variant(v, "PLC inhibitor")
    print("   the criterion by error term:", by_criterion(v))''')
sub('f7724e42','''d, half, p = m.dunnett(v, m.rm_anova(v)["error"]["pooled"])["PKA inhibitor"]
print(f"against the 4 controls not shared with Fig 4B, pooled error: differences {np.round(d, 1).tolist()} +/- {half:.1f}, smallest p {p.min():.3f}")''',
'''print("Against the 4 controls not shared with Fig 4B:")
variant(v, "PKA inhibitor")''')
sub('1b91d1a0','within 10%: {abs(d[k-1] - e) <= 0.1 * e}','within the tolerance of 5.02: {abs(d[k-1] - e) <= 5.02}')
sub('1b91d1a0','''    tests = m.dunnett(v, m.rm_anova(v)["error"]["pooled"])
''','')
sub('1b91d1a0','''    for name, (dd, half, p) in tests.items():
        print(f"   {name}, pooled error, sessions 1 to 9: differences {np.round(dd, 1).tolist()} +/- {half:.1f}; p {np.round(p, 3).tolist()}")''',
'''    for name in ("PKA inhibitor", "PLC inhibitor"):
        variant(v, name)''')
sub('7f926472','d = {k: g[k].mean(0) - g["control"].mean(0) for k in ("PLC inhibitor", "PKA inhibitor")}',
'''print("\\nSmallest p, and the daily differences furthest above and below control:")
for term, err in m.rm_anova(g)["error"].items():
    for k, (dd, half, p) in m.dunnett(g, err).items():
        print(f"  {k}, {term} error: smallest p {p.min():.3f} (session {p.argmin() + 1}); highest {dd.max():.2f} (session {dd.argmax() + 1}), lowest {dd.min():.2f} (session {dd.argmin() + 1})")
d = {k: g[k].mean(0) - g["control"].mean(0) for k in ("PLC inhibitor", "PKA inhibitor")}''')
sub('dcd10440','for i in range(4)}','for i in range(6)}')
sub('dcd10440',"smaller than each of the group's other changes:","smaller than the group's changes from day 1 to 2, 3 to 4 and 4 to 5:")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n' if raw.endswith('\n') else '')

H='entries/rioult-pedotti-2015/m1plc.py'; h=open(H).read()
new='''def marks(name, title, copies):
    """Anything in a sheet that tells copied responses from the others. `copies` maps each recording column to its copied
    rows. A number format counts when no other response of the column has it."""
    ws, plain = sheet(name, title, formulas=True), sheet(name, title)
    cells = [ws[f"{c}{r}"] for c, rows in copies.items() for r in rows]
    if not cells:
        return "no copied responses"
    others = {c: {ws[f"{c}{r}"].number_format for r in column(plain, c) if r not in rows} for c, rows in copies.items()}
    font = lambda x: (x.font.name, x.font.sz, x.font.b, x.font.i, x.font.strike, x.font.u, str(x.font.color and (x.font.color.type, x.font.color.value)))
    fonts = {c: {font(ws[f"{c}{r}"]) for r in column(plain, c) if r not in rows} for c, rows in copies.items()}
    rows = {r for x in copies.values() for r in x}
    return {"copied cells": len(cells),
            "formulas": sum(isinstance(x.value, str) for x in cells),
            "filled": sum(x.fill.fill_type is not None for x in cells),
            "with a comment": sum(x.comment is not None for x in cells),
            "own number format": sum(x.number_format not in others[x.column_letter] for x in cells),
            "own font": sum(font(x) not in fonts[x.column_letter] for x in cells),
            "hidden rows": sum(ws.row_dimensions[r].hidden for r in rows),
            "text in their rows": sorted({x.value for r in rows for x in ws[r] if isinstance(x.value, str) and x.value.strip() and not x.value.startswith("=")}),
            "conditional formats in the sheet": len(ws.conditional_formatting)}


def longest_shared_run('''
assert h.count('def longest_shared_run(')==1
h=h.replace('def longest_shared_run(',new)
old='''agonist. This is an assumption; the notebook shows what supports it and the result under the other reading.'''
assert old in h
h=h.replace("notebook shows that no such run occurs between different recordings, apart from two entered in two workbooks.","notebook shows that no such run occurs between different recordings, apart from two entered in two workbooks, and\n  that the sheets do not mark the copies.")
open(H,'w').write(h)
E
python3 $TMPDIR/edit.py && git diff --stat && date -u && python tools/entry.py all entries/rioult-pedotti-2015 2>&1 | tail -20; date -u
```

```
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:625:    "def without_repeat(groups, only):\n",
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:670:    "    print(f\"session {k}: difference {d[k-1]:.2f}, printed {e}, within 10%: {abs(d[k-1] - e) <= 0.1 * abs(e)}\")\n",
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:676:    "without_repeat(g, \"PLC inhibitor\")\n",
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:731:    "without_repeat(hits[\"2A\"], \"PKA inhibitor\")"
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:773:    "    print(f\"session {k}: difference {d[k-1]:.3f}, printed {e}, within 10%: {abs(d[k-1] - e) <= 0.1 * e}\")\n",
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:777:    "without_repeat(g, \"PLC inhibitor\")\n",
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:823:    "without_repeat(latency[\"2A\"], \"PKA inhibitor\")"
entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb:1269:    "    print(f\"session {k}: difference {d[k-1]:.2f}, printed {e}, within 10%: {abs(d[k-1] - e) <= 0.1 * abs(e)}; session {k + 1} (reading b): {d[k]:.2f}\")\n",
 entries/rioult-pedotti-2015/m1plc.py               |  25 ++++-
 .../reproduce_rioult_pedotti_2015.ipynb            | 109 +++++++++++++++------
 2 files changed, 101 insertions(+), 33 deletions(-)
Tue Dec 22 14:40:55 UTC 2026
Installed kernelspec registry-rioult-pedotti-2015 in executed/rioult-pedotti-2015/.venv/share/jupyter/kernels/registry-rioult-pedotti-2015
0 error(s)
pass  reproduce_rioult_pedotti_2015.ipynb  (33 s)
Tue Dec 22 14:41:43 UTC 2026
```

**Agent**

The run took 48 s in total. I'll batch the remaining text edits so there's only one more full run. Checking the new outputs:

**Agent calls Bash**

```bash
N=executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb
o(){ python3 $TMPDIR/d.py $N $1 $(($1+1)) | sed -n '/^--- out/,$p'; }
for i in 8 15 17 ; do echo "##### $i"; o $i | cut -c1-900; done; grep -n "fig4a-d1-antagonist-impairs" -A40 claims/rioult-pedotti-2015.yaml | grep tolerance
```

```
##### 8
--- out
measure   figures  comparisons  identical  smallest largest-difference of the others
success 2A and 2A          276          0                                       4.00
success 2A and 2B         1344          0                                       3.13
success 2A and 4A          552          0                                       6.00
success 2A and 4B          672          8                                       7.50
success 2A and 3A          720          0                                      10.50
success 2B and 2B          378          0                                       5.00
success 2B and 4A         1288          0                                       5.00
success 2B and 4B         1568          0                                       6.00
success 2B and 3A          980          0                                       9.00
success 4A and 4A          253          0                                       6.89
success 4A and 4B          644          0                                       4.04
success 4A and 3A          690          0                                      10.00
success 4B and 4B          378          0                                       8.00
success 4B and 3A          840          0                                       7.50
success 3A and 3A           10          0                                      20.00
latency 2A and 2A          253          0                                       1.66
latency 2A and 4A          529          0                                       2.40
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb
o(){ python3 $TMPDIR/d.py $N $1 $(($1+1)) | sed -n '/^--- out/,$p'; }
for i in 26 29 32 35 38 41 ; do echo "##### $i"; o $i | grep -v "^CI\|^difference\|^ *1  *2"; done
```

```
##### 26
--- out
Success rate: group F(2, 21) = 2.451, p = 0.1105; interaction F(16, 168) = 2.557, p = 0.0015

PLC inhibitor minus control, pooled error, 95% CI = difference +/- 12.37
Dunnett p    0.906   0.906   0.439   0.122   0.020   0.001   0.032   0.070   0.031
  sessions with p <= 0.05: [5, 6, 7, 9]

PLC inhibitor minus control, residual error, 95% CI = difference +/- 8.40
Dunnett p    0.809   0.809   0.180   0.014   0.000   0.000   0.001   0.004   0.001
  sessions with p <= 0.05: [4, 5, 6, 7, 8, 9]
session 5: difference -14.26, printed -14.26, within the tolerance of 12.29: True
session 6: difference -19.30, printed -19.3, within the tolerance of 12.29: True
session 7: difference -13.35, printed -13.35, within the tolerance of 12.29: True
session 9: difference -13.43, printed -13.43, within the tolerance of 12.29: True

--- out
the criterion by error term: {'pooled': 'reproduced', 'residual': 'reproduced'}
control: mean of sessions 5, 6, 7, 9 per rat [23.3, 6.4, 30.5, 13.0, 22.5, 42.0, 26.0, 18.7, 15.8, 20.0, 33.5, 35.2]
PLC inhibitor: mean of sessions 5, 6, 7, 9 per rat [0.7, 0.0, 8.2, 17.0, 14.9, 12.2]
[... 167 more lines not kept]
```

**Agent**

Everything the verifier computed is confirmed. The extended table also shows why "the other days" was wrong: the day 6 to 7 change is -0.80, lower than -0.50. Next, the text and the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
P='attempts/rioult-pedotti-2015-01.yaml'; t=open(P).read(); d=yaml.safe_load(t)
for w in (100,105,110,120): print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
E
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/allen-2026-01.yaml'))
for r in d['verifications']: print({k:(v if k!='results' else v[:1]) for k,v in r.items()})
E
sed -n 1262,1275p entries/rioult-pedotti-2015/*.ipynb; sed -n 60,110p transcripts/rioult-pedotti-2015/author-revise-1-report.md; grep -n '"agrees"' -B8 -A20 schemas/attempt*.json | head -90
```

```
100 True
105 False
110 False
120 False
{'date': '2026-11-25', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.", 'results': [{'claim': 'fig1b-metabolic-rate', 'agrees': True, 'outcome': 'reproduced', 'reason': "Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control vs chronic p = 0.030, the acute-OA pairs 0.64 and 0.17. The deposit has 26 squid, while the paper's ANOVA has df 26 (29 squid), so F differs (3.80 vs 4.47).", 'response': 'No change.'}]}
{'date': '2026-11-25', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "The full executed notebook of the first revision, the helper module, the claims file and the attempt record, with the paper's full text (round 2). Its report is transcripts/allen-2026/verifier-2-report.md.", 'results': [{'claim': 'fig1b-metabolic-rate', 'agrees': True, 'outcome': 'reproduced', 'reason': 'Agrees with the stated outcome.', 'response': 'No change.'}], 'findings': [{'finding': 1, 'agrees': True, 'reason': 'Cell 58 shows a 16-name header against 15 values per row. Value columns 2 to 15 equal workspace samples Ct_8.1_1 to Re_8.1_2, and Re_8.1_3 has no match. That value column 1 is the gill sample is inferred from its header position; the output shows only that it matches no workspace sample. The shifted labels under the read.csv naming are shown, through the helper\'s emulation. The filter counts are not
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,re
P='entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb'
raw=open(P).read(); nb=json.loads(raw); C={c['id']:c for c in nb['cells']}
def sub(i,old,new):
    s=''.join(C[i]['source']); assert s.count(old)==1,(i,old,s.count(old))
    C[i]['source']=s.replace(old,new).splitlines(keepends=True)
sub('b3b868df','print("Without the repeated first session:")','print("Dunnett\'s tests without the repeated first session:")')
c4=[c['id'] for c in nb['cells'] if 'within 10%: {abs(d[k-1] - e) <= 0.1 * abs(e)}' in ''.join(c['source'])]; assert len(c4)==1,c4
sub(c4[0],'within 10%: {abs(d[k-1] - e) <= 0.1 * abs(e)}','within the tolerance of 11.28: {abs(d[k-1] - e) <= 11.28}')
sub('8aba1f62','''Without those 5 the interaction holds (p = 0.0051) and sessions 6 and 7
are significant, which would be partially reproduced. With only the 4 controls that are not shared, the interaction holds (p = 0.0079) and no session is significant, which would be not reproduced.
The first session is entered twice; without the repeat the interaction has p = 0.0192 and the same four sessions are significant.''',
'''Without them the outcome depends on the error term, and the criterion accepts either one.

- Without those 5 the interaction holds (p = 0.0051). With the pooled error sessions 6 and 7 are significant, which would be partially reproduced. With the residual
error all four sessions are (p = 0.008, below 0.001, 0.001 and 0.014), which the criterion counts as reproduced.
- With only the 4 controls that are not shared the interaction holds (p = 0.0079). With the pooled error no session is significant, which would be not reproduced. With the
residual error session 7 is (p = 0.040), which the criterion counts as partially reproduced.

The first session is entered twice; without the repeat the interaction has p = 0.0192 and the same four sessions are significant with the pooled error. The residual error adds sessions 4 and 8, as it does on the full data.''')
sub('dfcb379e','''Against the 4 controls not shared with Fig 4B the smallest p is 0.259.
Without the repeated first session no session is significant either (pooled error).''',
'''Against the 4 controls not shared with Fig 4B the smallest p is 0.259 with the pooled error and 0.068 with the residual error.
Without the repeated first session no session is significant with the pooled error (smallest p 0.226), and session 6 is with the residual error (p = 0.039).''')
sub('7e2a7970','those are the sessions where Dunnett\'s test is significant (reading (b)).','those are the sessions where Dunnett\'s test is significant (reading (b)); the residual error adds sessions 1 and 2.')
sub('7e2a7970','but the difference is significant in 3 of them, so','but the difference is significant in 3 of them (5 with the residual error), so')
sub('efb68dae','the largest daily difference is\n-8.77 points on day 3 (95% CI -22.23 to 4.70).','the largest daily deficit is\n8.77 points on day 3 (95% CI of the difference -22.23 to 4.70), and on day 1, before the injections, the group is 8.94 points above control.')
sub('efb68dae','for the tests by session, where the smallest p is 0.253.','for the tests by session, where the smallest p is 0.240 (day 1, PLC inhibitor above control) and the smallest for a deficit is 0.253 (day 3).')
sub('919a803c','smaller than its changes\nbetween the other days (reading (b)).','smaller than its changes\nfrom day 1 to 2, 3 to 4 and 4 to 5, the intervals the criterion names (reading (b)). From day 6 to 7 it changes by -0.80, which is lower.')
sub('4328f217','All 11 are taken as co-treated because the deposited mean, the caption "N =11" and the paper agree on it.',
'''All 11 are taken as co-treated because the deposited mean, SEM and N are the paper's for this group.
The amplitude workbook they trace to does not support this further: Dryad describes it as two groups too, and its two blocks match the two blocks here.''')
sub('9105c5ac','Without the two recordings shared with the PLC inhibitor workbook the','The 13 raclopride + agonist columns are taken as one group, as their caption and the paper\'s N have it, though Dryad describes that workbook as holding two groups. Without the two recordings shared with the PLC inhibitor workbook the')
sub('0795aee6','Their latencies are close too. The files do not say which experiment they belong to.','For six of the seven with latencies, the closest Fig 4B latency row is that of the same rat. The files do not say which experiment they belong to.\n  The Fig 2A success result without them depends on the error term of Dunnett\'s test.')
sub('0795aee6','repeat an earlier stretch of the same recording exactly.\n','repeat an earlier stretch of the same recording exactly, and the sheets do not mark them.\n')
sub('0795aee6','while its caption and average treat the 11 recordings as one.','while its caption and average treat the 11 recordings as one. It describes the matching amplitude workbook the same way, and that one has two blocks too.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n' if raw.endswith('\n') else '')
R='entries/rioult-pedotti-2015/README.md'; r=open(R).read()
old='''The Fig 2A success
claim would be partially reproduced without the 5 shared PLC agonist rats, and not reproduced without all 8 shared rats.'''
assert old in r
r=r.replace(old,'''Without the shared rats
the outcome of the Fig 2A success claim depends on the error term of Dunnett's test, which the paper does not name. Without the 5 shared
PLC agonist rats it would be partially reproduced with the pooled error, the one that gives the paper's intervals, and reproduced with the residual error.
Without all 8 shared rats it would be not reproduced with the pooled error and partially reproduced with the residual error.''')
open(R,'w').write(r)
E
python3 $TMPDIR/edit2.py
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/rioult-pedotti-2015-01.yaml'; d=yaml.safe_load(open(P))
O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def s(x,k,old,new):
    assert x[k].count(old)==1,(old,x[k].count(old)); x[k]=x[k].replace(old,new)
o=O['fig2a-plc-inhibitor-impairs-learning']
s(o,'notes','Without those 5 the interaction has p = 0.0051 and sessions 6 and 7 are significant; without all 8 (4 controls left) the interaction has p = 0.0079 and no session is significant.',
 'Without those 5 the interaction has p = 0.0051; sessions 6 and 7 are significant with the pooled error, and 5, 6, 7 and 9 with the residual error (p = 0.008, below 0.001, 0.001, 0.014). Without all 8 (4 controls left) the interaction has p = 0.0079; no session is significant with the pooled error, and session 7 is with the residual error (p = 0.040).')
s(o,'notes','By the criterion the first case would be partially reproduced and the second not reproduced.',
 'The criterion accepts either error term, so by its wording the first case would be reproduced and the second partially reproduced. With the pooled error alone, the one that gives the printed intervals, they would be partially reproduced and not reproduced.')
s(o,'notes',"Without the repeated session Dunnett's test is still significant in sessions 5, 6, 7 and 9 (p =","Without the repeated session Dunnett's test with the pooled error is still significant in sessions 5, 6, 7 and 9 (p =")
o=O['fig2a-pka-inhibitor-no-effect-on-learning']
s(o,'notes','the smallest p is 0.259. Without the repeated first session it is 0.226.','the smallest p is 0.259 (0.068 residual). Without the repeated first session it is 0.226 (0.039 residual, session 6).')
o=O['fig2a-plc-inhibitor-longer-latency']
s(o,'notes','is significant in sessions 3, 4 and 6 and in no other.','is significant in sessions 3, 4 and 6 and in no other; the residual error adds sessions 1 and 2.')
s(o,'notes',"Dunnett's test then gives the same sessions 3, 4 and 6.","Dunnett's test with the pooled error then gives the same sessions 3, 4 and 6.")
s(o,'notes','whose latencies are close in the two files.','and for six of the seven with latencies the closest Fig 4B latency row is that of the same rat.')
o=O['fig2a-pka-inhibitor-latency-unaffected']
s(o,'notes','the smallest p is 0.818 and 0.567.','the smallest p is 0.818 and 0.567 (pooled).')
o=O['fig2b-acute-plc-inhibitor-impairs-learning']
s(o,'notes','(smallest p 0.253)','(smallest p 0.240, session 1, where the PLC inhibitor group is 8.94 points above control; the largest deficit is 8.77 points in session 3, p = 0.253)')
o=O['fig2b-no-improvement-day-2-to-3']
s(o,'notes','3.40 from 4 to 5).','3.40 from 4 to 5, the intervals the criterion names; -0.80 from 6 to 7).')
o=O['fig5a-plc-agonist-rescues-ltp-d2']
i=next(i for i,x in enumerate(o['deviations']) if x.startswith('Assumption.'))
o['deviations'][i]='''Assumption. All 11 columns of PLCag&Raclo(Fig5).xlsx are taken as raclopride + agonist. Its deposited mean and SEM are over all 11 and equal the paper's 162.9 and 9.82 (N = 11), and its chart is captioned "PLCagonist & Raclopride" and "N =11". The first block (143.98, SEM 5.70) does not have the paper's agonist values (150.3, SEM 9.81) and matches no recording of the PLC agonist workbook. That 9 of the 11 trace to PLCag&Raclo-SynStrength(Fig5).xlsx, captioned "3m3fbs+raclo", does not add support. Dryad describes that workbook as "PLCagonist and PLCag+raclopride groups" too, and the first LTP block traces only to its first block (J to M) and the second only to its second (S to W), which fits two groups as well as one.'''
o=O['fig5b-baseline-transmission-unchanged']
o['notes']+=' The 13 raclopride + agonist columns stand in blocks of 7 and 6, and Dryad describes their workbook as holding PLC agonist and PLC agonist + raclopride groups, so their grouping has the same doubt as the LTP recordings.'

s(F[0],'statement','With only the 4 other controls, no session of Fig 2A differs from control.',
 "With only the 4 other controls, the success rate of the Fig 2A PLC inhibitor rats differs from control in no session by Dunnett's test with the pooled error, and in session 7 only with the residual error (p = 0.040). Their latency still differs in sessions 3 and 4 (p = 0.002 and 0.007, pooled).")
s(F[0],'statement','is that of the same rat, close in value and not equal.','is that of the same rat, and none is equal (mean difference 0.26 to 0.76 for five of them and 1.57 for the sixth).')
f=F[5]
s(f,'statement','Either the description or the use of all 11 as one group is wrong, and no column says which.',
 'Either the description or the use of all 11 as one group is wrong, and no column says which. PLCag&Raclo-SynStrength(Fig5).xlsx has the same problem. Its caption says "3m3fbs+raclo" and "N =13", Dryad describes it as "PLCagonist and PLCag+raclopride groups", and its columns stand in unlabelled blocks of 7 and 6. The first LTP block traces only to its first block and the second only to its second.')
s(F[8],'statement','columns J to S, 8 of 13 recordings.','columns J to S, 9 of 13 recordings, and the SEM divides by the root of 8.')
assert F[9]['kind']=='methods_unavailable'
s(F[9],'statement','or the first five m-3m3fbs alone.','or the first five m-3m3fbs alone, and the same for the two blocks of PLCag&Raclo-SynStrength(Fig5).xlsx.')
s(F[12],'statement','are significant in sessions 3, 4 and 6 only.','are significant in sessions 3, 4 and 6 only (with the pooled error, which gives the printed intervals; the residual error adds sessions 1 and 2).')
s(F[13],'statement','and nothing in the files marks it.','and the sheets do not mark it (typed values, with no fill, comment, font or number format of their own and no text in the rows).')
s(F[13],'statement','No run of 5 or more equal responses occurs between two different recordings, apart from the two recordings entered in two workbooks.',
 'In every pair of different recordings compared, no run of 5 or more equal responses occurs, apart from the two recordings entered in two workbooks. A stretch shared by an LTP series in percent and an amplitude in millivolts would not show this way.')

R1={x['claim']:x for x in d['verifications'][0]['results']}
s(R1['fig2a-plc-inhibitor-impairs-learning'],'response','A new cell compares the rows of every pair of experiments (C4), and only Figs 2A and 4B share rats.','A new cell compares the rows of the experiments of Figs 2A, 2B, 4A and 4B (C4), and only Figs 2A and 4B share rats. Fig 3A was left out and is added after round 2.')
R1['fig2a-plc-inhibitor-longer-latency']['reason']+=' (B5) I rebuilt the tests without the repeated session; with pooled error latency stays significant in sessions 3, 4 and 6.'
R1['fig5a-plc-agonist-rescues-ltp-d2']['reason']+=" (B8) The claims file's header says the Dryad descriptions were read, but it does not flag the two-group description in B2."

A="Agrees with the stated outcome, which meets the claims file's criterion on the deposited data."
B="Agrees that it is blocked. It lacks data the criterion needs, and cell 7 now lists every sheet, table and cached link, which supports the block."
N='No change.'
rev={
'fig2a-plc-inhibitor-impairs-learning':(A+' (Item 1) The criterion accepts Dunnett\'s test "under one of the named readings", and cell 26 prints the variants without the shared rats with the pooled error only. With the residual error, dropping the 5 agonist rats gives p = 0.008, <0.001, 0.001 and 0.014 in sessions 5, 6, 7 and 9, reproduced by the criterion\'s wording, and dropping all 8 gives 0.27, 0.13, 0.040 and 0.105, partially reproduced. The stated results hold only if the pooled error alone decides. My round-1 report made the same omission for the 5-rat case. (Item 5) Cell 8 does not include Fig 3A.',
 'No change to the outcome. The notebook prints both error terms for each variant and applies the criterion to each, with the claim\'s tolerance; the p-values equal the verifier\'s. The conclusion, the notes and the README now state the result under each error term. Fig 3A is added to the comparison of rats and shares none. The checks of the printed differences, which used 10%, now use the claim\'s tolerance here and for the Fig 2A latency and Fig 4A claims, and all still pass.'),
'fig2a-pka-inhibitor-no-effect-on-learning':(A,'No change to the outcome. The variants are also printed with the residual error, for consistency with the claim above.'),
'fig2a-plc-inhibitor-longer-latency':(A+' (Items 9 and 11) "Their latencies are close too" is shown for six of the seven rats with latencies; control 7 ranks 6th (r = 0.53), and control 1 is only loosely close (1.57). "Significant in sessions 3, 4 and 6 only" holds for the pooled error; the residual error adds sessions 1 and 2.',
 'No change to the outcome. The texts on the shared latencies give the distances and the exception, and the error term is named in the conclusion, the notes and finding 13.'),
'fig2b-acute-plc-inhibitor-impairs-learning':(A+' (Items 2 and 3) The text gives the smallest p as 0.253, and cell 38 prints 0.240 for the PLC inhibitor in session 1. The text calls -8.77 on day 3 the largest daily difference, and day 1 is +8.94. It is the largest deficit, not the largest difference.',
 'No change to the outcome. Both are corrected in the conclusion and the notes, and the cell now prints the smallest p and the highest and lowest daily difference per group.'),
'fig2b-no-improvement-day-2-to-3':(A+' (Item 10) Cell 42 says "smaller than its changes between the other days", and cell 41 shows changes only up to day 5.',
 'No change to the outcome. The changes up to day 7 are added. The change from day 6 to 7 is -0.80, lower than -0.50, so the sentence was wrong. It now names the three intervals of the criterion.'),
'fig3b-plc-inhibitor-baseline-transmission-unchanged':(A+' (B4) The window for baseline transmission is resolved.',N),
'fig4b-plc-agonist-alone-no-effect':(A+" It depends on the file's group labels. This is stated in the conclusions and notes, which is sufficient.",N),
'fig5a-plc-agonist-rescues-ltp-d2':('Agrees. The assumption (all 11 columns co-treated) is stated, and it is reasonable because the deposited mean, SEM and N equal the paper\'s. The alternative is run and gives partially reproduced. One argument for it is weak. The record and cell 18 say 9 of the 11 columns trace to the workbook captioned "3m3fbs+raclo". Dryad describes that workbook as holding two groups too, and neither text says so. The first LTP block traces only to that workbook\'s first block and the second only to its second. The same split in both files fits two groups as well as one.',
 'No change to the outcome. The trace is no longer given as support for the assumption. The notebook prints the match between the blocks, and the conclusion, the deviation and finding 6 state it with Dryad\'s description of the amplitude workbook. The question to the paper\'s authors now covers both workbooks.'),
'fig5a-plc-agonist-alone-ltp-unchanged':('Agrees. The assumption (42 responses before induction) is stated and reasonable. One of 8 variants falls outside tolerance and is disclosed. The outcome also holds for the rival group of columns.',N),
'fig5b-baseline-transmission-unchanged':(B+' (B6) Resolved for the two duplicate recordings; the two-group description of the amplitude file is not mentioned in the notebook or the findings.',
 'No change to the outcome. The description and the blocks of 7 and 6 are now in the notebook, the notes and finding 6.'),
}
blocked=[c for c,o in O.items() if o['outcome']=='blocked']; assert len(blocked)==5
res=[]
for c,o in O.items():
    why,resp=rev.get(c,(B if c in blocked else A,N))
    res.append({'claim':c,'agrees':True,'outcome':o['outcome'],'reason':why,'response':resp})
finds=[
 {'finding':1,'agrees':True,'reason':'Shown by cell 11: 8 of 12 identical, 5 agonist and 3 control, and the closest latency row for six of seven. The sentence on the 4 other controls rests on cell 26 and needs "success rate, pooled error"; for latency, sessions 3 and 4 still differ (p = 0.002 and 0.007). Critical is right. The same rats are filed under two experiments and, for five, two treatments, with no note.',
  'response':'Severity kept. The sentence now names the measure and the error term, and gives the result with the residual error and for latency.'},
 {'finding':2,'agrees':True,'reason':'Shown by cell 10: 24 of 24 and 23 of 23 rats, and 5 of 5 in both overtraining sheets. Both ANOVAs match. Critical is right. One session is deposited as two, and the interaction p moves from 0.0015 to 0.0192.','response':'Severity kept. No change.'},
 {'finding':3,'agrees':True,'reason':'Shown by cell 13: D = N and E = O in 143 of 143 responses, and LTP column J follows E. The name PLCinh003 for column J is in cell 19. Critical is right. At least one recording is under the wrong group. The effect here is small (ratio 0.995 with or without them, cell 95).','response':'Severity kept. No change.'},
 {'finding':14,'agrees':True,'reason':'Shown for the counts by cell 15: 14 of 31, 12 of 29 and 3 of 7 recordings; 12 LTP values with at least 16 of 20 copied; 5 and 22 pre-drug responses in columns G and H. Not shown: that nothing marks the rows, and the claim for all pairs of recordings, as cell 15 skips every pair of a deposited amplitude and a cached amplitude. Critical is right, provided the rows are unmarked. Deposited LTP values change by at most 1.98 points, but the last-10 PLC inhibitor test moves from p = 0.034 to 0.062.',
  'response':'Severity kept. Cell 15 now checks the copied rows of all seven workbooks. None has a formula, fill, comment, font or number format of its own, none is hidden, and no text stands in them. The 196 skipped pairs are now compared, and none shares a run of 5 or more responses.'},
]
d['verifications'].append({'date':'2026-12-22','kind':'agent','by':d['verifications'][0]['by'],
 'reviewed':"The full executed notebook of the first revision, the helper module, the claims file, the README and the attempt record (round 2). It agrees with all 26 outcomes and found no misreading of the paper in the claims file that changes a criterion. It notes that the averaging formula of finding 9 covers 9 of 13 recordings, not 8, which is corrected, and that the round-1 record left out two of its points, which are added. Its report is transcripts/rioult-pedotti-2015/verifier-2-report.md.",
 'results':res,'findings':finds})
# em dash / wording guard
txt=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100); assert '\u2014' not in txt and 'rather' not in txt
open(P,'w').write(txt)
E
python3 $TMPDIR/rec.py && python tools/entry.py all entries/rioult-pedotti-2015 2>&1 | tail -15
grep -n "—\|rather" entries/rioult-pedotti-2015/{README.md,m1plc.py,*.ipynb}; git status --short | grep -v '^??'; git diff --stat; date -u
```

```
Installed kernelspec registry-rioult-pedotti-2015 in executed/rioult-pedotti-2015/.venv/share/jupyter/kernels/registry-rioult-pedotti-2015
0 error(s)
pass  reproduce_rioult_pedotti_2015.ipynb  (31 s)
 M attempts/rioult-pedotti-2015-01.yaml
 M entries/rioult-pedotti-2015/README.md
 M entries/rioult-pedotti-2015/m1plc.py
 M entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb
 attempts/rioult-pedotti-2015-01.yaml               | 327 ++++++++++++++++++---
 entries/rioult-pedotti-2015/README.md              |   6 +-
 entries/rioult-pedotti-2015/m1plc.py               |  25 +-
 .../reproduce_rioult_pedotti_2015.ipynb            | 150 +++++++---
 4 files changed, 412 insertions(+), 96 deletions(-)
Tue Dec 22 14:43:41 UTC 2026
```

**Agent calls Bash**

```bash
N=executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb
python3 $TMPDIR/d.py $N 0 99 > $TMPDIR/all.txt; grep -n "within the tolerance\|the criterion by error\|Error\|Traceback\|Dunnett's tests without" $TMPDIR/all.txt | grep -v print; python3 $TMPDIR/d.py $N 27 28; python3 $TMPDIR/d.py $N 39 40; git diff attempts | grep '^[-+]' | head -150 | cut -c1-200; git status --short --ignored | head -20
```

```
929:the criterion by error term: {'pooled': 'reproduced', 'residual': 'reproduced'}
935:Dunnett's tests without the repeated first session:
945:   the criterion by error term: {'pooled': 'partially reproduced', 'residual': 'reproduced'}
951:   the criterion by error term: {'pooled': 'not reproduced', 'residual': 'partially reproduced'}
1005:Dunnett's tests without the repeated first session:
1068:Dunnett's tests without the repeated first session:
1137:Dunnett's tests without the repeated first session:

=== [27] markdown  id=8aba1f62
**Result: reproduced.** The interaction is F(16, 168) = 2.557, p = 0.0015, as printed. The PLC inhibitor group is below control
by 14.26, 19.30, 13.35 and 13.43 points in sessions 5, 6, 7 and 9, the printed values, and with the pooled error these are the sessions
where Dunnett's test is significant. This is the result on the file as deposited. It depends on 8 control rats whose success
rates are also those of Fig 4B rats, 5 of them from the PLC agonist group. Without them the outcome depends on the error term, and the criterion accepts either one.

- Without those 5 the interaction holds (p = 0.0051). With the pooled error sessions 6 and 7 are significant, which would be partially reproduced. With the residual
error all four sessions are (p = 0.008, below 0.001, 0.001 and 0.014), which the criterion counts as reproduced.
- With only the 4 controls that are not shared the interaction holds (p = 0.0079). With the pooled error no session is significant, which would be not reproduced. With the
residual error session 7 is (p = 0.040), which the criterion counts as partially reproduced.

The first session is entered twice; without the repeat the interaction has p = 0.0192 and the same four sessions are significant with the pooled error. The residual error adds sessions 4 and 8, as it does on the full data.
[... 177 more lines not kept]
```

**Agent**

My grep filtered out the tolerance lines, because they contain the word "printed". I'll confirm those checks directly.

**Agent calls Bash**

```bash
grep -n "within the tolerance of [0-9.]*: \(True\|False\)" $TMPDIR/all.txt; python tools/entry.py check entries/rioult-pedotti-2015; python3 tools/claims_check.py rioult-pedotti-2015 2>&1 | tail -3; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/rioult-pedotti-2015-01.yaml'))
from collections import Counter;print(Counter(o['outcome'] for o in d['outcomes']),len(d['findings']),[len(v['results']) for v in d['verifications']])"; date -u
```

```
923:session 5: difference -14.26, printed -14.26, within the tolerance of 12.29: True
924:session 6: difference -19.30, printed -19.3, within the tolerance of 12.29: True
925:session 7: difference -13.35, printed -13.35, within the tolerance of 12.29: True
926:session 9: difference -13.43, printed -13.43, within the tolerance of 12.29: True
1062:session 3: difference 7.910, printed 7.91, within the tolerance of 5.02: True
1063:session 4: difference 5.970, printed 5.97, within the tolerance of 5.02: True
1064:session 6: difference 6.978, printed 6.978, within the tolerance of 5.02: True
1545:session 3: difference -12.13, printed -12.13, within the tolerance of 11.28: True; session 4 (reading b): -12.57
1546:session 4: difference -12.57, printed -12.57, within the tolerance of 11.28: True; session 5 (reading b): 0.33
0 error(s)
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

Counter({'reproduced': 21, 'blocked': 5}) 14 [26, 26]
Tue Dec 22 14:43:58 UTC 2026
```

**Agent**

The round-2 revision is done. No outcome changed and none is proposed for change, so a third verification round isn't needed. The verifier agreed with all 26 outcomes: 21 reproduced and 5 blocked. The entry re-ran cleanly with 0 errors, and nothing is committed.

**Corrected**
- **Fig 2A without the shared control rats:** the results I had stated held only with the pooled error term, while the criterion accepts either one. The notebook now runs both, and my p-values match the verifier's.

| Controls dropped | Pooled error | Residual error |
|---|---|---|
| 5 PLC agonist rats | partially reproduced | reproduced |
| all 8 shared rats | not reproduced | partially reproduced |

- **Fig 2B:** the smallest p is 0.240, not 0.253. The -8.77 points on day 3 is the largest deficit, not the largest difference.
- **Fig 2B rate of learning:** adding days 5 to 7 showed my sentence was wrong, because the day 6 to 7 change (-0.80) is below the day 2 to 3 change (-0.50). It now names only the intervals in the criterion.
- **Raclopride + agonist grouping:** I no longer use the match to the amplitude workbook as support. Dryad describes that workbook as holding two groups too, and the two files split the same way. The assumption now rests on the deposited mean, SEM and N equalling the paper's.
- **Smaller fixes:** these cover the averaging formula (9 of 13 recordings, not 8), the wording on shared-rat latencies, and the error term in findings 1 and 13. I also added two round-1 points the record had left out.

**Added**
- **Rat comparison:** Fig 3A is now included and shares no rats with the other experiments.
- **Copied responses:** the 196 recording pairs skipped before are now compared, and none shares a copied run. The sheets do not mark the copied rows in any way.
- **Tolerance checks:** I found that three claims printed a 10% check instead of the claim's own tolerance. They now use the right one, and all still pass.

The record now holds round 2 for all 26 claims and the four critical findings, which the verifier agreed are critical.

**Not done**
- **No reader question:** the verifier found no misreading of the paper that changes a criterion.
- **Still open:** only the paper's authors can say which slice columns were co-treated, which baseline the agonist group used, and which experiment the shared rats belong to. The first two are recorded as questions in the findings, and so is the third.

## End of run

31 turns, 6 minutes, $2.38 at API prices, result: success.
