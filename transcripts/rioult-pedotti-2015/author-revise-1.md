# rioult-pedotti-2015 · author-revise-1 · run 51072080872

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/rioult-pedotti-2015 transcripts/rioult-pedotti-2015 paper questions; cat transcripts/rioult-pedotti-2015/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Tue Dec 22 13:54:47 UTC 2026
.:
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
[... 429 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/999cf601-ca1e-48f1-a095-ee848347ee82/tool-results/btn93rsrz.txt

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

**Agent calls Bash**

```bash
cut -c1-3000 docs/protocol.md | sed -n '45,330p'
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
sed -n '330,900p' docs/protocol.md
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
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/rioult-pedotti-2015/m1plc.py; ls -la entries/rioult-pedotti-2015; cat entries/rioult-pedotti-2015/entry.yaml entries/rioult-pedotti-2015/README.md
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
- Before and after a drug: the value deposited per recording, a formula in each workbook (first 60 responses before
  and 60 after; 55 and 55 in the PLC agonist workbook).
- LTP baseline of the PLC agonist alone (no percentages are deposited): the 42 responses before LTP induction, as in
  the control, PLC inhibitor and raclopride + agonist workbooks. This is an assumption; the notebook shows others.
- Quadrature sizes in dunnett_p: standard choices that do not change a result.
"""

import hashlib
import re
import warnings
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep rioult; ls questions | grep rioult; ls executed | grep rioult; ls summaries|grep rioult; git status --short | head; cat claims/rioult-pedotti-2015.yaml | head -150
```

```
rioult-pedotti-2015-01.yaml
rioult-pedotti-2015
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
# Claims for Rioult-Pedotti et al. (2015), "Dopamine Promotes Motor Cortex Plasticity and
# Motor Skill Learning via PLC Activation", PLoS ONE, doi:10.1371/journal.pone.0124986.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read: the open access JATS text of the version of record from Europe PMC
# (PMC4418826), flattened, with main text, Material and Methods, Results, figure legends and
# Discussion. No PDF or figure image was supplied, so nothing here was read from a plot. The
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '150,900p' claims/rioult-pedotti-2015.yaml
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/999cf601-ca1e-48f1-a095-ee848347ee82/tool-results/b2x21bj7x.txt

Preview (first 2KB):
  - {quantity: "mean difference in latency, PLC inhibitor minus control, session 6 (the text gives no unit)", value: 6.978, tolerance: 5.02}
  criterion: Repeated measures ANOVA of latency on group and session, then Dunnett's tests against
    control (Statistical Analysis; notes at the top). The error degrees of freedom imply 23 of the
    24 rats; the text does not say which is left out or why, so rats with complete latency data
    are used. The text says the latencies were significantly longer in all sessions but lists
    post hoc results for sessions 3, 4 and 6 only. Readings are (a) a main effect of group with
    the PLC inhibitor mean above control in every session; (b) a main effect of group with
    Dunnett's test significant in sessions 3, 4 and 6. Reproduced when the group effect has
    p <= 0.05, the three differences are within tolerance, and (a) or (b) holds. Partially
    reproduced when the group effect holds with the PLC inhibitor mean over sessions above
    control, but not all of the above does. Not reproduced otherwise. The notebook lists every session with a significant test.
- id: fig2a-pka-inhibitor-latency-unaffected
  statement: Intervals between reaching trials are unaffected by continuous infusion of the PKA
    inhibitor.
  source: Results, PLC inhibitor impairs motor skill acquisition and M1 synaptic plasticity,
    paragraph 1; Figure 2A right
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,330p' attempts/rioult-pedotti-2015-01.yaml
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
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '330,900p' attempts/rioult-pedotti-2015-01.yaml; cat papers/match/dryad-mp5s3.yaml | cut -c1-3000; ls -la /tmp/dryad/mp5s3/2823 executed/rioult-pedotti-2015; cat transcripts/rioult-pedotti-2015/author-report.md | cut -c1-3000
```

```
- No LTP sheet is deposited for this group. The values come from the amplitudes of the sheet 'All indiv
    ampl' of a linked workbook that Excel cached in PLCagonist-SynStrength(Fig5).xlsx. They are taken
    as the paper's group because their first 60 responses are those of the deposited agonist recordings
    and 5 of the 7, the printed N, continue after a gap with larger responses.
  - The averaging window for saturated LTP is open. The deposited value per recording, the mean of the
    last 20 responses, is used, with the last 10 as the other reading.
  - The paper does not name the LTP test. Student's unpaired t-test is used as the claims file says, with
    Welch's shown.
- claim: fig5b-baseline-transmission-unchanged
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_rioult_pedotti_2015.ipynb
  output: claim:fig5b-baseline-transmission-unchanged
  notes: The criterion needs all five conditions, and raclopride alone (N = 10) and SCH23390 + agonist
    (N = 4) are not in the files. The other three agree with the claim. The ratios are 1.029 (PLC agonist,
    n = 7), 0.993 (PLC inhibitor, n = 9) and 0.995 (raclopride + agonist, n = 13), within tolerance, with
    paired p = 0.268, 0.549 and 0.650. Without the two recordings shared with the PLC inhibitor workbook
    the last is 0.995 (n = 11, p = 0.707). With the last 10 responses in the file the ratio is 1.049 for
    the PLC inhibitor (p = 0.034) and 1.050 for raclopride + agonist (p = 0.024).
findings:
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('--- out'); print(''.join(t))
E
python3 $TMPDIR/dump.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 0 15
```

```
=== 0 markdown 20009630 None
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
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 15 42
```

```
=== 15 code b3b868df ['dunnett-error-term']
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

def anova_line(groups):
    a = m.rm_anova(groups)
    return "group F(%d, %d) = %.3f, p = %.4f; interaction F(%d, %d) = %.3f, p = %.4f" % (*a["group"], *a["interaction"])

def dunnett_table(groups, only=None):
    a = m.rm_anova(groups)
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 42 80
```

```
=== 42 markdown 7b2a195a None
**Result: reproduced.** LTP with the PKA inhibitor is 148.45% (n = 5), 11.68 points below control, with p = 0.31 by Student's test, as printed. Welch's test gives 0.26.
=== 43 markdown 288433c5 None
## fig2e-pka-above-plc-inhibitor-ltp

> Saturated LTP is higher with the PKA inhibitor than with the PLC inhibitor.
=== 44 code fcfd4986 ['claim:fig2e-pka-above-plc-inhibitor-ltp']
compare("PKA inhibitor", "PLC inhibitor")
print("printed: p = 0.0027")
--- out
(a) deposited, last 20: PKA inhibitor 148.45 +/- 5.17 (n = 5), PLC inhibitor 117.20 +/- 4.75 (n = 8); difference 31.25; Student t = 4.287, p = 0.0013; Welch p = 0.0013
(b) last 10: PKA inhibitor 148.29 +/- 4.83 (n = 5), PLC inhibitor 116.99 +/- 4.97 (n = 8); difference 31.29; Student t = 4.231, p = 0.0014; Welch p = 0.0010
printed: p = 0.0027

=== 45 markdown 783d1bf1 None
**Result: reproduced.** LTP is 31.25 points higher with the PKA inhibitor than with the PLC inhibitor, p = 0.0013 by both tests. The printed p is 0.0027.
=== 46 markdown f0a654c8 None
## fig3a-plc-inhibitor-no-effect-on-learned-success

> Once the task has been learned, continuous infusion of the PLC inhibitor does not change reaching success.
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('claims/rioult-pedotti-2015.yaml').read()
i=t.index('- id: fig3b'); print(t[i:i+3500]); i=t.index('- id: fig5a-d2'); print(t[i:])
E
```

```
- id: fig3b-plc-inhibitor-baseline-transmission-unchanged
  statement: The PLC inhibitor does not change baseline field potential amplitude in M1 layer II/III
    horizontal connections (0.788 mV before, 0.784 mV after).
  source: Results, PLC inhibitor has no effect on movement execution and M1 synaptic transmission,
    paragraph 2; Figure 3B
  quote: remained unchanged in shape and amplitude ... baseline 0.788±0.050 mV, N = 9; PLC inhibitor
    0,784±0.052 mV, N = 9, p = 0.48
  statistics:
  - about: amplitude before against after PLC inhibitor
    test: not named
    p: 0.48
    n: 9 recordings
  expected:
  - {quantity: field potential amplitude at baseline, value: 0.788, tolerance: 0.050, unit: mV}
  - {quantity: field potential amplitude with PLC inhibitor, value: 0.784, tolerance: 0.052, unit: mV}
  criterion: A claim of absence. The test is not named; amplitudes were recorded before and after
    superfusion in the same recordings (Results, same paragraph), so a paired two-tailed t-test at
    0.05 is used. Reproduced when p > 0.05 and both means are within tolerance; partially
    reproduced when p > 0.05 but a mean is outside; not reproduced when p <= 0.05. The averaging
    window is open; the deposited value per recording is used if there is one, otherwise the mean of
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/scan.py <<'E'
import zipfile,re,sys
from pathlib import Path
import openpyxl,xlrd
R=Path('/tmp/dryad/mp5s3/2823')
for p in sorted(R.glob('*.xlsx')):
    z=zipfile.ZipFile(p); print('##',p.name)
    wb=openpyxl.load_workbook(p,data_only=True)
    for ws in wb: print('  sheet',ws.title,ws.dimensions,ws.sheet_state)
    for n in z.namelist():
        if 'externalLink' in n or 'comment' in n or 'drawing' in n or 'chart' in n:
            s=z.read(n).decode('utf8','replace')
            print('  ',n,len(s), re.findall(r'Target="([^"]+)"',s)[:3] if n.endswith('.rels') else re.findall(r'<sheetName val="([^"]+)"',s), s.count('<cell ') if 'externalLink' in n else re.findall(r'<a:t>([^<]*)|<c:f>([^<]*)',s)[:12])
E
python3 -c 'import openpyxl,xlrd' 2>/dev/null && PY=python3 || PY=executed/rioult-pedotti-2015/.venv/bin/python; echo $PY; $PY -I $TMPDIR/scan.py
```

```
executed/rioult-pedotti-2015/.venv/bin/python
executed/rioult-pedotti-2015/.venv/lib/python3.13/site-packages/openpyxl/worksheet/_reader.py:329: UserWarning: Unknown extension is not supported and will be removed
  warn(msg)
## Ctrl-PLCinh SynStrength(Fig3).xlsx
  sheet Tabelle1 A1:P597 visible
  sheet Tabelle2 A1:A1 visible
   xl/drawings/_rels/drawing1.xml.rels 429 ['../charts/chart1.xml', '../charts/chart2.xml'] []
   xl/charts/chart2.xml 107850 [] [('LTPsat U-73122   ', ''), ('', '[1]Ana038!$B$10:$B$518'), ('', "'[2]All indiv ampl'!$R$11:$R$306"), ('', '[1]Ana038!$B$10:$B$518'), ('', "'[2]All indiv ampl'!$S$11:$S$287"), ('', 'Tabelle1!$N$11:$N$173'), ('', 'Tabelle1!$N$11:$N$173'), ('', '[1]Ana038!$B$10:$B$518'), ('', 'Tabelle1!$M$11:$M$173'), ('', 'Tabelle1!$P$11:$P$70'), ('', 'Tabelle1!$P$11:$P$70'), ('', '[1]Ana038!$B$10:$B$518')]
   xl/charts/chart1.xml 112224 [] [('LTPsat U-73122   ', ''), ('', '[1]Ana038!$B$10:$B$518'), ('', "'[2]All indiv ampl'!$R$11:$R$306"), ('', '[1]Ana038!$B$10:$B$518'), ('', "'[2]All indiv ampl'!$S$11:$S$287"), ('', '[1]Ana038!$B$10:$B$518'), ('', "'[2]All indiv ampl'!$O$11:$O$506"), ('', '[1]Ana038!$B$10:$B$518'), ('', "'[2]All indiv ampl'!$P$11:$P$295")]
   xl/drawings/drawing1.xml 1810 [] []
   xl/externalLinks/externalLink2.xml 39515 ['All indiv ampl', 'BL-Antagonist- Ampl', 'Drug Effect %', '(AVG amp)l'] 675
   xl/externalLinks/_rels/externalLink1.xml.rels 395 ['[removed: a home directory path]/Desktop/Andi_Zürich/DATA/ANALYZED%20DATA/PLCagonist&amp;Raclo_Analysis.xlsx'] 0
   xl/externalLinks/externalLink1.xml 26513 ['Ana037', 'Ana038', 'Ana040', 'Ana041', 'Ana042', 'Ana043_1', 'Ana043_2'] 510
   xl/externalLinks/_rels/externalLink2.xml.rels 422 ['[removed: a home directory path]/Desktop/Andi_Zürich/DATA/ANALYZED%20DATA/PLC%20project/PLCinhibitor/PLCinh-SynStrength_AVG.xlsx'] 0
## PKAinhibitor(Fig2).xlsx
  sheet Tabelle1 A2:X367 visible
   xl/drawings/drawing2.xml 3091 [] [('N =5', '')]
   xl/charts/_rels/chart1.xml.rels 307 ['../drawings/drawing2.xml'] []
   
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/scan2.py <<'E'
import zipfile,re,sys,warnings
warnings.filterwarnings('ignore')
from pathlib import Path
import xml.etree.ElementTree as ET
import openpyxl
R=Path('/tmp/dryad/mp5s3/2823')
def strip(r):
    for e in r.iter(): e.tag=e.tag.split('}')[-1]
    return r
for p in sorted(R.glob('*.xlsx')):
    z=zipfile.ZipFile(p); print('##',p.name)
    for n in sorted(z.namelist()):
        if re.search(r'externalLink\d+\.xml$',n):
            root=strip(ET.fromstring(z.read(n))); names=[s.attrib['val'] for s in root.iter('sheetName')]
            print(' LINK',n)
            for d in root.iter('sheetData'):
                cols={}; strs=[]
                for c in d.iter('cell'):
                    l,r=re.match(r'([A-Z]+)(\d+)',c.attrib['r']).groups()
                    v=c.find('v'); v=None if v is None else v.text
                    if c.attrib.get('t')=='str': strs.append((c.attrib['r'],v))
                    elif c.attrib.get('t')!='e' and v: cols.setdefault(l,{})[int(r)]=float(v)
                print('   ',names[int(d.attrib['sheetId'])],{l:(min(s),max(s),len(s),round(min(s.values()),3),round(max(s.values()),3)) for l,s in cols.items()},strs[:20])
        if re.search(r'chart\d+\.xml$',n):
            root=strip(ET.fromstring(z.read(n))); print(' CHART',n,[''.join(t.itertext()) for t in root.iter('title')])
            seen=set()
            for ref in [*root.iter('numRef'),*root.iter('strRef')]:
                f=ref.findtext('f'); pts=[(int(q.attrib['idx']),q.findtext('v')) for q in ref.iter('pt')]
                k=(f,len(pts),pts[0] if pts else 0)
                if k in seen: continue
                seen.add(k); print('    ',ref.tag,f,len(pts),pts[:2],pts[-1:] )
    wb=openpyxl.load_workbook(p,data_only=True)
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value,str) : print('  TXT',ws.title,c.coordinate,repr(c.value))
                if c.comment: print('  COMMENT',c.coordinate,c.comment.text)
E
executed/rioult-pedotti-2015/.venv/bin/python -I $TMPDIR/scan2.py > $TMPDIR/s2.txt; wc $TMPDIR/s2.txt; cut -c1-900 $TMPDIR/s2.txt | grep -v 'fmr1' | head -330
```

```
359  2013 15453 /tmp/claude-1001/s2.txt
## Ctrl-PLCinh SynStrength(Fig3).xlsx
 CHART xl/charts/chart1.xml ['LTPsat U-73122   ']
     numRef [1]Ana038!$B$10:$B$518 509 [(0, '1.0'), (1, '2.0')] [(508, '509.0')]
     numRef '[2]All indiv ampl'!$R$11:$R$306 0 [] []
     numRef '[2]All indiv ampl'!$S$11:$S$287 0 [] []
     numRef '[2]All indiv ampl'!$O$11:$O$506 395 [(66, '0.763445222222222'), (67, '0.766480333333333')] [(460, '0.0')]
     numRef '[2]All indiv ampl'!$P$11:$P$295 279 [(0, '0.798325888888889'), (1, '0.79737')] [(284, '0.0')]
 CHART xl/charts/chart2.xml ['LTPsat U-73122   ']
     numRef [1]Ana038!$B$10:$B$518 509 [(0, '1.0'), (1, '2.0')] [(508, '509.0')]
     numRef '[2]All indiv ampl'!$R$11:$R$306 0 [] []
     numRef '[2]All indiv ampl'!$S$11:$S$287 0 [] []
     numRef Tabelle1!$N$11:$N$173 97 [(66, '0.0586747793599453'), (67, '0.0492716088911475')] [(162, '0.0562453106151477')]
     numRef Tabelle1!$M$11:$M$173 97 [(66, '0.763445222222222'), (67, '0.766480333333333')] [(162, '0.825320333333333')]
     numRef Tabelle1!$P$11:$P$70 60 [(0, '0.0393941750542744'), (1, '0.0434974753727794')] [(59, '0.0522754649405436')]
     numRef Tabelle1!$O$11:$O$70 60 [(0, '0.798325888888889'), (1, '0.79737')] [(59, '0.754202333333333')]
 LINK xl/externalLinks/externalLink1.xml
    Ana037 {} []
    Ana038 {'B': (10, 518, 509, 1.0, 509.0)} [('C3', 'S1-R1')]
    Ana040 {} []
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pz.py <<'E'
import re,xml.etree.ElementTree as ET
from pathlib import Path
R=Path('/tmp/dryad/mp5s3/2823')
for p in sorted(R.glob('*.pzfx')):
    r=ET.parse(p).getroot()
    for e in r.iter(): e.tag=e.tag.split('}')[-1]
    print('##',p.name,[(c.tag,c.attrib) for c in r][:30])
    for i in r.iter('Info'): print('  INFO',' | '.join(t.strip() for t in i.itertext() if t.strip())[:800])
    for t in r.iter('Table'):
        print('  TABLE',''.join(t.find('Title').itertext()),t.attrib)
        for c in t: 
            if 'Column' in c.tag: print('    ',c.tag,''.join(c.find('Title').itertext()) if c.find('Title') is not None else None,[sum(bool(''.join(d.itertext()).strip()) for d in s.findall('d')) for s in c.findall('Subcolumn')],'excluded',sum('Excluded' in d.attrib for d in c.iter('d')))
    
import xlrd
b=xlrd.open_workbook(str(R/'PLC overtrain_data.xls'))
for s in b.sheets(): print(s.name,s.nrows,s.ncols,[ (i,s.row_values(i)) for i in range(s.nrows) if i>5 or i==0][:40])
E
executed/rioult-pedotti-2015/.venv/bin/python -I $TMPDIR/pz.py | cut -c1-1800
```

```
## PKA_PLC_single injections.pzfx [('Created', {}), ('InfoSequence', {}), ('Info', {'ID': 'Info0'}), ('TableSequence', {}), ('Table', {'ID': 'Table0', 'XFormat': 'none', 'YFormat': 'replicates', 'Replicates': '10', 'TableType': 'TwoWay', 'EVFormat': 'AsteriskAfterNumber'}), ('Template', {'{urn:schemas-microsoft-com:datatypes}dt': 'bin.base64'})]
  INFO Project info 1 | Experiment Date | 2013-12-12 | Experiment ID | Notebook ID | Project | Experimenter | Protocol
  TABLE Hits_100 {'ID': 'Table0', 'XFormat': 'none', 'YFormat': 'replicates', 'Replicates': '10', 'TableType': 'TwoWay', 'EVFormat': 'AsteriskAfterNumber'}
     RowTitlesColumn None [7] excluded 0
     YColumn control [7, 7, 7, 7, 7, 7, 7, 7, 7, 0] excluded 0
     YColumn PKA inhibitor [7, 7, 7, 7, 7, 7, 7, 7, 7, 0] excluded 0
     YColumn PLC inhibitor [7, 7, 7, 7, 7, 7, 7, 7, 7, 7] excluded 0
## pka plc mapk_results.pzfx [('Created', {}), ('InfoSequence', {}), ('Info', {'ID': 'Info0'}), ('TableSequence', {}), ('Table', {'ID': 'Table0', 'XFormat': 'none', 'YFormat': 'replicates', 'Replicates': '11', 'TableType': 'TwoWay', 'EVFormat': 'AsteriskAfterNumber'}), ('Table', {'ID': 'Table1', 'XFormat': 'none', 'YFormat': 'replicates', 'Replicates': '12', 'TableType': 'TwoWay', 'EVFormat': 'AsteriskAfterNumber'}), ('Template', {'{urn:schemas-microsoft-com:datatypes}dt': 'bin.base64'})]
  INFO Project info 1 | Experiment Date | 2011-06-16 | Experiment ID | Notebook ID | Project | Experimenter | Protocol
  TABLE latencies {'ID': 'Table0', 'XFormat': 'none', 'YFormat': 'replicates', 'Replicates': '11', 'TableType': 'TwoWay', 'EVFormat': 'AsteriskAfterNumber'}
     YColumn control [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9] excluded 0
     YColumn PKA inhibitor [9, 9, 9, 9, 9, 9, 0, 0, 0, 0, 0] excluded 0
     YColumn PLC inhibitor [9, 9, 9, 9, 9, 9, 0, 0, 0, 0, 0] excluded 0
  TABLE hits_100 {'ID': 'Table1', 'XFormat': 'none', 'YFormat': 'replicates', 'Replicates': '12', 'TableType': 'TwoWay', 'EVFormat': 'AsteriskAfterNumber'}
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p1.py <<'E'
import sys,itertools; sys.path.insert(0,'entries/rioult-pedotti-2015')
import numpy as np, m1plc as m, openpyxl
from scipy import stats
for n,t in (("PLCag&Raclo(Fig5).xlsx","LTPsat %"),("PLCag&Raclo-SynStrength(Fig5).xlsx","antagonist effect per min"),("PLCagonist-SynStrength(Fig5).xlsx","BL-Antagonist- Ampl"),("PLCinh(Fig2).xlsx","Tabelle1")):
    f=m.sheet(n,t,True); v=m.sheet(n,t); print('##',n)
    prev=None
    import re
    for col in 'CD':
        prev=None
        for r in range(11,200):
            x=str(f[f'{col}{r}'].value); k=re.sub(r'(?<=[A-Z])\d+','#',x)
            if k!=prev: print('  ',col,r,x); prev=k
    for r in [*range(1,10),*range(71,81),*range(150,200)]:
        c=[(x.coordinate,x.value,v[x.coordinate].value) for x in f[r] if isinstance(x.value,str) and x.value.startswith('=') and x.column_letter not in 'CDEFG']
        if c: print('  ',r,c[:16])
E
PYTHONWARNINGS=ignore executed/rioult-pedotti-2015/.venv/bin/python -B $TMPDIR/p1.py | cut -c1-1500
```

```
## PLCag&Raclo(Fig5).xlsx
   C 11 =AVERAGE(H11:T11)
   C 53 None
   C 83 =AVERAGE(H83:T83)
   C 181 =AVERAGE(H181:O181)
   C 193 None
   D 11 =STDEV(H11:T11)/SQRT(6)
   D 53 None
   D 83 =STDEV(H83:T83)/SQRT(5)
   D 181 =STDEV(H181:O181)/SQRT(5)
   D 193 None
   71 [('B71', '=B70+1', 61)]
   72 [('B72', '=B71+1', 62)]
   73 [('B73', '=B72+1', 63)]
   74 [('B74', '=B73+1', 64)]
   75 [('B75', '=B74+1', 65)]
   76 [('B76', '=B75+1', 66)]
   77 [('B77', '=B76+1', 67)]
   78 [('B78', '=B77+1', 68)]
   79 [('B79', '=B78+1', 69)]
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p2.py <<'E'
import sys,itertools; sys.path.insert(0,'entries/rioult-pedotti-2015')
import numpy as np, m1plc as m
from scipy import stats
P={k:m.prism(f) for k,f in (("2A",m.MINIPUMP),("2B",m.CANNULA),("4A",m.D1),("4B",m.D2))}
for meas in ("hits","lat"):
    T={}
    for fig,tabs in P.items():
        for t,g in tabs.items():
            if t.lower().startswith(meas):
                T[fig]=[(k,i+1,r[1:] if fig=="2A" else r) for k,v in g.items() for i,r in enumerate(v)]
    for a,b in itertools.combinations_with_replacement(T,2):
        res=[]
        for x,y in (itertools.combinations(T[a],2) if a==b else itertools.product(T[a],T[b])):
            n=min(len(x[2]),len(y[2]))
            for sh in (0,1) if len(x[2])!=len(y[2]) else (0,):
                X=x[2][:n] if len(x[2])==n else x[2][sh:sh+n]; Y=y[2][:n] if len(y[2])==n else y[2][sh:sh+n]
                res.append((np.abs(X-Y).max(),np.abs(X-Y).mean(),int((np.abs(X-Y)<1e-3).sum()),x[:2],y[:2],sh))
        res.sort(key=lambda r:r[0]); print(meas,a,b,'exact',sum(r[0]<1e-3 for r in res),[ (round(r[0],2),r[2],r[3],r[4]) for r in res if r[0]>=1e-3][:3],'max sessions equal nonexact',max(r[2] for r in res if r[0]>=1e-3))
ag=m.agonist_alone()
for c,s in ag.items():
    r=sorted(s); print(c,[round(np.mean([s[k] for k in r if lo<=k<=hi]),3) if any(lo<=k<=hi for k in r) else None for lo,hi in ((11,70),(71,110),(111,160),(171,190),(191,210),(211,230),(231,250),(251,270),(271,300))])
raw=m.cached("PLCagonist-SynStrength(Fig5).xlsx",2,"All indiv ampl")
for c in 'KLN': 
    s=raw[c]; print(c,[ (k,round(s[k],3)) for k in list(sorted(s))[::40]])
for k in (11,100,200,280): print(k,np.mean([raw[c][k] for c in 'BCDEF' if k in raw[c]]),raw['K'].get(k),np.mean([raw[c][k] for c in 'BCDEFHI' if k in raw[c]]),raw['N'].get(k))
# match agonist amps vs all other
b,a,d=m.amplitudes("raclopride + agonist")
for c,s in ag.items():
    x=np.array([s[k] for k in range(11,71) if k in s])
    print(c,max((np.corrcoef(x,np.array(list(b[e].values()))[:len(x)])[0,1],e) for e in b))
    # trace LTP
x5={c:np.array([s[r] for r in sorted(s) if r<160]) for c,s in ag.items()}
for g in m.LTP:
  for c,s in m.ltp(g)[0].items():
    x=np.array([s[r] for r in sorted(s) if r<=48]); best=max((np.corrcoef(x,y[k:k+len(x)])[0,1],c2,k) for c2,y in x5.items() for k in range(len(y)-len(x)+1)); 
    if best[0]>.9: print(g,c,best)
for g in m.AMPLITUDE:
    b,a,d=m.amplitudes(g)
    for n in (55,60): print(g,n,np.allclose([np.mean(list(v.values())[:n]) for v in b.values()],d[:,0]),np.allclose([np.mean(list(v.values())[:n]) for v in a.values()],d[:,1]), np.abs(np.array([np.mean(list(v.values())[:n]) for v in a.values()])-d[:,1]).max(), np.abs(np.array([np.mean(list(v.values())[:n]) for v in b.values()])-d[:,0]).max())
E
PYTHONWARNINGS=ignore executed/rioult-pedotti-2015/.venv/bin/python -B $TMPDIR/p2.py
```

```
hits 2A 2A exact 0 [(np.float64(4.0), 3, ('PKA inhibitor', 3), ('PLC inhibitor', 2)), (np.float64(5.94), 1, ('control', 2), ('PLC inhibitor', 3)), (np.float64(6.0), 2, ('PKA inhibitor', 3), ('PLC inhibitor', 1))] max sessions equal nonexact 4
hits 2A 2B exact 0 [(np.float64(3.13), 2, ('PKA inhibitor', 5), ('PKA inhibitor', 4)), (np.float64(4.0), 0, ('control', 8), ('PLC inhibitor', 7)), (np.float64(4.0), 0, ('PKA inhibitor', 6), ('control', 8))] max sessions equal nonexact 3
hits 2A 4A exact 0 [(np.float64(6.0), 1, ('control', 8), ('PLC agonist + D1 antagonist', 1)), (np.float64(8.0), 1, ('PLC inhibitor', 5), ('D1 antagonist', 6)), (np.float64(8.0), 0, ('PLC inhibitor', 6), ('PLC agonist + D1 antagonist', 3))] max sessions equal nonexact 4
hits 2A 4B exact 8 [(np.float64(7.5), 1, ('control', 8), ('Racloprid + PLC agonist', 3)), (np.float64(8.0), 1, ('control', 8), ('Racloprid + Saline', 8)), (np.float64(8.0), 0, ('control', 11), ('Racloprid + Saline', 6))] max sessions equal nonexact 4
hits 2B 2B exact 0 [(np.float64(5.0), 0, ('PLC inhibitor', 1), ('PLC inhibitor', 7)), (np.float64(6.0), 2, ('control', 7), ('control', 9)), (np.float64(7.0), 0, ('control', 2), ('PKA inhibitor', 9))] max sessions equal nonexact 2
hits 2B 4A exact 0 [(np.float64(5.0), 1, ('PLC inhibitor', 1), ('PLC agonist + D1 antagonist', 1)), (np.float64(5.0), 0, ('PLC inhibitor', 7), ('D1 antagonist', 6)), (np.float64(6.0), 1, ('control', 1), ('PLC agonist + D1 antagonist', 2))] max sessions equal nonexact 3
hits 2B 4B exact 0 [(np.float64(6.0), 2, ('control', 5), ('control', 3)), (np.float64(7.0), 1, ('control', 2), ('Racloprid + Saline', 3)), (np.float64(7.0), 1, ('control', 6), ('PLC agonist', 6))] max sessions equal nonexact 3
hits 4A 4A exact 0 [(np.float64(6.89), 1, ('D1 antagonist', 7), ('D1 antagonist', 9)), (np.float64(7.0), 1, ('control', 1), ('control', 6)), (np.float64(7.11), 3, ('D1 antagonist', 5), ('D1 antagonist', 9))] max sessions equal nonexact 3
hits 4A 4B exact 0 [(np.float64(4.
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p3.py <<'E'
import sys,itertools; sys.path.insert(0,'entries/rioult-pedotti-2015')
import numpy as np, m1plc as m
from scipy import stats
a,b=m.prism(m.MINIPUMP),m.prism(m.D2)
A=a["latencies"]["control"][:,1:]
labs=[(g,j+1) for g,v in b["Latency"].items() for j in range(len(v))]; B=np.vstack(list(b["Latency"].values()))
D=np.abs(A[:,None]-B[None]).mean(2); M=np.abs(A[:,None]-B[None]).max(2)
for i in range(len(A)):
    o=np.argsort(D[i])[:3]; print('2A lat control',i+1,[(labs[j],round(D[i,j],2),round(M[i,j],2),round(np.corrcoef(A[i],B[j])[0,1],3)) for j in o])
for i,j in ((4,0),(5,1),(9,8)): print(A[i].round(2),B[j].round(2),(A[i]/B[j]).round(2))
for g in ('PKA inhibitor','PLC inhibitor'):
    X=a['latencies'][g][:,1:]; d=np.abs(X[:,None]-B[None]).mean(2); print(g,d.min(1).round(2))
print({k:len(v) for k,v in b['Latency'].items()})
# internal repeats
S={}
for g in m.AMPLITUDE:
    be,af,_=m.amplitudes(g)
    for c in be: S['amp',g,c]={**be[c],**af[c]}
for g in m.LTP:
    for c,s in m.ltp(g)[0].items(): S['ltp',g,c]=s
for c,s in m.agonist_alone().items(): S['cache','agonist',c]=s
raw={}
def runs(x,y,same,L=5):
    out=[];kx=sorted(x);ky=sorted(y);vx=[x[k] for k in kx];vy=[y[k] for k in ky]
    pos={}
    for j,v in enumerate(vy): pos.setdefault(round(v,9),[]).append(j)
    seen=set()
    for i,v in enumerate(vx):
        for j in pos.get(round(v,9),[]):
            if (same and j<=i) or (i,j) in seen: continue
            n=0
            while i+n<len(vx) and j+n<len(vy) and abs(vx[i+n]-vy[j+n])<1e-9: seen.add((i+n,j+n)); n+=1
            if n>=L: out.append((kx[i],kx[i+n-1],ky[j],ky[j+n-1],n))
    return out
K=list(S)
for i,k in enumerate(K):
    r=runs(S[k],S[k],True)
    if r: print('internal',k,r)
    for l in K[i+1:]:
        r=runs(S[k],S[l],False)
        if r and not(k[0]=='amp' and l[0]=='cache'): print('cross',k,l,r[:3])
E
PYTHONWARNINGS=ignore executed/rioult-pedotti-2015/.venv/bin/python -B $TMPDIR/p3.py
```

```
2A lat control 1 [(('PLC agonist', 1), np.float64(1.57), np.float64(8.85), np.float64(0.936)), (('Racloprid + PLC agonist', 2), np.float64(3.49), np.float64(14.46), np.float64(0.61)), (('Racloprid + Saline', 1), np.float64(5.46), np.float64(15.74), np.float64(0.829))]
2A lat control 2 [(('Racloprid + Saline', 8), np.float64(2.66), np.float64(6.91), np.float64(0.325)), (('PLC agonist', 2), np.float64(2.67), np.float64(8.86), np.float64(0.289)), (('Racloprid + Saline', 4), np.float64(2.74), np.float64(8.88), np.float64(0.019))]
2A lat control 3 [(('control', 1), np.float64(1.94), np.float64(4.3), np.float64(0.001)), (('PLC agonist', 6), np.float64(1.94), np.float64(6.91), np.float64(-0.004)), (('Racloprid + Saline', 8), np.float64(2.14), np.float64(6.71), np.float64(0.102))]
2A lat control 4 [(('Racloprid + Saline', 10), np.float64(2.5), np.float64(4.92), np.float64(-0.058)), (('PLC agonist', 6), np.float64(2.5), np.float64(7.37), np.float64(-0.43)), (('control', 1), np.float64(2.64), np.float64(4.89), np.float64(-0.276))]
2A lat control 5 [(('control', 1), np.float64(0.26), np.float64(0.96), np.float64(0.968)), (('Racloprid + Saline', 1), np.float64(1.05), np.float64(2.8), np.float64(0.932)), (('control', 2), np.float64(1.18), np.float64(2.1), np.float64(0.876))]
2A lat control 6 [(('control', 2), np.float64(0.34), np.float64(1.12), np.float64(0.997)), (('PLC agonist', 3), np.float64(1.26), np.float64(1.74), np.float64(0.903)), (('Racloprid + Saline', 3), np.float64(1.32), np.float64(6.18), np.float64(0.674))]
2A lat control 7 [(('Racloprid + Saline', 5), np.float64(0.8), np.float64(2.22), np.float64(0.945)), (('control', 5), np.float64(0.91), np.float64(1.69), np.float64(0.964)), (('Racloprid + Saline', 2), np.float64(0.92), np.float64(2.83), np.float64(0.914))]
2A lat control 8 [(('Racloprid + PLC agonist', 5), np.float64(1.23), np.float64(6.14), np.float64(0.917)), (('PLC agonist', 2), np.float64(1.32), np.float64(4.56), np.float64(0.946)), (('Racloprid + PLC agon
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/p4.py <<'E'
import sys,itertools; sys.path.insert(0,'entries/rioult-pedotti-2015')
import numpy as np, m1plc as m, pandas as pd
from scipy import stats
def copied(s,L=5):
    rows=sorted(s); v=np.array([s[r] for r in rows]); out={}
    for lag in range(1,len(v)):
        same=np.append(np.abs(v[lag:]-v[:-lag])<1e-9,False); st=None
        for i,x in enumerate(same):
            if x and st is None: st=i
            if not x and st is not None:
                if i-st>=L:
                    for k in range(st,i): out.setdefault(rows[k+lag],rows[k])
                st=None
    return out
D={}
for g in m.LTP:
    ser,dep=m.ltp(g); u=[];u10=[];win=[];rn=[]
    for c,s in ser.items():
        cp=copied(s); L=sorted(s)[-20:]; w=sum(r in cp for r in L); win.append(w)
        un={r:x for r,x in s.items() if r not in cp}; base=np.mean([x for r,x in un.items() if r<=52])
        u.append(m.last_mean(un,20)); rn.append(100*u[-1]/base); u10.append(m.last_mean(un,10))
        nb=sum(r<=52 for r in cp); 
        # does source of copies in window lie outside/inside window
        print(g,c,'n',len(s),'copied',len(cp),'in base',nb,'last20 copied',w,'distinct in last20',len({round(s[r],9) for r in L}),'cross-LTP',sum(r>52 and q<=52 for r,q in cp.items()),round(dep[list(ser).index(c)],1),round(u[-1],1),round(rn[-1],1))
    D[g]=(dep,np.array(u),np.array(u10),np.array(rn)); print(g,[round(x.mean(),2) for x in D[g]],[round(m.sem(x),2) for x in D[g]])
for a,b in (("PLC inhibitor","control"),("PKA inhibitor","control"),("PKA inhibitor","PLC inhibitor"),("raclopride + agonist","control")):
    print(a,b,[tuple(round(z,4) for z in m.t_tests(D[a][i],D[b][i])[1:]) for i in range(4)])
for g in m.AMPLITUDE:
    be,af,dep=m.amplitudes(g); B=[];A=[]
    for c in be:
        s={**be[c],**af[c]}; cp=copied(s); un={r:x for r,x in s.items() if r not in cp}
        W=list(af[c])[:60]
        print(g,c,'n',len(s),'copied',len(cp),'before',sum(r<=70 for r in cp),'after',sum(r>70 for r in cp),'in dep window',sum(r in cp for r in range(77 if g!='PLC agonist' else 81,137)),'pre-drug pasted after',sum(r>70 and q<=70 for r,q in cp.items()), [r for r,q in cp.items() if r>70 and q<=70][:1])
        B.append(np.mean([x for r,x in un.items() if r<=70])); A.append(np.mean([x for r,x in un.items() if r>70][:60]))
    A,B=np.array(A),np.array(B); al=A/B
    print(g,B.mean(),A.mean(),'ratio',al.mean(),stats.ttest_rel(B,A).pvalue)
x=[];
for bl in ('raw','un'):
  x=[]
  for c,s in m.agonist_alone().items():
    if max(s)<160: continue
    cp=copied(s); un={r:v for r,v in s.items() if bl=='raw' or r not in cp}
    pre=[r for r in sorted(un) if r<160][-42:]; x.append(100*m.last_mean(un,20)/np.mean([un[r] for r in pre]))
    if bl=='raw': print(c,'copied',len(cp),'last20',sum(r in cp for r in sorted(s)[-20:]),'base',sum(r in cp for r in sorted(r for r in s if r<160)[-42:]))
  x=np.array(x); print(bl,x.mean(),m.sem(x),m.t_tests(x,D['control'][0 if bl=='raw' else 1])[1:],m.t_tests(D['raclopride + agonist'][0 if bl=='raw' else 1],x)[1:])
E
PYTHONWARNINGS=ignore executed/rioult-pedotti-2015/.venv/bin/python -B $TMPDIR/p4.py; date -u
```

```
Tue Dec 22 13:56:44 UTC 2026
control H n 152 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 157.1 157.1 157.1
control I n 152 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 136.1 136.1 136.1
control J n 152 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 150.8 150.8 150.8
control K n 152 copied 27 in base 0 last20 copied 17 distinct in last20 20 cross-LTP 0 164.9 164.7 164.6
control L n 152 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 206.2 206.2 206.2
control M n 152 copied 24 in base 0 last20 copied 20 distinct in last20 20 cross-LTP 0 152.9 151.4 151.4
control N n 152 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 152.9 152.9 152.9
control [np.float64(160.13), np.float64(159.88), np.float64(157.92), np.float64(159.88)] [8.34, 8.37, 7.92, 8.37]
PLC inhibitor H n 153 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 127.7 127.7 127.7
PLC inhibitor I n 153 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 115.1 115.1 115.1
PLC inhibitor J n 153 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 112.7 112.7 112.7
PLC inhibitor K n 153 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 132.0 132.0 132.0
PLC inhibitor L n 153 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 92.6 92.6 92.6
PLC inhibitor M n 153 copied 16 in base 0 last20 copied 16 distinct in last20 20 cross-LTP 0 105.2 104.6 104.6
PLC inhibitor N n 152 copied 0 in base 0 last20 copied 0 distinct in last20 17 cross-LTP 0 126.4 126.4 126.2
PLC inhibitor O n 153 copied 33 in base 0 last20 copied 19 distinct in last20 19 cross-LTP 0 126.0 124.0 124.0
PLC inhibitor [np.float64(117.2), np.float64(116.88), np.float64(116.53), np.float64(116.86)] [4.75, 4.72, 4.71, 4.71]
PKA inhibitor H n 115 copied 0 in base 0 last20 copied 0 distinct in last20 20 cross-LTP 0 166.9 166.9 166.9
PKA inhibitor I n 115 copied 23
[... 60 more lines not kept]
```

**Agent**

All the LTP and amplitude conclusions hold once the copied responses are left out, so this is a data finding and no outcome changes. Next I'll read the remaining notebook cells, then make the edits.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb 80 99; grep -ln "verifications:" attempts/*.yaml | head -400 | tail -2; python3 - <<'E'
import json;s=json.load(open('schemas/'+[f for f in __import__('os').listdir('schemas') if 'attempt' in f][0]))
def f(o,p=''):
    if isinstance(o,dict):
        if 'verifications' in o: print(json.dumps(o['verifications'],indent=1)[:5000]); return
        for v in o.values(): f(v)
f(s)
E
ls schemas
```

```
=== 80 markdown 4328f217 None
**Result: reproduced.** LTP with raclopride and the PLC agonist is 162.85% (n = 11), as printed, and does not differ from control (difference 2.72, p = 0.849) or from the PLC agonist alone
(difference 11.35, p = 0.494). The values for the agonist alone come from the cached amplitudes; no baseline or window tried gives p below 0.345.
=== 81 markdown 1257441f None
## fig5a-plc-agonist-alone-ltp-unchanged

> The PLC agonist alone does not affect LTP saturation (150.3% of baseline).
=== 82 code 2cb30afd ['claim:fig5a-plc-agonist-alone-ltp-unchanged']
for n, ref in ((20, ltp20), (10, ltp10)):
    x = agonist_values["42 responses before induction (adopted)", n]
    t, p, w = m.t_tests(x, ref["control"])
    print(f"last {n}: PLC agonist alone {x.mean():.2f} +/- {m.sem(x):.2f} (n = {len(x)}), control {ref['control'].mean():.2f}; difference {x.mean() - ref['control'].mean():.2f}; Student t = {t:.3f}, p = {p:.4f}; Welch p = {w:.4f}")
print("printed: 150.3 +/- 9.81 (N = 5)")
print("Every baseline and window: smallest p against control", agonist_table[["p against control", "Welch"]].min().min(),
      "; means outside the tolerance:", agonist_table[~agonist_table["within 150.3 +/- 9.81"]][["baseline", "last responses", "mean"]].values.tolist())
--- out
last 20: PLC agonist alone 151.50 +/- 9.87 (n = 5), control 160.13; difference -8.63; Student t = -0.668, p = 0.5192; Welch p = 0.5213
last 10: PLC agonist alone 149.47 +/- 8.92 (n = 5), control 157.94; difference -8.48; Student t = -0.708, p = 0.4952; Welch p = 0.4938
printed: 150.3 +/- 9.81 (N = 5)
Every baseline and window: smallest p against control 0.494 ; means outside the tolerance: [['60 responses before the drug', 20, 162.186]]
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p5.py <<'E'
import sys; sys.path.insert(0,'entries/rioult-pedotti-2015')
import m1plc as m, numpy as np
raw=m.cached("PLCagonist-SynStrength(Fig5).xlsx",2,"All indiv ampl")
for lo,hi in ((11,155),(171,278),(279,300)):
    e=n=0
    for r in range(lo,hi+1):
        v=[raw[c][r] for c in 'BCDEF' if r in raw[c]]
        if r in raw['K'] and v: n+=1; e+=abs(raw['K'][r]-np.mean(v))<1e-6
    print(lo,hi,n,e)
print([(r,raw['K'][r],[raw[c].get(r) for c in 'BCDEF']) for r in (279,285,292,297)])
E
PYTHONWARNINGS=ignore executed/rioult-pedotti-2015/.venv/bin/python -B $TMPDIR/p5.py; sed -n 1,60p tools/entry.py; f=$(grep -l "^verifications:" attempts/*.yaml | tail -1); echo $f; sed -n '/^verifications:/,$p' $f | head -60
```

```
11 155 145 145
171 278 108 108
279 300 19 0
[(279, 0.8449864, [0.783606, 1.493902, 0.666077, 0.530603, None]), (285, 0.890471, [0.791048, 1.555276, 0.763438, 0.614948, None]), (292, 0.8311720000000001, [None, 1.491421, 0.669074, 0.571616, None]), (297, 0.9051492, [None, 1.540166, 0.773522, 0.656541, None])]
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'PYEOF'
import json
E='entries/rioult-pedotti-2015/'
h=open(E+'m1plc.py').read()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
h=rep(h,'''- Before and after a drug: the value deposited per recording, a formula in each workbook (first 60 responses before
  and 60 after; 55 and 55 in the PLC agonist workbook).''','''- Before and after a drug: the value deposited per recording, a formula in each workbook (the 60 responses before and
  the first 60 after for the PLC inhibitor, 60 and 59 for raclopride + agonist, 55 and 55 for the PLC agonist).''')
h=rep(h,'''- Quadrature sizes in dunnett_p''','''- Groups of the slice recordings: "PLCag&Raclo(Fig5).xlsx" does not label its columns. All 11 are taken as raclopride +
  agonist. This is an assumption; the notebook shows what supports it and the result under the other reading.
- Copied responses: a run of 5 or more consecutive values that repeats an earlier stretch of the same recording. The
  notebook shows that no such run occurs between different recordings, apart from two entered in two workbooks.
- Quadrature sizes in dunnett_p''')
h=rep(h,'''def sem(x):''','''def inventory(name):
    """Everything a workbook holds: sheets, cells cached from other workbooks, and the captions of its charts."""
    z = zipfile.ZipFile(ROOT / name)
    out = {"sheets": {ws.title: ws.dimensions for ws in openpyxl.load_workbook(ROOT / name, data_only=True)}, "links": [], "charts": []}
    for part in sorted(z.namelist()):
        if re.search(r"externalLinks/externalLink\\d+\\.xml$", part):
            root = _strip(ET.fromstring(z.read(part)))
            target = next(iter(ET.fromstring(z.read(part.replace("externalLinks/", "externalLinks/_rels/") + ".rels")))).attrib["Target"]
            names, cached_cells = [s.attrib["val"] for s in root.iter("sheetName")], {}
            for data in root.iter("sheetData"):
                cells = {}
                for c in data.iter("cell"):
                    if c.attrib.get("t", "n") == "n" and c.find("v") is not None:
                        cells.setdefault(re.match("[A-Z]+", c.attrib["r"]).group(), []).append(float(c.find("v").text))
                cached_cells[names[int(data.attrib["sheetId"])]] = cells
            out["links"].append((target.split("/")[-1], {n: cached_cells.get(n, {}) for n in names}))
        elif re.search(r"(charts/chart|drawings/drawing)\\d+\\.xml$", part):
            root = _strip(ET.fromstring(z.read(part)))
            texts = ["".join(t.itertext()).strip() for t in root.iter("title")] if "chart" in part.split("/")[-1] else \\
                    ["".join(t.itertext()).strip() for t in root.iter("txBody")]
            out["charts"] += [t for t in texts if t]
    return out


def copied(series, shortest=5):
    """{row: earlier row} of the responses in a run that repeats an earlier stretch of the same recording exactly."""
    rows = sorted(series)
    v, out = np.array([series[r] for r in rows]), {}
    for lag in range(1, len(v)):
        start = None
        for i, same in enumerate([*(np.abs(v[lag:] - v[:-lag]) < 1e-9), False]):
            if same and start is None:
                start = i
            elif not same and start is not None:
                if i - start >= shortest:
                    for k in range(start, i):
                        out.setdefault(rows[k + lag], rows[k])
                start = None
    return out


def without_copies(series):
    drop = copied(series)
    return {r: v for r, v in series.items() if r not in drop}


def longest_shared_run(x, y):
    """Longest run of consecutive responses that two recordings have in common."""
    a, b = (np.array([s[r] for r in sorted(s)]) for s in (x, y))
    best, previous = 0, np.zeros(len(b) + 1, int)
    for value in a:
        current = np.zeros(len(b) + 1, int)
        current[1:] = np.where(np.abs(b - value) < 1e-9, previous[:-1] + 1, 0)
        best, previous = max(best, int(current.max())), current
    return best


def sem(x):''')
open(E+'m1plc.py','w').write(h)

P=E+'reproduce_rioult_pedotti_2015.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def cell(i): return next(c for c in C if c['id']==i)
def lines(s): return s.splitlines(True)
def sub(i,a,b): c=cell(i); c['source']=lines(rep(''.join(c['source']),a,b))
def app(i,s): c=cell(i); c['source']=lines(''.join(c['source']).rstrip('\n')+'\n'+s)
def sett(i,s): cell(i)['source']=lines(s)
def after(i,new):
    k=next(n for n,c in enumerate(C) if c['id']==i); C[k+1:k+1]=new
def code(i,tags,s): return {"cell_type":"code","execution_count":None,"id":i,"metadata":{"tags":tags},"outputs":[],"source":lines(s)}
def md(i,s): return {"cell_type":"markdown","id":i,"metadata":{},"source":lines(s)}

# sanity: deposited amplitude means
app('78b1270f','''print("\\nWhich responses the deposited amplitude means average:")
for g, (n_before, n_after) in {"PLC inhibitor": (60, 60), "raclopride + agonist": (60, 59), "PLC agonist": (55, 55)}.items():
    before, after, dep = m.amplitudes(g)
    gap = [max(abs(np.mean(list(s.values())[:n]) - d) for s, d in zip(x.values(), dep[:, i])) for i, (x, n) in enumerate(((before, n_before), (after, n_after)))]
    print(f"  {g}: first {n_before} before and first {n_after} after, largest difference from the deposited means {gap[0]:.1e} and {gap[1]:.1e} mV")''')
sub('66c033c3','30\ns, the last 10 minutes). ','30\ns, the last 10 minutes). The deposited amplitude means are those of the first 60, 60 or 55 responses before the drug and the first 60, 59 or 55 after it. ')
sub('66c033c3','### Problems found','''### Everything the files hold

The next two cells list every table, sheet, chart caption and cached link, and look for rats entered in more than one experiment.

### Problems found''')
after('66c033c3',[
code('inv00001',['sanity','file-inventory'],'''for name in (m.MINIPUMP, m.CANNULA, m.D1, m.D2):
    print(name, {t: {g: v.shape for g, v in groups.items()} for t, groups in m.prism(name).items()})
print(m.OVERTRAINED, list(m.overtrained()))
for name in sorted({v[0] for v in [*m.LTP.values(), *m.AMPLITUDE.values()]}):
    inv = m.inventory(name)
    print(f"\\n{name}\\n  sheets: {inv['sheets']}\\n  chart captions: {inv['charts']}")
    for target, sheets in inv["links"]:
        print("  cached from", target)
        for s, cells in sheets.items():
            print(f"    {s!r}:", {c: f"{len(v)} values, {min(v):.3g} to {max(v):.3g}" for c, v in cells.items()} or "no numbers")'''),
code('match001',['sanity','rats-in-several-experiments'],'''def rat_rows(tables):     # Fig 2A without its repeated first session
    return {fig: [(g, i + 1, r[1:] if fig == "2A" else r) for g, v in groups.items() for i, r in enumerate(v)] for fig, groups in tables.items()}
rows = []
for measure, tables in (("success", hits), ("latency", latency)):
    for a, b in itertools.combinations_with_replacement(tables, 2):
        x, y = rat_rows(tables)[a], rat_rows(tables)[b]
        dist = []
        for r, s in (itertools.combinations(x, 2) if a == b else itertools.product(x, y)):
            n = min(len(r[2]), len(s[2]))         # Fig 2B has 7 sessions; both alignments with 8 are tried
            for i, j in {(0, 0), (len(r[2]) - n, len(s[2]) - n)}:
                dist.append(np.abs(r[2][i:i + n] - s[2][j:j + n]).max())
        d = np.array(dist)
        rows.append({"measure": measure, "figures": f"{a} and {b}", "pairs": len(d), "identical": int((d < 1e-3).sum()),
                     "smallest largest-difference of the others": d[d >= 1e-3].min()})
print(pd.DataFrame(rows).round(2).to_string(index=False))'''),
md('match002','''Rats are shared between Figs 2A and 4B only. No other pair of experiments, and no experiment with itself, has two identical rows.'''),
])
# finding shared controls: latency
app('8720e36c','''
# Latencies are not identical, so compare rows: is the closest Fig 4B latency row that of the same rat? This takes the
# rats of the latency tables to be in the order of the success tables (the 12th control has no latency row here).
labels = [(g, j) for g, v in b["Latency"].items() for j in range(len(v))]
rows4b = np.vstack(list(b["Latency"].values()))
print("\\nLatency rows of the Fig 2A controls against the 27 of Fig 4B (mean absolute difference over 8 sessions):")
for i, r in enumerate(lat2a):
    d = np.abs(rows4b - r).mean(1)
    text = f"  control {i + 1:2d}: closest is {labels[d.argmin()][0]} {labels[d.argmin()][1] + 1}, {d.min():.2f}"
    if i in shared:
        k = labels.index(shared[i])
        text += f"; the rat with the same success rates, {shared[i][0]} {shared[i][1] + 1}: {d[k]:.2f}, rank {int((d < d[k]).sum()) + 1}, r = {np.corrcoef(r, rows4b[k])[0, 1]:.3f}"
    print(text)''')
after('8720e36c',[md('shared02','''For six of the seven shared controls that have latencies, the closest latency row of Fig 4B is that of the rat with the same success
rates. The latencies are close and not equal, as if computed twice from the same rats. So the shared rows are the same
rats, and the shared controls bear on the Fig 2A latencies too.''')])
# traces
sub('5f3c1aef','''            best = max((np.corrcoef(x, y[k:k + len(x)])[0, 1], k) for k in range(len(y) - len(x) + 1))
            if best[0] > 0.999:
                print(f"  LTP {g} {c}: amplitude {key[0]} {key[1]}, start {best[1] + 1} of {len(y)}")''','''            starts = [k + 1 for k in range(len(y) - len(x) + 1) if np.corrcoef(x, y[k:k + len(x)])[0, 1] > 0.999]
            if starts:
                print(f"  LTP {g} {c}: amplitude {key[0]} {key[1]}, start {' or '.join(map(str, starts))} of {len(y)}")''')
sub('589eb6b6','''Those of the PLC inhibitor start at response
50, 55 or 113, so most or all of their responses are in the drug too.''','''Those of the PLC inhibitor start at response
50 or 55, so most of their responses are in the drug too (column M also fits from response 113, where the amplitudes of the
recording repeat, see the copied responses below).''')
after('589eb6b6',[
code('copied01',['finding-copied-responses'],'''recordings = {}
for g in m.LTP:
    for c, s in m.ltp(g)[0].items():
        recordings["LTP", g, c] = s
for g in m.AMPLITUDE:
    before, after, _ = m.amplitudes(g)
    for c in before:
        recordings["amplitude", g, c] = {**before[c], **after[c]}
for c, s in m.agonist_alone().items():
    recordings["cached amplitude", "PLC agonist", c] = s
rows = []
for (kind, g, c), s in recordings.items():
    cp = m.copied(s)
    if cp:
        blocks, r = [], sorted(cp)
        for row in r:
            if blocks and row - blocks[-1][1] <= 2 and row - cp[row] == blocks[-1][1] - cp[blocks[-1][1]]:
                blocks[-1][1] = row
            else:
                blocks.append([row, row])
        biggest = max(blocks, key=lambda x: x[1] - x[0])
        window = {"LTP": sorted(s)[-20:], "cached amplitude": sorted(s)[-20:] if max(s) > 160 else [],
                  "amplitude": [q for q in sorted(s) if q > 70][:60]}[kind]
        rows.append({"kind": kind, "group": g, "column": c, "responses": len(s), "copied": len(cp),
                     "largest block, rows": f"{biggest[0]}-{biggest[1]}", "same as rows": f"{cp[biggest[0]]}-{cp[biggest[1]]}",
                     "copied in the averaged window": f"{sum(q in cp for q in window)} of {len(window)}",
                     "copies of responses before the drug": sum(q > 70 >= o for q, o in cp.items()) if kind != "LTP" else ""})
copies = pd.DataFrame(rows)
print(copies.to_string(index=False))
print("\\nrecordings with copied responses:", copies.groupby("kind").size().to_dict(), "of", pd.Series([k[0] for k in recordings]).value_counts().to_dict())
runs = {(x, y): m.longest_shared_run(recordings[x], recordings[y]) for x, y in itertools.combinations(recordings, 2)
        if not (x[0] == "amplitude" and y[0] == "cached amplitude")}
long = {k: v for k, v in runs.items() if v >= 5}
print(f"\\nReference, runs of 5 or more equal responses between two different recordings: {len(long)} of {len(runs)} pairs:", [(k[0][1:], k[1][1:], v) for k, v in long.items()])
print("longest run in any other pair:", max(v for v in runs.values() if v < 5))
s = recordings["LTP", "raclopride + agonist", "H"]
print("\\nExample, PLCag&Raclo(Fig5).xlsx column H:", {r: s[r] for r in (164, 165, 166)}, "and", {r: s[r] for r in (135, 136, 137)})'''),
md('copied02','''In many recordings a run of consecutive responses repeats an earlier stretch of the same recording to the last decimal. Measured
field potentials do not repeat this way, and between different recordings no such run occurs, apart from the two recordings
entered in two workbooks. The files do not mark these rows. They look like responses copied down to fill recordings that
were shorter than the others, which is a guess. Several deposited LTP values are averages made largely of copied responses, and in two PLC inhibitor
recordings responses from before the drug stand in rows after it. The LTP and amplitude sections below repeat each comparison without the copies.'''),
code('ragroup1',['finding-raclopride-agonist-groups'],'''name, title, letters, row = m.LTP["raclopride + agonist"]
f, v = m.sheet(name, title, formulas=True), m.sheet(name, title)
print(f"{name}\\n  chart captions: {m.inventory(name)['charts']}")
print("  deposited LTP average and SEM:", f"{f[f'T{row}'].value} = {v[f'T{row}'].value:.2f} and {f[f'U{row}'].value} = {v[f'U{row}'].value:.2f}")
print("  text in rows 1 to 9 of the recording columns:", [f[f"{c}{r}"].value for c in letters + "M" for r in range(1, 10) if isinstance(f[f"{c}{r}"].value, str)])
other = m.AMPLITUDE["raclopride + agonist"][0]
print(f"{other}\\n  chart captions: {m.inventory(other)['charts']}")

dep, ctrl = m.ltp("raclopride + agonist")[1], m.ltp("control")[1]
for label, x in (("all 11 (H to S)", dep), ("first block, 5 (H to L)", dep[:5]), ("second block, 6 (N to S)", dep[5:])):
    t, p, w = m.t_tests(x, ctrl)
    print(f"{label}: {x.mean():.2f} +/- {m.sem(x):.2f}; against control Student p = {p:.3f}, Welch p = {w:.3f}")
t, p, w = m.t_tests(dep[5:], dep[:5])
print(f"second block against first: Student p = {p:.3f}, Welch p = {w:.3f}")
print("paper: raclopride + agonist 162.9 +/- 9.82 (N = 11); PLC agonist alone 150.3 +/- 9.81 (N = 5)")

print("\\nIs the first block the PLC agonist recordings? Highest correlation of each baseline (38 responses) with any stretch of a cached agonist recording:")
agonist = {c: np.array([s[r] for r in sorted(s)]) for c, s in m.agonist_alone().items()}
for c, s in m.ltp("raclopride + agonist")[0].items():
    x = np.array([s[r] for r in sorted(s) if r <= 48])
    print(f"  {c}: {max(np.corrcoef(x, y[k:k + len(x)])[0, 1] for y in agonist.values() for k in range(len(y) - len(x) + 1)):.2f}", end="")
print()'''),
md('ragroup2','''Dryad describes this workbook as "LTP: PLC agonist and PLCag+raclopride groups", which would fit a block of 5 agonist recordings and a block of 6
co-treated ones. The workbook itself says otherwise. Its chart is captioned "PLCagonist & Raclopride" and "N =11", and its deposited mean and SEM are over all 11, the N, mean and SEM the paper
prints for raclopride + agonist. None of the 11 matches a recording of the PLC agonist workbook, while 9 of them trace to the amplitude workbook captioned "3m3fbs+raclo" (above), 4 of those from the first block. The first block does not have the paper's
agonist mean or SEM. All 11 are therefore taken as co-treated, as an assumption, because no column is labelled. The result under the other reading is shown with the claim.'''),
])
# missing data text
app('789d5f91','''source = m.cached(m.AMPLITUDE["PLC agonist"][0], 2, "All indiv ampl")
for lo, hi in ((11, 155), (171, 278)):
    same = [abs(source["K"][r] - np.mean([source[c][r] for c in "BCDEF" if r in source[c]])) < 1e-6 for r in range(lo, hi + 1) if r in source["K"]]
    print(f"  column K of the source workbook is the mean of columns B to F in {sum(same)} of {len(same)} rows, {lo} to {hi}")''')
sub('9d738999','''The files hold nothing for SCH23390''','''The inventory above lists every sheet, cached link and table. None holds anything for SCH23390''')
sub('9d738999','''nor for raclopride alone in slices, no
amplitudes in millivolts for the PKA inhibitor, and no latencies''','''or for raclopride alone in slices, amplitudes in
millivolts for the PKA inhibitor, or latencies''')
sub('9d738999','''continue after a gap with much larger responses.''','''continue after a gap with much larger responses. The source workbook is named PLCagonist_AVG Ampl&%.xlsx, has sheets named
"LTPsat Ampl" and "LTPsat %" (cached without numbers), and averages exactly these five in its column K.''')
# Dunnett without repeat
app('b3b868df','''
def without_repeat(groups, only):
    v = {k: x[:, 1:] for k, x in groups.items()}
    d, half, p = m.dunnett(v, m.rm_anova(v)["error"]["pooled"])[only]
    print(f"Without the repeated first session, {only}, pooled error: differences in sessions 2 to 9 {np.round(d, 1).tolist()} +/- {half:.2f}; p {np.round(p, 3).tolist()}; "
          f"sessions with p <= 0.05: {[i + 2 for i in range(len(p)) if p[i] <= 0.05]}")''')
sub('69d6e64c','''agonist_rats = [''','''without_repeat(g, "PLC inhibitor")
agonist_rats = [''')
sub('8aba1f62','''are significant. With only''','''are significant, which would be partially reproduced. With only''')
app('8aba1f62','''The first session is entered twice; without the repeat the interaction has p = 0.0192 and the same four sessions are significant.''')
app('f7724e42','''without_repeat(hits["2A"], "PKA inhibitor")''')
app('dfcb379e','''Without the repeated first session no session is significant either (pooled error).''')
app('1b91d1a0','''without_repeat(g, "PLC inhibitor")
print("\\nWithout the controls shared with Fig 4B (rows taken to be in the order of the success table):")
for label, drop in (("5 agonist rats of Fig 4B, 4 of them with latencies", [i for i in agonist_rats if i < 11]), ("all shared rats, 7 of them with latencies", [i for i in shared if i < 11])):
    v = {**g, "control": np.delete(g["control"], drop, axis=0)}
    tests = m.dunnett(v, m.rm_anova(v)["error"]["pooled"])
    print(f"without the {label} (n = {len(v['control'])}): {anova_line(v)}")
    for name, (dd, half, p) in tests.items():
        print(f"   {name}, pooled error, sessions 1 to 9: differences {np.round(dd, 1).tolist()} +/- {half:.1f}; p {np.round(p, 3).tolist()}")''')
app('22d20f9b','''without_repeat(latency["2A"], "PKA inhibitor")''')
# LTP copies effect
after('a2db3d65',[]) if False else None
after('32ebea68',[code('ltpcopy1',['copied-responses-effect'],'''clean = {g: {c: m.without_copies(s) for c, s in m.ltp(g)[0].items()} for g in m.LTP}
ltp_clean = {n: {g: np.array([100 * m.last_mean(s, n) / np.mean([v for r, v in s.items() if r <= 52]) for s in x.values()]) for g, x in clean.items()} for n in (20, 10)}
print("Without copied responses, in the baseline or after LTP:")
for g in m.LTP:
    share = [sum(r in m.copied(s) for r in sorted(s)[-20:]) for s in m.ltp(g)[0].values()]
    print(f"  {g}: copied among the last 20, per recording {share}; mean {ltp20[g].mean():.2f} as deposited, {ltp_clean[20][g].mean():.2f} +/- {m.sem(ltp_clean[20][g]):.2f} from the last 20 not copied, "
          f"largest change of a recording {np.abs(ltp_clean[20][g] - ltp20[g]).max():.2f}")
def compare_clean(a, b):
    for n in (20, 10):
        t, p, w = m.t_tests(ltp_clean[n][a], ltp_clean[n][b])
        print(f"without copied responses, last {n}: {a} {ltp_clean[n][a].mean():.2f}, {b} {ltp_clean[n][b].mean():.2f}; Student p = {p:.4f}; Welch p = {w:.4f}")''')])
sub('54532e27','''compare("PLC inhibitor", "control")''','''compare("PLC inhibitor", "control")
compare_clean("PLC inhibitor", "control")''')
sub('58155054','''compare("PKA inhibitor", "control")''','''compare("PKA inhibitor", "control")
compare_clean("PKA inhibitor", "control")''')
sub('fcfd4986','''compare("PKA inhibitor", "PLC inhibitor")''','''compare("PKA inhibitor", "PLC inhibitor")
compare_clean("PKA inhibitor", "PLC inhibitor")''')
sub('23981443','''compare("raclopride + agonist", "control")''','''compare("raclopride + agonist", "control")
compare_clean("raclopride + agonist", "control")''')
sub('23981443','''print("first five and last six columns of the workbook (the blank column between them has no explanation):",
      round(ltp20["raclopride + agonist"][:5].mean(), 2), round(ltp20["raclopride + agonist"][5:].mean(), 2))''','''print("\\nOther reading, Dryad's description: only the last six columns are co-treated, the first five are the agonist alone")
six, five = ltp20["raclopride + agonist"][5:], ltp20["raclopride + agonist"][:5]
print(f"last six {six.mean():.2f} +/- {m.sem(six):.2f}, within 162.9 +/- 9.82: {bool(abs(six.mean() - 162.9) <= 9.82)}")
for label, x in (("control", ltp20["control"]), ("the first five", five), ("the cached agonist recordings", agonist_values["42 responses before induction (adopted)", 20])):
    t, p, w = m.t_tests(six, x)
    print(f"  against {label} ({x.mean():.2f}): Student p = {p:.3f}, Welch p = {w:.3f}")''')
sub('2cb30afd','''print("printed: 150.3 +/- 9.81 (N = 5)")''','''print("printed: 150.3 +/- 9.81 (N = 5)")
x = []
for s in m.agonist_alone().values():
    if max(s) > 160:
        s = m.without_copies(s)
        x.append(100 * m.last_mean(s, 20) / np.mean([s[r] for r in sorted(s) if r < 160][-42:]))
t, p, w = m.t_tests(np.array(x), ltp_clean[20]["control"])
print(f"without copied responses: {np.mean(x):.2f} +/- {m.sem(np.array(x)):.2f}, control {ltp_clean[20]['control'].mean():.2f}; Student p = {p:.4f}; Welch p = {w:.4f}")
t, p, w = m.t_tests(five, ltp20["control"])
print(f"rival candidate for this group, the first five columns of PLCag&Raclo(Fig5).xlsx: {five.mean():.2f} +/- {m.sem(five):.2f}, within tolerance: {bool(abs(five.mean() - 150.3) <= 9.81)}; Student p = {p:.4f}; Welch p = {w:.4f}")''')
# time course
app('e6ca3df9','''
print("\\nTime course, % of the 42 responses before induction. Cached agonist recordings (rows before the drug, in the drug, after the gap):")
bins = [(11, 70), (71, 113), (114, 160), (171, 180), (181, 200), (201, 220), (221, 240), (241, 260), (261, 300)]
course = {}
for c, s in m.agonist_alone().items():
    if max(s) > 160:
        base = np.mean([s[r] for r in [r for r in sorted(s) if r < 160][-42:]])
        course[c] = [100 * np.mean([v for r, v in s.items() if lo <= r <= hi]) / base for lo, hi in bins]
print(pd.DataFrame(course, index=[f"{lo}-{hi}" for lo, hi in bins]).T.round(0).to_string())
print("First five columns of PLCag&Raclo(Fig5).xlsx, % of baseline (rows):")
bins = [(11, 52), (83, 92), (93, 112), (113, 132), (133, 152), (153, 172), (173, 192)]
print(pd.DataFrame({c: [np.mean([v for r, v in s.items() if lo <= r <= hi]) for lo, hi in bins] for c, s in list(m.ltp("raclopride + agonist")[0].items())[:5]},
                   index=[f"{lo}-{hi}" for lo, hi in bins]).T.round(0).to_string())''')
# amplitudes
sub('939638b2','''    out = {}
    for label, x in (("deposited means", dep[keep]), ("last 10 before, last 10 in the file", last[keep])):''','''    whole = [m.without_copies({**before[c], **after[c]}) for c in before]
    first = np.array([[np.mean([v for r, v in s.items() if r <= 70]), np.mean([v for r, v in s.items() if r > 70][:60])] for s in whole])
    late = np.array([[m.last_mean({r: v for r, v in s.items() if r <= 70}, 10), m.last_mean(s, 10)] for s in whole])
    out = {}
    for label, x in (("deposited means", dep[keep]), ("last 10 before, last 10 in the file", last[keep]),
                     ("without copied responses, all before and first 60 after", first[keep]), ("without copied responses, last 10 and last 10", late[keep])):''')
sub('bc3fc172','The criterion uses these.','''The criterion uses these. Which
responses are averaged is open in the paper, so the choice is a deviation, and the other window the criterion names is shown.''')
# save
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
PYEOF
tail -c 20 entries/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb | xxd | tail -1; cp -r entries/rioult-pedotti-2015 $TMPDIR/bak; python3 $TMPDIR/edit.py && python tools/entry.py all entries/rioult-pedotti-2015 2>&1 | tail -30; git diff --stat
```

```
00000010: 350a 7d0a                                5.}.
Installed kernelspec registry-rioult-pedotti-2015 in executed/rioult-pedotti-2015/.venv/share/jupyter/kernels/registry-rioult-pedotti-2015
0 error(s)
pass  reproduce_rioult_pedotti_2015.ipynb  (27 s)
 entries/rioult-pedotti-2015/m1plc.py               |  65 +++-
 .../reproduce_rioult_pedotti_2015.ipynb            | 329 +++++++++++++++++++--
 2 files changed, 370 insertions(+), 24 deletions(-)
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/out.py <<'E'
import json,sys
nb=json.load(open('executed/rioult-pedotti-2015/reproduce_rioult_pedotti_2015.ipynb'))
for c in nb['cells']:
    if c['id'] in sys.argv[1:]:
        print('=====',c['id']); print(''.join(''.join(o.get('text',[])) for o in c['outputs']))
E
python3 $TMPDIR/out.py 78b1270f inv00001 match001 8720e36c 5f3c1aef copied01 ragroup1 789d5f91
```

```
Tue Dec 22 13:59:10 UTC 2026
===== 78b1270f
LTP, % of baseline
                group                    file  recordings  baseline responses  responses after LTP baseline mean %  deposited LTP mean  sem  last 20 equal deposited
             control  PLCinh Ctrl(Fig2).xlsx           7                  42                  110  100.0 to 100.0              160.13 8.34                     True
       PLC inhibitor       PLCinh(Fig2).xlsx           8                  42                  111  100.0 to 100.2              117.20 4.75                     True
       PKA inhibitor PKAinhibitor(Fig2).xlsx           5                  38                   77  100.0 to 100.0              148.45 5.17                     True
raclopride + agonist  PLCag&Raclo(Fig5).xlsx          11                  42                  110  100.0 to 100.0              162.85 9.82                     True

Amplitude before and after the drug
                group                               file  recordings  responses before responses after  min mV  max mV  mean before  mean after
       PLC inhibitor Ctrl-PLCinh SynStrength(Fig3).xlsx           9                60       97 to 130   0.368   1.167        0.788       0.784
raclopride + agonist PLCag&Raclo-SynStrength(Fig5).xlsx          13                60        79 to 83   0.370   1.153        0.682       0.679
         PLC agonist  PLCagonist-SynStrength(Fig5).xlsx           7                60        76 to 85   0.285   1.004        0.535       0.550

Which responses the deposited amplitude means average:
  PLC inhibitor: first 60 before and first 60 after, largest difference from the deposited means 2.2e-16 and 4.4e-16 mV
  raclopride + agonist: first 60 before and first 59 after, largest difference from the deposited means 2.2e-16 and 3.3e-16 mV
  PLC agonist: first 55 before and first 55 after, largest difference from the deposited means 1.1e-16 and 2.2e-16 mV

[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py 69d6e64c f7724e42 1b91d1a0 22d20f9b ltpcopy1 54532e27 58155054 fcfd4986 939638b2 e6ca3df9 23981443 2cb30afd 4131fa89 | grep -v '^CI\|^difference\|^Dunnett'
```

```
===== 69d6e64c
Success rate: group F(2, 21) = 2.451, p = 0.1105; interaction F(16, 168) = 2.557, p = 0.0015

PLC inhibitor minus control, pooled error, 95% CI = difference +/- 12.37
                 1       2       3       4       5       6       7       8       9
  sessions with p <= 0.05: [5, 6, 7, 9]

PLC inhibitor minus control, residual error, 95% CI = difference +/- 8.40
                 1       2       3       4       5       6       7       8       9
  sessions with p <= 0.05: [4, 5, 6, 7, 8, 9]
session 5: difference -14.26, printed -14.26, within 10%: True
session 6: difference -19.30, printed -19.3, within 10%: True
session 7: difference -13.35, printed -13.35, within 10%: True
session 9: difference -13.43, printed -13.43, within 10%: True
control: mean of sessions 5, 6, 7, 9 per rat [23.3, 6.4, 30.5, 13.0, 22.5, 42.0, 26.0, 18.7, 15.8, 20.0, 33.5, 35.2]
PLC inhibitor: mean of sessions 5, 6, 7, 9 per rat [0.7, 0.0, 8.2, 17.0, 14.9, 12.2]

--- Variants for the two problems in the file ---
Without the repeated first session: group F(2, 21) = 3.013, p = 0.0707; interaction F(14, 147) = 2.030, p = 0.0192
Without the repeated first session, PLC inhibitor, pooled error: differences in sessions 2 to 9 [2.1, -6.2, -10.2, -14.3, -19.3, -13.4, -11.6, -13.4] +/- 12.61; p [0.909, 0.452, 0.131, 0.023, 0.001, 0.036, 0.077, 0.035]; sessions with p <= 0.05: [5, 6, 7, 9]
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'PYEOF'
import json
E='entries/rioult-pedotti-2015/'; P=E+'reproduce_rioult_pedotti_2015.ipynb'
nb=json.load(open(P)); C=nb['cells']
def cell(i): return next(c for c in C if c['id']==i)
def sub(i,a,b):
    c=cell(i); s=''.join(c['source']); assert s.count(a)==1,(i,s.count(a),a); c['source']=s.replace(a,b).splitlines(True)
def app(i,t): c=cell(i); c['source']=(''.join(c['source']).rstrip('\n')+t).splitlines(True)
def after(i,new): k=next(n for n,c in enumerate(C) if c['id']==i); C[k+1:k+1]=new
sub('copied01','"copied in the averaged window"','"copied in the window*"')
sub('copied01','print(copies.to_string(index=False))','print(copies.to_string(index=False))\nprint("* the last 20 responses of an LTP series, or the first 60 after the drug")')
sub('copied01','print("\\nrecordings with copied','print("\\nLTP recordings with at least 16 of the last 20 responses copied:", int(copies[copies["kind"] == "LTP"]["copied in the window*"].str.split().str[0].astype(int).ge(16).sum()))\nprint("recordings with copied')
sub('copied02','Several deposited LTP values are averages made largely of copied responses','In 12 of the 31 LTP recordings at least 16 of the 20 responses behind the deposited LTP value are copies')
sub('shared02','So the shared rows are the same\nrats, and the shared controls bear on the Fig 2A latencies too.','For the seventh (control 7) it is\nnot. This supports that the shared rows are the same rats, so the shared controls bear on the Fig 2A latencies too.')
sub('1b91d1a0','"all shared rats, 7 of them with latencies"','"8 shared rats, 7 of them with latencies"')
sub('ragroup2','The first block does not have the paper\'s\nagonist mean or SEM.','The first block has a mean of 143.98 and an SEM of 5.70,\nnot the paper\'s 150.3 and 9.81 for the agonist. Captions in these files can be left over from another workbook (the PLC agonist workbook has charts captioned\n"3m3fbs+raclo"), so the caption alone would not settle it.')
app('7e2a7970','''
Rats shared with Fig 4B are among the controls here too. Without those of its PLC agonist group the group effect has p = 0.0023, and without all shared rats (4 controls left) p = 0.0124; the PLC inhibitor mean stays
above control in every session, so reading (a) holds, and sessions 3 and 4 stay significant in both cases.''')
app('8b9c63d4','''
Without the repeated first session, or without the controls shared with Fig 4B, no session is significant either (smallest p 0.818 and 0.567, pooled).''')
app('711c4ad9','''
Two of the 7 control and 2 of the 8 inhibitor values average mostly copied responses; without the copies the means are 159.88 and 116.86 and p is 0.0005.''')
app('7b2a195a','''
Without copied responses the means are 148.37 and 159.88, p = 0.32.''')
app('783d1bf1',''' Without copied responses p is 0.0012 by Student's test.''')
sub('0a93dc10','the first 60 responses.','''the first 60 responses. Two recordings have copied responses
in that window, some of them from before the drug. Without the copies the means are 0.788 and 0.785 mV (p = 0.650), and the last-10 comparison has a ratio of 1.044 and p = 0.062.''')
app('cda5e0c8','''
The group's identity is in doubt: five of its 6 rats have the success rates of Fig 2A controls, which the paper describes as given the vehicle or the inactive U-73343 by minipump. The result holds for the labels of this file. If those five were controls, one agonist rat would
be left and the claim could not be tested.''')
after('e6ca3df9',[{"cell_type":"markdown","id":"course01","metadata":{},"source":'''The five series continue after the gap at 162% to 316% of the earlier level and settle at 123% to 177%. The first five columns of the raclopride + agonist LTP
workbook have the same course after induction. This is what repeated theta burst stimulation gives in these files, so the five are read as LTP recordings, though no label says so.'''.splitlines(True)}])
sub('4328f217','**Result: reproduced.**','**Result: reproduced, on an assumed grouping.**')
app('4328f217','''
Without copied responses the mean is 162.84 and p against control 0.836. The workbook does not label its columns, and Dryad describes it as holding two groups. All 11 are taken as co-treated because the deposited mean, the caption "N =11" and the paper agree on it.
If only the last six columns were co-treated, the mean would be 178.58, outside the tolerance, and the claim partially reproduced: no comparison would be significant (p = 0.286 against control, 0.076 against the first five columns, 0.183 against the cached agonist recordings).''')
app('410ece4b','''
Without copied responses it is 151.68 (p = 0.538). If the group were the first five columns of the raclopride + agonist workbook, as Dryad's description allows, the mean would be 143.98 (p = 0.175), which also meets the criterion.''')
app('9105c5ac','''
With the last 10 responses in the file the PLC inhibitor and raclopride + agonist amplitudes are about 5% higher after the drug (p = 0.034 and 0.024). Without copied responses the deposited-window result is the same (ratios 0.994, 0.996 and 1.028, no p below 0.279), and the last-10 p-values are 0.062 and 0.017.''')
sub('0795aee6','| fig5a-plc-agonist-rescues-ltp-d2 | reproduced |','| fig5a-plc-agonist-rescues-ltp-d2 | reproduced, on an assumed grouping |')
sub('0795aee6','LTP with the PLC agonist alone is computed from amplitudes that Excel cached from another workbook.','''LTP with the PLC agonist alone is computed from amplitudes that Excel cached from another workbook. All 11 unlabelled
columns of the raclopride + agonist LTP workbook are taken as co-treated.''')
sub('0795aee6','and five of those are in its PLC agonist group. The files','and five of those are in its PLC agonist group. Their latencies are close too. The files')
app('0795aee6','''
- In 14 of the 31 LTP recordings, 12 of the 29 amplitude recordings and 3 of the 7 cached ones, runs of responses repeat an earlier stretch of the same recording exactly.
  Leaving the copies out changes no outcome.
- Dryad describes the raclopride + agonist LTP workbook as holding two groups, while its caption and average treat the 11 recordings as one.''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

r=open(E+'README.md').read()
def rr(a,b):
    global r; assert r.count(a)==1,a; r=r.replace(a,b)
rr('''One outcome, LTP with the PLC agonist alone, rests on an assumed
baseline.''','''Two outcomes rest on an assumption: LTP with the PLC
agonist alone on its baseline, and LTP with raclopride + agonist on taking all 11 unlabelled columns of its workbook as that
group.''')
rr('Three problems in the files bear on what they\nshow.','Four problems in the files bear on what they\nshow.')
rr('''raclopride + agonist workbooks. The notebook shows each, and the Fig 2A results without the shared rats and without the
repeated session.''','''raclopride + agonist workbooks. In many slice recordings, runs of responses repeat an earlier stretch of the same recording
exactly, and 12 of the 31 LTP values average mostly such copies. The notebook shows each, with the Fig 2A results without the shared rats
and without the repeated session, and the slice results without the copied responses. No outcome changes without the repeated session
or the copied responses. Without the shared rats the Fig 2A success claim would be partially reproduced.''')
rr('and the deposited value per recording against the responses it averages.','the deposited value per recording against the responses it averages, and a list of every\nsheet, table and cached link.')
open(E+'README.md','w').write(r)
PYEOF
python3 $TMPDIR/edit2.py && python tools/entry.py all entries/rioult-pedotti-2015 2>&1 | tail -4; python3 $TMPDIR/out.py copied01 | tail -9; python3 - <<'E'
import yaml
t=open('attempts/rioult-pedotti-2015-01.yaml').read()
for w in range(95,112):
    d=yaml.safe_dump(yaml.safe_load(t),sort_keys=False,allow_unicode=True,width=w)
    a,b=set(t.splitlines()),set(d.splitlines()); print(w,len(a-b),end=' ')
E
```

```
Installed kernelspec registry-rioult-pedotti-2015 in executed/rioult-pedotti-2015/.venv/share/jupyter/kernels/registry-rioult-pedotti-2015
0 error(s)
pass  reproduce_rioult_pedotti_2015.ipynb  (26 s)

LTP recordings with at least 16 of the last 20 responses copied: 12
recordings with copied responses: {'LTP': 14, 'amplitude': 12, 'cached amplitude': 3} of {'LTP': 31, 'amplitude': 29, 'cached amplitude': 7}

Reference, runs of 5 or more equal responses between two different recordings: 2 of 2008 pairs: [(('PLC inhibitor', 'D'), ('raclopride + agonist', 'N'), 143), (('PLC inhibitor', 'E'), ('raclopride + agonist', 'O'), 143)]
longest run in any other pair: 1

Example, PLCag&Raclo(Fig5).xlsx column H: {164: 153.7242523238904, 165: 144.8299335854336, 166: 144.74833296484005} and {135: 153.7242523238904, 136: 144.8299335854336, 137: 144.74833296484005}

95 155 96 135 97 123 98 82 99 44 100 0 101 33 102 64 103 92 104 124 105 136 106 150 107 154 108 159 109 159 110 162 111 162
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'PYEOF'
import json,yaml
E='entries/rioult-pedotti-2015/'; P=E+'reproduce_rioult_pedotti_2015.ipynb'
nb=json.load(open(P))
c=next(c for c in nb['cells'] if c['id']=='8aba1f62'); s=''.join(c['source'])
a='With only the 4 controls that are not shared, the interaction holds (p = 0.0079) and no session is significant.'
assert s.count(a)==1; c['source']=s.replace(a,a[:-1]+', which would be not reproduced.').splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
r=open(E+'README.md').read(); a='Without the shared rats the Fig 2A success claim would be partially reproduced.'
assert r.count(a)==1
open(E+'README.md','w').write(r.replace(a,'The Fig 2A success\nclaim would be partially reproduced without the 5 shared PLC agonist rats, and not reproduced without all 8 shared rats.'))

R='attempts/rioult-pedotti-2015-01.yaml'; d=yaml.safe_load(open(R)); O={o['claim']:o for o in d['outcomes']}
def n(k,t): O[k]['notes']=O[k]['notes'].rstrip()+' '+t
def dv(k,*t): O[k].setdefault('deviations',[]).extend(t)
k='fig2a-plc-inhibitor-impairs-learning'
n(k,'By the criterion the first case would be partially reproduced and the second not reproduced. Without the repeated session Dunnett\'s test is still significant in sessions 5, 6, 7 and 9 (p = 0.023, 0.001, 0.036, 0.035).')
n('fig2a-pka-inhibitor-no-effect-on-learning','Without the repeated first session it is 0.226.')
n('fig2a-plc-inhibitor-longer-latency','Dunnett\'s test then gives the same sessions 3, 4 and 6. The controls include rats shared with Fig 4B, whose latencies are close in the two files. Without the 4 that are agonist rats there and have latencies the group effect has p = 0.0023, without all 7 p = 0.0124, and reading (a) holds in both.')
dv('fig2a-plc-inhibitor-longer-latency','The variants without the shared rats take the latency rows to be in the order of the success rows, as the files have no rat identifiers. Six of the seven rows support this, the closest Fig 4B latency row being that of the same rat.')
n('fig2a-pka-inhibitor-latency-unaffected','Without the repeated session or the controls shared with Fig 4B the smallest p is 0.818 and 0.567.')
n('fig2c-plc-inhibitor-reduces-ltp','Without copied responses (finding 14) the means are 116.86 and 159.88, Student p = 0.0005.')
n('fig2d-pka-inhibitor-ltp-unchanged','Without copied responses (finding 14) 148.37 against 159.88, p = 0.317.')
n('fig2e-pka-above-plc-inhibitor-ltp','Without copied responses (finding 14) p = 0.0012 and 0.0013.')
n('fig3b-plc-inhibitor-baseline-transmission-unchanged','Two of the 9 recordings have copied responses in the deposited window, some from before the drug (finding 14). Without the copies the means are 0.788 and 0.785, p = 0.650, and with the last 10 responses the ratio is 1.044, p = 0.062.')
n('fig4b-plc-agonist-alone-no-effect','The outcome is for the labels of this file. If those five were controls, one agonist rat would be left and the claim could not be tested.')
k='fig5a-plc-agonist-rescues-ltp-d2'
n(k,'Without copied responses (finding 14) the mean is 162.84, p = 0.836 against control. The workbook does not label its columns, and Dryad describes it as holding PLC agonist and PLC agonist + raclopride groups. If only the last six columns were co-treated the mean would be 178.58 (SEM 14.93), outside the tolerance, which would be partially reproduced (p = 0.286 against control, 0.076 against the first five columns, 0.183 against the cached agonist recordings). Question for the paper\'s authors, which columns were co-treated.')
O[k]['assumed']=True
dv(k,'Assumption. All 11 columns of PLCag&Raclo(Fig5).xlsx are taken as raclopride + agonist. Its chart is captioned "PLCagonist & Raclopride" and "N =11", its deposited mean and SEM are over all 11 and equal the paper\'s 162.9 and 9.82 (N = 11), and 9 of the 11, 4 of them in the first block, trace to the amplitude workbook captioned "3m3fbs+raclo". The first block (143.98, SEM 5.70) does not have the paper\'s agonist values (150.3, SEM 9.81) and matches no recording of the PLC agonist workbook.')
def order(o):
    keys=['claim','outcome','blocked_by','notebook','output','measured','assumed','notes','deviations']
    return {**{x:o[x] for x in keys if x in o},**{x:v for x,v in o.items() if x not in keys}}
d['outcomes']=[order(o) for o in d['outcomes']]
n2={o['claim']:o for o in d['outcomes']}; O=n2
n('fig5a-plc-agonist-alone-ltp-unchanged','Without copied responses (finding 14) 151.68, p = 0.538. If the group were the first five columns of PLCag&Raclo(Fig5).xlsx, as Dryad\'s description allows, the mean would be 143.98 (p = 0.175), which also meets the criterion.')
dev=O['fig5a-plc-agonist-alone-ltp-unchanged']['deviations']
i=next(i for i,x in enumerate(dev) if x.startswith('No LTP sheet')); dev[i]+=' The source workbook averages exactly these five in a column of its own and has sheets named "LTPsat Ampl" and "LTPsat %".'
n('fig5b-baseline-transmission-unchanged','Without copied responses (finding 14) the deposited-window ratios are 1.028, 0.994 and 0.996 with no p below 0.279, and the last-10 p-values are 0.062 for the PLC inhibitor and 0.017 for raclopride + agonist.')
n('fig5a-d2-antagonist-reduces-ltp','Every sheet, table and cached link was listed.')
n('fig5a-plc-agonist-rescues-ltp-d1','Every sheet, table and cached link was listed.')
n('text-pka-inhibitor-baseline-transmission-unchanged','The cached link to its source workbook has no numbers in the amplitude sheets.')
F=d['findings']
F[0]['statement']=F[0]['statement'].rstrip()+' For six of the seven shared controls with latencies, the closest Fig 4B latency row is that of the same rat, close in value and not equal.'
f=F[5]; f['output']='finding-raclopride-agonist-groups'
f['statement']='PLCag&Raclo(Fig5).xlsx holds two unlabelled blocks of 5 and 6 recordings, and Dryad describes it as "PLC agonist and PLCag+raclopride groups". Read that way, the block of 5 would be the PLC agonist alone, which has N = 5 in the paper. The workbook treats the 11 as one group. Its chart is captioned "PLCagonist & Raclopride" and "N =11", and the deposited mean and SEM are over all 11 and equal the paper\'s raclopride + agonist values. The first block averages 143.98% and the second 178.58%, and the paper\'s agonist value is 150.3%. Either the description or the use of all 11 as one group is wrong, and no column says which.'
q=next(x for x in F if x['kind']=='methods_unavailable' and 'LTP percentages' in x['statement'])
q['statement']=q['statement'].rstrip()+' A second question is whether all 11 columns of PLCag&Raclo(Fig5).xlsx had raclopride + m-3m3fbs, or the first five m-3m3fbs alone.'
assert len(F)==13,len(F)
F.append({'kind':'other','about':'data','severity':'critical','notebook':'reproduce_rioult_pedotti_2015.ipynb','output':'finding-copied-responses',
 'statement':'In many slice recordings a run of consecutive responses repeats an earlier stretch of the same recording to the last decimal, and nothing in the files marks it. This is so in 14 of the 31 LTP recordings, 12 of the 29 amplitude recordings and 3 of the 7 amplitude recordings cached in PLCagonist-SynStrength(Fig5).xlsx. In 12 LTP recordings at least 16 of the 20 responses averaged for the deposited LTP value are copies. In columns G and H of Ctrl-PLCinh SynStrength(Fig3).xlsx, 5 and 22 responses from before the drug stand again after it. No run of 5 or more equal responses occurs between two different recordings, apart from the two recordings entered in two workbooks. Leaving the copies out changes no outcome here, but time courses, numbers of responses and variances taken from these rows are wrong. Question for the authors, were shorter recordings filled up to a common length.'})

A='No change to the outcome. '
V=[
('fig2a-plc-inhibitor-impairs-learning','Interaction F(16,168) = 2.557, p = 0.0015. The four differences equal the printed ones, and Dunnett (pooled) is significant in exactly sessions 5, 6, 7 and 9. This depends on the control group in B1. (B1, affects a conclusion) Fig 2A controls include rats labelled PLC agonist in Fig 4B. Without the 5 agonist rats, only sessions 6 and 7 stay significant, which would be partially reproduced. Without all 8, no session is significant, although the interaction stays at p = 0.0079. The criterion is met on the paper\'s own N = 12, but the conclusion must state this. (B5) The first two Fig 2A columns are identical in every rat, and the notebook reruns only the ANOVA without the repeat, not Dunnett\'s tests.',
 A+'The conclusion states the dependence on the shared controls and now says what each variant would give under the criterion. Dunnett\'s tests without the repeated session are added and equal the verifier\'s (p = 0.023, 0.001, 0.036, 0.035). A new cell compares the rows of every pair of experiments (C4), and only Figs 2A and 4B share rats.'),
('fig2a-pka-inhibitor-no-effect-on-learning','Pooled error decides, and its smallest p is 0.215. Residual error gives p = 0.042 in session 6, but does not match the printed intervals. (B5) Without the repeated column the PKA inhibitor stays non-significant.',A+'Dunnett\'s tests without the repeated session are added (smallest p 0.226).'),
('fig2a-plc-inhibitor-longer-latency','Group F(2,20) = 7.398, p = 0.0039. The differences match, the PLC inhibitor mean is above control in all 9 columns, and sessions 3, 4 and 6 are significant, so readings (a) and (b) both hold. (C5) Could not check whether the shared controls affect the Fig 2A latency claims; needed are nearest-match distances between the latency rows of the two files.',A+'The distances are added. For six of the seven shared controls with latencies the closest Fig 4B row is that of the same rat. The claim is repeated without them (group p = 0.0023 without the agonist rats, 0.0124 without all shared rats) and without the repeated session.'),
('fig2a-pka-inhibitor-latency-unaffected','No session is significant under either error term; the smallest p is 0.77.',A+'The variants without the repeated session and without the shared controls are added; the smallest p is 0.818 and 0.567.'),
('fig2b-acute-plc-inhibitor-impairs-learning','Interaction F(12,150) = 1.980, p = 0.0297. The PLC inhibitor mean is below control over days 2-3 (-3.18) and days 2-7 (-2.63). Post hoc p > 0.8 holds only for the test on session means (0.958, 0.973); per session, p goes down to 0.24.','No change. The conclusion already says where the printed p > 0.8 holds.'),
('fig2b-no-improvement-day-2-to-3','The mean change is -0.50 ± 2.37, so (a) and (b) both hold.','No change.'),
('fig2b-latency-no-group-difference','The cannula file has only a Hits_100 table. (B7) The search for missing data is narrower than the text claims.',A+'The notebook now lists every table, sheet, chart caption and cached link of all 12 files, and none holds these latencies.'),
('fig2c-plc-inhibitor-reduces-ltp','117.20 against 160.13, both in tolerance. Student p = 0.0005, Welch p = 0.0013.',A+'While adding the outputs asked for, copied responses were found in the slice recordings (finding 14). The comparison without them is added (116.86 against 159.88, p = 0.0005).'),
('fig2d-pka-inhibitor-ltp-unchanged','148.45, in tolerance; Student p = 0.308, Welch p = 0.263.',A+'The comparison without copied responses is added (p = 0.317).'),
('fig2e-pka-above-plc-inhibitor-ltp','Difference +31.25, p = 0.0013. The printed p = 0.0027 is not recovered.',A+'The comparison without copied responses is added (p = 0.0012).'),
('fig3a-plc-inhibitor-no-effect-on-learned-success','|t(4)| = 0.2820, p = 0.792.','No change.'),
('fig3a-plc-inhibitor-no-effect-on-learned-latency','t(4) = 1.907, p = 0.129. With n = 5, the CI is -3.14 to 0.58.','No change.'),
('fig3b-plc-inhibitor-baseline-transmission-unchanged','Deposited means are 0.788 and 0.784 mV, paired p = 0.549. (B4) With the last 10 responses, amplitude rises by about 5%, paired p = 0.034. The criterion makes the deposited value decide, so the outcome stands. The conclusion should report this, and the window choice should be recorded as a deviation, which cell 41 does not call one. (C6) Whether the deposited means are the first 60 (or 55) responses is stated and never shown.',A+'The conclusion reports the last-10 result, and the section now calls the window a deviation, as the record did. The data check shows which responses the deposited means average (60 and 60 here, 60 and 59 for raclopride + agonist, 55 and 55 for the agonist); the docstring, which said 60 after for raclopride + agonist, is corrected. The result without copied responses is added.'),
('text-pka-inhibitor-baseline-transmission-unchanged','The PKA inhibitor sheet that was read holds percentages, not mV. (B7) The search for missing data is narrower than the text claims.',A+'All sheets and cached links are listed. The link to the PKA inhibitor source workbook has no numbers in its amplitude sheets.'),
('fig4a-d1-antagonist-impairs-learning','Interaction p = 0.0238. The differences match, and sessions 3 and 4 are significant under both error terms.','No change.'),
('fig4a-plc-agonist-prevents-d1-deficit','No session is significant with pooled error; the smallest p is 0.059 in session 8. Residual error gives p = 0.008 there, with the co-treated group above control.','No change. The conclusion states both.'),
('fig4b-d2-antagonist-impairs-learning','Interaction p = 0.0003. Session 3 is -17.00, p = 0.010 pooled.','No change.'),
('fig4b-plc-agonist-prevents-d2-deficit','No session is significant under either error term; the smallest p is 0.25.','No change.'),
('fig4b-plc-agonist-alone-no-effect','No session is significant under either error term; the smallest p is 0.235. (B1) The labels in either file could be the wrong ones, so the shared rats also bear on this claim.',A+'The conclusion now says that five of the 6 agonist rats are Fig 2A controls, and that the claim could not be tested if those were controls.'),
('fig4a-latency-unaffected','Interaction F(14,140) = 1.157, p = 0.315.','No change.'),
('fig4b-latency-unaffected','Interaction F(21,161) = 1.090, p = 0.364. The group main effect, a variant only, is p = 0.054.','No change.'),
('fig5a-d2-antagonist-reduces-ltp','No file or Dryad description names slices with raclopride alone.',A+'All sheets and cached links are listed (B7).'),
('fig5a-plc-agonist-rescues-ltp-d1','No file or description names slices with SCH23390.',A+'All sheets and cached links are listed (B7).'),
('fig5a-plc-agonist-rescues-ltp-d2','Reproduced, with a serious caveat. All 11 columns give 162.85 ± 9.82. Student p = 0.849 against control and 0.494 against agonist alone. This assumes all 11 are co-treated, which the archive contradicts. (B2, affects a conclusion) Dryad describes the file as "LTP: PLC agonist and PLCag+raclopride groups", which is two groups. If only the last 6 are co-treated, the mean is outside 162.9 ± 9.82 and the claim becomes partially reproduced. The paper\'s N = 11 and 162.9 ± 9.82 match the pooled 11, so the paper may itself have pooled two groups. This reading was not run or stated.',A+'It is now marked as resting on an assumption, and the other reading is run and stated in the conclusion. A new cell shows the evidence. The workbook\'s chart is captioned "PLCagonist & Raclopride" and "N =11", its deposited mean and SEM are over all 11, and no column matches a recording of the PLC agonist workbook. There are no labels or comments on the columns, so the question to the paper\'s authors is added. The finding on this file now points at that cell.'),
('fig5a-plc-agonist-alone-ltp-unchanged','151.50 ± 9.87, in tolerance, p = 0.519. The group and baseline are inferred. (B3, affects a conclusion) That these are post-induction LTP data rests on a row gap and N = 5. The adopted 42-response baseline is reasonable and disclosed. One of the 8 variants gives 162.19, outside tolerance. The first 5 columns of the raclopride + agonist workbook are a rival candidate and also meet the criterion (144.0, p = 0.18), so the outcome holds under either identity.',A+'The time course of the five series across the gap is added beside that of the first five columns (C3). The source workbook averages exactly these five in a column of its own and has sheets named "LTPsat Ampl" and "LTPsat %". The rival group is computed in the claim\'s cell and named in the conclusion.'),
('fig5b-baseline-transmission-unchanged','The criterion needs five conditions and three are present. Those three have ratios 0.993, 0.995 and 1.029, all in tolerance, with no paired p ≤ 0.05 on deposited means. (B4) With the last 10 responses paired p = 0.034 for the PLC inhibitor and 0.024 for raclopride + agonist. (B6) Two recordings appear in both amplitude files, and the 13 columns split 7 and 6 around a gap, so the N = 13 label has the same doubt as B2.',A+'The conclusion now gives the last-10 results. The chart of the 13 recordings is captioned "3m3fbs+raclo" and "N =13", which is shown; the 7 and 6 columns are not analysed apart, as the claim is blocked.'),
]
assert [v[0] for v in V]==[o['claim'] for o in d['outcomes']],[v[0] for v in V if v[0] not in O]
d['verifications']=[{'date':'2026-12-22','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':'The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper\'s full text and Dryad\'s file list. It checked the Dunnett and ANOVA helpers against scipy and a least-squares model. It found no misreading of the paper in the claims file that changes a criterion. Its report is transcripts/rioult-pedotti-2015/verifier-1-report.md.',
 'results':[{'claim':c,'agrees':True,'outcome':O[c]['outcome'],'reason':a,'response':b} for c,a,b in V]}]
open(R,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
PYEOF
python3 $TMPDIR/rec.py && python tools/entry.py all entries/rioult-pedotti-2015 2>&1 | tail -3; python tools/entry.py handover entries/rioult-pedotti-2015 | tail -2
git diff attempts | grep '^[-+]' | head -60; git diff -U0 | grep '^+' | grep -n '—\|\brather\b'; date -u; ls transcripts/rioult-pedotti-2015; git status --short | grep -v '^??'
```

**Agent calls Bash**

```bash
ls tests scripts | head -40; grep -rn "rioult" README.md summaries papers/*.yaml 2>/dev/null | head; ls -a entries/rioult-pedotti-2015; sed -n 1,20p docs/agents/author-revise-1.md 2>/dev/null
```

```
Installed kernelspec registry-rioult-pedotti-2015 in executed/rioult-pedotti-2015/.venv/share/jupyter/kernels/registry-rioult-pedotti-2015
0 error(s)
pass  reproduce_rioult_pedotti_2015.ipynb  (26 s)
wrote executed/rioult-pedotti-2015/handover
--- a/attempts/rioult-pedotti-2015-01.yaml
+++ b/attempts/rioult-pedotti-2015-01.yaml
-    is F(14, 147) = 2.030, p = 0.0192.
+    is F(14, 147) = 2.030, p = 0.0192. By the criterion the first case would be partially reproduced and
+    the second not reproduced. Without the repeated session Dunnett's test is still significant in sessions
+    5, 6, 7 and 9 (p = 0.023, 0.001, 0.036, 0.035).
-    4B the smallest p is 0.259.
+    4B the smallest p is 0.259. Without the repeated first session it is 0.226.
-    first session the group effect has p = 0.0068.
+    first session the group effect has p = 0.0068. Dunnett's test then gives the same sessions 3, 4 and
+    6. The controls include rats shared with Fig 4B, whose latencies are close in the two files. Without
+    the 4 that are agonist rats there and have latencies the group effect has p = 0.0023, without all
+    7 p = 0.0124, and reading (a) holds in both.
+  - The variants without the shared rats take the latency rows to be in the order of the success rows,
+    as the files have no rat identifiers. Six of the seven rows support this, the closest Fig 4B latency
+    row being that of the same rat.
[... 57 more lines not kept]
```

```
Exit code 2
scripts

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
papers/keys.yaml:398:  10.1371/journal.pone.0124986: rioult-pedotti-2015
.
..
README.md
[... 6 more lines not kept]
```

**Agent**

Round 1 of the verification is answered, and no outcome changed: 21 claims reproduced and 5 blocked, and the verifier agreed with all 26. `entry.py all` gives 0 errors and the notebook runs from a clean environment in 26 s. The handover package is rebuilt; nothing is committed or pushed.

**Outcomes**
- **Now marked as assumed:** `fig5a-plc-agonist-rescues-ltp-d2` stays reproduced, but rests on treating all 11 unlabelled columns of its workbook as raclopride + agonist.
    - **For:** the workbook's caption ("N =11"), its deposited mean and SEM, and the paper's values all agree with 11.
    - **Against:** Dryad describes two groups. If only the last six columns were co-treated, the mean would be 178.58 and the claim partially reproduced. The notebook and record now say so.
- **Fig 2A success:** it still depends on controls shared with Fig 4B. It would be partially reproduced without the 5 shared agonist rats, and not reproduced without all 8 shared rats.

**New critical finding (14), not in the verifier's report**
- In 14 of 31 LTP recordings and 12 of 29 amplitude recordings, runs of responses repeat an earlier stretch of the same recording exactly.
- In 12 LTP recordings, at least 16 of the 20 responses behind the deposited value are copies.
- Leaving the copies out changes no outcome. Round 2 should review this finding with the other critical ones.

**Added or corrected**
- **Repeated session (B5):** Dunnett's tests without the repeated first session match the verifier's own figures.
- **Shared rats (B1):** every pair of experiments is compared, and only Figs 2A and 4B share rats. Latencies also match closely for six of the seven shared controls that have them. The Fig 2A latency claims hold without the shared rats.
- **Missing data (B7):** every sheet, table, caption and cached link is listed, and the blocked claims stay blocked.
- **Agonist-alone LTP (B3):** the time courses, the rival group and more evidence for the group's identity are shown.
- **Averaging windows (B4):** the last-10 results are in the conclusions. One docstring count is corrected (59 responses, not 60).
- **Findings:** the shared-controls finding, the two-group workbook finding and the LTP methods question are updated.

**Not done**
- The 13 raclopride + agonist amplitude recordings are not analysed as separate blocks of 7 and 6 (B6), because that claim is blocked.
- No question went to a reader, since the verifier found no misreading that changes a criterion. Which columns were co-treated, and why responses repeat, are recorded as questions for the paper's authors.

## End of run

29 turns, 8 minutes, $2.89 at API prices, result: success.
