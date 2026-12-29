# wright-2025 · claims · run 51792728075

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -80; wc paper/*.txt; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{if(p)exit} p' docs/protocol.md; ls paper; cat schemas/claims.schema.json; grep -ln "datasets:" claims/*.yaml | head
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
[... 522 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/10.3389-fnagi.2025.1505908.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/10.3389-fnagi.2025.1505908.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/10.3389-fnagi.2025.1505908.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/wright-2025.yaml; ls papers | head; grep -rl "wright-2025\|1505908\|002037\|002175" --include=* . 2>/dev/null | grep -v '^./.git/' | head; for d in 002037 002175; do curl -sS -A "generic-client" https://api.dandiarchive.org/api/dandisets/$d/versions/draft/ | python3 -c "
import json,sys
m=json.load(sys.stdin)
print(m.get('name'));print(m.get('description'));print(json.dumps(m.get('relatedResource'),indent=0));print(m.get('protocol'),m.get('keywords'))"; done; which pdftoppm; python3 -c "import fitz;print(fitz.__doc__)"
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnagi.2025.1505908.pdf",
 "pages": "4-11"
}
```

**Agent calls Bash**

```bash
head -70 claims/anderson-2025.yaml; grep -n -A6 "datasets:" claims/arbabi-2023.yaml | head -30
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

```
# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
# and 000486.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
# used. The flattened text drops the equations and the Data Availability statement, so both were read
# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
# the publisher; a value read from a figure by eye is marked as such.
#
# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
#
# Datasets, from the Data Availability statement. Main Plaid experiments 000888, main Replay
# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. It cites version
# 0.241014.2127 of each of the four. The analysis
# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
pip install --target "$TMPDIR/pk" pymupdf 2>&1 | tail -1; cd "$TMPDIR" && PYTHONPATH=pk python3 -c "
import fitz
d=fitz.open('paper/10.3389-fnagi.2025.1505908.pdf')
print(len(d))
for p in range(3,11): d[p].get_pixmap(dpi=170).save(f'p{p+1}.png')
for p in d:
  for l in p.get_links():
    u=l.get('uri','')
    if u and 'doi.org' not in u: print(p.number+1,u)
"; pwd; cd - >/dev/null
curl -sSL -A generic-client "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11830726/fullTextXML" | grep -oiE '.{80}(supplementary|github|figshare|zenodo).{120}' | head
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11.png"
}
```

Result: no output.

**Agent**

The paper's tables leave the unit of analysis implicit, but the printed p and η² values may settle it. I'm checking that arithmetic before writing.

**Agent calls Bash**

```bash
cd "$TMPDIR"; python3 -c "import scipy" 2>/dev/null || pip install --target pk scipy 2>&1 | tail -1
cat > chk.py <<'E'
from scipy.stats import chi2,norm,t
def kw(p,N,k=4): return (chi2.isf(p,k-1)-k+1)/(N-k)
def mw(p,N): return norm.isf(p/2)**2/N
def rng(f,p,N,h): return f"{f(p+h,N):.3f}-{f(p-h,N):.3f}"
print("T1 KW");[print(p,e,{N:rng(kw,p,N,h) for N in(33,132,165,957)}) for p,e,h in((.007,.06,.0005),(.0005,.09,.00005),(.13,.02,.005))]
print("T1 MW");[print(p,e,{N:rng(mw,p,N,h) for N in Ns}) for p,e,h,Ns in((.003,.13,.0005,(14,56,70,75)),(.03,.05,.005,(19,76,95)),(.002,.06,.0005,(33,132,165)),(.01,.06,.005,(19,76,95)))]
print("SRH int",[ (p,[round(chi2.isf(x,4)/164,3) for x in(p+.005,p-.005)]) for p in(.02,.01)])
print("T3 KW");[print(p,e,{N:rng(kw,p,N,h) for N in(29,58,232)}) for p,e,h in((.004,.19,.0005),(.13,.05,.005))]
print("T3 MW",{N:rng(mw,.0004,N,.00005) for N in(29,58,232)})
print("SR r=Z/sqrt n");[print(p,e,n,round(norm.isf(p/2)/n**.5,2),round(norm.isf(p/2)**2/n,2)) for p,e,n in((.02,.89,7),(.03,.73,9),(.13,.20,7),(.049,.81,6),(.74,.13,7),(.61,.22,7),(.11,.53,9),(.25,.47,6),(.31,.34,9))]
print("T4 MW");[print(p,e,{N:rng(mw,p,N,h) for N in(12,13)}) for p,e,h in((.007,.62,.0005),(.34,.08,.005),(.26,.11,.005),(.11,.21,.005),(.42,.05,.005))]
print("T2/T4 KW",{N:rng(kw,.04,N,.005) for N in(12,13,14,15)}, "T2 MW .29",{N:rng(mw,.04,N,.005) for N in(14,15)})
print("5BC",{N:rng(mw,.03,N,.005) for N in(62,)}, "eta .18 n14 p",2*norm.sf((.18*14)**.5))
def rp(r2,n): return 2*t.sf((r2*(n-2)/(1-r2))**.5,n-2)
for lab,L,ns in(("acA",((.53,.005),(.49,.01),(.45,.02),(.44,.02)),(12,13)),("acP",((.43,.02),(.35,.04),(.40,.02),(.45,.01),(.49,.009),(.46,.01)),(12,13)),("ch",((.30,.04),(.35,.02),(.25,.07),(.24,.08)),(13,14,15))):
  print(lab);[print(r,p,{n:round(rp(r,n),4) for n in ns}) for r,p in L]
E
PYTHONPATH=pk python3 chk.py; cd - >/dev/null; sed -n 1,60p papers/match/002037.yaml
```

```
WARNING: Target directory /tmp/claude-1001/pk/bin already exists. Specify --upgrade to force replacement.
T1 KW
0.007 0.06 {33: '0.309-0.320', 132: '0.070-0.072', 165: '0.056-0.058', 957: '0.009-0.010'}
0.0005 0.09 {33: '0.501-0.516', 132: '0.114-0.117', 165: '0.090-0.093', 957: '0.015-0.016'}
0.13 0.02 {33: '0.088-0.094', 132: '0.020-0.021', 165: '0.016-0.017', 957: '0.003-0.003'}
T1 MW
0.003 0.13 {14: '0.609-0.653', 56: '0.152-0.163', 70: '0.122-0.131', 75: '0.114-0.122'}
0.03 0.05 {19: '0.234-0.264', 76: '0.058-0.066', 95: '0.047-0.053'}
0.002 0.06 {33: '0.277-0.305', 132: '0.069-0.076', 165: '0.055-0.061'}
0.01 0.06 {19: '0.311-0.415', 76: '0.078-0.104', 95: '0.062-0.083'}
SRH int [(0.02, [np.float64(0.068), np.float64(0.075)]), (0.01, [np.float64(0.075), np.float64(0.091)])]
T3 KW
0.004 0.19 {29: '0.403-0.424', 58: '0.186-0.196', 232: '0.044-0.047'}
0.13 0.05 {29: '0.102-0.110', 58: '0.047-0.051', 232: '0.011-0.012'}
T3 MW {29: '0.425-0.441', 58: '0.212-0.220', 232: '0.053-0.055'}
SR r=Z/sqrt n
0.02 0.89 7 0.88 0.77
0.03 0.73 9 0.72 0.52
0.13 0.2 7 0.57 0.33
0.049 0.81 6 0.8 0.65
[... 47 more lines not kept]
```

**Agent**

The arithmetic settles it. The behavior tests use one value per mouse per age (chronic) or per mouse per baseline/post period (acute). I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/wright-2025.yaml <<'E'
# Claims for Wright, Weible, Estes and Wehr (2025), "Ketamine does not rescue plaque load or gap
# detection in the 5XFAD mouse model of Alzheimer's disease", Front. Aging Neurosci. 17:1505908,
# doi:10.3389/fnagi.2025.1505908, tested on DANDI:002037 (histology) and DANDI:002175 (behavior).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record (published 3 February 2025), paper/10.3389-fnagi.2025.1505908.txt,
# with main text, Methods, legends and Tables 1 to 5. Pages 4 to 11 of the PDF were opened to read the
# figures and tables. The paper mentions no supplement. It links no analysis code, so none was read,
# and its data availability statement names no archive.
#
# Seen of the datasets: title and description on the archive only. 002037 is described as raw
# fluorescence images from 24 5XFAD mice (acute 6 ketamine and 4 saline, chronic 7 and 7), 002175 as
# startle sessions of 5XFAD and wild-type mice, both protocols. Both say that counts may differ from
# the paper's because of mice excluded for Pde6b genotype. 002037 does not mention plaque counts,
# plaque outlines or wild-type sections; 002175 gives 30 kHz for the piezo signal, the paper 10 kHz.
#
# Data the paper used. 5XFAD heterozygotes (27) and wild-type (WT) littermates (35), both sexes.
#   Acute protocol: WT-Ket 7, WT-Sal 9, 5XFAD-Ket 7, 5XFAD-Sal 6 (Figure 3). One injection of ketamine
#   (Ket, 10 mg/kg i.p.) or saline (Sal) after the baseline session at p119; sessions at p120, 121,
#   122, 124, 126, 129 and 134.
#   Chronic protocol: WT-Ket 11, WT-Sal 8, 5XFAD-Ket 7, 5XFAD-Sal 7 (Figure 1; Figure 5A prints n=8 for
#   5XFAD-Sal). Daily injections from p45 to p156; sessions at p45 and on 7 days from each of p60, p90,
#   p120 and p150.
#   Each session has 40 presentations each of a startle stimulus (100 dB, 25 ms noise burst) alone
#   ("pure startle") and preceded by a 4, 32 or 256 ms gap in 80 dB noise, ending 50 ms before it.
#   Variables used: piezo signal, trial type, session age, genotype, sex, treatment, body weight.
#   Histology: 30 um coronal sections with anti-Abeta42 and DAPI, primary auditory cortex (ACtx) and
#   caudal pontine reticular nucleus (PRNc), from 5XFAD mice (acute 13, chronic 14 by the figures).
#
# SHARED METHODS, cited in the criteria by letter. "Arithmetic" marks what was worked out from printed
# p-values and effect sizes, with eta2 = (H - k + 1)/(N - k) for Kruskal-Wallis and Z^2/N for
# Mann-Whitney. The paper does not print these formulas.
#
# (S) Session measures (Methods, Data analysis). A trial's startle is the area of the rectified piezo
#   signal in the 100 ms after startle onset. Gap detection for a gap duration is the percent reduction
#   of the session's median startle on gap trials relative to its median pure startle,
#   100 (1 - median gap / median pure). The acclimation session is left out. Open: how a session's pure
#   startle amplitude is summarised. Readings are (S1) the median over trials, as in the gap detection
#   sentence, and (S2) the mean over trials.
#
# (C) Chronic values. The Methods say baseline was collected on seven days from p45, but Figure 1A
#   shows one p45 session, the Methods start injections after it, and the "sixteen previous gap
#   detection sessions" by p120 are 1 acclimation + 1 baseline + 7 + 7. Baseline is the p45 session.
#   The unit of the Table 1 tests is not stated. Arithmetic gives one value per mouse and age, with all
#   five ages pooled, N = 165 (33 mice x 5) for groups and genotype, 70 for 5XFAD and 95 for WT.
#   One value per mouse, one per session, and four ages without baseline all miss the printed eta2.
#   So the tests use mouse by age values, treated as independent. A test on one value per mouse (mean
#   over ages) is shown as a variant. Open: how the seven sessions of an age are combined. Readings are
#   (C1) the mean, as stated for the acute protocol (Methods, Statistics), and (C2) the median.
#
# (A) Acute values. Baseline is the p119 session; post is the mean of the 7 post-injection sessions
#   (Methods, Statistics). Unit of the Table 3 group and genotype tests, not stated: arithmetic gives
#   N = 58, the baseline and the post value of each of 29 mice, pooled. The signed-rank (SR) tests pair
#   the baseline and post values of each mouse within a group. Post values alone (N = 29) are a variant.
#
# (T) Tests (Methods, Statistics). Kruskal-Wallis (KW) for four groups, Mann-Whitney (MW) for two,
#   Scheirer-Ray-Hare (SRH) for interactions, Pearson for correlations. Two-sided at alpha 0.05;
#   sidedness is not stated and two-sided is the standard choice. Within-genotype MW tests of treatment
#   in the chronic protocol use alpha 0.0125 (Table 1 footnote). Exact or approximate p-values are not
#   stated. Readings are (T1) the normal approximation and (T2) the exact distribution. With 6 pairs an
#   exact SR p can only be 0.03, 0.06 or more. The printed "<0.05" with effect size 0.81 fits
#   Z = 1.99, which is the approximation, so T1 is the better supported.
#
# (P) Plaque measures (Methods, Imaging and Data analysis). Plaques, dense core and diffuse together,
#   are counted and outlined by hand on 200X images, blind to group, inside a region aligned to the
#   Allen CCFv3. Density is plaques per mm2 of region, size is the mean plaque area in um2, coverage is
#   summed plaque area over region area. ACtx layers 1, 2, 3, 4, 5a, 5b, 6a and 6b are each 12.5% of
#   the cortical thickness; Tables 2 and 4 use deep layers 5a to 6b. No threshold for calling a plaque
#   is given, so the outlining cannot be repeated from the text alone. Open: the number of sections and
#   hemispheres per mouse and how they are combined. Readings are (P1) counts and areas summed over a
#   mouse's sections, then divided, and (P2) the mean over sections. Also open for the deep layers:
#   (P3) the four layers pooled as one region or (P4) the mean of the four layer values. The unit is the
#   mouse; the group n in Figures 2 and 4 are mice. In Table 4 the arithmetic fits N = 12 better than
#   the stated 13 (sex, p = 0.007 with eta2 = 0.62), which the paper does not explain.
#
# (R) Correlations (Results, Behavior correlates with plaque load). Pearson over 5XFAD mice, Ket and Sal
#   pooled, one point per mouse, no correction for multiple comparisons mentioned. Chronic behavior is
#   that of p150, by (C). Acute behavior is called p120. Readings are (R1) the mean of the 7
#   post-injection sessions and (R2) the p120 session. The acute values in Figure 5A and 5B match the
#   "Post" values of Figure 3 by eye, which supports R1. The layers of ACtx are not stated. Readings are
#   (R3) all layers and (R4) deep layers 5a to 6b. The points of Figure 6A and 6B average about 4%
#   coverage by eye, near the average over all layers in Figures 2B and 4A (4 to 5%) and below the
#   deep-layer bars (6 to 9%), which supports R3. Mean plaque size in Figure 6A runs from 2 to 14
#   without a unit, against 100 to 600 um2 in Figure 2D; the conversion is not given, and a linear one
#   does not change r2.
#
# Expected values of r2 and eta2 have a tolerance of 10% of the reported value. "Datasets" name where
# the archive descriptions place the experiment; whether the files hold what is needed is for the author.
schema_version: 2
paper: doi:10.3389/fnagi.2025.1505908
claims:
- id: fig1b-startle-group-effect
  statement: In the chronic protocol, pure startle amplitude differs among the four groups (WT-Ket,
    WT-Sal, 5XFAD-Ket, 5XFAD-Sal).
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 1; Figure 1B; Table
    1, Column 1
  quote: We observed a significant difference among these four groups for pure startle amplitude
  statistics:
  - test: Kruskal-Wallis test
    statistic: eta2 = 0.06
    p: 0.007
    n: 11 WT-Ket, 8 WT-Sal, 7 5XFAD-Ket and 7 5XFAD-Sal mice
  datasets:
  - "002175"
  criterion: KW test (T) of pure startle amplitude (S) on the four groups, over mouse by age values
    (C). Reproduced when p < 0.05. Readings S1 and S2, C1 and C2.
- id: fig1b-ketamine-raises-startle-5xfad
  statement: Chronic ketamine increases startle amplitude in 5XFAD mice, with larger startles in
    5XFAD-Ket than in 5XFAD-Sal mice.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 1; Figure 1B; Table
    1, Column 3
  quote: Startles were significantly more robust for 5XFAD-Ket vs. 5XFAD-Sal mice
  statistics:
  - test: Mann-Whitney test
    statistic: eta2 = 0.13
    p: 0.003
    corrected: Bonferroni (corrected alpha = 0.0125)
    n: 7 5XFAD-Ket and 7 5XFAD-Sal mice
  datasets:
  - "002175"
  criterion: MW test (T) of pure startle amplitude (S), 5XFAD-Ket against 5XFAD-Sal, over mouse by
    age values (C). Reproduced when p < 0.0125 and 5XFAD-Ket is larger; partially reproduced when it
    is larger with p between 0.0125 and 0.05. Readings S1 and S2, C1 and C2. The two groups' p45
    values are shown, as the paper rests the reading as a treatment effect on their overlap.
- id: fig1b-wt-startle-not-significant
  statement: In WT mice of the chronic protocol, startles appear smaller with ketamine than with saline,
    but the difference is not significant after correction for multiple comparisons.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 1; Figure 1B; Table
    1, Column 3
  quote: WT-Ket mice appeared to have smaller startles compared with WT-Sal mice, though this difference
    was not significant when corrected for multiple comparisons
  statistics:
  - test: Mann-Whitney test
    statistic: eta2 = 0.05
    p: 0.03
    corrected: Bonferroni (corrected alpha = 0.0125; the printed p is compared with it)
    n: 11 WT-Ket and 8 WT-Sal mice
  datasets:
  - "002175"
  criterion: A claim of absence, judged on the paper's MW test (T) of pure startle amplitude (S1),
    WT-Ket against WT-Sal, over mouse by age values (C1), at the corrected alpha of 0.0125.
    Reproduced when p >= 0.0125; not reproduced when p is below it. The direction and eta2 are given
    either way. The Figure 1 legend calls the same difference "modestly but significantly smaller",
    which holds only at alpha 0.05; that threshold is shown as a variant.
- id: table1-startle-genotype-age-interaction
  statement: Startle amplitude in the chronic protocol has no main effect of genotype but a significant
    interaction of genotype and age, as startles grow with age in WT and not in 5XFAD mice.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 1 (continued on page
    6); Figure 1B; Table 1, Column 2 and footnote a
  quote: While there was no main effect of genotype on startle responses, there was a significant
    interaction between genotype and age (Table 1, Column 2, SRH test), reflecting an increase in WT
    startles with age that was absent in 5XFAD mice
  statistics:
  - about: main effect of genotype
    test: Mann-Whitney test
    statistic: eta2 = 0
    p: 0.67
    n: 19 WT and 14 5XFAD mice
  - about: interaction of genotype and age
    test: Scheirer-Ray-Hare test
    statistic: eta2 = 0.07
    p: 0.02
    n: 19 WT and 14 5XFAD mice
  datasets:
  - "002175"
  criterion: Over mouse by age values (C) of pure startle amplitude (S), treatments pooled, an MW test
    of genotype and an SRH test of genotype by age, with the five ages as levels (T). Reproduced when
    the interaction has p < 0.05, the WT mean rises from p45 to p150 by more than the 5XFAD mean, and
    the MW test has p >= 0.05. Partially reproduced when only the interaction and its direction hold.
    Readings S1 and S2, C1 and C2 for the interaction; the absence of a main effect is judged on S1
    and C1.
- id: fig1b-saline-startle-decline
  statement: 5XFAD mice given chronic saline show a progressive reduction of startle with age that is
    not seen in 5XFAD mice given chronic ketamine.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 1 (continued on page
    6); Figure 1B
  quote: Thus 5XFAD mice that received chronic saline injections and behavioral testing showed a
    progressive reduction of startle responses ... but this reduction was not seen in mice that
    received chronic ketamine injections
  datasets:
  - "002175"
  criterion: The paper names no test of this trend, which it reads from the group means in Figure 1B,
    so it is judged on those means (S, C) at the five ages. Open is what counts as a progressive
    reduction. Readings are (a) the mean at p150 is below that at p45, and (b) the means also never
    rise by more than 1 SE from one age to the next. Reproduced when 5XFAD-Sal shows the reduction
    and the 5XFAD-Ket mean at p150 is not below its p45 mean. The mice's own changes from p45 to p150
    are shown.
- id: fig1cd-short-gaps-no-effect
  statement: In the chronic protocol, detection of 4 ms and 32 ms gaps shows no difference among groups,
    between genotypes or between treatments.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 2; Figure 1C and 1D;
    Table 1, 4ms and 32ms gaps
  quote: For gap detection, mice showed no treatment or genotype differences for shorter gaps (4 and 32
    ms
  statistics:
  - about: 4 ms, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.97
  - about: 4 ms, genotype
    test: Mann-Whitney test
    statistic: eta2 = 0
    p: 0.62
  - about: 4 ms, WT-Ket against WT-Sal
    test: Mann-Whitney test
    statistic: eta2 = 0
    p: 0.97
  - about: 4 ms, 5XFAD-Ket against 5XFAD-Sal
    test: Mann-Whitney test
    statistic: eta2 = 0
    p: 0.92
  - about: 32 ms, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.02
    p: 0.13
  - about: 32 ms, genotype
    test: Mann-Whitney test
    statistic: eta2 = 0.01
    p: 0.29
  - about: 32 ms, WT-Ket against WT-Sal
    test: Mann-Whitney test
    statistic: eta2 = 0.04
    p: 0.07
  - about: 32 ms, 5XFAD-Ket against 5XFAD-Sal
    test: Mann-Whitney test
    statistic: eta2 = 0.01
    p: 0.33
  datasets:
  - "002175"
  criterion: A claim of absence, judged on the paper's tests (T) of gap detection (S) over mouse by age
    values (C1), for each gap a KW test of the four groups, an MW test of genotype (alpha 0.05), and
    an MW test of treatment within each genotype (alpha 0.0125). Reproduced when none of the eight is
    significant; partially reproduced when the two KW tests are not but another test is; not
    reproduced when a KW test is. All p and eta2 are given.
- id: fig1e-256ms-group-effect
  statement: In the chronic protocol, detection of 256 ms gaps differs among the four groups.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 2; Figure 1E; Table
    1, Column 1
  quote: We did observe a significant effect among the four groups for 256ms gap detection
  statistics:
  - test: Kruskal-Wallis test
    statistic: eta2 = 0.09
    p: 0.0005
    n: 11 WT-Ket, 8 WT-Sal, 7 5XFAD-Ket and 7 5XFAD-Sal mice
  datasets:
  - "002175"
  criterion: KW test (T) of 256 ms gap detection (S) on the four groups, over mouse by age values (C).
    Reproduced when p < 0.05. Readings C1 and C2.
- id: fig1e-256ms-5xfad-deficit-worsens
  statement: 5XFAD mice of the chronic protocol detect 256 ms gaps less well than WT mice, and the
    deficit worsens with age.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 2; Figure 1E; Table
    1, Column 2 and footnote b
  quote: 5XFAD mice exhibited impaired 256ms gap detection that worsened with age relative to WTs
  statistics:
  - about: main effect of genotype
    test: Mann-Whitney test
    statistic: eta2 = 0.06
    p: 0.002
    n: 19 WT and 14 5XFAD mice
  - about: interaction of genotype and age
    test: Scheirer-Ray-Hare test
    statistic: eta2 = 0.07
    p: 0.01
    n: 19 WT and 14 5XFAD mice
  datasets:
  - "002175"
  criterion: Over mouse by age values (C) of 256 ms gap detection (S), treatments pooled, an MW test of
    genotype and an SRH test of genotype by age with the five ages as levels (T). Reproduced when both
    have p < 0.05, 5XFAD is lower overall, and the WT minus 5XFAD difference of means is larger at
    p150 than at p45. Partially reproduced when one of the two tests holds in the stated direction.
    Readings C1 and C2.
- id: fig1e-256ms-no-ketamine-effect-5xfad
  statement: Chronic ketamine has no effect on 256 ms gap detection in 5XFAD mice.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 2, last sentence;
    Figure 1E; Table 1, Column 3
  quote: Thus ketamine did not appear to have any effect on gap detection deficits in 5XFAD mice
  statistics:
  - test: Mann-Whitney test
    statistic: eta2 = 0.04
    p: 0.1
    corrected: Bonferroni (corrected alpha = 0.0125)
    n: 7 5XFAD-Ket and 7 5XFAD-Sal mice
  datasets:
  - "002175"
  criterion: A claim of absence, judged on the paper's MW test (T) of 256 ms gap detection (S),
    5XFAD-Ket against 5XFAD-Sal, over mouse by age values (C1), at the corrected alpha of 0.0125.
    Reproduced when p >= 0.0125. The direction and eta2 are given either way. The quoted sentence
    covers all gaps; the shorter ones are in fig1cd-short-gaps-no-effect.
- id: fig1e-256ms-wt-treatment-difference
  statement: In WT mice of the chronic protocol, 256 ms gap detection differs between ketamine and saline
    groups after correction, a difference already present at baseline that the paper attributes to
    cohort.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 2; Figure 1E; Table
    1, Column 3
  quote: While a significant effect of treatment was seen with WT mice (Table 1, Column 3, with
    correction for multiple comparisons), this is likely simply a cohort difference between Ket and
    Sal injected mice, as the two groups ... already differed at baseline
  statistics:
  - test: Mann-Whitney test
    statistic: eta2 = 0.06
    p: 0.01
    corrected: Bonferroni (corrected alpha = 0.0125)
    n: 11 WT-Ket and 8 WT-Sal mice
  datasets:
  - "002175"
  criterion: MW test (T) of 256 ms gap detection (S), WT-Ket against WT-Sal, over mouse by age values
    (C). Reproduced when p < 0.0125 with WT-Ket lower (Figure 1E) and the WT-Ket mean is also lower at
    p45. No test is reported for the baseline difference, so its direction alone is judged. Partially
    reproduced when only one of the two parts holds. Readings C1 and C2.
- id: fig1f-chronic-body-weight
  statement: Body weight in the chronic protocol does not differ among the four groups, by genotype or by
    treatment.
  source: Results, Effects of chronic ketamine on gap detection behavior, paragraph 3; Figure 1F
  quote: No differences in weight were observed among the four groups, or when data were analyzed by
    genotype or treatment
  datasets:
  - "002175"
  criterion: A claim of absence. The legend of Figure 1 refers to Table 1 for all statistics, but Table
    1 has no row for weight. The tests are those the Methods prescribe (T), a KW test of the four
    groups and MW tests of genotype and of treatment, at alpha 0.05, over one weight per mouse and age
    as plotted in Figure 1F. Reproduced when none is significant. How weights within an age are
    combined is open and taken as C1. "Treatment" may be tested (a) with genotypes pooled or (b)
    within each genotype at alpha 0.0125, as in Table 1; (b), the paper's form in this protocol, is
    judged and (a) is shown.
- id: fig2-no-plaques-in-wt
  statement: WT mice have no amyloid plaques, with no antibody labeling of Abeta42 in their sections in
    either protocol.
  source: Results, Effects of chronic ketamine on plaque load; Figure 2 legend; Results, Acute plaque
    load, last sentence
  quote: No antibody labeling was observed in sections from WT mice
  datasets:
  - "002037"
  criterion: Judged on sections of WT mice stained for Abeta42, by the plaque identification of (P), in
    ACtx and PRNc. Reproduced when no plaque is found in any WT mouse. The paper gives neither the
    number of WT mice sectioned nor a labeling threshold.
- id: fig2-chronic-no-effect-actx
  statement: Chronic ketamine does not change plaque coverage, plaque density or mean plaque size in the
    deep layers of auditory cortex of 5XFAD mice; these measures also do not differ among the four
    treatment by sex groups or by sex.
  source: Results, Effects of chronic ketamine on plaque load; Figure 2B to 2D; Table 2, ACtx rows
  quote: even in the deep layers of ACtx, we saw no significant effects among the four groups (male and
    female mice injected either with ketamine or saline), or when analyzing by treatment or sex for any
    of the plaque measures
  statistics:
  - about: coverage, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.71
  - about: coverage, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.01
    p: 0.73
    n: 7 5XFAD-Ket and 7 5XFAD-Sal mice
  - about: coverage, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.07
    p: 0.3
  - about: density, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.78
  - about: density, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.03
    p: 0.73
    n: 7 5XFAD-Ket and 7 5XFAD-Sal mice
  - about: density, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.06
    p: 0.35
  - about: mean size, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.5
  - about: mean size, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0
    p: 0.64
    n: 7 5XFAD-Ket and 7 5XFAD-Sal mice
  - about: mean size, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.02
    p: 0.17
  datasets:
  - "002037"
  criterion: A claim of absence, judged on the paper's tests (T) at alpha 0.05, one value per mouse for
    layers 5a to 6b (P). For each of the three measures, a KW test of the four treatment by sex groups
    and MW tests of treatment and of sex. Reproduced when none of the nine is significant; partially
    reproduced when the three treatment tests are not but another is; not reproduced when a treatment
    test is. How sections and layers are combined is open (P1 to P4); P1 with P3, the formula in the
    Methods applied to the region as a whole, is judged and the others are shown.
- id: fig2d-chronic-larger-plaques-prnc
  statement: Chronic ketamine increases mean plaque size in the caudal pontine reticular nucleus of
    5XFAD mice.
  source: Results, Effects of chronic ketamine on plaque load; Figure 2D; Table 2, Mean plaque size,
    PRNc
  quote: In PRNc, a significant treatment effect was seen for mean plaque size, with larger plaques
    observed in ketamine-treated compared with saline-treated 5XFAD mice
  statistics:
  - about: four treatment by sex groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.47
    p: 0.04
  - about: treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.29
    p: 0.04
    n: 7 5XFAD-Ket and 7 5XFAD-Sal mice
  datasets:
  - "002037"
  criterion: One mean plaque size per mouse in PRNc (P). Reproduced when the MW test of treatment (T) has
    p < 0.05 with larger plaques in 5XFAD-Ket and the KW test of the four treatment by sex groups has
    p < 0.05; partially reproduced when only the MW test holds. Readings P1 and P2, T1 and T2.
- id: table2-chronic-prnc-coverage-density
  statement: In PRNc, chronic ketamine does not change plaque coverage or plaque density.
  source: Results, Effects of chronic ketamine on plaque load; Figure 2B and 2C; Table 2, PRNc rows
  quote: Ketamine had almost no effect on Aß42 plaque measures (Figure 2). The only significant effect of
    ketamine we saw was an increase in mean plaque size in PRNc
  statistics:
  - about: coverage, four treatment by sex groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.96
  - about: coverage, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.01
    p: 0.64
  - about: density, four treatment by sex groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.75
  - about: density, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.02
    p: 0.6
  datasets:
  - "002037"
  criterion: A claim of absence, judged on the paper's MW tests of treatment (T) at alpha 0.05 on
    coverage and density in PRNc, one value per mouse (P1). Reproduced when neither is significant;
    not reproduced when either is. The KW tests and P2 are shown.
- id: fig3b-acute-startle-no-effect
  statement: Acute dosing with ketamine or saline has no significant effect on pure startle amplitude.
  source: Results, Effects of acute ketamine on gap detection behavior, paragraph 2; Figure 3B; Table 3,
    Pure startle
  quote: We found no significant effects on pure startle amplitude following acute dosing with ketamine
    or saline
  statistics:
  - about: four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.05
    p: 0.13
  - about: genotype
    test: Mann-Whitney test
    statistic: eta2 = 0.05
    p: 0.08
  - about: baseline against post, WT-Ket
    test: signed-rank test
    statistic: eta2 = 0.22
    p: 0.61
  - about: baseline against post, WT-Sal
    test: signed-rank test
    statistic: eta2 = 0.53
    p: 0.11
  - about: baseline against post, 5XFAD-Ket
    test: signed-rank test
    statistic: eta2 = 0.13
    p: 0.74
  - about: baseline against post, 5XFAD-Sal
    test: signed-rank test
    statistic: eta2 = 0.47
    p: 0.25
  datasets:
  - "002175"
  criterion: A claim of absence, judged on the paper's tests (T) at alpha 0.05 with the values of (A) and
    startle amplitude S1. Reproduced when none of the four SR tests of baseline against post is
    significant and neither the KW test of groups nor the MW test of genotype is; partially reproduced
    when only the SR tests are all without effect; not reproduced when an SR test is significant.
- id: fig3c-acute-256ms-genotype
  statement: In the acute protocol, 256 ms gap detection differs among the four groups, and this is
    attributable to genotype, with 5XFAD mice lower than WT.
  source: Results, Effects of acute ketamine on gap detection behavior, paragraph 2; Figure 3C; Table 3,
    256ms gaps
  quote: A significant difference among 5XFAD-Ket, 5XFAD-Sal, WT-Ket, and WT-Sal groups of mice for 256ms
    gap detection, and a trend for 32ms gap detection, (Figure 3C, Table 3, Column 1) were
    attributable to effects of genotype
  statistics:
  - about: four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.19
    p: 0.004
    n: 7 WT-Ket, 9 WT-Sal, 7 5XFAD-Ket and 6 5XFAD-Sal mice
  - about: genotype
    test: Mann-Whitney test
    statistic: eta2 = 0.22
    p: 0.0004
    n: 16 WT and 13 5XFAD mice
  datasets:
  - "002175"
  criterion: With the values of (A), a KW test of the four groups and an MW test of genotype (T) on 256
    ms gap detection (S). Reproduced when both have p < 0.05 and 5XFAD is lower than WT; partially
    reproduced when only the genotype test holds.
- id: fig3c-acute-32ms-genotype
  statement: In the acute protocol, 32 ms gap detection is lower in 5XFAD than in WT mice, while the
    difference among the four groups is only a trend.
  source: Results, Effects of acute ketamine on gap detection behavior, paragraph 2; Figure 3C; Table 3,
    32ms gaps
  quote: a trend for 32ms gap detection, (Figure 3C, Table 3, Column 1) were attributable to effects of
    genotype
  statistics:
  - about: four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.03
    p: 0.22
  - about: genotype
    test: Mann-Whitney test
    statistic: eta2 = 0.07
    p: 0.05
    p_relation: "<"
    n: 16 WT and 13 5XFAD mice
  datasets:
  - "002175"
  criterion: With the values of (A), an MW test of genotype (T) on 32 ms gap detection (S). Reproduced
    when p < 0.05 with 5XFAD lower than WT. The KW test of the four groups is reported and not judged,
    as the paper gives no threshold for a trend and prints p = 0.22.
- id: fig3c-acute-no-change-long-gaps
  statement: No group changes its 32 ms or 256 ms gap detection between baseline and the two weeks after
    a single injection of ketamine or saline.
  source: Results, Effects of acute ketamine on gap detection behavior, paragraph 2; Figure 3C; Table 3,
    Column 3
  quote: no group showed a significant change between baseline and the postinjection interval
  statistics:
  - about: 32 ms, WT-Ket
    test: signed-rank test
    statistic: eta2 = 0.25
    p: 0.5
  - about: 32 ms, WT-Sal
    test: signed-rank test
    statistic: eta2 = 0.06
    p: 0.86
  - about: 32 ms, 5XFAD-Ket
    test: signed-rank test
    statistic: eta2 = 0.26
    p: 0.5
  - about: 32 ms, 5XFAD-Sal
    test: signed-rank test
    statistic: eta2 = 0.04
    p: 0.92
  - about: 256 ms, WT-Ket
    test: signed-rank test
    statistic: eta2 = 0.06
    p: 0.87
  - about: 256 ms, WT-Sal
    test: signed-rank test
    statistic: eta2 = 0.34
    p: 0.31
  - about: 256 ms, 5XFAD-Ket
    test: signed-rank test
    statistic: eta2 = 0.19
    p: 0.61
  - about: 256 ms, 5XFAD-Sal
    test: signed-rank test
    statistic: eta2 = 0.04
    p: 0.92
  datasets:
  - "002175"
  criterion: A claim of absence, judged on the paper's SR tests (T) of baseline against post (A) in each
    group, for 32 and 256 ms gap detection (S), at alpha 0.05. Reproduced when none of the eight is
    significant. Partially reproduced when a WT group changes but neither 5XFAD group does; not
    reproduced when a 5XFAD group changes.
- id: fig3c-acute-4ms-improves
  statement: In the acute protocol, 4 ms gap detection improves from baseline to the post-injection
    sessions after both saline and ketamine, which the paper takes as an effect of repeated sessions
    and not of treatment.
  source: Results, Effects of acute ketamine on gap detection behavior, paragraph 2; Figure 3C; Table 3,
    4ms gaps, Column 3
  quote: Signed-rank comparisons of baseline and postinjection means did reveal effects for 4ms gap
    detection (Table 3, Column 3). However, these effects were seen following both saline and ketamine
    injections
  statistics:
  - about: WT-Ket
    test: signed-rank test
    statistic: eta2 = 0.89
    p: 0.02
    n: 7 mice
  - about: WT-Sal
    test: signed-rank test
    statistic: eta2 = 0.73
    p: 0.03
    n: 9 mice
  - about: 5XFAD-Ket (not significant)
    test: signed-rank test
    statistic: eta2 = 0.20
    p: 0.13
    n: 7 mice
  - about: 5XFAD-Sal
    test: signed-rank test
    statistic: eta2 = 0.81
    p: 0.05
    p_relation: "<"
    n: 6 mice
  datasets:
  - "002175"
  criterion: SR test (T) of baseline against post (A) for 4 ms gap detection (S) in each group.
    Reproduced when detection rises with p < 0.05 in at least one saline and one ketamine group and the
    mean rises in all four; partially reproduced when the mean rises in all four but the tests hold for
    one treatment only. Readings T1 and T2, which can differ here because the groups have 6 to 9 mice.
    The effect sizes printed as eta2 for this test fit Z divided by the square root of n, except that of
    5XFAD-Ket, which does not fit its p of 0.13.
- id: fig3d-acute-body-weight
  statement: Body weight in the acute protocol does not differ across groups, genotypes or treatments.
  source: Results, Effects of acute ketamine on gap detection behavior, paragraph 2, last sentence; Figure
    3D
  quote: Body weight showed no differences across groups, genotypes, or treatments
  datasets:
  - "002175"
  criterion: A claim of absence. The legend of Figure 3 refers to Table 3 for all statistics, but Table
    3 has no row for weight. The tests are those of the other rows of Table 3 (T) at alpha 0.05, a KW
    test of the four groups, an MW test of genotype, and an SR test of baseline against post in each
    group, on baseline and post weights (A) as plotted in Figure 3D. Reproduced when none is
    significant. An MW test of Ket against Sal is shown as a variant.
- id: fig4-acute-no-treatment-effect-actx
  statement: A single dose of ketamine does not significantly change plaque coverage, density or mean size
    in the deep layers of auditory cortex two weeks later; coverage and density are slightly lower with
    ketamine, with small effect sizes.
  source: Results, Acute plaque load; Figure 4A to 4C; Table 4, ACtx rows, Column 2
  quote: do appear to show a slight beneficial effect of ketamine treatment, which lowered plaque
    coverage and plaques/mm2, these effects were not significant and the effect sizes were small
  statistics:
  - about: coverage, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.05
    p: 0.42
    n: 7 5XFAD-Ket and 6 5XFAD-Sal mice
  - about: density, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.08
    p: 0.34
    n: 7 5XFAD-Ket and 6 5XFAD-Sal mice
  - about: mean size, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.03
    p: 0.52
    n: 7 5XFAD-Ket and 6 5XFAD-Sal mice
  datasets:
  - "002037"
  criterion: A claim of absence, judged on the paper's MW tests of treatment (T) at alpha 0.05 on the
    three measures, one value per mouse for layers 5a to 6b (P1 with P3; the other readings are
    shown). Reproduced when none is significant; not reproduced when any is. The direction and eta2 of
    coverage and density are given beside the paper's 0.05 and 0.08.
- id: fig4-acute-sex-effect-actx
  statement: In the acute protocol, plaque coverage and density in deep auditory cortex differ among the
    four treatment by sex groups, driven by greater coverage and density in females.
  source: Results, Acute plaque load; Table 4, ACtx rows, Columns 1 and 3
  quote: significant effects among the four groups (treatment X sex) were observed for % plaque coverage
    and plaques/mm2 (Table 4, Column 1). These effects were driven predominantly by robust sex effects,
    with significantly greater plaque coverage and density observed in females
  statistics:
  - about: coverage, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.63
    p: 0.04
  - about: density, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.67
    p: 0.04
  - about: coverage, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.62
    p: 0.007
  - about: density, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.62
    p: 0.007
  datasets:
  - "002037"
  criterion: One value per mouse for layers 5a to 6b (P). For coverage and for density, a KW test of the
    four treatment by sex groups and an MW test of sex (T). Reproduced when all four have p < 0.05 with
    females higher; partially reproduced when the sex tests hold for at least one measure. Readings P1
    and P2, P3 and P4, T1 and T2.
- id: fig4-acute-prnc-no-effect
  statement: In the acute protocol, no plaque measure in PRNc differs by group, treatment or sex.
  source: Results, Acute plaque load; Figure 4A to 4C; Table 4, PRNc rows
  quote: We found no effects of group, treatment, or sex on any plaque measures in PRNc
  statistics:
  - about: coverage, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.58
  - about: coverage, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.03
    p: 0.52
  - about: coverage, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.08
    p: 0.34
  - about: density, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0
    p: 0.59
  - about: density, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0
    p: 0.87
  - about: density, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.11
    p: 0.26
  - about: mean size, four groups
    test: Kruskal-Wallis test
    statistic: eta2 = 0.11
    p: 0.27
  - about: mean size, treatment
    test: Mann-Whitney test
    statistic: eta2 = 0.11
    p: 0.26
  - about: mean size, sex
    test: Mann-Whitney test
    statistic: eta2 = 0.21
    p: 0.11
  datasets:
  - "002037"
  criterion: A claim of absence, judged on the paper's tests (T) at alpha 0.05, one value per mouse in
    PRNc (P1; P2 is shown). For each measure, a KW test of the four treatment by sex groups and MW
    tests of treatment and of sex. Reproduced when none of the nine is significant; partially
    reproduced when the three treatment tests are not but another is; not reproduced when a treatment
    test is.
- id: acute-plaque-power-analysis
  statement: A power analysis indicates that an acute ketamine effect on plaque load as small as the one
    seen would need about 62 mice, against the 13 used, to be significant.
  source: Results, Acute plaque load
  quote: A power analysis indicated that for an effect this small to achieve significance, we would need
    to roughly quintuple our sample size (from n = 13 to n = 62 mice)
  datasets:
  - "002037"
  depends_on:
  - fig4-acute-no-treatment-effect-actx
  expected:
    quantity: total number of mice needed
    value: 62
    tolerance: 6.2
    unit: mice
  criterion: The paper gives neither the method, the power nor the alpha. The effect is that of treatment
    on ACtx plaque load, read as (a) coverage (eta2 = 0.05) or (b) density (eta2 = 0.08). "To achieve
    significance" is read as (c) the sample at which the same effect size gives p = 0.05 in the MW
    test, or (d) the sample that detects it with a set power, for which 0.8 at two-sided alpha 0.05 is
    the common choice and not the paper's. Reproduced when the total is within tolerance under any
    reading, with the effect size measured from the data. Every combination is shown.
- id: fig5a-chronic-p120-startle
  statement: At p120, chronic 5XFAD-Ket mice have larger startles than chronic 5XFAD-Sal mice (eta2 =
    0.18), while ketamine has no effect on startle in acute 5XFAD mice.
  source: Results, Protocol effects on behavior; Figure 5A
  quote: chronic 5XFADKet mice had significantly greater startles relative to chronic 5XFAD-Sal mice (see
    Figure 1B). At p120, this effect is robust (η2 = 0.18). In contrast, ketamine had no effect on
    startles in the acute protocol
  datasets:
  - "002175"
  expected:
    quantity: eta2 of treatment on chronic 5XFAD startle at p120
    value: 0.18
    tolerance: 0.018
  criterion: Pure startle amplitude (S) at p120, 5XFAD-Ket against 5XFAD-Sal, eta2 from the MW test (T)
    as Z^2/N. Chronic values are one per mouse for the p120 week (C). No p is printed for p120; with 14
    mice an eta2 of 0.18 corresponds to p of about 0.11, so the word "significantly" is read as resting
    on Figure 1B, and significance at p120 is reported and not required. Reproduced when 5XFAD-Ket is
    larger in the chronic mice with eta2 within tolerance and the MW test of Ket against Sal in acute
    5XFAD mice has p >= 0.05; partially reproduced when the direction and the acute result hold but
    eta2 is out of tolerance. Readings S1 and S2, C1 and C2, and R1 and R2 for the acute value; the
    acute absence is judged on S1 and R1.
- id: fig5a-chronic-ket-matches-acute
  statement: At p120, startles of chronic 5XFAD-Ket mice are comparable to those of acute 5XFAD-Ket and
    5XFAD-Sal mice, so that it is the chronic saline group that is reduced.
  source: Results, Protocol effects on behavior; Figure 5A
  quote: illustrates that chronic 5XFAD-Ket startles were comparable to those of both 5XFAD-Ket and
    5XFAD-Sal acute mice
  datasets:
  - "002175"
  criterion: The paper shows group means with SE and names no test. Values as in fig5a-chronic-p120-startle.
    "Comparable" is open. Readings are (a) the mean +/- SE of chronic 5XFAD-Ket overlaps that of each
    acute group, as in Figure 5A, and (b) MW tests, the paper's test for two groups (Methods,
    Statistics), of chronic 5XFAD-Ket against each acute group have p >= 0.05. Reproduced when the
    groups are comparable and the chronic 5XFAD-Sal mean is the lowest of the four. The outcome is the
    one both readings give.
- id: fig5bc-chronic-better-4ms
  statement: At p120, mice of the chronic protocol detect 4 ms gaps better than mice of the acute
    protocol.
  source: Results, Protocol effects on behavior; Figure 5B and 5C
  quote: Chronic mice exhibited significantly better 4ms gap detection compared with acute mice
  statistics:
  - test: Mann-Whitney test
    statistic: eta2 = 0.07
    p: 0.03
    n: 33 chronic and 29 acute mice
  datasets:
  - "002175"
  criterion: MW test (T) of 4 ms gap detection (S) at p120, chronic against acute, genotypes and
    treatments pooled, one value per mouse (arithmetic gives N = 62, all mice). Reproduced when p < 0.05
    with chronic higher; partially reproduced when chronic is higher without significance. Readings C1
    and C2 for the chronic value, R1 and R2 for the acute value.
- id: fig5bc-genotype-trend-acute-only
  statement: At p120, an effect of genotype on gap detection trends toward significance in acute mice but
    not in chronic mice.
  source: Figure 5B and 5C legend
  quote: An effect of genotype also trended toward significance for acute mice, but not chronic mice
  datasets:
  - "002175"
  criterion: The paper gives no test, p or gap duration for this sentence. The test for one factor is MW
    (Methods, Statistics), here WT against 5XFAD with treatments pooled at p120, on values as in
    fig5bc-chronic-better-4ms. The gap is open. Readings are (a) 4 ms, the subject of the sentence
    before it, (b) each of the three gaps, holding if any acute gap shows it and no chronic gap does,
    and (c) the mean over the three gaps. No range is given for a trend, so it is read as p < 0.1, a
    common choice that is not the paper's. Reproduced when p < 0.1 with 5XFAD lower in acute mice and p
    >= 0.1 in chronic mice, under any reading. The p-values are given for all.
- id: fig6a-chronic-actx-correlation
  statement: In chronic 5XFAD mice at p150, 32 ms gap detection falls as plaque coverage and mean plaque
    size in auditory cortex rise.
  source: Results, Behavior correlates with plaque load; Figure 6A; Table 5, Chronic, primary auditory
    cortex
  quote: For chronic mice (p150), 32ms gap detection decreased as both % plaque coverage and mean plaque
    size in ACtx increased
  statistics:
  - about: 32 ms gap detection against coverage
    test: Pearson correlation
    statistic: r2 = 0.30
    p: 0.04
    n: 14 5XFAD mice
  - about: 32 ms gap detection against mean plaque size
    test: Pearson correlation
    statistic: r2 = 0.35
    p: 0.02
    n: 14 5XFAD mice
  datasets:
  - "002037"
  - "002175"
  expected:
  - quantity: r2, 32 ms gap detection against coverage
    value: 0.30
    tolerance: 0.03
  - quantity: r2, 32 ms gap detection against mean plaque size
    value: 0.35
    tolerance: 0.035
  criterion: Pearson correlation over mice (R) of p150 gap detection (S, C) with each plaque measure (P).
    Reproduced when both are negative with p < 0.05 and r2 within tolerance; partially reproduced when
    both are negative with p < 0.05 and an r2 is out of tolerance, or when one of the two is fully
    met. Readings R3 and R4, C1 and C2, P1 and P2.
- id: fig6b-acute-actx-correlation
  statement: In acute 5XFAD mice, 4 ms and 32 ms gap detection fall as plaque coverage and density in
    auditory cortex rise.
  source: Results, Behavior correlates with plaque load; Figure 6B; Table 5, Acute, primary auditory
    cortex
  quote: For acute mice (p120), both 4ms and 32ms gap detection decreased as % plaque coverage and
    plaques/mm2 in ACtx increased
  statistics:
  - about: 4 ms against coverage
    test: Pearson correlation
    statistic: r2 = 0.53
    p: 0.005
  - about: 4 ms against density
    test: Pearson correlation
    statistic: r2 = 0.49
    p: 0.01
  - about: 32 ms against coverage
    test: Pearson correlation
    statistic: r2 = 0.45
    p: 0.02
  - about: 32 ms against density
    test: Pearson correlation
    statistic: r2 = 0.44
    p: 0.02
  datasets:
  - "002037"
  - "002175"
  expected:
  - quantity: r2, 4 ms against coverage
    value: 0.53
    tolerance: 0.053
  - quantity: r2, 4 ms against density
    value: 0.49
    tolerance: 0.049
  - quantity: r2, 32 ms against coverage
    value: 0.45
    tolerance: 0.045
  - quantity: r2, 32 ms against density
    value: 0.44
    tolerance: 0.044
  criterion: Pearson correlation over mice (R) of gap detection (S) with each plaque measure (P).
    Reproduced when all four are negative with p < 0.05 and r2 within tolerance; partially reproduced
    when at least two are negative with p < 0.05. Readings R1 and R2, R3 and R4, P1 and P2. The
    number of mice is given, as the printed p and r2 fit 12 mice for some pairs and 13 for others.
- id: fig6c-acute-prnc-correlation
  statement: In acute 5XFAD mice, 32 ms and 256 ms gap detection fall as plaque coverage in PRNc rises,
    and startle amplitude and detection of all three gaps fall as plaque density in PRNc rises.
  source: Results, Behavior correlates with plaque load; Figure 6C; Table 5, Acute, caudal pontine
    reticular nucleus
  quote: In these mice, % plaque coverage correlated inversely with 32ms and 256ms gap detection, and
    plaques/mm2 increased as each of the behavioral measures decreased
  statistics:
  - about: 32 ms against coverage
    test: Pearson correlation
    statistic: r2 = 0.40
    p: 0.02
  - about: 256 ms against coverage
    test: Pearson correlation
    statistic: r2 = 0.49
    p: 0.009
  - about: pure startle against density
    test: Pearson correlation
    statistic: r2 = 0.43
    p: 0.02
  - about: 4 ms against density
    test: Pearson correlation
    statistic: r2 = 0.35
    p: 0.04
  - about: 32 ms against density
    test: Pearson correlation
    statistic: r2 = 0.45
    p: 0.01
  - about: 256 ms against density
    test: Pearson correlation
    statistic: r2 = 0.46
    p: 0.01
  datasets:
  - "002037"
  - "002175"
  expected:
  - quantity: r2, 32 ms against coverage
    value: 0.40
    tolerance: 0.04
  - quantity: r2, 256 ms against coverage
    value: 0.49
    tolerance: 0.049
  - quantity: r2, pure startle against density
    value: 0.43
    tolerance: 0.043
  - quantity: r2, 4 ms against density
    value: 0.35
    tolerance: 0.035
  - quantity: r2, 32 ms against density
    value: 0.45
    tolerance: 0.045
  - quantity: r2, 256 ms against density
    value: 0.46
    tolerance: 0.046
  criterion: Pearson correlation over mice (R) of each behavioral measure (S) with coverage and density in
    PRNc (P). Reproduced when all six are negative with p < 0.05 and r2 within tolerance; partially
    reproduced when at least three are negative with p < 0.05. Readings R1 and R2, P1 and P2, and S1
    and S2 for startle.
- id: table5-chronic-prnc-no-correlation
  statement: In chronic 5XFAD mice, no plaque measure in PRNc correlates with startle or gap detection.
  source: Results, Behavior correlates with plaque load; Table 5, Chronic, caudal pontine reticular
    nucleus
  quote: In PRNc, plaque metrics were similarly correlated with gap detection, but only in acute mice
  statistics:
  - about: smallest p of the 12 correlations, 32 ms against mean plaque size
    test: Pearson correlation
    statistic: r2 = 0.25
    p: 0.07
    n: 14 5XFAD mice
  datasets:
  - "002037"
  - "002175"
  criterion: A claim of absence, judged on the paper's Pearson correlations (R) at alpha 0.05, of p150
    startle and of 4, 32 and 256 ms gap detection (S1, C1) with coverage, density and mean plaque size
    in PRNc (P1). Reproduced when none of the 12 is significant; not reproduced when any is. All r2 are
    given beside Table 5.
- id: ketamine-no-effect-on-correlations
  statement: Ketamine does not change the strength of the correlations between plaque load and gap
    detection deficits.
  source: Introduction, last paragraph
  quote: We found strong correlations between plaque load and gap detection deficits, but ketamine had no
    effect on the strength of these correlations
  datasets:
  - "002037"
  - "002175"
  depends_on:
  - fig6a-chronic-actx-correlation
  - fig6b-acute-actx-correlation
  - fig6c-acute-prnc-correlation
  criterion: The paper states this in the Introduction and Abstract and reports no test for it. The Methods
    name none, and the Results only pool the treatments because gap detection showed no treatment
    effect. The test is therefore open. The readings the text allows compare Pearson correlations
    computed for 5XFAD-Ket and for 5XFAD-Sal mice, for the 12 pairs significant in Figure 6, as (a) the
    difference of the two r by Fisher's z, or (b) the interaction of treatment and plaque measure in a
    linear regression, at alpha 0.05. Neither test is the paper's. With 4 to 7 mice per group both have
    little power, so a result without effect is weak support. Both are shown with the r of each group;
    the author decides whether a choice can be defended or the claim is methods_underspecified.
E
python tools/claims_check.py claims/wright-2025.yaml paper/10.3389-fnagi.2025.1505908.txt; grep -nE "—|\brather\b" claims/wright-2025.yaml
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/wright-2025.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
print({tuple(c['datasets']) :sum(x['datasets']==c['datasets'] for x in d) for c in d})
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i "s/With 4 to 7 mice per group both have/With 6 or 7 mice per group both have/; s/The mice's own changes from p45 to p150/Each mouse's change from p45 to p150/" claims/wright-2025.yaml
python tools/claims_check.py claims/wright-2025.yaml paper/10.3389-fnagi.2025.1505908.txt; grep -n "6 or 7 mice\|Each mouse's" claims/wright-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/wright-2025.yaml` with 34 claims, and the checker reports 0 problems.

**Text read**
- I read the version of record (3 February 2025): main text, Methods, legends and Tables 1 to 5. I opened PDF pages 4 to 11 for the figures and tables.
- The paper mentions no supplement and links no analysis code.
- For the datasets, I saw only the titles and descriptions on the archive.

**Counts**

| | Claims |
|---|---|
| With a quote | 34 |
| With statistics | 25 (85 p-values) |
| With a criterion | 34 |
| With expected values | 5 |
| Resting on 002175 only | 21 |
| Resting on 002037 only | 8 |
| Resting on both | 5 |

**Settled from the paper's own numbers**
- **Unit of the behavior tests:** the paper does not state it. The printed p and η² fit one value per mouse and age in the chronic protocol (N = 165). In the acute protocol they fit one baseline and one post value per mouse (N = 58). The other units I tried do not fit.
- **Chronic baseline:** the Methods say seven days from p45. Figure 1A and the "sixteen previous" sessions imply a single p45 session, which the criteria use.

**Left open, with the readings named**
- **Startle per session:** median or mean over trials.
- **Combining a week's sessions:** mean or median.
- **p-values:** normal approximation or exact. This matters most for the acute groups of 6 to 9 mice.
- **Plaque measures:** sections summed or averaged, and deep layers pooled or averaged.
- **Acute "p120" behavior:** mean of the 7 post-injection sessions (supported by the figures) or the p120 session alone.
- **Auditory cortex layers in the correlations:** all layers (supported by the Figure 6 axes) or layers 5a to 6b.
- **Wording with no stated threshold or test:** "progressive reduction", "comparable" and "trended". The body weight tests also have no printed results, so the criterion uses the tests the Methods prescribe.
- **Power analysis:** method, power and alpha are not given.

**Missing from the paper**
- There is no test behind the statement that ketamine did not change the strength of the correlations. The claim offers two possible tests and flags it as possibly `methods_underspecified`.
- There is no threshold for calling a plaque; outlining was manual. The description of 002037 mentions raw images of 5XFAD mice only, with no plaque counts, outlines or wild-type sections. The histology and correlation claims may be hard to test from it.

**Inconsistencies noted in the file**
- The Figure 1 legend calls the WT startle difference significant; the Results say it is not after correction.
- Figure 5A prints n = 8 for chronic 5XFAD-Sal, against 7 elsewhere.
- Table 4 fits 12 mice better than the stated 13.
- The acute 5XFAD-Ket 4 ms effect size does not fit its p-value.
- The η² of 0.18 at p120 corresponds to p of about 0.11, although the text calls the difference significant.
- The archive describes 10 acute histology mice; the paper reports 13.

## End of run

22 turns, 4 minutes, $1.77 at API prices, result: success.
