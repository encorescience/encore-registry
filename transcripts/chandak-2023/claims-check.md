# chandak-2023 · claims-check · run 51905137223

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/chandak-2023.yaml $f; done; cat claims/chandak-2023.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md; ls . claims docs
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (59.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/70174f95-e1ec-401e-a8e7-b16716d5cb22/tool-results/b5cif8oog.txt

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
wc -l claims/chandak-2023.yaml; sed -n 1,330p claims/chandak-2023.yaml | cut -c1-2000 | head -c 28000
```

```
878 claims/chandak-2023.yaml
# Claims for Chandak & Raman (2023), Nature Communications, "Neural manifolds for odor-driven
# innate and acquired appetitive preferences", doi:10.1038/s41467-023-40443-2, on Figshare
# 22656154.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record (JATS text of PMC10404252: main text, Methods, legends), the
# Supplementary Information (Supplementary Figures 1 to 8, text and figure pages) and the peer
# review file, published with the paper, which holds the authors' replies. "Rebuttal Figure" below
# means a figure of the first round of replies in that file. The main-text figures were not
# supplied (no main PDF) and could not be opened. Where a claim uses a number printed only in a
# main figure, it is taken from the rebuttal version of that panel, and the criterion says so; the
# published panel may differ. The third supplement (Reporting Summary) has no extractable text and
# was not read.
#
# Code read. None. The Code availability statement puts the code inside the Figshare deposit
# itself, together with the data, and a reader does not open the deposit. The author should read
# that code. Where it settles a detail named as open below, protocol step 2 applies (Methods
# first, then the paper's code).
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 56500 claims/chandak-2023.yaml | tail -c +28001
```

```
der one reading; partially reproduced when each is only below the matching
    same-period R2.
- id: fig5b-on-conditioning
  statement: After ON-conditioning, locusts trained with hexanol or isoamyl acetate respond to the
    trained odorant in the unrewarded test, while those trained with benzaldehyde or citral do not.
  source: Results, Innate versus acquired appetitive preferences, paragraph 2; Figure 5b and 5c
  quote: We found that locusts trained with hexanol or isoamyl acetate as a conditioned stimulus
    robustly responded to the presentation of these odorants in the test trials. However, we found
    that locusts trained with citral and benzaldehyde showed no palp-opening response during the
    testing phase
  expected:
  - quantity: fraction of hexanol-trained locusts responding to hexanol
    value: 0.63
    tolerance: 0.063
  - quantity: fraction of isoamyl acetate-trained locusts responding to isoamyl acetate
    value: 0.63
    tolerance: 0.063
  - quantity: fraction of benzaldehyde-trained locusts responding to benzaldehyde
    value: 0
    tolerance: 0
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} p' docs/protocol.md | head -c 27000
```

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
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
awk 'length>0' paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'length>0' paper/*.txt | head -c 57500 | tail -c +29001
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'length>0' paper/*.txt | head -c 86000 | tail -c +57501
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "id: fig4b\|id: fig5b" claims/chandak-2023.yaml; sed -n '/id: fig4c/,/id: fig5b/p' claims/chandak-2023.yaml; echo =====; tail -60 claims/chandak-2023.yaml
```

