# wright-2025 · claims-check · run 51794480493

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt claims/wright-2025.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/wright-2025.yaml $t; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/wright-2025.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Wright, Weible, Estes and Wehr (2025), "Ketamine does not rescue plaque load or gap
2	# detection in the 5XFAD mouse model of Alzheimer's disease", Front. Aging Neurosci. 17:1505908,
3	# doi:10.3389/fnagi.2025.1505908, tested on DANDI:002037 (histology) and DANDI:002175 (behavior).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record (published 3 February 2025), paper/10.3389-fnagi.2025.1505908.txt,
8	# with main text, Methods, legends and Tables 1 to 5. Pages 4 to 11 of the PDF were opened to read the
9	# figures and tables. The paper mentions no supplement. It links no analysis code, so none was read,
10	# and its data availability statement names no archive.
11	#
12	# Seen of the datasets: title and description on the archive only. 002037 is described as raw
13	# fluorescence images from 24 5XFAD mice (acute 6 ketamine and 4 saline, chronic 7 and 7), 002175 as
14	# startle sessions of 5XFAD and wild-type mice, both protocols. Both say that counts may differ from
15	# the paper's because of mice excluded for Pde6b genotype. 002037 does not mention plaque counts,
16	# plaque outlines or wild-type sections; 002175 gives 30 kHz for the piezo signal, the paper 10 kHz.
17	#
18	# Data the paper used. 5XFAD heterozygotes (27) and wild-type (WT) littermates (35), both sexes.
19	#   Acute protocol: WT-Ket 7, WT-Sal 9, 5XFAD-Ket 7, 5XFAD-Sal 6 (Figure 3). One injection of ketamine
20	#   (Ket, 10 mg/kg i.p.) or saline (Sal) after the baseline session at p119; sessions at p120, 121,
[... 969 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6a3a6ae-77a3-4c52-908b-a315dff57b57/tool-results/bbcj29d58.txt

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
cat paper/10.3389-fnagi.2025.1505908.txt | head -620; ls paper | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 620,1130p paper/10.3389-fnagi.2025.1505908.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1130,1250p paper/10.3389-fnagi.2025.1505908.txt; awk '/Reader/{f=1} f' docs/protocol.md | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1155,1290p paper/10.3389-fnagi.2025.1505908.txt; grep -n '^#' docs/protocol.md
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1} f' docs/protocol.md | head -c 15000
```

Result: not kept, because it reads the paper's text.

```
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
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1} f' docs/protocol.md | head -c 26000 | tail -c 11000; grep -ln '^checks:' claims/*.yaml | head -3; python -c "import fitz; print('fitz')"; which pdftoppm; python -c "import scipy; print('scipy')"
```

```
Exit code 1
hem under `inputs`, as for any
     other claim. If it cannot be tested here, block it for the reason that
     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
     never `data_missing`. Data the paper names but that are not public
     anywhere stay `data: dataset`, blocked with `data_missing`.
   - The notes of a `with_inputs` claim say which side a difference comes
     from as far as the outputs show: whether the dataset's measures match
     the paper's per-cell values where those are published, and whether the
     outside labels match the paper's counts.
