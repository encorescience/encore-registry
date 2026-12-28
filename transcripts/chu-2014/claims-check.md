# chu-2014 · claims-check · run 50977222962

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/chu-2014.yaml; python tools/claims_check.py claims/chu-2014.yaml paper/*.txt; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/chu-2014.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
2	# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
3	# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
8	# header calls it the version of record; its pages are the publisher's "article in press" proof
9	# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
10	# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
11	# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
12	# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
13	# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
14	# so. No figure was seen: the PDF could not be rendered in this run (no poppler; Chromium gave blank
15	# pages). Figure claims rest on the legends, the Results and the text extracted from the figures.
16	# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
17	# is meant to hold; no claim or criterion comes from it.
18	# Code: the paper links none. It names only the deposit at http://crcns.org/.
19	# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
20	# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
[... 1254 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; F=10.1016-j.visres.2014.01.008.txt; grep -v -E '^\s*[0-9]*\s*$' $F > $TMPDIR/p.txt; wc $TMPDIR/p.txt; which pdftoppm mutool; python -c "import fitz" ; python -c "import pypdf"; python -c "import pypdfium2"
```

```
Exit code 1
  2525  16979 110280 /tmp/claude-1001/p.txt
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
```

**Agent calls Bash**

```bash
cd paper; grep -v -E '^\s*[0-9]*\s*$' 10.1016-j.visres.2014.01.008.txt | head -c 29000
```

```
DOI: 10.1016/j.visres.2014.01.008
Version: version of record
Source: PDF supplied by a person
Stored: 2026-12-20
Extracted: PyMuPDF, dehyphenated, NFKC
------------------------------------------------------------------------
=== page 1 ===
Tuning dissimilarity explains short distance decline of spontaneous
spike correlation in macaque V1 q
Cheng C. Chu a
Q1
, Ping F. Chien a, Chou P. Hung a,b,⇑
a Institute of Neuroscience and Brain Research Center, National Yang-Ming Univ., Taipei 112, Taiwan
b Dept. of Neuroscience, Georgetown University, 3970 Reservoir Rd. NW, NRB EP-04, Washington, DC 20007, United States
Q2
1 3
a r t i c l e
i n f o
Article history:
Received 4 October 2013
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -v -E '^\s*[0-9]*\s*$' 10.1016-j.visres.2014.01.008.txt | tail -c +29001 | head -c 29000
```

```
/bin/bash: line 1: cd: paper: No such file or directory
es pixel covariation patterns pre
ceding each spike.
Spike-triggered analysis estimates the low dimensional linear
subspace of the full stimulus space (Chichilnisky, 2001; de Ruyter
van Steveninck & Bialek, 1988; Paninski, 2003; Schwartz et al.,
2006) and is similar to the Wiener/Volterra approach to determine
the firing rate function of a neuron (Korenberg, Sakai, & Naka,
1989). Each spike provides a reference point for its preceding stim
ulus frames. We averaged all the spike-triggered stimulus frames
in a defined temporal window preceding the spike across the entire
stimulus space (spike triggered average, STA) as follows,
STA 1⁄4 1
N
X
N
i1⁄41
Si
where N is the total number of spikes recorded, and Si is the stim
ulus preceding the ith spike. We used a spike-triggered analysis
[... 632 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -v -E '^\s*[0-9]*\s*$' 10.1016-j.visres.2014.01.008.txt | tail -c +58001 | head -c 29000
```

```
/bin/bash: line 1: cd: paper: No such file or directory
nce based on signal detec
tion theory. We plotted the receiver operating characteristic
(ROC) curve for each monkey based on the binary correlation sig
nificance and predicted correlation probability (Figs. 9B and D).
The area under the curve (AUC) was significantly higher than
chance (M1: 0.69 and 0.70 for cell- and pair-wise cross-validation,
respectively; M2: 0.63 and 0.65, resp.; p < 10�5 in all cases, z-test
vs. chance 0.5). It was also significantly higher than expected from
columnar or layer-specific organization, based on vertical (within
penetration) and horizontal (within-row) shuffling (M1: 0.57 and
0.53 for vertical and horizontal, resp.; M2: 0.54 and 0.52, resp.;
p < 10�10 in all cases, based on n = 20 cell-wise cross-validations,
two-tailed t-test).
OD similarity
OD
STRF
SF/
phase/
Orient.
[... 836 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; grep -v -E '^\s*[0-9]*\s*$' paper/10.1016-j.visres.2014.01.008.txt | tail -c +86900 | head -c 11500; which gs pdftocairo qpdf convert; python -c "import PIL;print('pil')"; pip list 2>/dev/null | grep -i -E "pdf|fitz|yaml"; grep -l "^checks" claims/*.yaml | head -3; grep -A25 "^checks" claims/adams-2017.yaml | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.visres.2014.01.008.pdf",
 "pages": "13-16"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls requirements* tools | head -60; python -m venv $TMPDIR/v && timeout 200 $TMPDIR/v/bin/pip install -q pymupdf 2>&1 | tail -3; mkdir -p $TMPDIR/img; cat > $TMPDIR/r.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]); print(len(d))
for i in range(len(d)): d[i].get_pixmap(dpi=130).save(f"{sys.argv[2]}/p{i+1}.png")
E
$TMPDIR/v/bin/python $TMPDIR/r.py paper/*.pdf $TMPDIR/img; echo $TMPDIR; ls $TMPDIR/img
```

Result: not kept, because it reads the paper's text.

**Agent**

Rendering works, so I can see the figures the first reader could not.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p17.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1]); o=sys.argv[2]
def z(n,p,x0,y0,x1,y1,dpi=300):
    s=72/130
    d[p-1].get_pixmap(dpi=dpi,clip=pymupdf.Rect(x0*s,y0*s,x1*s,y1*s)).save(f"{o}/{n}.png")
z("f1",3,500,110,920,680,280)
z("f8",13,110,545,990,1145,240)
z("f6",12,250,500,990,950,260)
z("f10",15,250,800,860,1310,260)
z("f11",16,200,680,740,950,330)
z("f2",4,100,100,1000,800,150)
z("f3",8,100,100,1000,900,150)
E
$TMPDIR/v/bin/python -I $TMPDIR/z.py paper/*.pdf $TMPDIR/img
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f8.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1]); o=sys.argv[2]; s=72/130
def pix(p,x0,y0,x1,y1,dpi): return d[p-1].get_pixmap(dpi=dpi,clip=pymupdf.Rect(x0*s,y0*s,x1*s,y1*s))
P=d[14].get_pixmap(dpi=520)  # 4x of 130dpi
g=lambda x,y:P.pixel(int(x*4),int(y*4))[:3]
for nm,x0,x1,cx,cy0,cy1 in (("M1",341,475.5,492,844,978),("M2",640,774.5,791,844,978)):
    bar=[(1-2*i/400,g(cx,cy0+1+(cy1-cy0-2)*i/400)) for i in range(401)]
    w=(x1-x0)/5; n=["OD","SF","STRF","Col","Hd"]
    for i in range(5):
        for j in range(i+1,5):
            c=g(x0+w*(j+.5),844+(978-844)/5*(i+.5))
            v=min(bar,key=lambda b:sum((a-q)**2 for a,q in zip(b[1],c)))
            print(nm,n[i],n[j],c,round(v[0],2))
pix(7,60,80,1020,1000,150).save(o+"/p7z.png")
pix(11,320,140,820,1060,260).save(o+"/f5.png")
pix(8,150,300,950,1300,130).save(o+"/f3g.png")
import math
def r(a):
    x=[.2*i for i in range(8)];mx=sum(x)/8;my=sum(a)/8
    sxy=sum((p-mx)*(q-my) for p,q in zip(x,a));q=sxy/math.sqrt(sum((p-mx)**2 for p in x)*sum((b-my)**2 for b in a));return q,q*math.sqrt(6/(1-q*q))
print(r([18.8,23.5,20.3,15.6,12.5,12.3,7.8,7.8]),r([70,67.5,62.5,60,57.5,57.6,57.5,55]),"t crit .001 two-tailed df6 = 5.959; R=",5.959/math.sqrt(5.959**2+6))
E
$TMPDIR/v/bin/python -I $TMPDIR/c.py paper/*.pdf $TMPDIR/img
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7z.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f5.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f3g.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re,textwrap
F="claims/chu-2014.yaml"; t=open(F).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
def field(cid,name,text):
    global t
    assert ": " not in text and " #" not in text,(cid,text)
    m=re.search(rf"^- id: {re.escape(cid)}\n(?:  .*\n)+",t,re.M); b=m.group(0)
    new="\n".join(textwrap.wrap(f"{name}: {text}",96,initial_indent="  ",subsequent_indent="    ",break_on_hyphens=False,break_long_words=False))+"\n"
    b2,n=re.subn(rf"^  {name}: .*\n(?:    .*\n)*",lambda _:new,b,flags=re.M); assert n==1,cid
    t=t[:m.start()]+b2+t[m.end():]
def crit(cid): 
    m=re.search(rf"^- id: {re.escape(cid)}\n(?:  .*\n)+",t,re.M).group(0)
    return " ".join(re.search(r"^  criterion: (.*\n(?:    .*\n)*)",m,re.M).group(1).split())
def sub(cid,a,b):
    c=crit(cid); assert c.count(a)==1,(cid,a,c); field(cid,"criterion",c.replace(a,b))
rep("""# so. No figure was seen: the PDF could not be rendered in this run (no poppler; Chromium gave blank
# pages). Figure claims rest on the legends, the Results and the text extracted from the figures.
""","""# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
""")
field("fig1de-od-depth","criterion","The OD index of 2.4.4 (negative is contralateral) per unit, by contact depth, per monkey. No test is given. The measure is the median, the line in the boxes of Figure 1D and 1E. The depth 0.2 mm is left out of the comparison of depths, since its box in the figure is collapsed to almost a point in both monkeys (as from one or a few units) and has the lowest median there (about -0.6 in M1 and -0.4 in M2), which the paper passes over; the result with it is shown. Reproduced when, in both monkeys, the median OD index over all units is below 0 and the depth from 0.4 to 1.6 mm with the lowest median is 1.0 or 1.2 mm (in the figure 1.2 mm in M1 and 1.0 mm in M2); partially reproduced when this holds in one monkey, or when the overall bias holds in both and the depth in neither.")
sub("fig2g-3g-4h-unimodal-similarities","The histogram bins are not given; a standard choice is stated by the author and shown with a second width.","The bins drawn in Figures 2G, 3G and 4H are 0.1 wide from -1 to 1 and are used; a second width is shown.")
field("fig5-similarity-declines-with-distance","criterion","x1 to x4 against x5 of the standard method, per monkey (O1). The paper shows boxplots (Figure 5), says \"on average\" and names no test. The measure is the median similarity at each of the 8 distances, as drawn in Figure 5, and the slope of a straight line through the 8 medians, a standard summary the paper does not name. Reproduced when, in both monkeys, the slope is negative for x2, x3 and x4 and closer to 0 for x1 than for any of them; partially reproduced when this holds in one monkey, or for two of the three tunings in both. The Pearson correlation over pairs is reported and not judged, because the paper's own Figure 10B shows it near 0 in M2 for SF/phase/orientation (about 0.03) and color (about -0.03), and no closer to 0 for OD (about -0.08; values read from the color scale).")
sub("fig6hi-raw-peak-declines","The r and p are text in the figure, which was not seen; the first printed is given to M1, which the p-values support (404 and 778 pairs).","The r and p are printed in the panels, H for M1 and I for M2.")
c=crit("fig6jk-cp-declines"); i=c.index("Reproduced when")
field("fig6jk-cp-declines","criterion",c[:i]+"Reproduced when both monkeys have R within tolerance; partially reproduced when R is negative with p < 0.05 in both. The p-value is reported beside the paper's p < 0.001 and does not decide, because with 8 points p < 0.001 needs an R beyond -0.925, so an R of -0.9 as printed would fail it (p = 0.002).")
sub("fig6lm-cs-weak-decline","(Section 2.4.8 fits its log; the figure's axis labels run 0.0002, 0.001, 0.01, 0.02, which suggests a log axis)","(Section 2.4.8 fits its log, and the axis of Figure 6L and 6M is logarithmic)")
sub("fig8-od-pair-types","are not in the text or legend and may be read from the axes of Figure 8, not seen here. Readings are (a) the bins of the figure's axes and (b), an assumption for want of any stated limit, three equal parts of the OD index range from -1 to 1.","are not given anywhere. Figure 8 plots a 10 by 10 grid of OD index bins, 0.2 wide from -1 to 1, with the words Contra, Binoc and Ipsi set under the axis and no limits drawn. The three classes are, as an assumption, three equal parts of the range from -1 to 1; a second split on the figure's bins (contralateral below -0.4, ipsilateral above 0.4) is also run, and the 10 by 10 grid is shown. CS is averaged on the log scale, as the color scale of Figure 8K to 8O is log10 (-3.5 to -2), and the untransformed mean is a variant.")
sub("fig8-color-pairs","The limit between color and gray cells is not given; the readings are (a) the bins of the axes of Figure 8, not seen here, and (b), an assumption, the sign of the ratio (which response is larger).","The limit between color and gray cells is not given; Figure 8 plots a 10 by 10 grid of the ratio from -1 (Gray) to 1 (Color) with no limit drawn. The sign of the ratio (which response is larger) is used as an assumption, and the grid is shown.")
c=crit("fig8-depth"); i=c.index("Reproduced when")
field("fig8-depth","criterion",c[:i]+"CS is averaged on the log scale of Figure 8O. \"Particularly near layer 4\" has no measure; it is judged, as an assumption, on pairs of cells at the same depth, for the number of significant pairs and mean CS, the value at 1.0 or 1.2 mm against the mean over the other depths. CP is left out of that part and its depth profile reported, because Figure 8J shows the highest CP at the most superficial depths (0.2 to 0.4 mm), not near layer 4. Reproduced when CP, mean CS and the number of significant pairs per depth bin are all higher for similar depths, and the number and mean CS at 1.0 or 1.2 mm are above that mean; partially reproduced when only the first part holds. Monkeys are shown apart and pooled, as the paper does not say which is plotted.")
field("strf-sta-beats-energy","statement","For the STRF factor, STA-to-STA similarity alone predicts spike correlation better than measures that combine STA and STC, such as receptive field energy (1.5% in M1 and 2.3% in M2).")
sub("table1-single-factor-betas","The minus signs are garbled in the text and are taken from Results 3.5.3 (\"i.e. negative beta coefficients\").","The minus signs are garbled in the text and were read from the table in the PDF.")
sub("fig11ef-tunings-add","The figure was not seen; its extracted labels hold, per panel, six marks of significance (at least \"**\", p < 0.01) and four \"n.s.\", which with OD and distance not significant leaves the three tunings significant for CP and CS.","The marks in Figure 11E and 11F are the same in both monkeys, \"**\" (p < 0.01) for SF/phase/orientation in CP, \"***\" (p < 0.001) for the other five, and \"n.s.\" for OD and distance.")
sub("fig11ad-order-of-factors","The sign before \"3 factors\" is garbled in the text; the readings are three or more, and about three.","The legend says \"after ~3 factors are included\" (read from the PDF); this is taken as three or more, and the result for two or more is shown.")
sub("fig10ab-factor-correlations","The figure shows R as color and gives no numbers or test.","The figure shows R as color and gives no numbers or test; read from the color scale, R is about 0.09 to 0.2 between tunings, about -0.5 between STRF and distance, and within 0.08 of 0 for OD.")
rep("""  - about: sum of single-factor models against combined model, CP and CS, both monkeys
    test: unpaired t-test
    p: 0.01
    p_relation: <
    n: 20 repeats
""","""  - about: sum of single-factor models against combined model, CP, both monkeys
    test: unpaired t-test
    p: 0.01
    p_relation: <
    n: 20 repeats
  - about: sum of single-factor models against combined model, CS, both monkeys
    test: unpaired t-test
    p: 0.001
    p_relation: <
    n: 20 repeats
""")
field("fig10cd-reduced-additivity","criterion","Sum of the five single-factor EVs against the EV of the five-factor model, unpaired t-test over n = 20 cell cross-validations (Figure 10 legend), for CP and CS per monkey. The reduction is a percentage of the summed EV; percentage points are excluded by Figure 10C and 10D, where the differences are about 1.6 to 4.4 points. The bars there give reductions of about 11% (CP, M1), 18% (CS, M1), 17% (CP, M2) and 26% (CS, M2), so the printed 10 to 20% cannot bound each of the four and is applied to their mean (about 18% in the figure). Range widened by 10% of each bound, 9 to 22. Reproduced when the combined EV is lower at p < 0.05 in all four and the mean reduction is within the range; partially reproduced when only the test holds. Each reduction is reported. Table 1 and the totals in the text give smaller ones, about 4% (CP, M1), 17% (CP, M2), 9% (CS, M1) and 9% (CS, M2), which leave out the factors marked n.s.")
c=crit("model-selection-three-factors")
field("model-selection-three-factors","criterion",c+" The paper says that only OD fell at the screening, yet it prints a cross-validated p = 0.21 for distance and CS in M2 (3.5.3), above the limit of 0.2; whether distance falls at the screening or later does not change the outcome and is reported.")
field("table3-similarity-scores","statement","Mean pairwise similarity (the factor values) is 0.17 in M1 and 0.33 in M2 for SF/phase/orientation, 0.2 in both for STRF, and 0.07 and 0.08 for color.")
rep("- id: strf-sta-beats-energy\n","""- id: color-strongest-predictor
  statement: Over the model as a whole, color (and luminance) similarity is the strongest predictor
    of spike correlation, followed by STRF similarity.
  source: Discussion, paragraph 2
  quote: Our model suggests that color ... (and luminance) tuning similarity is the strongest predictor,
    fol ... lowed by spatiotemporal receptive field similarity
  depends_on:
  - table1-cp-single-factor-variance
  - table1-cs-single-factor-variance
  - table1-combined-betas
  criterion: PLACEHOLDER
- id: strf-sta-beats-energy
""")
field("color-strongest-predictor","criterion","The paper names no measure for this ranking. Readings are (a) the size of the coefficients in the five-factor model (the paragraph goes on to call the coefficients of Tables 1 and 3 \"factor weights\"), for CP and for CS, and (b) the single-factor EV of Table 1 averaged over CP and CS. Reproduced when, under one reading, color ranks first and STRF second in both monkeys (under (a), for both CP and CS); partially reproduced when color ranks first in both monkeys and STRF is not second. The paper's own tables give the whole order under (b), and under (a) for CP only, SF/phase/orientation being second for CS.")
ch=[
"Header. The PDF was rendered in this check, so the note that no figure was seen is replaced; criteria that rested on unseen figures were checked against Figures 1 to 11.",
"fig1de-od-depth. The criterion failed on the paper's own figure, where the lowest median is at 0.2 mm in both monkeys, from a collapsed box. That depth is left out of the comparison and shown.",
"fig2g-3g-4h-unimodal-similarities. The bins were called not given; Figures 2G, 3G and 4H show bins 0.1 wide.",
"fig5-similarity-declines-with-distance. The criterion used the Pearson correlation over pairs, which Figure 10B shows near 0 or slightly positive for SF/phase/orientation in M2, so the paper's own result failed it. Now judged on the medians Figure 5 plots.",
"fig6hi-raw-peak-declines. The assignment of r and p to the monkeys was a guess; the panels confirm it.",
"fig6jk-cp-declines. The criterion asked for p < 0.001 with 8 points, which an R of -0.9 cannot give. R within tolerance now decides and p is reported.",
"fig6lm-cs-weak-decline. The log axis is confirmed from the figure.",
"fig8-od-pair-types. The figure's axes give 0.2 wide bins and no limits between classes, so the reading that took limits from them is replaced by two stated splits; CS is on a log10 scale in the figure.",
"fig8-color-pairs. The figure draws no limit between gray and color; the reading that took one from it is removed and the sign of the ratio is kept as an assumption.",
"fig8-depth. The criterion asked for the highest CP near layer 4, while Figure 8J has it at 0.2 to 0.4 mm. The layer 4 part is now judged on number and CS.",
"color-strongest-predictor. Added. The Discussion's overall ranking (color, then STRF) had no claim.",
"strf-sta-beats-energy. The statement said correlation probability; the paper does not say which measure. Now spike correlation, as the criterion already allowed.",
"table1-single-factor-betas. The minus signs were read from the table in the PDF.",
"fig11ef-tunings-add. The marks were inferred from extracted labels; they are now read from the figure, which agrees.",
"fig11ad-order-of-factors. The garbled sign is \"~\", so the text now says about three.",
"fig10ab-factor-correlations. Approximate R values from the color scale added; the criterion is unchanged.",
"fig10cd-reduced-additivity. The statistics gave p < 0.01 for all; the figure marks CS at p < 0.001. The percentage point reading is excluded by the figure, and the range is applied to the mean of the four reductions because CS in M2 falls by about 26% in the figure.",
"model-selection-three-factors. Noted that the printed p = 0.21 for distance (CS, M2) does not fit the statement that only OD fell at the screening.",
"table3-similarity-scores. The statement called the similarities low, which the paper does not say; removed.",
"Checker. Its four values not found (10^-10 three times, 1.4*e-07) were confirmed in the PDF.",
"Open. The supplement (Figures S1 to S3) was not supplied; figs1-temporal-cutoff, figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od rest on the main text alone.",
"Open. The paper contradicts itself on the pair set (O1), on the likelihoods and p-values of Table 2, and on CS between color pairs (3.4 against 4.4); the criteria name these and none can be settled from the text.",
"Open. How p-values are taken with cross-validation (O4) is not defined; several claims of absence depend on it.",
"Open. Limits for contralateral, binocular and ipsilateral cells, and for gray and color cells, are given nowhere; those used are assumptions.",
"Open. That varying the STRF and distance coefficients worsens performance (3.5.4, paragraph 2) has no claim, since the paper marks it \"not shown\" and gives no values.",
]
t=t.rstrip("\n")+"\nchecks:\n- date: 2026-12-22\n  kind: agent\n  model: claude-opus-5-6\n  ready: true\n  changes:\n"
for c in ch:
    assert ": " not in c and " #" not in c,c
    t+="\n".join(textwrap.wrap("- "+c,96,initial_indent="  ",subsequent_indent="    ",break_on_hyphens=False))+"\n"
open(F,"w").write(t)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/chu-2014.yaml paper/10*.txt; grep -n -i -E "\brather\b|—" claims/chu-2014.yaml; grep -n "not seen\|garbled" claims/chu-2014.yaml; git status --short; git diff --stat; python -c "
import yaml,datetime;d=yaml.safe_load(open('claims/chu-2014.yaml'));print(len(d['claims']),d['checks'][0]['date'],len(d['checks'][0]['changes']),all(isinstance(x,str) for x in d['checks'][0]['changes']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/chu-2014.yaml: 54 claims, 54 quotes, 32 statistical values, 4 problems`

The file validates and every quote matches. The 4 problems are p-values whose printed form the checker cannot parse: 10^-10 three times and `1.4*e-07` once. I confirmed all four in the PDF.

I rendered the PDF, which the first reader could not do. That showed several criteria that the paper's own figures would have failed.

**Criteria the paper itself would have failed**
- **`fig1de-od-depth`**: the lowest median is at 0.2 mm in both monkeys, from a box collapsed almost to a point. That depth is now left out of the comparison and reported.
- **`fig5-similarity-declines-with-distance`**: this used the correlation over pairs, which Figure 10B shows near 0 for SF/phase/orientation in M2. It now uses the medians Figure 5 plots.
- **`fig6jk-cp-declines`**: p < 0.001 is impossible with 8 points at R = -0.9. R within tolerance now decides.
- **`fig8-depth`**: CP peaks at 0.2 to 0.4 mm, not near layer 4. The layer 4 part now rests on the number of significant pairs and CS.
- **`fig10cd-reduced-additivity`**: CS in M2 falls by about 26%, so the 10 to 20% range now applies to the mean of the four reductions. The percentage-point reading is dropped, and the CS p-value is corrected to < 0.001.

**Statements**
- **`strf-sta-beats-energy`**: now says "spike correlation", because the paper does not say which measure it means.
- **`table3-similarity-scores`**: removed "low", which the paper does not say.
- **`color-strongest-predictor`**: added for the Discussion's overall ranking of color, then STRF.

**Details settled or restated from the figures**
- **`fig8-od-pair-types`, `fig8-color-pairs`**: the figure draws no limits between classes, so those used are now stated as assumptions.
- **`model-selection-three-factors`**: notes that the printed p = 0.21 for distance conflicts with only OD failing the screening.
- **Smaller corrections**: the header, `fig2g-3g-4h-unimodal-similarities`, `fig6hi-raw-peak-declines`, `fig6lm-cs-weak-decline`, `table1-single-factor-betas`, `fig10ab-factor-correlations`, `fig11ad-order-of-factors` and `fig11ef-tunings-add`.

**What remains open**
- The supplement (Figures S1 to S3) was not supplied. It bears on `figs1-temporal-cutoff`, `figs2-evoked-vs-spontaneous`, `od-third-monkey` and part of `fig8-layer4-od`.
- The paper contradicts itself on the pair set, on Table 2's likelihoods and p-values, and on CS between color pairs.
- It never defines how p-values are taken with cross-validation, and several claims of absence depend on that.
- It gives no limits for the OD and color classes.
- The result that varying the STRF and distance coefficients worsens performance has no claim, because the paper marks it "not shown".

**Ready:** yes. The `checks` entry is added with `ready: true`, and nothing was committed or pushed.

## End of run

33 turns, 3 minutes, $1.91 at API prices, result: success.