```
305:- id: fig4b-on-regressor
342:- id: fig4bc-shuffled-control
431:- id: fig5b-on-conditioning
- id: fig4c-off-regressor
  statement: A regression on OFF activity also predicts palp-opening probability, less well than the
    ON-regressor (R2 = 0.489 against 0.726).
  source: Results, Predicting behavioral preferences, paragraph 2; Figure 4c; Supplementary Figure 2c
    legend
  quote: Both the regressors performed relatively well with the ON-regressor performance being better
    than the OFF-regressor
  expected:
    quantity: R2 of predicted against actual POR probability, OFF-regressor
    value: 0.489
    tolerance: 0.0489
  depends_on:
  - fig4b-on-regressor
  criterion: As fig4b-on-regressor, with the 4 s after odor termination as input, trained and tested
    on OFF activity, under the same readings. Reproduced when R2 is within tolerance and below the
    ON-regressor's under one reading; partially reproduced when only the order holds.
- id: fig4bc-shuffled-control
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
awk 'length>0' paper/*.txt | head -c 114000 | tail -c +86001
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'length>0' paper/*.txt | head -c 142000 | tail -c +114001; which pdftotext pdftoppm; python -c "import fitz;print(fitz.__doc__)"; python -c "import pypdf"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## \|^# \|^=\|^---\|supp[0-9]" paper/*.txt | cut -c1-150 | tail -90; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/*.txt; n=$(grep -n "^## Individual locust responses" $f | head -1 | cut -d: -f1); sed -n "$n,375p" $f | awk 'length>0' | sed 's/\\documentclass.*\\end{document}/[TEX]/' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 378,535p paper/*.txt | cut -c1-1500 | grep -v '^ *$' | tail -n +4
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-40443-2.supp1.pdf",
 "pages": "2-17"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1338,1810p paper/*.txt | grep -v '^ *$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install --target $TMPDIR/mu pymupdf 2>&1 | tail -2; mkdir -p $TMPDIR/img; cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import fitz
d=fitz.open(sys.argv[2]); print(len(d))
for p in sys.argv[4:]:
    p=int(p); d[p-1].get_pixmap(dpi=110).save(f"{sys.argv[3]}_{p}.png")
E
python -I $TMPDIR/r.py $TMPDIR/mu paper/*supp1.pdf $TMPDIR/img/s 4 6 8 10 12 14 16 17; ls $TMPDIR/img
```

**Agent calls Bash**

```bash
f=paper/*.txt; grep -n "Rebuttal Fig[a-z.]* [0-9]*:" $f; sed -n 440,515p $f | grep -v '^ *$' | cut -c1-300; sed -n 536,565p $f; sed -n 1740,1752p $f; grep -n "N_{\|Conditioning with hexanol\|hexanol *:" $f | cut -c1-200; sed 's/\\documentclass[^$]*\$\$[^$]*\$\$\\end{document}/[TEX]/g' $f | grep -A6 "During Hebbian learning"
```

**Agent calls Bash**

```bash
f=paper/*.txt; sed -n 663,1000p $f | grep -v '^ *$'
```

**Agent calls Bash**

```bash
f=paper/*.txt; sed -n 1000,1337p $f | grep -v '^ *$'
```

**Agent calls Bash**

```bash
f=paper/*.txt; sed -n 1811,2600p $f | grep -v '^ *$' | head -c 29000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/*.txt; sed -n 2255,2607p $f | grep -v '^ *$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -I $TMPDIR/r.py $TMPDIR/mu paper/*supp2.pdf $TMPDIR/img/r 14 17 18 20 33 34 50 59 60 2>/dev/null; ls $TMPDIR/img; cat tools/claims_check.py | head -80; ls claims; grep -n "^checks" -A25 claims/*.yaml | head -60; ls schemas 2>/dev/null
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_10.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_16.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python -I $TMPDIR/r.py $TMPDIR/mu paper/*supp1.pdf $TMPDIR/img/s 2 2>/dev/null; pip install --target $TMPDIR/sp scipy 2>&1 | tail -1; cat > $TMPDIR/c.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from scipy import stats
P=[(-.17,-.145),(-.15,.005),(-.14,-.243),(-.13,-.24),(-.08,-.165),(-.07,-.15),(-.04,-.04),(0,-.04),(.02,-.125),(.01,-.16),(.01,-.18),(.03,-.17),(.01,-.215),(.135,.13),(.15,.07),(.15,0),(.15,-.125),(.2,.06),(.36,-.015),(.41,.003),(.52,-.003),(.545,-.16)]
r=np.corrcoef(np.array(P).T)[0,1]; print("5a R",r,"R2",r*r,len(P))
for R in (.73,.85,.82,.55,.78,.78**.5):
  print(R,[(n,f"{2*stats.t.sf(R*np.sqrt((n-2)/(1-R*R)),n-2):.1e}") for n in (80,100,158,160)])
for R in (.93,.95,.89,.62,.08): print(R,[(n,f"{2*stats.t.sf(R*np.sqrt((n-2)/(1-R*R)),n-2):.1e}") for n in (100,160)])
E
python -I $TMPDIR/c.py $TMPDIR/sp
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/r_20.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/r_33.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/r_50.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/r_17.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/r_18.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_8.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s_2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pymupdf
d=pymupdf.open(sys.argv[2]); p=d[1]; r=p.rect
p.get_pixmap(dpi=260,clip=pymupdf.Rect(0,r.height*.1,r.width*1,r.height*.5)).save(sys.argv[3]+"_2a.png")
p.get_pixmap(dpi=260,clip=pymupdf.Rect(0,r.height*.45,r.width*1,r.height*.9)).save(sys.argv[3]+"_2b.png")
E
python -I $TMPDIR/z.py $TMPDIR/mu paper/*supp1.pdf $TMPDIR/img/z; cat schemas/claims.schema.json | head -150
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/z_2a.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

## Prompt

[Image: original 2210x1144, displayed at 2000x1035. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/z_2b.png"
}
```