5. Decide now which claims are blocked, and why; a block that depends on a
   selection (too few units under the claim's own rule) is decided once the
   selection is made. Give the main reason under
   `blocked_by` and any others in the notes:
   - `data_missing`: something the claim needs is not in the dataset and
     not public anywhere else, or for an outside input, not public. When the
     paper deposited it in another public archive, the claim is
     `data: elsewhere` instead (step 4).
   - `metadata_insufficient`: the data are there but cannot be interpreted or
     linked, for lack of a description, label, identifier or mapping.
[... 147 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnagi.2025.1505908.pdf",
 "pages": "4-11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -h -A14 '^checks:' claims/adams-2017.yaml claims/aimon-2019.yaml; ls papers/datasets | grep wright; cat papers/datasets/wright-2025.yaml; grep -n 'absence\|expected\|checks' tools/claims_check.py | head -30; python -c "import numpy" ; python --version
```

```
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
--
checks:
- date: 2026-12-08
  kind: agent
 
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
which mutool gs convert magick chromium google-chrome firefox pdftocairo uv pip node; grep -in 'supplement\|github\|code avail' paper/*.txt | head; mkdir -p $TMPDIR/v && timeout 120 pip install -q --target $TMPDIR/v pymupdf 2>&1 | tail -3; ls $TMPDIR/v
```

Result: not kept, because it reads the paper's text.

**Agent**

The statistics I compared match the printed tables so far. I'm rendering the figures next, to check the statements that rest on reading them.

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import sys
sys.path.insert(0, sys.argv[1])
import fitz
d=fitz.open(sys.argv[2]); o=sys.argv[3]
for p in (4,7,8,9,10):
    pg=d[p-1]; r=pg.rect
    rs=[(i.get('xref'),i['bbox']) for i in pg.get_image_info(xrefs=True)]
    print(p,r,rs)
    pg.get_pixmap(dpi=170).save(f"{o}/p{p}.png")
E
python -I $TMPDIR/r.py $TMPDIR/v paper/10.3389-fnagi.2025.1505908.pdf $TMPDIR; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/r2.py <<'E'
import sys
sys.path.insert(0, sys.argv[1])
import pymupdf as fitz
d=fitz.open(sys.argv[2]); o=sys.argv[3]
for n,p,b in (("f1",4,(127,96,468,416)),("f2",7,(85,250,511,485)),("f3",8,(56,96,284,295)),("f4",8,(311,96,539,561)),("f5",9,(56,96,284,229)),("f6",10,(85,96,511,466))):
    d[p-1].get_pixmap(clip=fitz.Rect(*b),dpi=300).save(f"{o}/{n}.png")
E
python -I $TMPDIR/r2.py $TMPDIR/v paper/10.3389-fnagi.2025.1505908.pdf $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f6.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
sed -i 's/(85,250,511,485)/(310,96,511,360)/' $TMPDIR/r2.py; python -I $TMPDIR/r2.py $TMPDIR/v paper/10.3389-fnagi.2025.1505908.pdf $TMPDIR
cat > $TMPDIR/a.py <<'E'
import sys; from math import *
from statistics import NormalDist as N
z=lambda p:-N().inv_cdf(p/2)
def tp(t,df):
    # two-sided t p by integration
    c=gamma((df+1)/2)/(sqrt(df*pi)*gamma(df/2)); n=20000; h=t/n
    s=sum((1 if i in(0,n) else 4 if i%2 else 2)*c*(1+(i*h)**2/df)**(-(df+1)/2) for i in range(n+1))*h/3
    return 1-2*s
for r2,p in [(.53,.005),(.49,.01),(.45,.02),(.44,.02),(.40,.02),(.49,.009),(.43,.02),(.35,.04),(.45,.01),(.46,.01)]:
    print(r2,p,[round(tp(sqrt(r2*(n-2)/(1-r2)),n-2),4) for n in(12,13)])
print([round(tp(sqrt(r*12/(1-r)),12),4) for r in(.30,.35,.25)])
print("MW Z2/N", [(p,n,round(z(p)**2/n,3)) for p,n in [(.003,70),(.03,95),(.002,165),(.01,95),(.1,70),(.07,95),(.0004,58),(.08,58),(.05,58),(.03,62),(.04,14),(.007,12),(.007,13),(.34,13),(.42,13),(.17,14),(.73,14),(.3,14),(.35,14)]])
print("SR", [(p,n,round(z(p)/sqrt(n),2)) for p,n in [(.61,7),(.11,9),(.74,7),(.25,6),(.5,7),(.86,9),(.92,6),(.87,7),(.31,9),(.61,7),(.02,7),(.03,9),(.13,7)]])
print("p for eta2 .18", [(n,round(2*(1-N().cdf(sqrt(.18*n))),3)) for n in(14,15)])
for e in(.05,.08): print(e,1.96**2/e,(1.96+.8416)**2/e)
E
python $TMPDIR/a.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/wright-2025.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# Data the paper used. 5XFAD heterozygotes (27) and wild-type (WT) littermates (35), both sexes.
""","""# Data the paper used. 5XFAD heterozygotes (27) and wild-type (WT) littermates (35), both sexes
#   (Methods, Mice): 5XFAD 7 female and 6 male acute, 6 female and 8 male chronic; WT 9 female and 7
#   male acute, 8 female and 11 male chronic.
""")
r("""1 acclimation + 1 baseline + 7 + 7. Baseline is the p45 session.
""","""1 acclimation + 1 baseline + 7 + 7. Baseline is the p45 session.
#   If the data hold more baseline days before the first injection, their mean is shown as a variant.
""")
r("by eye, near the average over all layers in Figures 2B and 4A (4 to 5%) and below the\n","by eye, near the average over all layers in Figures 2B and 4A (3.5 to 5%) and below the\n")
r("""have p < 0.05, the WT mean rises""","""have p < 0.05, the WT mean rises""") if False else None
r("""    and C1.
- id: fig1b-saline-startle-decline""","""    and C1. The paper names no test for the absence of an increase in 5XFAD mice, so the change of the
    5XFAD mean from p45 to p150 is given, and a rise is stated in the notes.
- id: fig1b-saline-startle-decline""")
r("""    reduction. Readings are (a) the mean at p150 is below that at p45, and (b) the means also never
    rise by more than 1 SE from one age to the next. Reproduced when 5XFAD-Sal shows the reduction
    and the 5XFAD-Ket mean at p150 is not below its p45 mean. Each mouse's change from p45 to p150
    are shown.
""","""    reduction. Readings are (a) the mean at p150 is below that at p45, and (b) the means at p120 and
    p150 are both below each of the means at p45, p60 and p90, the pattern drawn in Figure 1B.
    Reproduced when 5XFAD-Sal shows the reduction and the 5XFAD-Ket mean at p150 is not below its p45
    mean. Each mouse's change from p45 to p150 is shown.
""")
r("""  source: Results, Effects of chronic ketamine on plaque load; Figure 2D; Table 2, Mean plaque size,
    PRNc
""","""  source: Figure 2 legend and Figure 2D; Results, Effects of chronic ketamine on plaque load; Table 2,
    Mean plaque size, PRNc
""")
r("""    one treatment only. Readings T1 and T2,""","""    one treatment only. That the rise is seen in all four groups is from Figure 3C and Results, Protocol
    effects on behavior ("seen for all acute groups in Figure 3C"). Readings T1 and T2,""")
r("""    reading, with the effect size measured from the data. Every combination is shown.
""","""    reading, with the effect size measured from the data. Every combination is shown. With the printed
    eta2 and N = Z^2/eta2, the readings give about 77 (a, c), 48 (b, c), 157 (a, d) and 98 (b, d) mice,
    none within tolerance of 62, so the paper's calculation is not recovered by any of them. A miss
    under every reading therefore does not by itself speak against the data, and the author decides
    whether the claim is methods_underspecified.
""")
r("""    common choice that is not the paper's. Reproduced""","""    common choice that is not the paper's; the Results call the 32 ms group test of Table 3 a trend at
    p = 0.22, so the paper's own use is wider. By eye, Figure 5B shows the two genotypes level at 4 ms
    and apart at 32 and 256 ms, so (a) is the reading the figure supports least. Reproduced""")
r("""    number of mice is given, as the printed p and r2 fit 12 mice for some pairs and 13 for others.
""","""    number of mice is given, as the printed p and r2 fit 12 mice for some pairs and 13 for others,
    while each panel of Figure 6B shows 13 points by eye.
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, data. Added the number of females and males per genotype and protocol (Methods, Mice), which the treatment by sex tests need.
  - Header C. The Methods say baseline was collected on seven days, against Figure 1A and the Results. The p45 session is kept as baseline, and the mean of further pre-injection days, if the data hold them, is now a variant.
  - Header R. The average coverage over all layers in Figures 2B and 4A was given as 4 to 5%; read again by eye it is about 3.5 to 5%. The support for R3 stands.
  - table1-startle-genotype-age-interaction. The criterion lets the 5XFAD mean rise by less than the WT mean, while the paper says the increase was absent in 5XFAD. The 5XFAD change is now to be given and any rise stated.
  - fig1b-saline-startle-decline. Reading (b) allowed rises of up to 1 SE, a threshold that is nowhere in the paper. It now uses the pattern of Figure 1B, with p120 and p150 below the three earlier ages. Grammar of the last sentence corrected.
  - fig2d-chronic-larger-plaques-prnc. The quote is from the Figure 2 legend, which the source did not name; added.
  - fig3c-acute-4ms-improves. The requirement that the mean rises in all four groups had no citation; added (Results, Protocol effects on behavior, and Figure 3C).
  - acute-plaque-power-analysis. Added that the named readings, applied to the printed eta2, give 48 to 157 mice and none is within tolerance of 62, so that a miss is not read as a fault of the data.
  - fig5bc-genotype-trend-acute-only. Added that the paper calls p = 0.22 a trend elsewhere, and that Figure 5B shows no genotype difference at 4 ms, which bears on reading (a).
  - fig6b-acute-actx-correlation. Added that Figure 6B shows 13 points per panel by eye, beside the arithmetic that fits 12 mice for some pairs.
  - Unsettled. The method, power and alpha of the power analysis are not in the paper.
  - Unsettled. The test behind "no effect on the strength of these correlations" is not in the paper (ketamine-no-effect-on-correlations).
  - Unsettled. The gap duration, test and p-value of the genotype trend at p120 are not in the paper (fig5bc-genotype-trend-acute-only).
  - Unsettled. The units of the Table 1 and Table 3 tests are inferred from printed p and eta2, not stated. The arithmetic was repeated for a sample of the rows and agrees with N = 165, 95 and 70 (chronic) and 58 (acute).
  - Unsettled. Figure 5A prints n = 8 for chronic 5XFAD-Sal, against 7 in Figures 1 and 2 and 14 chronic 5XFAD mice in the Methods.
  - Not given claims of their own. The sparse plaques in superficial ACtx layers, which the paper presents as agreeing with earlier work, and the description of the 5XFAD-Ket startle trajectory against WT (Results, chronic paragraph 1), for which it reports no test.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py; python tools/claims_check.py claims/wright-2025.yaml paper/*.txt; git status --short; git diff --stat; grep -n '—\|rather' claims/wright-2025.yaml; awk 'length>100' claims/wright-2025.yaml | grep -v '^  - ' ; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/wright-2025.yaml'));print([type(c).__name__ for c in d['checks'][0]['changes']])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/wright-2025.yaml` is ready for an attempt, and I recorded the check with `ready: true`. No statement, statistic, expected value or claim id needed changing.

**Checker (after my edits):** `claims/wright-2025.yaml: 34 claims, 34 quotes, 85 statistical values, 0 problems`

I compared the recorded statistics with Tables 1 to 5 and checked the figure-based statements against images of Figures 1 to 6. I also repeated the file's arithmetic on a sample of rows, and it holds.

**Changes, by claim**
- **Header, data:** added the number of females and males per genotype and protocol, which the treatment by sex tests need.
- **Header C:** the Methods say baseline ran seven days, but Figure 1A and the Results show one p45 session. The p45 session stays as baseline, and a mean over any further baseline days is now a variant.
- **Header R:** average coverage over all cortical layers corrected from "4 to 5%" to "3.5 to 5%", read by eye.
- **`table1-startle-genotype-age-interaction`:** the change in the 5XFAD mean must now be reported, because the paper says the increase was absent in those mice.
- **`fig1b-saline-startle-decline`:** removed a "1 SE" allowance that is not in the paper. The reading now follows the pattern in Figure 1B.
- **`fig2d-chronic-larger-plaques-prnc`:** the source now names the Figure 2 legend, where the quote is.
- **`fig3c-acute-4ms-improves`:** added the missing citation for a rise in all four groups.
- **`acute-plaque-power-analysis`:** with the paper's own effect sizes, the readings give about 48 to 157 mice, and none is within tolerance of 62. The criterion now says a miss does not by itself count against the data.
- **`fig5bc-genotype-trend-acute-only`:** noted that the paper calls p = 0.22 a trend elsewhere, and that Figure 5B shows no genotype difference at 4 ms.
- **`fig6b-acute-actx-correlation`:** noted that each panel shows 13 points, while some printed p-values fit 12 mice.

**Still open (the paper does not settle these)**
- The method, power and alpha of the power analysis.
- The test behind "no effect on the strength of these correlations".
- The gap duration, test and p-value for the p120 genotype trend.
- The units of the Table 1 and Table 3 tests, which are inferred from the printed p-values and effect sizes.
- The number of chronic 5XFAD saline mice, printed as 8 in Figure 5A and 7 in Figures 1 and 2.

**Coverage:** every main finding has a claim, and all claims come from this paper. Two minor descriptions have none: sparse plaques in the superficial cortical layers, and the 5XFAD ketamine startle trajectory against WT. Both are noted under `checks`.

Nothing was committed or pushed.

## End of run

24 turns, 3 minutes, $1.27 at API prices, result: success.
