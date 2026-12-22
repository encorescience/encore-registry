# soda-2019 · claims · run 50971491089

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; grep -rl "4B2J-MWG" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools schemas; wc paper/*.txt; grep -rl "4B2J-MWG" . 2>/dev/null | grep -v '^./.git/' | head; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -rl "4B2J-MWG" --exclude-dir=.git . 2>/dev/null | head; ls papers | head; cat papers/datasets/soda-2019* 2>/dev/null; cat schemas/claims.schema.json | head -c 9000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +52001 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent**

The text's symbols are garbled (±, =, −, < all become one glyph), so I'll check the PDF pages for signs and figures. I'll also look up the dataset's title and description.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def f(o):
    if isinstance(o,dict):
        if '4b2j' in json.dumps(o).lower() and not any('4b2j' in json.dumps(v).lower() for v in o.values() if isinstance(v,(dict,list))):
            print({k:v for k,v in o.items() if k in('id','title','name','description','doi','paper','version')}, list(o))
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
grep -niE "github|modeldb|code access|availab|supplement|extended data" paper/*.txt | head
which pdftoppm mutool; python3 -c "import fitz; print(fitz.__doc__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.1985-18.2019.pdf",
 "pages": "2-11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import importlib
for m in ['pypdf','PyPDF2','pdfplumber','pypdfium2','pikepdf','PIL','numpy','pdfminer','matplotlib']:
    try: importlib.import_module(m);print(m,'ok')
    except Exception as e: print(m,'no')"; which gs convert magick qpdf mupdf chromium google-chrome firefox libreoffice pip uv
grep -n -i -A12 "4b2j-mwg" targets/ebrains_choices.yaml | head -40
python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
print(type(d), list(d)[:10] if isinstance(d,dict) else d[0])
E
grep -n -i -m3 -o '.\{300\}4B2J-MWG.\{900\}' targets/ebrains.json; grep -n -A25 '4B2J-MWG' targets/ebrains.json | cut -c1-600 | head -50
```

```
pypdf no
PyPDF2 no
pdfplumber no
pypdfium2 no
pikepdf no
PIL no
numpy no
pdfminer no
matplotlib no
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
42:  - 10.25493/4B2J-MWG
43-  - 10.25493/6B00-3N8
44-  - 10.25493/SKKX-4W3
45-  - 10.25493/C8P7-6X0
46-  - 10.25493/HT6M-VF
47-  - 10.25493/VKV1-X9C
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '2205,2225p' targets/ebrains.json; echo $TMPDIR; pip install --target "$TMPDIR/pdflib" pypdfium2 pillow 2>&1 | tail -3
```

```
"relation": "IsDocumentedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "4b2j-mwg",
   "kg_id": "071117f4-3d05-400b-8e2a-696adb93346f",
   "name": "Investigation of spatial distribution of excitation in cerebellar cortical slices",
   "url": "https://search.kg.ebrains.eu/instances/071117f4-3d05-400b-8e2a-696adb93346f",
   "doi": "10.25493/4B2J-MWG",
   "published_version": "v1",
   "latest": true,
   "versions": [
    "10.25493/4B2J-MWG"
   ],
   "released": "2020-03-28",
   "license": "Creative Commons Attribution Non Commercial Share Alike 4.0 International",
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/pdflib')
import pypdfium2 as p
d=p.PdfDocument(sys.argv[2])
for i in range(2,11):
    im=d[i].render(scale=2.6).to_pil()
    w,h=im.size
    if i in (2,3): im.save(f'{sys.argv[1]}/p{i+1}.png')
    else:
        im.crop((0,0,w,h//2+60)).save(f'{sys.argv[1]}/p{i+1}a.png'); im.crop((0,h//2-60,w,h)).save(f'{sys.argv[1]}/p{i+1}b.png')
E
python3 $TMPDIR/r.py $TMPDIR paper/*.pdf; ls -la $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

## Prompt

[Image: original 1521x2036, displayed at 1494x2000. Multiply coordinates by 1.02 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

Result: no output.

**Message**

[Image: original 1521x2036, displayed at 1494x2000. Multiply coordinates by 1.02 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11a.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
from math import *
def p2(t,df):
    N=20000;b=atan(abs(t)/sqrt(df));h=b/N
    f=lambda x:cos(x)**(df-1)
    s=f(0)+f(b)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N))
    return 1-2*(s*h/3)*exp(lgamma((df+1)/2)-lgamma(df/2))/sqrt(pi)
for n,a,sa,na,b,sb,nb,p in [("12pA",4.1,.1,6,48.1,14.2,8,.017),("20pA",39.2,9.5,6,93.7,16,8,.014),("xint",11.7,.8,6,5.5,2.5,8,.04),("nmda",37,5.1,6,95.3,17.7,5,.03),
("Ecore",12.9,1.7,5,29.5,4.9,5,.0106),("Earea",49.9,3.1,5,58.8,2.1,5,.0468),("Ncore",18.9,1.6,5,26.1,1.7,5,.015),("spk",23.5,5.3,12,54.2,11.4,9,.015),("ltp",20.4,4.2,12,102.4,34.9,9,.047),
("freqinc",102.6,19.3,6,21.1,8.7,8,.032),("ith",-42.8,7.7,6,-8.6,14.4,8,0),("Vltp",28.4,3.3,6,109.4,6.7,6,8e-6),("Vltparea",3.3,1.5,6,10.2,3.3,6,.047),("ltdarea",91.4,1.9,6,81.3,3.7,6,.037),("ltdmag",34.9,2.8,6,24.9,2.6,6,.0026),("Vcore",8.4,.7,6,32,4.1,6,.0005),("surr",37.3,1.5,6,22,2.5,6,.0004)]:
    va,vb=sa*sa,sb*sb;w=(va+vb)**2/(va*va/(na-1)+vb*vb/(nb-1))
    sp=sqrt(((na-1)*va*na+(nb-1)*vb*nb)/(na+nb-2)*(1/na+1/nb))
    d=b-a;print(n,"student %.2g welch %.2g paper %g"%(p2(d/sp,na+nb-2),p2(d/sqrt(va+vb),w),p))
for n,m,s,k,p in [("ithWT",42.8,7.7,6,.0055),("ithKO",8.6,14.4,8,.07),("rinWT",67.8,16.5,8,.0014),("rinKO",46.9,9,10,.00012)]: print(n,"one-sample %.2g paper %g"%(p2(m/s,k-1),p))
E
python3 $TMPDIR/t.py; grep -nP '\x{FFFD}' paper/*.txt | head -2; sed -n '330,520p' schemas/claims.schema.json | tail -60; awk 'length>0' claims/aimon-2019.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/soda-2019.yaml <<'E'
# Claims for Soda, Mapelli, Locatelli, Botta, Goldfarb, Prestori & D'Angelo (2019), J Neurosci
# 39(13):2383-2397, "Hyperexcitability and Hyperplasticity Disrupt Cerebellar Signal Transfer in the
# IB2 KO Mouse Model of Autism", doi:10.1523/jneurosci.1985-18.2019, on EBRAINS 4B2J-MWG.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record, as text extracted from its PDF (main text, Methods, Table 1,
# legends of Figures 1 to 9). The paper mentions no supplement. The extraction turns the signs for
# plus-minus, equals, minus, less-than, micro and others into one glyph, so signs and numbers were
# read from the PDF pages, and quotes are cut with "..." at those glyphs. Figures 1 to 9 and Table 1
# were seen in the PDF. Values said below to be "read from the figure" are approximate.
#
# Code: the paper links none. It says VSDi maps were made with "custom-made routines written in
# MATLAB", and patch-clamp data analyzed with pClamp10 and Mini Analysis Program.
#
# The dataset: only its title and description on the archive were read ("Investigation of spatial
# distribution of excitation in cerebellar cortical slices"). They describe voltage-sensitive dye
# recordings of the spread of excitation in the granular layer after single-pulse mossy fiber
# stimulation in acute slices of the cerebellar vermis, as in this paper. They do not mention the
# patch-clamp recordings, the genotypes, the drugs or the plasticity induction. Which of the
# paper's conditions it holds is for the author to find.
#
# Data the paper used, as it reports them: wild-type (WT) and IB2 KO mice of either sex, 17 to 24
# days old; acute parasagittal slices of the cerebellar vermis, 220 um thick, at 32 C, in Krebs'
# solution with 10 uM SR95531 (gabazine) unless stated.
# - Patch clamp, granule cells, whole cell: excitability (800 ms steps, -4 to 22 pA by 2 pA, from
#   -80 mV), voltage-activated currents, EPSCs (-70 mV) and IPSCs (+10 mV) to mossy fiber
#   stimulation, NMDA EPSCs (-70 mV, Mg-free, NBQX), and plasticity after high-frequency
#   stimulation (HFS, 100 pulses at 100 Hz at -50 mV). n counts cells.
# - Voltage-sensitive dye imaging (VSDi, Di-4-ANEPPS) of the granular layer: MICAM01 camera, 0.5
#   kHz, pixels 4.5 x 4.5 um, F0 from the 50 ms before the stimulus, Delta F/F0, 10 sweeps averaged
#   at 0.1 Hz, 3 x 3 cubic and 3 x 3 spatial filters. Three sets: before and after gabazine (Figure
#   3, 5 WT and 5 KO), before and after 50 uM APV (Figure 4, 5 and 5), before and 30 min after HFS
#   (Figure 9, 6 and 6). n counts recordings; the paper does not give the number of mice.
#
# Tolerances are the paper's printed SEM of each mean (its stated spread), unless said otherwise.
#
# What the paper leaves open, for every claim that needs it (the readings are to be run):
# - TEST. The Methods name the "unpaired Student's t test unless otherwise stated". They do not say
#   whether equal variances were assumed. Recomputed here from the printed means, SEMs and n, some
#   p-values fit the pooled form (excitation area, NMDA core, LTD area, surround LTD, spikes in HFS)
#   and others the Welch form (discharge frequency, NMDA EPSC, EPSC LTP, LTP magnitude by VSDi). So
#   the readings are (t1) pooled variance and (t2) Welch, two-sided, p < 0.05. Printed p-values that
#   neither form gives from the printed summaries are named in the claims concerned.
# - CHANGE. For changes within a genotype after HFS no test is named. The readings are (c1) a paired
#   t test of the values before and after, (c2) a one-sample t test of the percent changes against
#   zero, and (c3) the unpaired t test the Methods give as the default.
# - PEAK. VSDi maps hold "the peak value of granular layer responses"; the time window searched for
#   the peak is not given. Taken as the largest depolarizing Delta F/F0 from the stimulus to the end
#   of the sweep; this is an assumption.
# - LAYER. How the granular layer was outlined is not said, nor is the region that areas are a
#   percentage of. The readings are (l1) all granular layer pixels in the field and (l2) the circle
#   shown in Figures 3A, 4A and 9A, taken as 30 um in radius around the center (the extent of the
#   distance axes in Figures 3B and 9B, about 30 um each way).
# - STIMULUS. The Methods give single 200 us pulses at 0.1 to 0.33 Hz, but say the E/I maps used
#   "medium frequency stimulation", without a number.
schema_version: 2
paper: doi:10.1523/jneurosci.1985-18.2019
claims:
- id: table1-passive-properties
  statement: IB2 KO granule cells have a slightly but significantly higher membrane resistance (2.7
    against 2.0 GOhm) and smaller membrane capacitance (3.2 against 3.6 pF) than WT granule cells.
  source: Table 1; Results, Enhanced intrinsic excitability in IB2 KO granule cells, paragraph 1
  quote: input Cm was slightly but significantly smaller and that input Rm was slightly but
    significantly higher in IB2 KO compared with WT granule cells (Table 1)
  statistics:
  - about: membrane resistance, KO against WT
    test: unpaired t test
    p: 0.05
    p_relation: "<"
    n: 92 WT and 76 KO granule cells
  - about: membrane capacitance, KO against WT
    test: unpaired t test
    p: 0.001
    p_relation: "<"
    n: 92 WT and 76 KO granule cells
  expected:
  - {quantity: "Rm, WT", value: 2.0, tolerance: 0.1, unit: GOhm}
  - {quantity: "Rm, KO", value: 2.7, tolerance: 0.2, unit: GOhm}
  - {quantity: "Cm, WT", value: 3.6, tolerance: 0.1, unit: pF}
  - {quantity: "Cm, KO", value: 3.2, tolerance: 0.1, unit: pF}
  criterion: Cm from the area under the current transient to 10 mV hyperpolarizing pulses from -70
    mV, Rm from the steady-state current, cells whose series resistance varied by more than 20% left
    out (Methods, Experimental design, electrophysiological recordings; Table 1 note). Reproduced
    when the means are within tolerance and both differences are significant (p < 0.05, unpaired t
    test, readings t1 and t2 of the opening comment); partially reproduced when both differences are
    significant in the paper's direction but a mean is out of tolerance.
- id: table1-resting-potential-similar
  statement: Resting membrane potential does not differ between WT and IB2 KO granule cells (-50.2
    against -49.2 mV).
  source: Results, paragraph 1; Table 1
  quote: there were no significant differences in resting membrane potential between IB2 KO and WT
    cerebellar granule cells
  expected:
  - {quantity: "Vm, WT", value: -50.2, tolerance: 1.4, unit: mV}
  - {quantity: "Vm, KO", value: -49.2, tolerance: 1.5, unit: mV}
  criterion: A claim of absence, judged on the paper's test, an unpaired t test at p < 0.05 (Table 1
    note; 34 WT and 30 KO cells). Reproduced when the test finds no difference, not reproduced when
    it does. The difference is given either way. If t1 and t2 of the opening comment disagree, t1,
    the test as named, decides.
- id: fig1b-higher-discharge-frequency
  statement: IB2 KO granule cells fire at a higher frequency than WT cells at low (12 pA, 48.1
    against 4.1 Hz) and high (20 pA, 93.7 against 39.2 Hz) current injection.
  source: Results, Enhanced intrinsic excitability in IB2 KO granule cells, paragraph 1; Figure 1B
  quote: KO granule cells showed a higher discharge frequency compared with WT granule cells both at
    low current injection ... and at high current injection
  statistics:
  - about: 12 pA, KO against WT
    test: unpaired t test
    p: 0.017
    n: 6 WT and 8 KO granule cells
  - about: 20 pA, KO against WT
    test: unpaired t test
    p: 0.014
    n: 6 WT and 8 KO granule cells
  expected:
  - {quantity: "discharge frequency at 12 pA, WT", value: 4.1, tolerance: 0.1, unit: Hz}
  - {quantity: "discharge frequency at 12 pA, KO", value: 48.1, tolerance: 14.2, unit: Hz}
  - {quantity: "discharge frequency at 20 pA, WT", value: 39.2, tolerance: 9.5, unit: Hz}
  - {quantity: "discharge frequency at 20 pA, KO", value: 93.7, tolerance: 16.0, unit: Hz}
  criterion: Frequency is the number of spikes divided by the 800 ms step, from -80 mV, in gabazine
    (Methods, Granule cell excitability; Figure 1B legend). Reproduced when the four means are
    within tolerance and KO exceeds WT at both currents at p < 0.05 by the unpaired t test (t1 or t2
    of the opening comment); partially reproduced when only the tests hold.
- id: fig1b-leftward-shift
  statement: The frequency-intensity plot of IB2 KO granule cells is shifted to the left (x-intercept
    of the linear fit 5.5 against 11.7 pA), with no significant change of slope (6.5 against 5.7
    spike/pA).
  source: Results, Enhanced intrinsic excitability in IB2 KO granule cells, paragraph 1; Figure 1B and
    its legend
  quote: shifting the frequency-intensity plot toward the left
  statistics:
  - about: x-intercept, KO against WT
    test: unpaired Student's t test
    p: 0.04
    n: 6 WT and 8 KO granule cells
  - about: slope, KO against WT
    test: unpaired Student's t test
    p: 0.46
    n: 6 WT and 8 KO granule cells
  expected:
  - {quantity: "x-intercept, WT", value: 11.7, tolerance: 0.8, unit: pA}
  - {quantity: "x-intercept, KO", value: 5.5, tolerance: 2.5, unit: pA}
  - {quantity: "slope, WT", value: 5.7, tolerance: 0.9, unit: spike/pA}
  - {quantity: "slope, KO", value: 6.5, tolerance: 0.5, unit: spike/pA}
  criterion: A line is fitted to spike frequency against current per cell, and intercepts and slopes
    compared by unpaired t test (Figure 1B legend; the test is the Methods' default). The range of
    currents fitted is not given. The readings are (a) the steps at which the cell fires and (b) all
    steps from the last silent one up. Reproduced when under one reading the means are within
    tolerance, the KO intercept is lower at p < 0.05 and the slopes do not differ at p < 0.05;
    partially reproduced when only the tests hold.
- id: fig1c-larger-current-densities
  statement: The transient inward current density and the transient and persistent outward current
    densities are significantly larger in IB2 KO than in WT granule cells.
  source: Results, Enhanced intrinsic excitability in IB2 KO granule cells, paragraph 1; Figure 1C,
    left
  quote: was significantly larger in IB2 KO compared with WT granule cells. The transient and
    persistent outward current densities ... were also significantly larger in IB2 KO compared with
    WT granule cells
  statistics:
  - about: each of the three current densities, KO against WT
    test: unpaired Student's t test
    p: 0.05
    p_relation: "<"
  criterion: Voltage-clamp steps with leak and capacitance subtracted (P/4), currents divided by input
    Cm and measured at -40 and +20 mV (Methods, Granule cell excitability; Figure 1C legend), read
    as inward at -40 and outward at +20 mV. The time at which the persistent current is taken is not
    given; the end of the step is assumed. Reproduced when all three densities are larger in KO at p
    < 0.05 (unpaired t test, t1 or t2 of the opening comment); partially reproduced when one or two
    are. The paper prints no values; those read from the figure are about 380 and 700 (inward), 255
    and 470 (transient outward), 180 and 310 pA/pF (persistent outward) for WT and KO.
- id: fig1b-wt-blockers-no-effect
  statement: In WT granule cells, blocking AMPA and NMDA receptors does not significantly change the
    discharge frequency at 12 or 20 pA.
  source: Results, Enhanced intrinsic excitability in IB2 KO granule cells, paragraph 2; Figure 1B
  quote: In WT granule cells, the perfusion of AMPA and NMDA receptor antagonists did not cause any
    significant changes in the frequency-intensity plot
  statistics:
  - about: WT at 12 pA, blockers against control
    test: unpaired t test
    p: 0.76
    n: 8 cells with blockers and 6 control cells
  - about: WT at 20 pA, blockers against control
    test: unpaired t test
    p: 0.28
    n: 8 cells with blockers and 6 control cells
  expected:
  - {quantity: "discharge frequency at 12 pA, WT, blockers", value: 5.3, tolerance: 3.0, unit: Hz}
  - {quantity: "discharge frequency at 20 pA, WT, blockers", value: 26.6, tolerance: 5.6, unit: Hz}
  criterion: A claim of absence, judged on the paper's unpaired t test at p < 0.05 at 12 and at 20 pA,
    with and without 10 uM NBQX, 50 uM D-APV and 50 uM 7-Cl-Kyn (Figure 1B legend). Reproduced when
    neither differs, not reproduced when either does. If t1 and t2 of the opening comment disagree,
    t1, the test as named, decides.
- id: fig1b-ko-blockers-normalize
  statement: With AMPA and NMDA receptors blocked, the excitability of IB2 KO granule cells falls, and
    their discharge frequency no longer differs from that of WT cells at 12 pA (2.0 against 5.3 Hz)
    or 20 pA (35.7 against 26.6 Hz).
  source: Results, Enhanced intrinsic excitability in IB2 KO granule cells, paragraph 2; Figure 1B
  quote: AMPA and NMDA receptor antagonists caused a significant reduction in excitability, so that the
    frequency-intensity plot did no longer differ from that of WT granule cells
  statistics:
  - about: 12 pA with blockers, KO against WT
    test: unpaired t test
    p: 0.34
    n: 8 WT and 6 KO granule cells
  - about: 20 pA with blockers, KO against WT
    test: unpaired t test
    p: 0.52
    n: 8 WT and 6 KO granule cells
  expected:
  - {quantity: "discharge frequency at 12 pA, KO, blockers", value: 2.0, tolerance: 1.5, unit: Hz}
  - {quantity: "discharge frequency at 20 pA, KO, blockers", value: 35.7, tolerance: 12.0, unit: Hz}
  criterion: Two parts. The absence of a KO against WT difference with blockers is judged on the
    paper's unpaired t test at p < 0.05, at 12 and 20 pA. The reduction in KO is called significant
    without a printed test; it is judged by the same unpaired t test of KO cells with and without
    blockers at 12 and 20 pA. Reproduced when neither KO against WT comparison is significant and
    the KO reduction is significant at one current or both; partially reproduced when only the first
    part holds.
- id: fig1c-blockers-outward-similar
  statement: With glutamate receptors blocked, the outward current densities of IB2 KO granule cells
    do not differ from WT, while the inward current density remains larger in the figure.
  source: Results, Enhanced intrinsic excitability in IB2 KO granule cells, paragraph 2; Figure 1C,
    right (exc block)
  quote: in the presence of glutamate receptor antagonists, the outward current densities were not
    different from WT granule cells (Fig. 1C)
  statistics:
  - about: inward current density with blockers, KO against WT (asterisk in Figure 1C, right)
    test: unpaired Student's t test
    p: 0.05
    p_relation: "<"
  criterion: Measured as in fig1c-larger-current-densities. A claim of absence for the outward
    currents, judged on the unpaired t test at p < 0.05 (Methods default). Reproduced when neither
    the transient nor the persistent outward density differs, not reproduced when either does. The
    inward result is reported beside it.
- id: fig2a-ampa-gaba-similar
  statement: The AMPA EPSC peak (-38.1 pA in WT, -34.1 pA in KO) and the GABA-A IPSC peak (45.4 and
    51.7 pA) evoked by mossy fiber stimulation are similar in WT and IB2 KO granule cells.
  source: Results, Similar AMPA and GABAA but increased NMDA receptor-mediated currents at IB2 KO
    granule cell synapses, paragraph 1; Figure 2A
  quote: showed similar amplitudes in WT and IB2 KO mice
  statistics:
  - about: AMPA EPSC peak, KO against WT
    test: unpaired Student's t test
    p: 0.66
    n: 13 WT and 7 KO granule cells
  - about: GABA-A IPSC peak, KO against WT
    test: unpaired Student's t test
    p: 0.69
    n: 13 WT and 7 KO granule cells
  expected:
  - {quantity: "AMPA EPSC peak, WT", value: -38.1, tolerance: 7.1, unit: pA}
  - {quantity: "AMPA EPSC peak, KO", value: -34.1, tolerance: 5.7, unit: pA}
  - {quantity: "GABA-A IPSC peak, WT", value: 45.4, tolerance: 8.4, unit: pA}
  - {quantity: "GABA-A IPSC peak, KO", value: 51.7, tolerance: 13.4, unit: pA}
  criterion: Peaks of averaged currents filtered at 1.5 kHz, EPSC at -70 mV and IPSC at +10 mV
    (Methods, Postsynaptic currents; Figure 2 legend). A claim of absence, judged on the paper's
    unpaired t test at p < 0.05. Reproduced when neither peak differs, not reproduced when either
    does.
- id: fig2b-ampa-gaba-ratio-similar
  statement: The ratio of AMPA EPSC to GABA-A IPSC does not differ between WT (0.95) and IB2 KO (0.86)
    granule cells.
  source: Results, Similar AMPA and GABAA but increased NMDA receptor-mediated currents at IB2 KO
    granule cell synapses, paragraph 1; Figure 2B
  quote: Accordingly, no differences were observed in the AMPA-EPSC/GABAA-IPSC ratio in granule cells
  statistics:
  - test: unpaired Student's t test
    p: 0.71
    n: 13 WT and 7 KO granule cells
  expected:
  - {quantity: "AMPA EPSC / GABA-A IPSC ratio, WT", value: 0.95, tolerance: 0.15}
  - {quantity: "AMPA EPSC / GABA-A IPSC ratio, KO", value: 0.86, tolerance: 0.19}
  criterion: The ratio is taken per cell, as both currents come from the same cells (Figure 2 legend).
    A claim of absence, judged on the paper's unpaired t test at p < 0.05. Reproduced when the
    ratios do not differ, not reproduced when they do.
- id: fig2a-nmda-epsc-larger
  statement: The NMDA EPSC peak is about 2.5 times larger in IB2 KO than in WT granule cells (-95.3
    against -37.0 pA).
  source: Results, Similar AMPA and GABAA but increased NMDA receptor-mediated currents at IB2 KO
    granule cell synapses, paragraph 2; Figure 2A
  quote: The NMDA-EPSC peak was enhanced in IB2 KO synapses ... by 2.5 times
  statistics:
  - test: unpaired Student's t test
    p: 0.03
    n: 6 WT and 5 KO granule cells
  expected:
  - {quantity: "NMDA EPSC peak, WT", value: -37.0, tolerance: 5.1, unit: pA}
  - {quantity: "NMDA EPSC peak, KO", value: -95.3, tolerance: 17.7, unit: pA}
  criterion: Peak at -70 mV in Mg-free solution with 10 uM NBQX and 10 uM SR95531. Reproduced when both
    means are within tolerance and KO is larger at p < 0.05 by the unpaired t test (t1 or t2 of the
    opening comment); partially reproduced when only the test holds.
- id: fig2b-nmda-ratio-larger
  statement: The NMDA EPSC relative to the other synaptic current is significantly larger in IB2 KO than
    in WT granule cells.
  source: Figure 2B, right histogram, and its legend
  inferred: Shown only in the histogram, where KO carries the mark for p < 0.01; no sentence states the
    result or its values. The legend calls the quantity the NMDA EPSC/IPSC ratio and the axis of the
    figure calls it the NMDA EPSC/AMPA EPSC ratio.
  statistics:
  - test: unpaired Student's t test
    p: 0.01
    p_relation: "<"
  criterion: The denominator is either (a) the AMPA EPSC, as the axis says, or (b) the IPSC, as the
    legend says. NMDA EPSCs were recorded in different cells (Figure 2 legend), and the paper does
    not say how a ratio with an error was formed; each NMDA EPSC over the genotype's mean
    denominator is assumed. Reproduced when the ratio is larger in KO at p < 0.05 (unpaired t test)
    under one reading. The bars read from the figure are about 0.95 (WT) and 2.8 (KO).
- id: fig3ab-wt-center-surround
  statement: In WT, the granular layer response to mossy fiber stimulation is organized in
    center/surround structures with a Mexican hat profile, a core of excitation surrounded by
    inhibition.
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 2; Figure 3A and 3B
  quote: granular layer response to mossy fiber stimuli self-organized in C/S structures characterized
    by a Mexican hat profile, with an excitation core surrounded by inhibition
  criterion: Maps as in the Methods, VSDi data analysis. E is the map of response peaks in control; I
    is the change of the peak map caused by 10 uM SR95531, positive where the response grows after
    the drug; both are normalized to a maximum of 1; the balance is (E - I)/E. Where E is zero or
    less the balance is undefined, and the sign of E - I is used (an assumption). The maps of the
    recordings are aligned along the mossy fiber bundle, centered on the peak of excitation in
    control and averaged. The formula has no lower bound while Figure 3A runs from -1 to 1; the
    readings are (a) values cut at -1 and 1 and (b) values divided by the largest absolute value;
    the sign is the same in both. The direction of the profile in Figure 3B is not given; the
    readings are (c) a line through the center along the mossy fiber bundle, (d) the line at right
    angles to it and (e) the mean over all directions. Reproduced when the averaged WT profile is
    positive at the center and falls below zero on both sides within 30 um (the axis of Figure 3B)
    under one of c, d or e; for e, below zero at some distance within 30 um. The outcome under each
    is shown. See PEAK and STIMULUS in the opening comment.
- id: fig3c-core-diameter
  statement: The excitation core of the center/surround structures is larger in IB2 KO than in WT
    granular layers (diameter 29.5 against 12.9 um).
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 2, point 1; Figure 3C, right
  quote: Excitation was enhanced generating larger cores compared with WT
  statistics:
  - test: unpaired Student's t test
    p: 0.0106
    n: 5 recordings for each genotype
  expected:
  - {quantity: "excitation core diameter, WT", value: 12.9, tolerance: 1.7, unit: um}
  - {quantity: "excitation core diameter, KO", value: 29.5, tolerance: 4.9, unit: um}
  criterion: The E/I balance map of each recording is made as in fig3ab-wt-center-surround, and one
    diameter taken per recording. The paper does not define the edge of the core. The readings are
    (a) the full width of the profile through the peak where the balance crosses zero, excitation
    prevailing inside, (b) the full width at half the peak, and (c) the diameter of the circle with
    the area of the connected region around the peak, with the edge at zero or at half the peak. For
    a and b the profile directions are those of that claim. Read from the averaged profiles in
    Figure 3B, the widths at zero are about 18 (WT) and 38 um (KO), and at half the peak about 13
    and 29 um, so b is the closer to the printed values. Reproduced when under one reading both
    means are within tolerance and KO is larger at p < 0.05 by the unpaired t test (t1 or t2 of the
    opening comment); partially reproduced when only the test holds. The legend marks this
    difference p < 0.01, against 0.0106 in the text. Pixels are 4.5 um wide, so a diameter needs
    interpolation between pixels; linear interpolation is a standard choice.
  depends_on:
  - fig3ab-wt-center-surround
- id: fig3-weaker-surround-inhibition
  statement: Inhibition in the surround is weaker in IB2 KO than in WT granular layers (WT/KO ratio
    2.83).
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 2, point 2; Figure 3B
  quote: Inhibition was weaker in the surround
  expected:
  - {quantity: "WT/KO ratio of surround inhibition", value: 2.83, tolerance: 0.17}
  criterion: Maps as in fig3ab-wt-center-surround. The paper does not say which measure of inhibition
    the ratio is of, nor how its SEM was formed. The readings are (a) the mean of the negative E/I
    balance values outside the core, (b) the lowest value of the E/I balance profile outside the
    core, and (c) the mean of the normalized I map outside the core, within 30 um of the center. The
    ratio is WT mean over KO mean. No test is reported. Reproduced when the ratio is within
    tolerance under one reading; partially reproduced when it exceeds 1 under all three without
    being within tolerance.
  depends_on:
  - fig3c-core-diameter
- id: fig3c-excitation-area
  statement: The share of the granular layer that shows excitation is larger in IB2 KO than in WT (58.8
    against 49.9%), and the share showing inhibition is smaller.
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 2, point 3; Figure 3C, left
  quote: Granular layer areas showing excitation were consequently larger in IB2 KO mice than in WT
    mice
  statistics:
  - about: excitation area, KO against WT
    test: unpaired Student's t test
    p: 0.0468
    n: 5 recordings for each genotype
  expected:
  - {quantity: "excitation area, WT", value: 49.9, tolerance: 3.1, unit: "%"}
  - {quantity: "excitation area, KO", value: 58.8, tolerance: 2.1, unit: "%"}
  criterion: Per recording, the percentage of granular layer pixels whose E/I balance, made as in
    fig3ab-wt-center-surround, is above zero; inhibition is below zero. The paper does not state the
    zero limit; it follows from its description of the balance as regions of prevailing excitation
    and inhibition, and from Figure 3C, where the two shares read from the figure add to about 100%
    in each genotype. The region counted is open (LAYER in the opening comment, l1 and l2).
    Reproduced when under one reading both means are within tolerance and KO is larger at p < 0.05
    by the unpaired t test (t1 or t2); partially reproduced when only the test holds.
  depends_on:
  - fig3ab-wt-center-surround
- id: fig3b-stovepipe-shift
  statement: The center/surround organization is kept in IB2 KO granular layers but shifts from a
    Mexican hat to a stovepipe hat profile, with a broader excitation core and a poor inhibitory
    surround.
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 2; Figure 3B
  quote: the altered C/S organization in IB2 KO mice showed larger excitation cores with poor
    inhibitory surrounds, shifting from the Mexican hat shape to the so-called stovepipe hat shape
  criterion: The paper draws the shift from its core diameter and surround inhibition results and gives
    no test for the shape itself. Judged on the averaged profiles of Figure 3B, made as in
    fig3ab-wt-center-surround. Reproduced when the KO profile has a wider core than WT (readings of
    fig3c-core-diameter) and a less negative surround (readings of fig3-weaker-surround-inhibition)
    under all readings; partially reproduced when only one of the two holds, or when they hold under
    some readings only.
  depends_on:
  - fig3ab-wt-center-surround
  - fig3c-core-diameter
  - fig3-weaker-surround-inhibition
- id: fig4-nmda-component-larger
  statement: The NMDA receptor component of the VSDi signal is about twice as large in IB2 KO as in WT
    granular layers (KO/WT ratio 2.16).
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 3; Figure 4B and 4C, left
  quote: component of the VSDi signal was larger in IB2 KO than WT granular layers
  statistics:
  - about: normalized amplitude of the NMDA component, KO against WT (Figure 4C)
    test: unpaired Student's t test
    p: 0.01
    p_relation: "<"
    n: 5 recordings for each genotype
  expected:
  - {quantity: "KO/WT ratio of the NMDA component", value: 2.16, tolerance: 0.29}
  criterion: The NMDA component is the control peak map minus the peak map in 50 uM APV, aligned and
    centered on its own peak (Methods, VSDi data analysis). The Methods word the subtraction as "the
    average map of APV effect" taken from the control map; it is read as the difference that leaves
    the part APV removes. Where the amplitude is taken is open. The readings are (a) the peak of the
    map, (b) the mean over the core of fig4c-nmda-core-diameter and (c) the mean over the granular
    layer. The unit is open too; the readings are (d) Delta F/F0 and (e) the component as a fraction
    of the control peak of the same recording. Normalizing each recording to its own component peak
    is ruled out, as Figure 4B shows different peaks for the genotypes. The ratio is KO mean over WT
    mean. Reproduced when under one reading the ratio is within tolerance and KO is larger at p <
    0.05 by the unpaired t test (t1 or t2 of the opening comment); partially reproduced when only
    the test holds.
- id: fig4c-nmda-core-diameter
  statement: The core of the NMDA receptor contribution is broader in IB2 KO than in WT granular layers
    (diameter 26.1 against 18.9 um).
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 3; Figure 4C, right
  quote: with peaks of NMDA receptor contribution in cores with a diameter of 26.1
  statistics:
  - test: unpaired Student's t test
    p: 0.015
    n: 5 recordings for each genotype
  expected:
  - {quantity: "NMDA component core diameter, WT", value: 18.9, tolerance: 1.6, unit: um}
  - {quantity: "NMDA component core diameter, KO", value: 26.1, tolerance: 1.7, unit: um}
  criterion: Per recording, on the NMDA component map of fig4-nmda-component-larger. The edge of the
    core is not defined, and the averaged profiles in Figure 4B do not cross zero. The readings are
    (a) the full width at half the peak of the profile through the center and (b) the diameter of
    the circle with the area of the connected region above half the peak. Profile directions are
    those of fig3ab-wt-center-surround. Reproduced when under one reading both means are within
    tolerance and KO is larger at p < 0.05 by the unpaired t test (t1 or t2 of the opening comment);
    partially reproduced when only the test holds. The legend marks this difference p < 0.01,
    against 0.015 in the text.
- id: fig5b-more-spikes-during-hfs
  statement: During high-frequency mossy fiber stimulation, IB2 KO granule cells generate more spikes
    than WT cells (54.2 against 23.5).
  source: Results, Enhanced long-term potentiation at the IB2 KO mossy fiber-granule cell relay,
    paragraph 1; Figure 5A and 5B
  quote: During HFS, IB2 KO generated more spikes than WT granule cells
  statistics:
  - test: unpaired Student's t test
    p: 0.015
    n: 12 WT and 9 KO granule cells
  expected:
  - {quantity: "spikes during HFS, WT", value: 23.5, tolerance: 5.3, unit: spikes}
  - {quantity: "spikes during HFS, KO", value: 54.2, tolerance: 11.4, unit: spikes}
  criterion: Number of spikes per cell during the 1 s, 100 Hz train from -50 mV in current clamp (Figure
    5 legend). Reproduced when both means are within tolerance and KO is larger at p < 0.05 by the
    unpaired t test (t1 or t2 of the opening comment); partially reproduced when only the test
    holds.
- id: fig5d-larger-ltp
  statement: After HFS the AMPA EPSC is potentiated in both genotypes, about fivefold more in IB2 KO
    than in WT granule cells (102.4 against 20.4%).
  source: Results, Enhanced long-term potentiation at the IB2 KO mossy fiber-granule cell relay,
    paragraph 2; Figure 5C and 5D
  quote: The increase in amplitude of AMPA-EPSCs was approximately fivefold larger in IB2 KO mice than
    in WT mice
  statistics:
  - test: unpaired Student's t test
    p: 0.047
    n: 12 WT and 9 KO granule cells
  expected:
  - {quantity: "EPSC change after HFS, WT", value: 20.4, tolerance: 4.2, unit: "%"}
  - {quantity: "EPSC change after HFS, KO", value: 102.4, tolerance: 34.9, unit: "%"}
  criterion: Percent change of the EPSC peak from the 10 min control period to 20 min after HFS (average
    of 30 traces), in gabazine (Methods, Postsynaptic currents; Figure 5 legend). Reproduced when
    both means are within tolerance and KO is larger at p < 0.05 by the unpaired t test (t1 or t2 of
    the opening comment); partially reproduced when only the test holds.
- id: fig6b-current-threshold
  statement: After HFS the current needed to generate spikes falls significantly in WT granule cells
    (-42.8%) but not in IB2 KO cells (-8.6%).
  source: Results, Enhanced long-term potentiation at the IB2 KO mossy fiber-granule cell relay,
    paragraph 3; Figure 6B
  quote: decreased significantly compared with control in WT granule cells ... but not in IB2 KO
    granule cells
  statistics:
  - about: threshold current after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.0055
    n: 6 WT granule cells
  - about: threshold current after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.07
    n: 8 KO granule cells
  expected:
  - {quantity: "change of threshold current, WT", value: -42.8, tolerance: 7.7, unit: "%"}
  - {quantity: "change of threshold current, KO", value: -8.6, tolerance: 14.4, unit: "%"}
  criterion: The threshold current is read as (a) the smallest 2 pA step that evokes a spike or (b) the
    x-intercept of the linear fit of fig1b-leftward-shift; the paper does not say which. Change from
    control to 20 min after HFS (Figure 6 legend). The test is open (CHANGE in the opening comment).
    Reproduced when under one reading the means are within tolerance, the fall is significant in WT
    (p < 0.05) and not in KO; partially reproduced when only the tests hold. A one-sample test on
    the printed KO mean and SEM gives p of about 0.57, not 0.07, and the KO bar of the figure
    carries the mark for p < 0.01, whose comparison is not explained.
- id: fig6b-frequency-increase-smaller
  statement: The increase in spike frequency after HFS is smaller in IB2 KO than in WT granule cells
    (21.1 against 102.6%).
  source: Results, Enhanced long-term potentiation at the IB2 KO mossy fiber-granule cell relay,
    paragraph 3; Figure 6B
  quote: the increase in spike frequency was less pronounced in IB2 KO than in WT granule cells
  statistics:
  - test: unpaired Student's t test
    p: 0.032
    n: 6 WT and 8 KO granule cells
  expected:
  - {quantity: "increase in spike frequency, WT", value: 102.6, tolerance: 19.3, unit: "%"}
  - {quantity: "increase in spike frequency, KO", value: 21.1, tolerance: 8.7, unit: "%"}
  criterion: Change from control to 20 min after HFS (Figure 6 legend). The current at which frequency
    is compared is not given. The readings are (a) the largest step, 22 pA, where the mean
    frequencies read from Figure 6B give about 100% (WT) and 20% (KO), and (b) the mean over the
    steps at which the cell fires in control. Reproduced when under one reading both means are
    within tolerance and the increase is smaller in KO at p < 0.05 by the unpaired t test (t1 or t2
    of the opening comment); partially reproduced when only the test holds. Neither form of the test
    gives 0.032 from the printed means and SEMs (about 0.001 and 0.006).
- id: fig6d-rin-high-increases
  statement: Input resistance above -70 mV rises after HFS in both WT (67.8%) and IB2 KO (46.9%)
    granule cells.
  source: Results, Enhanced long-term potentiation at the IB2 KO mossy fiber-granule cell relay,
    paragraph 4; Figure 6D
  quote: rapidly increased in both WT and IB2 KO mice following a similar time course, and remained
    potentiated throughout the recordings
  statistics:
  - about: Rin-high 20 min after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.0014
    n: 8 WT granule cells
  - about: Rin-high 20 min after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.00012
    n: 10 KO granule cells
  expected:
  - {quantity: "Rin-high change, WT", value: 67.8, tolerance: 16.5, unit: "%"}
  - {quantity: "Rin-high change, KO", value: 46.9, tolerance: 9.0, unit: "%"}
  criterion: Input resistance from the response to small current steps causing about 10 mV changes,
    above -70 mV, 20 min after HFS against control (Results, same paragraph). The test is open
    (CHANGE in the opening comment). Reproduced when the means are within tolerance and the rise is
    significant (p < 0.05) in both genotypes under one reading; partially reproduced when only the
    tests hold.
- id: fig6d-rin-low-unchanged
  statement: Input resistance below -70 mV does not change after HFS in WT or IB2 KO granule cells.
  source: Results, Enhanced long-term potentiation at the IB2 KO mossy fiber-granule cell relay,
    paragraph 4; Figure 6C and 6D
  quote: values remained unchanged in both WT and IB2 KO mice, providing an internal control for
    recording stability
  criterion: A claim of absence. The paper prints no test or value for it; it is judged on the test used
    for fig6d-rin-high-increases, at p < 0.05, on the responses below -70 mV. That test is itself
    not named, so the three forms under CHANGE in the opening comment are shown, and the Methods'
    default (c3) decides. Reproduced when neither genotype changes, not reproduced when either does.
- id: fig7a-ltp-needs-nmda
  statement: With NMDA receptors blocked HFS induces no LTP in either genotype; the EPSC is unchanged in
    WT (0.23%) and depressed in IB2 KO granule cells (-22.9%).
  source: Results, LTP dependence on NMDA and GABAA receptors in IB2 KO granule cells, paragraph 1;
    Figure 7A and 7B
  quote: HFS failed to induce LTP in both WT and IB2 KO mice ... Interestingly, a significant LTD
    appeared in IB2 KO mice
  statistics:
  - about: EPSC after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.89
    n: 7 WT granule cells
  - about: EPSC after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.03
    n: 6 KO granule cells
  expected:
  - {quantity: "EPSC change with NMDA receptors blocked, WT", value: 0.23, tolerance: 5.9, unit: "%"}
  - {quantity: "EPSC change with NMDA receptors blocked, KO", value: -22.9, tolerance: 4.9, unit: "%"}
  criterion: EPSC change 20 min after HFS with 50 uM D-APV and 50 uM 7-Cl-Kyn. The test is open (CHANGE
    in the opening comment). Reproduced when the means are within tolerance, WT does not change and
    KO falls at p < 0.05 under one reading; partially reproduced when neither genotype shows a
    significant increase but the KO depression is not significant.
- id: fig7c-gabaa-prevents-ltp
  statement: Without gabazine HFS induces no LTP in either genotype; the EPSC does not change
    significantly in WT (-12.6%) and is depressed in IB2 KO granule cells (-36.4%).
  source: Results, LTP dependence on NMDA and GABAA receptors in IB2 KO granule cells, paragraph 2;
    Figure 7C and 7D
  quote: removal of gabazine prevented LTP in both WT mice and IB2 KO mice ... Interestingly, a
    significant LTD appeared in IB2 KO mice
  statistics:
  - about: EPSC after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.38
    n: 7 WT granule cells (6 in the legend of Figure 7)
  - about: EPSC after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.005
    n: 7 KO granule cells
  expected:
  - {quantity: "EPSC change without gabazine, WT", value: -12.6, tolerance: 8.6, unit: "%"}
  - {quantity: "EPSC change without gabazine, KO", value: -36.4, tolerance: 8.3, unit: "%"}
  criterion: EPSC change 20 min after HFS in gabazine-free solution. The test is open (CHANGE in the
    opening comment). Reproduced when the means are within tolerance, WT does not change and KO
    falls at p < 0.05 under one reading; partially reproduced when neither genotype shows a
    significant increase but the KO depression is not significant.
- id: fig8a-ppr
  statement: After LTP induction the paired-pulse ratio falls significantly in WT (-19.6%) but not in IB2
    KO granule cells (-6.7%).
  source: Results, Different mechanisms of LTP expression, paragraph 1; Figure 8A
  quote: showed a significant reduction in WT ... but not in IB2 KO
  statistics:
  - about: PPR after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.033
    n: 8 WT granule cells
  - about: PPR after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.1
    n: 5 KO granule cells
  expected:
  - {quantity: "PPR change, WT", value: -19.6, tolerance: 9.3, unit: "%"}
  - {quantity: "PPR change, KO", value: -6.7, tolerance: 3.3, unit: "%"}
  criterion: PPR is the second over the first EPSC amplitude at a 20 ms interval (Methods, Postsynaptic
    currents), 20 min after HFS against control. The test is open (CHANGE in the opening comment).
    Reproduced when the means are within tolerance and the fall is significant (p < 0.05) in WT and
    not in KO under one reading; partially reproduced when only the tests hold.
- id: fig8a-cv
  statement: After LTP induction the coefficient of variation of the EPSC falls significantly in both WT
    (-28.3%) and IB2 KO (-30.0%) granule cells.
  source: Results, Different mechanisms of LTP expression, paragraph 1; Figure 8A
  quote: Interestingly, CV significantly decreased in both WT and IB2 KO
  statistics:
  - about: CV after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.002
    n: 12 WT granule cells
  - about: CV after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.012
    n: 9 KO granule cells
  expected:
  - {quantity: "CV change, WT", value: -28.3, tolerance: 6.7, unit: "%"}
  - {quantity: "CV change, KO", value: -30.0, tolerance: 8.0, unit: "%"}
  criterion: CV is the SD over the mean of EPSC amplitude (Methods, Postsynaptic currents), 20 min after
    HFS against control. The test is open (CHANGE in the opening comment). Reproduced when the means
    are within tolerance and the fall is significant (p < 0.05) in both genotypes under one reading;
    partially reproduced when only the tests hold.
- id: fig8b-quantal-plot
  statement: In the plot of inverse squared CV ratio against EPSC ratio, WT cells lie in the region of
    increased release (p/n), while IB2 KO cells are spread over the regions of increased p, n or
    quantum size q.
  source: Results, Different mechanisms of LTP expression, paragraph 2; Figure 8B
  quote: WT experimental data points were distributed homogenously in the quadrant corresponding to p/n
    increase, with no point falling in the regions of a pure n or q change. Conversely, the IB2 KO
    experimental dataset was heterogeneously distributed over regions of p, n, or q increase
  criterion: For each cell x is M2/M1 and y is (CV2/CV1)^-2, after over before HFS. With x above 1, y
    above x means n and p can increase, y equal to x only n, y below x an increase in q (Methods,
    Postsynaptic currents). No width is given for the diagonal, so cells are only classed as above
    or below it, and their distance to it is shown. Reproduced when every WT cell lies above the
    diagonal and KO cells lie on both sides; partially reproduced when KO cells lie on both sides
    and a larger share of WT than of KO cells lies above. No test is reported. In Figure 8B itself a
    WT point appears to lie below the diagonal.
- id: fig8d-mepsc
  statement: After LTP induction mEPSC frequency but not amplitude rises in WT granule cells (46.1 and
    3.3%), while mEPSC amplitude but not frequency rises in IB2 KO cells (28.9 and -16.9%).
  source: Results, Different mechanisms of LTP expression, paragraph 3; Figure 8C and 8D
  quote: Following LTP induction, mEPSC frequency, but not amplitude, increased in WT mice, while mEPSC
    amplitude, but not frequency, increased in IB2 KO mice
  statistics:
  - about: mEPSC amplitude after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.4
    n: 4 WT granule cells
  - about: mEPSC amplitude after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.016
    n: 4 KO granule cells
  - about: mEPSC frequency after HFS against control, WT
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.016
    n: 4 WT granule cells
  - about: mEPSC frequency after HFS against control, KO
    test: not named; the Methods' default is the unpaired Student's t test
    p: 0.11
    n: 4 KO granule cells
  expected:
  - {quantity: "mEPSC amplitude change, WT", value: 3.3, tolerance: 3.7, unit: "%"}
  - {quantity: "mEPSC amplitude change, KO", value: 28.9, tolerance: 5.66, unit: "%"}
  - {quantity: "mEPSC frequency change, WT", value: 46.1, tolerance: 12.9, unit: "%"}
  - {quantity: "mEPSC frequency change, KO", value: -16.9, tolerance: 6.0, unit: "%"}
  criterion: mEPSCs detected without TTX at five to seven times the baseline noise SD, in the 9 s between
    evoked EPSCs (Methods, Postsynaptic currents). The factor within five to seven is open, so both
    ends are run. The test is open (CHANGE in the opening comment). Reproduced when the means are
    within tolerance and only WT frequency and KO amplitude rise at p < 0.05 under one reading;
    partially reproduced when only the tests hold.
- id: fig9ab-plasticity-center-surround
  statement: Plasticity of the granular layer response after HFS has a center/surround organization, with
    LTP in the core and LTD in the surround, in WT and, with larger LTP cores and thinner LTD
    surrounds, in IB2 KO mice.
  source: Results, Altered spatial distribution of LTP and LTD in the granular layer of IB2 KO mice;
    Figure 9A and 9B
  quote: the C/S organization of core-LTP and surround-LTD in IB2 KO granular layers showed a shape
    alteration, with larger LTP cores and thinner LTD surrounds
  criterion: Plasticity maps compare peak response maps before and after HFS (Methods, VSDi data
    analysis), as percent change from before (axis of Figure 9B), 30 min after HFS (Figure 9C
    legend). The maps are aligned along the mossy fiber bundle, centered on the peak of the maximum
    LTP and averaged per genotype. Percent change is undefined for pixels without a response before
    HFS; the paper gives no response limit, so the maps are shown with every pixel that has a
    positive peak before HFS (an assumption). Profile directions are those of
    fig3ab-wt-center-surround. Reproduced when both averaged profiles are positive at the center and
    negative in the surround within 30 um, and the KO profile stays positive over a wider distance;
    partially reproduced when the organization holds in one genotype only, or the KO core is not
    wider. Centering each map on its maximum gives a positive center by construction; the notebook
    is to say so.
- id: fig9c-ltp-magnitude
  statement: The magnitude of LTP in the center is higher in IB2 KO than in WT granular layers (109.4
    against 28.4%).
  source: Results, Altered spatial distribution of LTP and LTD in the granular layer of IB2 KO mice,
    point 1; Figure 9C
  quote: LTP magnitude in the center was higher
  statistics:
  - test: unpaired Student's t test
    p: 0.000008
    n: 6 recordings for each genotype
  expected:
  - {quantity: "LTP magnitude in the center, WT", value: 28.4, tolerance: 3.3, unit: "%"}
  - {quantity: "LTP magnitude in the center, KO", value: 109.4, tolerance: 6.7, unit: "%"}
  criterion: Per recording, on the plasticity map of fig9ab-plasticity-center-surround, 30 min after HFS.
    What the center covers is not given. The readings are (a) the peak pixel and (b) the mean over
    the LTP core of fig9c-ltp-core-diameter. Reproduced when under one reading both means are within
    tolerance and KO is larger at p < 0.05 by the unpaired t test (t1 or t2 of the opening comment);
    partially reproduced when only the test holds.
  depends_on:
  - fig9ab-plasticity-center-surround
- id: fig9-ltp-area
  statement: The total area of the granular layer with LTP is larger in IB2 KO than in WT (10.2 against
    3.3%).
  source: Results, Altered spatial distribution of LTP and LTD in the granular layer of IB2 KO mice,
    point 2
  quote: LTP total area underwent an impressive increase
  statistics:
  - test: unpaired Student's t test
    p: 0.047
    n: 6 recordings for each genotype
  expected:
  - {quantity: "LTP area, WT", value: 3.3, tolerance: 1.5, unit: "%"}
  - {quantity: "LTP area, KO", value: 10.2, tolerance: 3.3, unit: "%"}
  criterion: Per recording, the percentage of granular layer pixels with LTP on the plasticity map of
    fig9ab-plasticity-center-surround. The printed LTP and LTD areas add to 94.7% (WT) and 91.5%
    (KO), so some pixels count as neither, but the paper gives no limit. The readings are (a) any
    increase is LTP and any decrease LTD, pixels without a measurable response before HFS counting
    as neither, and (b) a change counts only beyond a symmetric limit around zero; as no value is
    given, limits of 5, 10 and 20% are shown (values chosen here, not by the paper). The region is
    open (LAYER in the opening comment). The outcome rests on reading a unless b agrees. Reproduced
    when both means are within tolerance and KO is larger at p < 0.05 by the unpaired t test (t1 or
    t2); partially reproduced when only the test holds. From the printed means and SEMs a two-sided
    test gives p of about 0.09, not 0.047; a one-sided test gives about 0.04 and is shown as a
    variant.
  depends_on:
  - fig9ab-plasticity-center-surround
- id: fig9-ltd-area
  statement: The total area of the granular layer with LTD is smaller in IB2 KO than in WT (81.3 against
    91.4%).
  source: Results, Altered spatial distribution of LTP and LTD in the granular layer of IB2 KO mice,
    point 3
  quote: LTD total area and magnitude were decreased
  statistics:
  - test: unpaired Student's t test
    p: 0.037
    n: 6 recordings for each genotype
  expected:
  - {quantity: "LTD area, WT", value: 91.4, tolerance: 1.9, unit: "%"}
  - {quantity: "LTD area, KO", value: 81.3, tolerance: 3.7, unit: "%"}
  criterion: As fig9-ltp-area, with the same readings, for pixels with LTD. Reproduced when both means
    are within tolerance and KO is smaller at p < 0.05 by the unpaired t test (t1 or t2 of the
    opening comment); partially reproduced when only the test holds.
  depends_on:
  - fig9ab-plasticity-center-surround
- id: fig9c-ltd-magnitude
  statement: The total magnitude of LTD is smaller in IB2 KO than in WT granular layers (-24.9 against
    -34.9%).
  source: Results, Altered spatial distribution of LTP and LTD in the granular layer of IB2 KO mice,
    point 3; Figure 9C
  quote: LTD total area and magnitude were decreased
  statistics:
  - test: unpaired Student's t test
    p: 0.0026
    n: 6 recordings for each genotype
  expected:
  - {quantity: "total LTD magnitude, WT", value: -34.9, tolerance: 2.8, unit: "%"}
  - {quantity: "total LTD magnitude, KO", value: -24.9, tolerance: 2.6, unit: "%"}
  criterion: Per recording, the mean percent change over all pixels with LTD, as "total" is read here
    against the surround value of fig9-surround-ltd; pixels with LTD are those of fig9-ltd-area,
    under its readings. Reproduced when both means are within tolerance and LTD is weaker in KO at p
    < 0.05 by the unpaired t test (t1 or t2 of the opening comment); partially reproduced when only
    the test holds. From the printed means and SEMs both forms give p of about 0.026, ten times the
    printed 0.0026.
  depends_on:
  - fig9-ltd-area
- id: fig9c-ltp-core-diameter
  statement: The LTP core is broader in IB2 KO than in WT granular layers (diameter 32.0 against 8.4 um).
  source: Results, Altered spatial distribution of LTP and LTD in the granular layer of IB2 KO mice,
    point 4; Figure 9C
  quote: the LTP-center was broader in IB2 KO compared with WT
  statistics:
  - test: unpaired Student's t test
    p: 0.0005
    n: 6 recordings for each genotype
  expected:
  - {quantity: "LTP core diameter, WT", value: 8.4, tolerance: 0.7, unit: um}
  - {quantity: "LTP core diameter, KO", value: 32.0, tolerance: 4.1, unit: um}
  criterion: Per recording, on the plasticity map of fig9ab-plasticity-center-surround. The edge of the
    core is not defined. The readings are (a) the full width of the profile through the center where
    the change crosses zero, LTP inside and LTD outside, (b) the full width at half the peak, and
    (c) the diameter of the circle with the area of the connected region around the peak, with the
    edge at zero or at half the peak. Profile directions are those of fig3ab-wt-center-surround.
    Reproduced when under one reading both means are within tolerance and KO is larger at p < 0.05
    by the unpaired t test (t1 or t2 of the opening comment); partially reproduced when only the
    test holds. The WT value is less than two 4.5 um pixels, so interpolation matters; linear
    interpolation is a standard choice.
  depends_on:
  - fig9ab-plasticity-center-surround
- id: fig9-surround-ltd
  statement: LTD in the surround is less deep in IB2 KO than in WT granular layers (-22.0 against -37.3%).
  source: Results, Altered spatial distribution of LTP and LTD in the granular layer of IB2 KO mice,
    point 4; Figure 9B and 9D
  quote: the LTD in the surround was less deep
  statistics:
  - test: unpaired Student's t test
    p: 0.0004
    n: 6 recordings for each genotype
  expected:
  - {quantity: "surround LTD, WT", value: -37.3, tolerance: 1.5, unit: "%"}
  - {quantity: "surround LTD, KO", value: -22.0, tolerance: 2.5, unit: "%"}
  criterion: Per recording, on the plasticity map of fig9ab-plasticity-center-surround. The extent of the
    surround is not given. The readings are (a) the mean change over all pixels outside the LTP core
    (fig9c-ltp-core-diameter, edge at zero) within 30 um of the center and (b) the mean over only
    those of them with LTD. Reproduced when under one reading both means are within tolerance and
    LTD is weaker in KO at p < 0.05 by the unpaired t test (t1 or t2 of the opening comment);
    partially reproduced when only the test holds.
  depends_on:
  - fig9c-ltp-core-diameter
E
python tools/claims_check.py claims/soda-2019.yaml paper/*.txt
grep -n -i "rather\|—" claims/soda-2019.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/soda-2019.yaml'))['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/soda-2019.yaml`: 38 claims, valid against the schema. The checker finds every quote and reports one problem, a p-value it can't parse. That is the LTP magnitude p = 8 × 10⁻⁶ (`fig9c-ltp-magnitude`), which I confirmed on the PDF page.

**Text read**
- I read the version of record in full: main text, Methods, Table 1 and all nine figures with legends. The paper mentions no supplement and links no code; it says only that custom MATLAB routines were used.
- The extracted text turns ±, =, −, < and µ into one glyph. I read signs and numbers from the PDF pages and cut quotes at those glyphs.
- For the dataset I read only the title and description. They describe dye imaging of the granular layer after single-pulse stimulation. They don't mention patch clamp, genotypes, drugs or plasticity induction, so many claims may turn out untestable.

**Counts**

| Field | Claims |
|---|---|
| Quote | 37 (the other, the NMDA ratio in Figure 2B, is `inferred`) |
| Statistics | 31 |
| Criterion | 38 |
| Expected values | 30 |

Tolerances are the paper's printed SEMs.

**Details left open, with the readings named**
- **Unpaired t test:** pooled variance or Welch. The printed p-values fit a mix of the two.
- **Before/after tests within a genotype:** paired, one-sample on percent change, or the default unpaired test.
- **Core diameter (excitation, NMDA, LTP):** width at zero crossing (not for NMDA, whose profile never crosses zero), width at half peak, or equal-area circle. For excitation, half peak looks closest to the printed values.
- **Profile direction:** along the fiber bundle, across it, or averaged over all directions.
- **E/I scaling:** values cut at ±1, or divided by the largest absolute value.
- **Area percentages:** the whole granular layer, or the 30 µm circle.
- **Surround inhibition ratio:** three measures.
- **NMDA amplitude:** three locations and two units.
- **LTP and LTD limits:** any change, or beyond a limit. The 5, 10 and 20% limits are my choice, because the paper gives none.
- **LTP center and LTD surround:** two readings each.
- **Patch clamp:** fit range, spike threshold, current step for the frequency change, NMDA ratio denominator and mEPSC detection factor.
- **Assumptions, not readings:** the time window for the response peak, how persistent current is timed, and how undefined map pixels are handled. "Medium frequency stimulation" has no number in the paper.

**Missing or inconsistent in the paper**
- There are no printed values for the current densities, the NMDA ratio or the unchanged low-potential input resistance.
- The number of mice is not given for any imaging set.
- Some printed p-values don't follow from the printed means and SEMs:

| Result | Printed p | Recomputed p |
|---|---|---|
| LTD magnitude | 0.0026 | about 0.026 |
| LTP area | 0.047 | about 0.09 |
| Spike frequency increase | 0.032 | 0.001 to 0.006 |
| KO current threshold | 0.07 | about 0.57 |

- The excitation and NMDA core p-values (0.0106 and 0.015) are marked p < 0.01 in the figure legends.
- For the gabazine-free experiment, the text gives 7 WT cells and the legend 6.

## End of run

34 turns, 5 minutes, $1.92 at API prices, result: success.