Result: no output.

**Message**

[Image: original 2210x1287, displayed at 2000x1165. Multiply coordinates by 1.10 to map to original image.]

**Agent**

Supplementary Figure 1a's own counts also seem to conflict with the paper's "P > 0.1 for all odors". I'll check that and the class boundaries, then make the edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np
from scipy import stats
n="hex10 IAA hexanal hexanol 2oct 2hep hex.1 anis carv ethac guai garlic geran Msal euc bza neem chex apin oct3 cit lina".split()
m=[9,9,9,8,8,7,6,6,6,5,4,4,4,4,4,3,3,3,3,3,1,0]; f=[11,9,5,10,8,6,5,6,3,2,4,1,3,6,5,4,2,5,4,4,3,3]
T=np.add(m,f); print(T.sum()/572, np.median(T)/26)
b=lambda k:[1]*k+[0]*(13-k)
for i,o in enumerate(n):
  p=[stats.ttest_ind(b(m[i]),b(f[i]),equal_var=e).pvalue for e in(True,False)]
  c=[(round(stats.binom.sf(T[i]-1,26,q),3),round(stats.binom.cdf(T[i],26,q),3)) for q in (np.median(T)/26,T.sum()/572)]
  print(o,T[i],np.round(p,3),c)
E
python -I $TMPDIR/d.py $TMPDIR/sp
```

```
0.3811188811188811 0.3269230769230769
hex10 20 [0.372 0.373] [(np.float64(0.0), np.float64(1.0)), (np.float64(0.0), np.float64(1.0))]
IAA 18 [1. 1.] [(np.float64(0.0), np.float64(1.0)), (np.float64(0.001), np.float64(1.0))]
hexanal 14 [0.125 0.125] [(np.float64(0.021), np.float64(0.992)), (np.float64(0.075), np.float64(0.966))]
hexanol 18 [0.416 0.416] [(np.float64(0.0), np.float64(1.0)), (np.float64(0.001), np.float64(1.0))]
2oct 16 [1. 1.] [(np.float64(0.002), np.float64(0.999)), (np.float64(0.013), np.float64(0.996))]
2hep 13 [0.709 0.709] [(np.float64(0.05), np.float64(0.979)), (np.float64(0.148), np.float64(0.925))]
hex.1 11 [0.705 0.705] [(np.float64(0.2), np.float64(0.893)), (np.float64(0.4), np.float64(0.742))]
anis 12 [1. 1.] [(np.float64(0.107), np.float64(0.95)), (np.float64(0.258), np.float64(0.852))]
carv 9 [0.233 0.233] [(np.float64(0.49), np.float64(0.669)), (np.float64(0.711), np.float64(0.441))]
ethac 7 [0.199 0.2  ] [(np.float64(0.796), np.float64(0.346)), (np.float64(0.919), np.float64(0.166))]
guai 8 [1. 1.] [(np.float64(0.654), np.float64(0.51)), (np.float64(0.834), np.float64(0.289))]
garlic 5 [0.147 0.15 ] [(np.float64(0.959), np.float64(0.102)), (np.float64(0.989), np.float64(0.033))]
geran 7 [0.674 0.674] [(np.float64(0.796), np.float64(0.346)), (np.float64(0.919), np.float64(0.166))]
Msal 10 [0.44 0.44] [(np.float64(0.331), np.float64(0.8)), (np.float64(0.559), np.float64(0.6))]
euc 9 [0.695 0.695] [(np.float64(0.49), np.float64(0.669)), (np.float64(0.711), np.float64(0.441))]
bza 7 [0.674 0.674] [(np.float64(0.796), np.float64(0.346)), (np.float64(0.919), np.float64(0.166))]
neem 5 [0.635 0.635] [(np.float64(0.959), np.float64(0.102)), (np.float64(0.989), np.float64(0.033))]
chex 8 [0.416 0.416] [(np.float64(0.654), np.float64(0.51)), (np.float64(0.834), np.float64(0.289))]
apin 7 [0.674 0.674] [(np.float64(0.796), np.float64(0.346)), (np.float64(0.919), np.float64(0.166))]
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re,textwrap,yaml
P="claims/chandak-2023.yaml"; s=open(P).read()
def fill(t,ind=4,first=""):
    return textwrap.fill(t,100,initial_indent=first,subsequent_indent=" "*ind,break_on_hyphens=False,break_long_words=False)
def block(cid):
    i=s.index(f"- id: {cid}\n"); j=s.find("\n- id: ",i+1); return i,(j+1 if j>0 else len(s))
def field(cid,key,pairs):
    global s
    i,j=block(cid); b=s[i:j]
    m=re.search(rf"^  {key}: .*(?:\n    .*)*",b,re.M); t=" ".join(m[0].split())
    for a,c in pairs:
        assert t.count(a)==1,(cid,a,t.count(a)); t=t.replace(a,c)
    s=s[:i]+b[:m.start()]+fill(t,4,"  ")+b[m.end():]+s[j:]
# header
a="# - Supplementary Figure 8a. The legend"
assert s.count(a)==1
s=s.replace(a,"""# - Isoamyl acetate-ON group. Rebuttal Figure 14a gives n = 16, Supplementary Figure 8b n = 19.
# - Sex differences. The Results give P > 0.1 for all odorants, but the linalool counts drawn in
#   Supplementary Figure 1a (0 of 13 males, 3 of 13 females) give p = 0.07 in a two-sided t-test.
"""+a)
a="#   R = 0.73, p = 2.3*10-14.\n"; assert s.count(a)==1
s=s.replace(a,"""#   R = 0.73, p = 2.3*10-14. The legend's p fits 0.78 as R, not R2. The legend says 158 time points,
#   but the p-values of all four panels fit about 80, the 8 s shown at 10 Hz.
# - Supplementary Figure 5a. The second reply to Reviewer 1 (peer review file) says the axes are
#   vector norms, but the axes hold negative values. The points as drawn give R near 0.42 and R2
#   near 0.17, so the printed R2 = 0.42 looks like an R.
""")
field("fig1c-preference-classes","criterion",[("fit the mean. Readings","fit the mean, and so do the classes, computed from the counts of Supplementary Figure 1a. Readings")])
field("supp1a-no-sex-difference","criterion",[("The differences in counts","The counts drawn in Supplementary Figure 1a already give p = 0.07 for linalool (0 against 3 of 13; 0.08 with unequal variances), so a failure at linalool alone repeats the paper's own figure, and the notes should say so. The differences in counts")])
field("fig8ab-weights-similar","source",[("paragraph 3; Methods","paragraphs 3 and 5; Methods")])
field("fig9c-on-similarity","statement",[("and those of unappetitive odorants the reverse","and those of non-appetitive odorants tend to do the reverse")])
field("fig9c-on-similarity","criterion",[("negative for all four unappetitive ones, as in","negative for all four unappetitive ones and on average over the 17 non-appetitive ones, as in"),("(Rebuttal Figure 9c).","(Rebuttal Figure 9c), where several neutral odorants are positive."),("for the unappetitive group","for the non-appetitive group")])
field("supp5a-on-off-strength","source",[("Supplementary Figure 5a","Supplementary Figure 5a; second reply to Reviewer 1, comment 6 (peer review file)")])
field("supp5a-on-off-strength","criterion",[
("How a response in three components becomes one number is not said. The figure shows negative values, which excludes a vector length. Readings are (a) the mean over the three components and (b) the first component alone, each averaged over the 80 bins of the period.",
"The authors' second reply (comment 6) says how. The 80 points of a period are averaged to one three-component vector, and its norm is the response strength. The published figure shows negative values, which a norm cannot give, and its legend says only \"mean response\". Readings are (a) the norm, as the reply says, and, for the signed values drawn, (b) the mean over the three components and (c) the first component alone, each averaged over the 80 bins."),
("As the paper prints R2 for an R elsewhere (Supplementary Figure 8a), the correlation is reported beside its square. Reproduced when R2 is within tolerance with a positive slope under one reading.",
"The printed 0.42 has two readings, (i) R2, as labeled, and (ii) R, because the points as drawn give R near 0.42 and the paper prints R2 for an R elsewhere (Supplementary Figure 8a). Reproduced when R2 or R is within tolerance with a positive slope under one reading of the response; the notes say which. Partially reproduced when the slope is positive under (a) but no value is within tolerance.")])
field("fig10c-odor-ensembles","statement",[("benzaldehyde activates mainly ensemble 2 while still activating some neurons of ensemble 1","benzaldehyde and citral activate mainly ensemble 2 while still activating some neurons of ensemble 1")])
field("fig10c-odor-ensembles","source",[("paragraph 3; Figure 10c","paragraphs 2 and 3; Figure 10b and 10c")])
field("fig10c-odor-ensembles","criterion",[("respond to isoamyl acetate, more ensemble 1","respond to isoamyl acetate, more ensemble 2 than ensemble 1 neurons respond to citral, more ensemble 1")])
field("fig10de-hebbian-model","criterion",[("Three details are open.","Four details are open."),("The input is counts per bin or Hz.","The input is counts per bin or Hz. The output of a decoding neuron above its threshold is not defined; readings are its input itself (zero below threshold) and the excess of its input over the threshold.")])
field("supp8-por-follows-neural-similarity","criterion",[
("The bin is open too, (i) 100 ms as for Figure 7 or (ii) 50 ms, as is the smoothing of the curves. Reproduced when all four values are within tolerance under one bin;",
"The bin is not stated. The p-values printed in the four panels fit about 80 time points, which is 100 ms bins over 8 s, as for Figure 7, so (i) 100 ms is the main reading and (ii) 50 ms, nearer the legend's 158 time points, the other. The curves look smoothed and no smoothing is given, so they are run without and with the three-point moving average of the PCA (Methods). Reproduced when all four values are within tolerance under one of these;")])
field("fig7-pn-activity-predicts-por-dynamics","criterion",[("The benzaldehyde and citral test","The p-values printed beside these twelve run from 5.62e-52 to 3.01e-20. The benzaldehyde and citral test")])
ch=[
"Header. Three disagreements inside the paper added (isoamyl acetate-ON group size, linalool sex difference, axes and R2 of Supplementary Figure 5a), and the note on Supplementary Figure 8a extended (its p-values fit about 80 time points, not 158).",
"supp5a-on-off-strength. The criterion said the measure is not given and ruled out a vector length. The second reply to Reviewer 1 (comment 6) defines it as the norm of the mean three-component vector, so the norm is now the first reading; the two signed readings stay because the figure shows negative values. The points as drawn give R near 0.42, not R2, so R is named as a second reading of the printed value. Source extended and a partial outcome added.",
"supp8-por-follows-neural-similarity. The bin was left fully open; the printed p-values fit about 80 points (100 ms over 8 s), so 100 ms is now the main reading. The open smoothing now has named readings.",
"fig10c-odor-ensembles. Citral was left out of the statement and of the ensemble 2 test, although Results paragraphs 2 and 3 require both benzaldehyde and citral to activate mainly ensemble 2; added, with the source.",
"fig10de-hebbian-model. The output of a decoding neuron above threshold is not defined in the Methods and can change when DN1 exceeds DN2; named as a fourth open detail with two readings.",
"fig9c-on-similarity. The statement said unappetitive where the paper says non-appetitive; corrected, and the criterion now also tests the mean of the 17 non-appetitive odorants.",
"supp1a-no-sex-difference. Criterion kept; added that the counts in Supplementary Figure 1a give p = 0.07 for linalool, against the paper's P > 0.1 for all.",
"fig1c-preference-classes. Added that the class labels, not only the four indices, fit the mean and not the median (binomial test recomputed from the counts of Supplementary Figure 1a).",
"fig8ab-weights-similar. Source now includes paragraph 5, which states that about 50% of the neurons suffice.",
"fig7-pn-activity-predicts-por-dynamics. Added the range of the twelve printed p-values.",
"Checked without change. The values read from Supplementary Figures 1 to 8 and Rebuttal Figures 7, 8, 9 and 14 were compared with the rendered pages and agree.",
"Open. The main figures were not supplied, so values from Rebuttal Figure 14 and from the hidden table on page 33 of the peer review file (fig5b, fig6a, fig6b, fig6cd, fig7) may differ from the published Figures 6 and 7b.",
"Open. The paper's code is only inside the Figshare deposit and was not read. It may settle the regression settings (fig4b), the baseline for response classification (fig2d), the palp response window (fig5b) and the model details (fig10de).",
"Open. The paper gives no measure for several findings (trajectory overlap in fig3a, stable or weak weights in fig4d and fig4e, cluster purity in fig9ab, manifold overlap in supp6). The criteria say so, and outcomes on them rest on the measure chosen there.",
]
s=s.rstrip("\n")+"\nchecks:\n- date: 2026-12-26\n  kind: agent\n  model: claude-opus-5-6\n  ready: true\n  changes:\n"+"".join(fill(c,4,"  - ")+"\n" for c in ch)
open(P,"w").write(s)
d=yaml.safe_load(s); assert all(isinstance(c,str) for c in d["checks"][0]["changes"])
E
python $TMPDIR/e.py && python tools/claims_check.py claims/chandak-2023.yaml paper/*.txt; git status --short; grep -niE "—|–|\brather\b" claims/chandak-2023.yaml; git diff | head -330
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/chandak-2023.yaml: 37 claims, 37 quotes, 5 statistical values, 0 problems` (after the edits)

**Ready:** yes, `ready: true`. The check entry is at the end of the file. Nothing was committed, and I did not look at the dataset's data.

**Changes, by claim**
- **supp5a-on-off-strength:** the criterion ruled out a vector length and said the paper gives no measure. The authors' second reply defines the measure as the vector norm, so that is now the first reading.
  - The signed readings stay, because the figure shows negative values.
  - The points as drawn give R near 0.42 and R² near 0.17, so R is now a second reading of the printed "R² = 0.42". A partial outcome was added.
- **supp8-por-follows-neural-similarity:** the printed p-values fit about 80 time points, not the 158 in the legend. 100 ms bins are now the main reading, and the smoothing readings are named.
- **fig10c-odor-ensembles:** citral was missing from the statement and from the ensemble 2 test; both now include it.
- **fig10de-hebbian-model:** the decoding neurons' output above threshold is not defined in the paper. It is now named as open, with two readings.
- **fig9c-on-similarity:** the statement now says "non-appetitive", as the paper does. The criterion also tests the mean over all 17 non-appetitive odorants.
- **supp1a-no-sex-difference:** the test is unchanged. A note says the paper's own drawn counts give p = 0.07 for linalool, against its claim of P > 0.1 for all odorants.
- **fig1c-preference-classes:** a note says the odorant classes, like the printed indices, fit the mean and not the median.
- **fig8ab-weights-similar:** the source now includes Results paragraph 5.
- **fig7-pn-activity-predicts-por-dynamics:** the range of the printed p-values was added.
- **Header:** the paper's further disagreements with itself are listed.

I found no main finding without a claim, and no claim from outside this paper.

**Still open**
- **Main figures:** they were not supplied. The learning fractions (fig5b, fig6) and the fig7 correlations come from the peer review file and may differ from the published panels.
- **Code:** it is only inside the Figshare deposit, so it was not read. It may settle details of fig2d, fig4b, fig5b and fig10de.
- **No measure in the paper:** this affects trajectory overlap (fig3a), weight stability (fig4d, fig4e), cluster purity (fig9ab) and manifold overlap (supp6). Outcomes there rest on the measures chosen in the criteria.

## End of run

45 turns, 3 minutes, $2.27 at API prices, result: success.
