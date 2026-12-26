# chandak-2023 · claims · run 51902832772

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rl -i "22656154\|chandak" --include=* . 2>/dev/null | grep -v '^./.git/' | head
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
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{if(f)exit} f' docs/protocol.md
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
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/match/figshare-22656154.yaml papers/datasets/chandak-2023.yaml; grep -n -B2 -A25 22656154 targets/figshare.json papers/manifest.yaml | head -120; ls -la paper; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#\|^---\|^===" paper/*.txt | head -80; fold -s -w 4000 paper/*.txt | sed -n '9,110p' | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-40443-2.txt",
 "offset": 11,
 "limit": 117,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-40443-2.txt",
 "offset": 128,
 "limit": 220,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '340,2607p' paper/*.txt | grep -n "^#\|^---\|^===\|Supp.*Fig\|^\f" | cut -c1-200 | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '347,581p' paper/*.txt; sed -n '2600,2607p' paper/*.txt; which pdftoppm pdftotext; python -c "import fitz" ; python -c "import pypdf"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '581,2600p' paper/*.txt | grep -n -i "code\|softmax\|lasso\|gradient\|shuffl\|R2\|p <\|binomial\|figshare\|p-value\|statist" | cut -c1-260
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '450,520p' paper/*.txt; sed -n '880,1500p' paper/*.txt | cut -c1-400 | grep -v '^ *$' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1500,2230p' paper/*.txt | cut -c1-400 | grep -v '^ *$' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-40443-2.supp1.pdf",
 "pages": "4-16"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The peer review file prints the numbers behind Fig. 6 and Fig. 7b, so I need to look at those pages. I'm checking which PDF tools are available and reading the rest of the replies.

**Agent calls Bash**

```bash
which mutool gs convert magick qpdf node chromium google-chrome libreoffice; python -c "import pypdfium2" ; python -V; mkdir -p $TMPDIR/pk; pip install --target $TMPDIR/pk pypdfium2 pillow 2>&1 | tail -2; df -h $TMPDIR | tail -1
```

**Agent calls Bash**

```bash
sed -n '880,1290p' paper/*.txt | cut -c1-400 | grep -v '^ *$' | head -c 29000
```

**Agent calls Bash**

```bash
sed -n '2230,2600p' paper/*.txt | cut -c1-400 | grep -v '^ *$' | head -c 29000
```

```
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
/usr/bin/chromium
/usr/bin/google-chrome
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Python 3.13.18

Successfully installed pillow-13.0.0 pypdfium2-5.16.0
/dev/root       145G   61G   85G  42% /tmp/claude-1001
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

Rendering the pages that carry numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/pk')
import pypdfium2 as p
D='paper/10.1038-s41467-023-40443-2.'
for f,pg,s in [('supp2',[33,8,9,12,13,17,18,20,50,53],2.0),('supp1',[4,6,10,12,14,16],2.0)]:
    d=p.PdfDocument(D+f+'.pdf')
    for n in pg: d[n-1].render(scale=s).to_pil().save(f"{os.environ['TMPDIR']}/{f}_{n}.png")
E
python -I $TMPDIR/r.py; ls $TMPDIR/*.png; echo $TMPDIR; which tesseract
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp2_33.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp2_17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp2_20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp2_53.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_14.png"
}
```

Result: no output.

**Agent**

The supplement PDFs lack the main-text figures. The paper is open access, so I'll try to view its figure images on the publisher's site. I won't open the source data or the deposit.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p figs && for i in 1 2 4 5 6 7 8; do curl -sSL -m 60 -o figs/f$i.png -w "$i %{http_code} %{content_type} %{size_download}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41467-023-40443-2/MediaObjects/41467_2023_40443_Fig${i}_HTML.png"; done; file figs/*
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/r2.py <<'E'
import sys,os
T=os.environ['TMPDIR']
sys.path.insert(0,T+'/pk')
import pypdfium2 as p
D='paper/10.1038-s41467-023-40443-2.'
d=p.PdfDocument(D+'supp2.pdf')
pg=d[32]; print(pg.get_size(),pg.get_mediabox(),pg.get_cropbox())
tp=pg.get_textpage(); t=tp.get_text_range(); i=t.find('0.93'); print(i,tp.get_charbox(i) if i>=0 else t[:300])
for o in pg.get_objects(max_depth=3):
    if o.type==3: print('img',[round(x) for x in o.get_bounds()])
for n in range(len(d)):
    x=d[n].get_textpage().get_text_range()
    if '0.93' in x: print('page',n+1)
s=p.PdfDocument(D+'supp1.pdf')
for n in (8,16): s[n-1].render(scale=2).to_pil().save(f"{T}/supp1_{n}.png")
E
python -I $TMPDIR/r2.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_16.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/r3.py <<'E'
import sys,os
T=os.environ['TMPDIR']
sys.path.insert(0,T+'/pk')
import pypdfium2 as p
D='paper/10.1038-s41467-023-40443-2.'
s=p.PdfDocument(D+'supp1.pdf')
s[1].render(scale=3).to_pil().save(f"{T}/supp1_2.png")
E
python -I $TMPDIR/r3.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp2_18.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp1_2.png"
}
```

Result: no output.

## Prompt

[Image: original 1836x2376, displayed at 1545x2000. Multiply coordinates by 1.19 to map to original image.]

**Agent calls Bash**

```bash
python - <<'E'
try:
    from scipy.stats import binom
except ImportError:
    from math import comb
    class binom:
        pmf=staticmethod(lambda k,n,p: comb(n,k)*p**k*(1-p)**(n-k))
        cdf=staticmethod(lambda k,n,p: sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1)))
for m in (9,9.5,10):
    p=m/26
    print(m,[(k,round(binom.cdf(k,26,p),3)) for k in range(3,8)],[(k,round(1-binom.cdf(k-1,26,p),3)) for k in range(12,17)])
E
ls claims | head; grep -ln "figshare" claims/*.yaml | head -3; head -30 $(ls claims/*.yaml | grep -v fouke | tail -1)
```

```
9 [(3, 0.008), (4, 0.027), (5, 0.07), (6, 0.151), (7, 0.273)] [(12, 0.151), (13, 0.077), (14, 0.034), (15, 0.013), (16, 0.005)]
9.5 [(3, 0.005), (4, 0.017), (5, 0.047), (6, 0.109), (7, 0.21)] [(12, 0.206), (13, 0.112), (14, 0.054), (15, 0.023), (16, 0.008)]
10 [(3, 0.003), (4, 0.01), (5, 0.031), (6, 0.076), (7, 0.157)] [(12, 0.27), (13, 0.157), (14, 0.081), (15, 0.037), (16, 0.014)]
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
anderson-2025.yaml
andreassen-2022.yaml
claims/alasfour-2024.yaml
claims/andreassen-2022.yaml
claims/bellet-2021.yaml
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/chandak-2023.yaml <<'E'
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
#
# Data the paper used, as it reports them. Locusts (Schistocerca americana), young adults of
# either sex.
# (1) Innate behavior: 26 locusts (13 male, 13 female), 22 odorants once each in pseudorandom
#     order, 4 s pulses, palp-opening response (POR) scored 0 or 1; a 26 by 22 matrix, with the
#     trial order. A further 20 naive locusts had six presentations of hexanol.
# (2) Electrophysiology: 89 projection neurons (PNs) from 26 locusts, 22 odorants, ten trials
#     each, 4 s pulses; spike times or binned counts around the pulse. ON is the 4 s of odor, OFF
#     the 4 s after it.
# (3) Conditioning: palp separation tracked at 30 frames per s in the unrewarded test, four test
#     odorants (hexanol, isoamyl acetate or IAA, benzaldehyde, citral), eight training paradigms:
#     ON with each of the four odorants, OFF with hexanol or benzaldehyde at 0.5, 2 or 4 s gaps.
# (4) Behaving locusts: multi-unit RMS signals from 20 locusts (10 trained on hexanol, 10 on
#     benzaldehyde), six odorants, five trials before and five after training.
# (5) From outside: vapor pressures (The Good Scents Company), NMR and IR spectra.
# The odorants, in decreasing innate preference (Supplementary Figure 5b): hexanol 10%, hexanol
# (1%), IAA, 2-octanol, hexanal, 2-heptanone, anisole, hexanol 0.1%, M-salicylate, L-carvone,
# eucalyptus, guaiacol, cyclohexanone, benzaldehyde, geraniol, ethyl acetate, alpha-pinene,
# 1-octen-3-ol, neem, garlic, citral, linalool. Appetitive are the first five; unappetitive are
# neem, garlic, citral and linalool (Supplementary Figure 1a); the other 13 are neutral.
# "Non-appetitive" is neutral and unappetitive together (Results).
#
# Points where the paper disagrees with itself, used in the criteria.
# - Preference index. The Methods subtract the median normalized score over odorants. The indices
#   printed in Supplementary Figure 3 (0.31, 0.31, -0.11, -0.23) fit subtraction of the mean: the
#   counts readable in Supplementary Figure 1a give a mean score near 0.38 and a median near 0.33.
# - Training group sizes. Rebuttal Figure 14a labels benzaldehyde-ON n = 10 and citral-ON n = 18,
#   but its fractions (0.39 and 0.60) are only possible with 18 and 10, and Supplementary Figure
#   8d gives 18 for benzaldehyde-ON.
# - Supplementary Figure 8a. The legend prints R2 = 0.78, p = 8.4*10-18; the figure prints
#   R = 0.73, p = 2.3*10-14.
# - Figure 7b. The legend gives n-2 degrees of freedom with 158 time points; the p-values in the
#   rebuttal version fit 100 time points, the length the Methods give per odorant.
schema_version: 2
paper: doi:10.1038/s41467-023-40443-2
claims:
- id: fig1c-preference-classes
  statement: The 22 odorants evoke a broad range of innate palp-opening preferences, highest for
    hexanol at 10% and lowest for linalool, and a binomial test sorts them into appetitive, neutral
    and unappetitive odorants.
  source: Results, Innate appetitive preferences, paragraph 2; Figure 1b and 1c; Supplementary
    Figures 1a and 3
  quote: we obtained a broad range of preferences for the odor panel. Hexanol (at 10% v/v; leftmost
    odorant; x axis), a green-leaf volatile, had the highest preference, whereas linalool
    (rightmost odorant; x axis), a pesticide, had the lowest preference
  expected:
  - quantity: preference index, hexanol (1%)
    value: 0.31
    tolerance: 0.031
  - quantity: preference index, isoamyl acetate
    value: 0.31
    tolerance: 0.031
  - quantity: preference index, benzaldehyde
    value: -0.11
    tolerance: 0.011
  - quantity: preference index, citral
    value: -0.23
    tolerance: 0.023
  criterion: Normalized score is the number of locusts with a POR over 26, and the preference index
    subtracts a central value over the 22 odorants (Methods, Preference index). The Methods say
    the median; the values printed in Supplementary Figure 3 fit the mean. Readings are (a) the
    median and (b) the mean. The classes come from a one-sided binomial test at P < 0.1 (Figure 1c
    legend, "deviation from the median response"), whose null probability is the same central
    value, (a) or (b). Reproduced when, under one reading, hexanol 10% is highest and linalool
    lowest, the four indices are within tolerance, and the test gives the paper's five appetitive
    odorants (hexanol 10%, hexanol, IAA, 2-octanol, hexanal) and four unappetitive ones (neem,
    garlic, citral, linalool; colors of Supplementary Figure 1a). Partially reproduced when the
    two extremes hold but the indices or the classes do not.
- id: supp1a-no-sex-difference
  statement: Innate palp-opening responses do not differ significantly between male and female
    locusts for any odorant.
  source: Results, Innate appetitive preferences, paragraph 2; Supplementary Figure 1a
  quote: While appetitive preferences for certain odorants did vary between males and females in our
    dataset (e.g., hexanal and garlic), these differences were not significant
  statistics:
  - test: two-sided t-test, per odorant
    p: 0.1
    p_relation: ">"
    n: 13 male and 13 female locusts
  criterion: A claim of absence, judged on the paper's test. For each odorant, a two-sided
    two-sample t-test of the binary scores of 13 males against 13 females (Supplementary Figure 1a
    legend), uncorrected. Reproduced when P > 0.1 for all 22 odorants, and not reproduced when any
    falls at or below 0.1. The differences in counts are given either way.
- id: fig1d-vapor-pressure
  statement: The vapor pressure of the odorants poorly explains the number of palp-opening responses
    they evoke, with or without the outlier ethyl acetate.
  source: Results, Innate appetitive preferences, paragraph 3; Figure 1d; Supplementary Figure 1b
  quote: a regression between the vapor pressure of the stimuli against the behavioral responses
    poorly explained the observed POR trend
  data: with_inputs
  depends_on:
  - fig1c-preference-classes
  expected:
    quantity: R2 of vapor pressure against POR count, 17 odorants without ethyl acetate
    value: 0.1
    tolerance: 0.05
  criterion: Linear regression between vapor pressure and the POR total score over the odorants at
    1% with vapor pressures, 18 of them, without neem and garlic (Methods, Vapor pressure
    analysis), and again without ethyl acetate. R2 is printed to one decimal (0.1), so the
    tolerance is the rounding. Reproduced when the 17-odorant R2 is within tolerance and the
    18-odorant R2 is at most 0.15, the top of the value the paper calls "a very poor correlation"
    (Supplementary Figure 1b legend). The text supplied does not print the R2 of Figure 1d. The
    vapor pressures are from The Good Scents Company database, which the paper does not tabulate.
- id: fig1e-no-fatigue
  statement: The number of palp-opening responses does not fall over the 22 trials; it rises
    slightly (R2 = 0.23).
  source: Results, Innate appetitive preferences, paragraph 4; Figure 1e; Supplementary Figure 1c
  quote: our results indicate that locust performance remains robust and even slightly increased as
    the experiment progressed ( R 2 = 0.23
  expected:
    quantity: R2 of POR count against trial number
    value: 0.23
    tolerance: 0.023
  criterion: Linear regression of the number of locusts, of 26, with a POR in each trial on the
    trial number, 1 to 22 (Figure 1e legend). Reproduced when R2 is within tolerance and the slope
    is positive. It needs the order in which each locust received the odorants.
- id: fig1f-monte-carlo-converges
  statement: Preference indices from any random subset of eighteen or more locusts agree with those
    of all 26 locusts (R2 above 0.95).
  source: Results, Innate appetitive preferences, paragraph 4; Figure 1f
  quote: the results converged when any random subset of eighteen or more locusts was used to
    calculate behavioral preference indices for different odorants
  depends_on:
  - fig1c-preference-classes
  criterion: For each n from 1 to 26, 100 random subsets of n locusts; preference indices of the 22
    odorants from each subset, compared by R2 with those from all locusts (Methods, Monte Carlo
    simulations for evaluating behavioral stability; the "22 locusts" there is read as 26).
    Sampling is without replacement ("any n-locusts-out-of-26", Figure 1f legend). The order of
    averaging is open. Readings are (a) R2 for each subset, then the mean over 100 (legend, "mean
    ± s.e.m. correlation values across 100 random simulations"), and (b) the index averaged over
    the 100 subsets, then one R2 (Methods, "computed an average preference index, which was then
    compared"). Reproduced when, under one reading, R2 is above 0.95 for every n above 18 (legend);
    n = 18, which the Results include and the legend does not, is reported. The random seed is a
    standard choice.
- id: supp1d-repeated-presentation
  statement: Naive locusts respond consistently to hexanol when it is presented six times.
  source: Results, Innate appetitive preferences, paragraph 4; Supplementary Figure 1d
  quote: Our results indicate that the locusts’ PORs remained consistent even when the same odorant
    was encountered in a recurring fashion
  expected:
    quantity: fraction of the 120 presentations (20 locusts, six trials) with a POR, counted in
      Supplementary Figure 1d
    value: 0.933
    tolerance: 0.0933
  criterion: The paper names no measure or test of consistency; it shows the 20 by 6 matrix, in
    which 112 of 120 cells are palp openings and no trial has fewer than 17 of 20. Reproduced when
    the fraction is within tolerance and at least 17 of 20 locusts respond in each of the six
    trials, as in the figure.
- id: fig2d-responses-follow-valence
  statement: Odorants of higher valence activate more projection neurons during (ON) and after (OFF)
    the odor than odorants of lower valence, while inhibition grows as odorants become less
    appetitive.
  source: Results, Individual projection neuron responses, paragraph 2; Figure 2d
  quote: On average, odorants with higher valence elicited stronger ON and OFF responses across more
    PNs than those with lower valence, while inhibition increased as the odorants became less
    appetitive
  criterion: PNs are classified per odorant as in the Methods, Projection neuron response
    classification. ON-responsive is firing 6.5 s.d. above the mean of the 2 s before the odor in
    at least five of ten trials during the ON period; OFF-responsive is the same in the OFF period;
    inhibited is no bin above 2 s.d. of baseline during the odor and a 4 s mean rate below baseline,
    in at least five of ten trials. Bins are 50 ms (Methods, Dimensionality reduction), and a
    response is a peak bin above threshold (Figure 10c legend). Open is whether baseline mean and
    s.d. are taken (a) in each trial or (b) over the ten trials of the odorant; both are run. The
    paper gives no test of the trend. Readings of it are (i) the sign of the correlation over 22
    odorants between the number of PNs and the normalized POR score, and (ii) the mean number for
    the five appetitive against the 17 non-appetitive odorants. Reproduced when, under one reading,
    ON and OFF counts rise and inhibited counts fall with valence; partially reproduced when two of
    the three hold.
- id: fig2f-pn-selectivity
  statement: Most projection neurons respond to two or more odorants during the odor (84 of 89), few
    to ten or more (11 of 89), and tuning is more selective after the odor (70 of 89 to two or more,
    three to more than ten).
  source: Results, Individual projection neuron responses, paragraph 4; Figure 2f
  quote: We found that most PNs responded to at least two odorants or more during the ON period
    (84/89 PNs) and a small fraction of neurons (11/89 PNs) responded to ten or more odorants ...
    The odor-evoked responses were more selective during the OFF period, with 70/89 PNs responding
    to two or more odors and only three PNs responding to more than ten odorants
  expected:
  - quantity: PNs ON-responsive to two or more odorants
    value: 84
    tolerance: 8.4
    unit: PNs of 89
  - quantity: PNs ON-responsive to ten or more odorants
    value: 11
    tolerance: 1.1
    unit: PNs of 89
  - quantity: PNs OFF-responsive to two or more odorants
    value: 70
    tolerance: 7
    unit: PNs of 89
  - quantity: PNs OFF-responsive to more than ten odorants
    value: 3
    tolerance: 1
    unit: PNs of 89
  criterion: Classification as in fig2d-responses-follow-valence, with its two baseline readings.
    The tolerance of the last count is one PN, the smallest step. Reproduced when all four counts
    are within tolerance under one reading; partially reproduced when they are not, but fewer PNs
    pass two odorants in the OFF than in the ON period.
- id: fig2c-on-off-switching
  statement: Small groups of projection neurons change response epoch with valence. Eight of 89 are
    OFF-responders to a few appetitive odorants but ON-responders to some non-appetitive ones, and
    11 of 89 are ON-responsive to all five appetitive odorants but OFF-responsive to one or more
    unappetitive ones.
  source: Results, Individual projection neuron responses, paragraph 2; Figure 2c, PN B and PN C
  quote: A small fraction of neurons were OFF-responders to a few appetitive odors but switched to ON
    responses for some of the non-appetitive odorants (Fig. 2c ; PN B; 8/89 PNs with similar
    tuning). Complementing these responses, we also found a small fraction of PNs that was
    ON-responsive to all five appetitive odorants but was OFF-responsive to one or more
    unappetitive odorants (Fig. 2c , PN C; 11/89 PNs with similar tuning)
  expected:
  - quantity: PNs tuned like PN B
    value: 8
    tolerance: 1
    unit: PNs of 89
  - quantity: PNs tuned like PN C
    value: 11
    tolerance: 1.1
    unit: PNs of 89
  criterion: Classification as in fig2d-responses-follow-valence, with its two baseline readings.
    The rule for "similar tuning" is not given. For PN C, ON-responsive to all five appetitive
    odorants and OFF-responsive to at least one odorant that is (a) unappetitive in the strict sense
    (four odorants) or (b) non-appetitive (17). For PN B, "a few" and "some" are open; readings are
    OFF-responsive to at least (a) one or (b) two appetitive odorants, and not ON-responsive to
    those, with ON-responsive to at least one or two, respectively, non-appetitive odorants. The
    tolerance for PN B is one PN, the smallest step. Reproduced when both counts are within
    tolerance under some reading; partially reproduced when one is.
- id: fig2e-single-pn-valence-correlation
  statement: A small subset of projection neurons correlates strongly with innate preference across
    the 22 odorants, four of 89 above 0.75 for ON responses and two of 89 for OFF responses.
  source: Results, Individual projection neuron responses, paragraph 3; Discussion, paragraph 4;
    Figure 2e
  quote: responses in a small subset of PNs had a strong correlation with the overall innate
    preference for different odorants (Fig. 2e ; correlations >0.75 for 4/89 PNs for ON responses
    and 2/89 PNs for OFF responses)
  expected:
  - quantity: PNs with correlation above 0.75, ON
    value: 4
    tolerance: 1
    unit: PNs of 89
  - quantity: PNs with correlation above 0.75, OFF
    value: 2
    tolerance: 1
    unit: PNs of 89
  criterion: For each PN, the mean spiking over the 4 s ON (or OFF) period for each of the 22 odorants
    is correlated with the 22 innate behavioral responses (Figure 2e legend; authors' reply on
    Figure 2e, peer review file). The results speak of strong positive or negative correlations, so
    ">0.75" has two readings, (a) signed and (b) absolute value. Correlation is Pearson, a standard
    choice, as the paper does not name it. The tolerance is one PN, the smallest step. Reproduced
    when both counts are within tolerance under one reading.
- id: fig3a-pca-on-trajectories
  statement: In the space of the first three principal components, which hold about 30% of the
    variance, ON response trajectories of appetitive odorants evolve in a similar direction, and
    those of unappetitive odorants in another, without overlap.
  source: Results, Ensemble projection neuron responses, paragraph 1; Figure 3a
  quote: neural response trajectories evoked by odorants that were labeled as innately appetitive in
    the behavioral assay evolved in a similar direction (blue trajectories) ... the trajectories for
    odors labeled as unappetitive also evolved in a similar direction (red trajectories) and
    occupied a different region of the state space. Note that the sets of red and blue trajectories
    did not overlap
  expected:
    quantity: variance captured by the first three components
    value: 30
    tolerance: 3
    unit: percent
  criterion: PCA as in the Methods, Dimensionality reduction analysis. Trial-averaged ON activity in
    50 ms bins, 89 PNs by 1760 bins (80 bins, 22 odorants), covariance matrix, projection on the top
    three eigenvectors, the first bin of each odorant subtracted, three-point moving average. The
    paper gives no measure of direction or overlap. Readings are (a) the paper's own similarity
    measure (Figure 9c, mean angle to non-appetitive minus mean angle to appetitive odorants),
    applied to each odorant's mean three-component vector, with all five appetitive odorants
    positive and all four unappetitive negative; and (b) "did not overlap" as a plane that separates
    those five mean vectors from those four. Reproduced when the variance is within tolerance and
    either holds; partially reproduced when a separation holds without the variance.
- id: fig3b-dendrogram-on
  statement: Clustering of the 89-dimensional ON responses puts the appetitive odorants in one branch
    of the dendrogram and the unappetitive odorants in another.
  source: Results, Ensemble projection neuron responses, paragraph 2; Figure 3b
  quote: Appetitive odors cluster along the left branch, while unappetitive odors cluster on the
    right branch
  criterion: ON spikes of each PN summed over 4 s, one 89-vector per odorant, agglomerative
    clustering with correlation distance and farthest-distance (complete) linkage (Methods,
    Hierarchical clustering analysis). The leaf order does not change the tree. Reproduced when the
    top split of the tree puts all five appetitive odorants in one branch and all four unappetitive
    odorants in the other; partially reproduced when at most one of the nine is misplaced. Where the
    neutral odorants fall is reported.
- id: fig4b-on-regressor
  statement: A linear regression on ensemble ON activity predicts the palp-opening probability of
    left-out odorants (R2 = 0.726).
  source: Results, Predicting behavioral preferences, paragraph 1; Figure 4b
  quote: Overall, the R 2 value between the predicted value and the actual behavioral response was
    high ( R 2 = 0.726)
  expected:
    quantity: R2 of predicted against actual POR probability, ON-regressor
    value: 0.726
    tolerance: 0.0726
  criterion: Leave-one-odorant-out over 22 odorants. Input is each PN's activity over the 4 s ON
    period, output the normalized POR score, one weight per PN and a bias, mean squared error
    minimized by gradient descent, output bounded to 0 to 1 by a "softmax" (Methods, Linear
    regression to predict valence). With a single output a softmax is constant, so it is read as the
    logistic function. R2 is the squared correlation of predicted and actual values, because
    Supplementary Figure 2c prints a positive R2 for predictions far from the identity line. The
    learning rate, number of steps, starting weights and scaling of the inputs are not given and can
    change the result. Readings are gradient descent run until the training error stops falling, from
    (a) zero weights and (b) small random weights (mean over seeds), each with inputs as (i) spike
    counts (Methods, "number of spikes evoked") or (ii) mean rates (Methods, "Mean odor-evoked
    activity"). Reproduced when one of these is within tolerance.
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
  statement: Regressors trained on shuffled palp-opening probabilities predict values around the mean
    probability (about 0.4) and do much worse than the ON- and OFF-regressors.
  source: Results, Predicting behavioral preferences, paragraph 2; Figure 4b and 4c, right panels
  quote: predicted values around the mean POR probability for all odorants (Fig. 4b, c ; mean =
    ~0.4), and was significantly inferior compared to the ON- and OFF- regression approaches
  expected:
    quantity: mean prediction of the shuffled control
    value: 0.4
    tolerance: 0.04
  depends_on:
  - fig4b-on-regressor
  - fig4c-off-regressor
  criterion: The POR scores are shuffled over odorants before training (Methods, Linear regression to
    predict valence), and the rest is as in fig4b-on-regressor. The number of shuffles and the test
    behind "significantly inferior" are not given. Readings are (a) one shuffle, as the figure shows
    one, and (b) the distribution over many shuffles, here 1000 as a standard choice, with the real
    R2 above its 95th percentile. The R2 of the shuffled control is taken against (i) the true and
    (ii) the shuffled scores. Reproduced when the mean prediction is within tolerance and the real R2
    exceeds the shuffled one, by (b), for ON and for OFF; partially reproduced for one of them.
- id: fig4d-weights-stable
  statement: The weight given to each projection neuron stays stable whichever odorant is left out of
    training.
  source: Results, Predicting behavioral preferences, paragraph 3; Figure 4d
  quote: Our results indicate that the weights assigned to each PN remained stable irrespective of the
    odor that was left out to train the regression model
  depends_on:
  - fig4b-on-regressor
  - fig4c-off-regressor
  criterion: Pairwise correlations between the 22 leave-one-out weight vectors of the ON-regressors,
    and of the OFF-regressors (Figure 4d inset). The paper gives no number in the text supplied, and
    no threshold for "stable". It contrasts these high within-period correlations with weak ones
    between periods (Figure 4e). Reproduced when, for both periods, every within-period pair
    correlates more than every ON-OFF pair and the median within-period correlation is above 0.75,
    the level the paper itself calls strong (Discussion, paragraph 4); partially reproduced for one
    period.
- id: fig4e-on-off-weights-differ
  statement: The weights of the ON- and OFF-regressors are only weakly correlated, so different
    projection neurons carry the information in the two periods.
  source: Results, Predicting behavioral preferences, paragraph 4; Figure 4e
  quote: Our results indicate that there was only a weak correlation between weights assigned by the
    ON- and OFF- regressors
  depends_on:
  - fig4b-on-regressor
  - fig4c-off-regressor
  criterion: The 44 by 44 matrix of correlations between the 22 ON and 22 OFF weight vectors (Figure
    4e, right). The text supplied prints no value and the paper sets no threshold for "weak".
    Reproduced when all ON-OFF correlations are lower than all within-period ones, and the mean
    ON-OFF correlation explains less variance than the 0.1 the paper calls "very poor"
    (Supplementary Figure 1b), an absolute correlation below 0.32. Partially reproduced when only
    the order holds.
- id: supp2a-error-falls-with-pns
  statement: The prediction error of both regressors falls as more projection neurons are used, and
    appears to saturate near eighty.
  source: Results, Predicting behavioral preferences, paragraph 3; Supplementary Figure 2a
  quote: both the ON- and OFF- regressors’ performance improved as the number of PNs used in the
    analyses was increased
  depends_on:
  - fig4b-on-regressor
  - fig4c-off-regressor
  criterion: For n from 1 to 89, 1000 random subsets of n PNs, the regression of fig4b-on-regressor on
    each, and the average mean squared error of the predictions (Methods, Monte Carlo simulations
    for electrophysiology). Readings of the error are (a) on the left-out odorants, as elsewhere in
    Figure 4, and (b) on the training odorants. The printed errors (about 1 to 3.5 times 10-3) may
    help to choose. Reproduced when, for both regressors, the average error falls with n (negative
    rank correlation) and is lower at 89 than at 10 PNs, with ON below OFF at 89 as in the figure;
    partially reproduced for one regressor. Saturation is described only, and the change from 80 to
    89 PNs is reported.
- id: supp2bc-cross-period-prediction
  statement: Regressors do not transfer between periods. ON weights applied to OFF activity give R2 =
    0.291, and OFF weights applied to ON activity R2 = 0.156.
  source: Results, Predicting behavioral preferences, paragraph 4; Supplementary Figure 2b and 2c
  quote: this approach resulted in very poor prediction results ( R 2 of 0.291). Even poorer results
    were obtained when OFF-regressor was used to predict behavioral PORs using odor-evoked responses
    during stimulus presentation
  expected:
  - quantity: R2, trained on ON and predicted from OFF
    value: 0.291
    tolerance: 0.0291
  - quantity: R2, trained on OFF and predicted from ON
    value: 0.156
    tolerance: 0.0156
  depends_on:
  - fig4b-on-regressor
  - fig4c-off-regressor
  criterion: As fig4b-on-regressor and its readings, with the held-out odorant's activity taken from
    the other period (Supplementary Figure 2b and 2c legends). Reproduced when both values are within
    tolerance under one reading; partially reproduced when each is only below the matching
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
  - quantity: fraction of citral-trained locusts responding to citral
    value: 0
    tolerance: 0
  criterion: A locust responds when palp separation is above 6.5 s.d. over the 2 s baseline for at
    least 30 frames (1 s), with separation above 1.5 arbitrary units (Methods, Responsive locusts).
    Whether the 30 frames must be consecutive, and whether they are sought in (a) the 4 s of odor or
    (b) the odor and the 4 s after it, is not said; consecutive or not is run under both windows.
    The fractions are those of Rebuttal Figure 14a, the rebuttal version of Figure 6b. Reproduced
    when all four are within tolerance under one reading; partially reproduced when hexanol and
    isoamyl acetate fractions both exceed those of benzaldehyde and citral.
- id: fig5d-off-conditioning
  statement: When the reward follows the odorant by 0.5 s, hexanol training still produces responses
    to hexanol (12 of 20 locusts) and benzaldehyde training produces none to benzaldehyde.
  source: Results, Innate versus acquired appetitive preferences, paragraph 3; Figure 5d
  quote: Hexanol-OFF training produced significant PORs in 12/20 locusts, whereas benzaldehyde-OFF
    training yielded no significant responses
  expected:
  - quantity: fraction of hexanol-OFF (0.5 s) locusts responding to hexanol
    value: 0.6
    tolerance: 0.06
  - quantity: fraction of benzaldehyde-OFF (0.5 s) locusts responding to benzaldehyde
    value: 0
    tolerance: 0
  criterion: Responsive locusts as in fig5b-on-conditioning, with the same readings. Reproduced when
    both fractions are within tolerance under one reading.
- id: supp4-off-training-slower
  statement: Locusts trained with hexanol in the OFF paradigm open their palps later than those
    trained in the ON paradigm, both to hexanol and to isoamyl acetate.
  source: Results, Innate versus acquired appetitive preferences, paragraph 3; Supplementary Figure 4
  quote: For both odors, locusts used in the hexanol OFF-training paradigm were significantly slower
    in opening their palps (* indicates p < 0.05, one-sided t-test). Note that p = 0.047 for the
    left panel (Hexanol) and p = 0.043 for the right panel (IAA)
  statistics:
  - about: latency to hexanol, ON- against OFF-trained
    test: one-sided t-test
    p: 0.047
    n: responsive locusts among 19 hexanol-ON and 20 hexanol-OFF (0.5 s)
  - about: latency to isoamyl acetate, ON- against OFF-trained
    test: one-sided t-test
    p: 0.043
    n: responsive locusts among 19 hexanol-ON and 20 hexanol-OFF (0.5 s)
  depends_on:
  - fig5b-on-conditioning
  - fig5d-off-conditioning
  criterion: Latency is the time from odor onset to 50% of the peak palp separation, in locusts with a
    significant response to the test odorant (Supplementary Figure 4 legend). Open are the zero of
    the 50% level, (a) the raw separation or (b) separation above the 2 s baseline, and whether the
    t-test assumes equal variances; both are run. Reproduced when the OFF-trained mean is later with
    one-sided p < 0.05 for both odorants under one reading; partially reproduced for one odorant.
- id: fig6a-no-learning-4s
  statement: When the reward comes 4 s after the end of the odorant, no odor-reward association is
    learned, for hexanol or for benzaldehyde training.
  source: Results, A linear model predicts behavioral response dynamics, paragraph 1; Figure 6a
  quote: When the reward was presented 4 s after the termination of the odorant we found that no
    stimulus-reward associations were learned
  expected:
  - quantity: fraction of hexanol-OFF (4 s) locusts responding to hexanol
    value: 0.1
    tolerance: 0.05
  - quantity: fraction of hexanol-OFF (4 s) locusts responding to isoamyl acetate
    value: 0
    tolerance: 0.05
  - quantity: fraction of benzaldehyde-OFF (4 s) locusts responding to hexanol
    value: 0.14
    tolerance: 0.05
  - quantity: fraction of benzaldehyde-OFF (4 s) locusts responding to isoamyl acetate
    value: 0.05
    tolerance: 0.05
  criterion: Responsive locusts as in fig5b-on-conditioning, with the same readings. The legend says
    none of the locusts responded to any odorant, but the rebuttal versions of Figure 6c and 6d
    (Rebuttal Figure 14b and 14c) print the small fractions above and zero for benzaldehyde and
    citral. The tolerance is one locust in about 20, the smallest step. The paper reports no test.
    Reproduced when, under one reading, the four fractions are within tolerance, or lower, and no
    locust responds to benzaldehyde or citral.
- id: fig6b-cross-learning
  statement: After ON-conditioning with any of the four odorants, locusts respond to hexanol and
    isoamyl acetate and hardly at all to benzaldehyde and citral, even when trained with these.
  source: Results, A linear model predicts behavioral response dynamics, paragraph 2; Figure 6b
  quote: Surprisingly, locusts trained with citral and benzaldehyde showed no responses to the trained
    odorant, but a significant fraction of them showed PORs to hexanol and isoamyl acetate
  expected:
  - quantity: hexanol-trained, fraction responding to isoamyl acetate
    value: 0.68
    tolerance: 0.068
  - quantity: isoamyl acetate-trained, fraction responding to hexanol
    value: 0.56
    tolerance: 0.056
  - quantity: benzaldehyde-trained, fraction responding to hexanol
    value: 0.39
    tolerance: 0.039
  - quantity: benzaldehyde-trained, fraction responding to isoamyl acetate
    value: 0.39
    tolerance: 0.039
  - quantity: citral-trained, fraction responding to hexanol
    value: 0.6
    tolerance: 0.06
  - quantity: citral-trained, fraction responding to isoamyl acetate
    value: 0.6
    tolerance: 0.06
  criterion: Responsive locusts as in fig5b-on-conditioning, with the same readings. The values are
    those of Rebuttal Figure 14a, the rebuttal version of Figure 6b. Its rows are read as labeled;
    only the group sizes of benzaldehyde and citral look exchanged (opening comment). Reproduced when
    the six fractions are within tolerance under one reading, and at most one locust in any group
    responds to benzaldehyde or to citral, as in that figure. Partially reproduced when, in every
    group, the fractions for hexanol and isoamyl acetate exceed those for benzaldehyde and citral.
- id: fig6cd-reward-timing
  statement: In the OFF paradigm learning and cross-learning occur only when the reward comes within 2
    s of the end of the odorant; about 60% of locusts trained with benzaldehyde and a 0.5 s gap
    respond to hexanol and isoamyl acetate.
  source: Results, A linear model predicts behavioral response dynamics, paragraph 2; Figure 6c and 6d
  quote: For the OFF-training paradigm, we found that learning/cross-learning was observed only in
    those locusts that received rewards within 2 s of the termination of the conditioned stimulus.
    Interestingly, a large fraction of locusts (~60%) that received reward immediately after the
    termination of benzaldehyde (0.5 s after cessation) again paradoxically responded to hexanol and
    isoamyl acetate
  expected:
  - quantity: hexanol-OFF 0.5 s, fraction responding to isoamyl acetate
    value: 0.6
    tolerance: 0.06
  - quantity: hexanol-OFF 2 s, fraction responding to hexanol
    value: 0.56
    tolerance: 0.056
  - quantity: hexanol-OFF 2 s, fraction responding to isoamyl acetate
    value: 0.75
    tolerance: 0.075
  - quantity: benzaldehyde-OFF 0.5 s, fraction responding to hexanol
    value: 0.5
    tolerance: 0.05
  - quantity: benzaldehyde-OFF 0.5 s, fraction responding to isoamyl acetate
    value: 0.65
    tolerance: 0.065
  - quantity: benzaldehyde-OFF 2 s, fraction responding to hexanol
    value: 0.43
    tolerance: 0.043
  - quantity: benzaldehyde-OFF 2 s, fraction responding to isoamyl acetate
    value: 0.29
    tolerance: 0.029
  depends_on:
  - fig6a-no-learning-4s
  criterion: Responsive locusts as in fig5b-on-conditioning, with the same readings. The values are
    those of Rebuttal Figure 14b and 14c, the rebuttal versions of Figure 6c and 6d. Reproduced when
    all are within tolerance under one reading and each exceeds the fraction of the same training
    odorant and test odorant at the 4 s gap; partially reproduced when only the second part holds.
- id: fig7-pn-activity-predicts-por-dynamics
  statement: A sparse linear map from time-varying ensemble PN activity reproduces the mean
    palp-opening time courses of all six training paradigms, closely for hexanol and isoamyl acetate.
  source: Results, A linear model predicts behavioral response dynamics, paragraph 3; Figure 7a and 7b
  quote: We found that a linear mapping could indeed be found where the POR dynamics predicted from the
    neural responses were in good agreement with those observed in behavioral experiments
  expected:
  - quantity: R, hexanol-ON training, hexanol test
    value: 0.93
    tolerance: 0.093
  - quantity: R, hexanol-ON training, isoamyl acetate test
    value: 0.95
    tolerance: 0.095
  - quantity: R, isoamyl acetate-ON training, hexanol test
    value: 0.89
    tolerance: 0.089
  - quantity: R, isoamyl acetate-ON training, isoamyl acetate test
    value: 0.91
    tolerance: 0.091
  - quantity: R, benzaldehyde-ON training, hexanol test
    value: 0.83
    tolerance: 0.083
  - quantity: R, benzaldehyde-ON training, isoamyl acetate test
    value: 0.89
    tolerance: 0.089
  - quantity: R, citral-ON training, hexanol test
    value: 0.87
    tolerance: 0.087
  - quantity: R, citral-ON training, isoamyl acetate test
    value: 0.95
    tolerance: 0.095
  - quantity: R, hexanol-OFF (0.5 s) training, hexanol test
    value: 0.84
    tolerance: 0.084
  - quantity: R, hexanol-OFF (0.5 s) training, isoamyl acetate test
    value: 0.88
    tolerance: 0.088
  - quantity: R, benzaldehyde-OFF (0.5 s) training, hexanol test
    value: 0.76
    tolerance: 0.076
  - quantity: R, benzaldehyde-OFF (0.5 s) training, isoamyl acetate test
    value: 0.94
    tolerance: 0.094
  criterion: Per paradigm, PN activity and mean palp separation for the four test odorants, averaged
    over trials (locusts for the palps), at 10 Hz, from 2 s before to 8 s after odor onset, joined to
    400 points; scikit-learn Lasso with alpha 0.01, fitted and evaluated on the same data; R is the
    correlation of predicted and observed traces per test odorant over its 100 points (Methods,
    Mapping neural responses onto palp-opening response dynamics; Figure 7b legend). The values are
    from a table in the text layer of the peer review file, page 33, which does not show when the
    page is rendered; the published table could not be seen. Open, and able to change the fit
    through the penalty, are the units of PN activity, (a) Hz, (b) spikes per 100 ms bin or (c) mean
    spikes per 50 ms bin, and whether palp separation is raw or minus its 2 s baseline. The
    intercept is the Lasso default. Reproduced when at least ten of the twelve values are within
    tolerance under one reading; partially reproduced when all twelve correlations are positive with
    p < 0.05. The benzaldehyde and citral test correlations, low in that table (-0.25 to 0.62), are
    reported and not judged.
- id: fig8ab-weights-similar
  statement: The six models give highly similar weights to the projection neurons, and about half of
    the neurons suffice, with 21 positive, 19 negative and 49 zero weights.
  source: Results, A linear model predicts behavioral response dynamics, paragraph 3; Methods, Mapping
    neural responses, paragraph 2; Figure 8a to 8c
  quote: As can be seen, the weights assigned to PNs are highly similar, given the high correlation for
    all pairwise comparisons. c Mean spiking activities of all PNs that were assigned positive
    (black) or negative (gray) weights are shown. In total 21 PNs were assigned positive weights, 19
    PNs received negative weights <0, and the remaining 49 PNs were assigned a weight of 0
  expected:
  - quantity: PNs with positive mean weight
    value: 21
    tolerance: 2.1
    unit: PNs of 89
  - quantity: PNs with negative mean weight
    value: 19
    tolerance: 1.9
    unit: PNs of 89
  depends_on:
  - fig7-pn-activity-predicts-por-dynamics
  criterion: Weights of the six Lasso models of fig7-pn-activity-predicts-por-dynamics, under its
    readings, averaged over models for each PN and counted by sign (Methods). Pairwise correlations
    between the six weight vectors; in the rebuttal version of Figure 8b (Rebuttal Figure 7b) none is
    below about 0.65. Reproduced when both counts are within tolerance and all 15 correlations are at
    least 0.65 under one reading; partially reproduced when one of the two parts holds.
- id: fig8c-weights-follow-tuning
  statement: Positively weighted projection neurons respond more to hexanol and isoamyl acetate than
    to benzaldehyde and citral, and negatively weighted neurons the reverse.
  source: Results, A linear model predicts behavioral response dynamics, paragraph 4; Figure 8c to 8e;
    Rebuttal Figure 8 (peer review file)
  quote: we found that positively weighted PNs had stronger responses to the appetitive odors (hexanol
    and IAA) relative to non-appetitive odors (benzaldehyde and citral). Furthermore, the negatively
    weighted PNs had stronger responses for non-appetitive odorants
  statistics:
  - about: net firing rate, positively against negatively weighted PNs (peer review file only)
    test: t-test
    p: 0.005
    p_relation: "<"
    n: 21 PNs with positive and 19 with negative weights
  depends_on:
  - fig8ab-weights-similar
  criterion: For each PN, its firing rate for hexanol and isoamyl acetate minus that for benzaldehyde
    and citral, compared between the two groups of fig8ab-weights-similar by a t-test (Rebuttal
    Figure 8, which prints group means of 1.9 and -0.65 Hz). Open are the window, (a) the 4 s ON
    period or (b) ON and OFF together, and whether the two odorants of a pair are averaged or summed,
    which changes only the scale. Reproduced when the mean is positive for the first group, negative
    for the second and the groups differ at p < 0.05 under one window; partially reproduced when the
    groups differ in that direction but one mean has the wrong sign.
- id: fig9ab-four-clusters
  statement: Ensemble responses to the 22 odorants fall into four clusters, appetitive ON, appetitive
    OFF, non-appetitive ON and non-appetitive OFF, with appetitive and non-appetitive responses in
    separate supra-clusters or manifolds.
  source: Results, A spatiotemporal coding logic, paragraph 1; Figure 9a and 9b
  quote: the odor-evoked ensemble responses were organized into four well-defined subspaces/clusters
    ... appetitive ON, appetitive OFF, non-appetitive ON, and non-appetitive OFF (Fig. 9a, b , the
    non-appetitive cluster includes odorants with both neutral and negative valences)
  criterion: The planes of Figure 9a are schematic and the paper gives no manifold fit, so the test is
    the clustering of Figure 9b. The 44 vectors (22 odorants, ON and OFF, 89 PNs) are clustered with
    correlation distance (Figure 9b legend) and complete linkage as for Figure 3b (Methods,
    Hierarchical clustering analysis). How pure the clusters must be is not said, and the rebuttal
    version (Rebuttal Figure 9b) shows non-appetitive responses within the appetitive branches.
    Readings are (a) the legend as written, a cut into two clusters that separates the 10 appetitive
    from the 34 non-appetitive responses; and (b) a cut into four clusters in which each of the four
    groups has its majority in a different cluster. Reproduced when one holds without exception;
    partially reproduced when neither does but, within each of the four groups, the mean correlation
    distance is smaller than its mean distance to each other group. The PCA of Figure 9a is shown,
    computed as in fig3a-pca-on-trajectories with the OFF bins added.
- id: fig9c-on-similarity
  statement: ON responses of appetitive odorants point closer to those of other appetitive odorants
    than to non-appetitive ones, and those of unappetitive odorants the reverse.
  source: Results, A spatiotemporal coding logic, paragraph 3; Figure 9c; Supplementary Figure 5b
  quote: appetitive odors tend to have very similar neural responses within the group (dark cluster on
    the top left), and likewise for non-appetitive odors (dark cluster on bottom right)
  criterion: For each odorant, the 89-vector of mean ON responses, its angle (from cosine similarity)
    to the 21 others, and the mean angle to non-appetitive minus the mean angle to appetitive
    odorants (Figure 9c legend). Whether the mean response is (a) the raw rate or (b) minus the
    pre-odor baseline is not said; both are run. Reproduced when, under one reading, the net angle is
    positive for all five appetitive odorants and negative for all four unappetitive ones, as in the
    rebuttal version of the panel (Rebuttal Figure 9c). Partially reproduced when the mean net angle
    is positive for the appetitive and negative for the unappetitive group with exceptions among
    single odorants.
- id: fig9d-off-similarity
  statement: The same analysis of OFF responses gives a similar, less pronounced result.
  source: Results, A spatiotemporal coding logic, paragraph 3; Figure 9d; Supplementary Figure 5b
  quote: A similar result was also obtained when using the OFF-period responses to perform this
    analysis
  depends_on:
  - fig9c-on-similarity
  criterion: As fig9c-on-similarity, with OFF responses and the same readings. The supplement calls the
    trend less pronounced, and in the rebuttal version (Rebuttal Figure 9d) all five appetitive
    odorants are positive while citral and linalool are positive too. Reproduced when, under one
    reading, all five appetitive odorants have a positive net angle and their mean net angle exceeds
    that of the 17 non-appetitive odorants; partially reproduced when only the second part holds.
- id: supp5a-on-off-strength
  statement: Odorants with strong ON responses in PCA space also tend to have strong OFF responses (R2
    = 0.42).
  source: Supplementary Figure 5a
  quote: The best-fit line shown in red has an R2 = 0.42, indicating that the odors which have strong
    (or weak) ON-period responses (trajectories) also tend to have strong (or weak) OFF-period
    responses
  expected:
    quantity: R2 of mean OFF against mean ON response in PCA space, 22 odorants
    value: 0.42
    tolerance: 0.042
  depends_on:
  - fig9ab-four-clusters
  criterion: Each odorant's mean response in the PCA space of Figure 9a, OFF against ON (legend). How a
    response in three components becomes one number is not said. The figure shows negative values,
    which excludes a vector length. Readings are (a) the mean over the three components and (b) the
    first component alone, each averaged over the 80 bins of the period. As the paper prints R2 for
    an R elsewhere (Supplementary Figure 8a), the correlation is reported beside its square.
    Reproduced when R2 is within tolerance with a positive slope under one reading.
- id: supp6-manifolds-in-behaving-locusts
  statement: Similar appetitive and non-appetitive response manifolds appear in behaving locusts, and
    they overlap less after training.
  source: Results, A spatiotemporal coding logic, paragraph 4; Supplementary Figure 6b
  quote: Note that the two subspaces became less overlapping post-training
  expected:
  - quantity: variance on the first component, before training
    value: 27.6
    tolerance: 2.76
    unit: percent
  - quantity: variance on the second component, before training
    value: 15.05
    tolerance: 1.505
    unit: percent
  - quantity: variance on the first component, after training
    value: 28.64
    tolerance: 2.864
    unit: percent
  - quantity: variance on the second component, after training
    value: 19.73
    tolerance: 1.973
    unit: percent
  criterion: PCA of the 20-locust by 160-bin response matrices (50 ms bins, 4 s ON and 4 s OFF) of six
    odorants, before and after training, from the baseline-subtracted RMS signal (Methods, Monitoring
    neural responses in behaving locusts). The percentages are printed on the axes of Supplementary
    Figure 6b. The planes are schematic and the paper gives no measure of overlap. The one reading
    its other analyses allow is the net angle of Figure 9c on the 20-locust mean vectors,
    appetitive (hexanol, isoamyl acetate, 2-octanol) against non-appetitive (cyclohexanone,
    benzaldehyde, citral), ON and OFF apart. Reproduced when the variances are within tolerance and
    the separation (mean between-group minus mean within-group angle) is positive and larger after
    training in both periods; partially reproduced when one part holds. An outcome on the overlap
    rests on that choice of measure.
- id: fig10c-odor-ensembles
  statement: Hexanol and isoamyl acetate activate mainly the neurons of encoding ensemble 1, and
    benzaldehyde activates mainly ensemble 2 while still activating some neurons of ensemble 1.
  source: Results, A Hebbian neural network, paragraph 3; Figure 10c
  quote: some neurons (at the top of PN activity vectors) were activated more by hexanol and isoamyl
    acetate while responding less to benzaldehyde and citral. On the other hand, only a smaller
    subset of neurons that were strongly activated by benzaldehyde (near the bottom of PN activity
    vectors) also responded to hexanol and isoamyl acetate
  criterion: A PN responds to an odorant when its peak odor-evoked activity is above the mean plus 6.5
    s.d. of pre-stimulus activity (Figure 10c legend), on trial-averaged 50 ms bins (Methods,
    Hebbian neural network model). The 89 PNs are split into two nearly equal groups, those with more
    response to hexanol and those with more response to benzaldehyde (Methods). The quantity ranked
    is open. Readings are the hexanol minus benzaldehyde difference in (a) mean ON activity and (b)
    peak activity, split at the median. By construction hexanol and benzaldehyde fall in their own
    groups, so the test is on the rest. Reproduced when, under one reading, more ensemble 1 than
    ensemble 2 neurons respond to isoamyl acetate, more ensemble 1 neurons respond to isoamyl acetate
    than to benzaldehyde or to citral, and at least one ensemble 1 neuron responds to benzaldehyde
    and to citral each.
- id: fig10de-hebbian-model
  statement: A network with a decoding neuron, an anti-neuron and Hebbian plasticity on one input
    ensemble gives palp-opening output to hexanol and isoamyl acetate, and none to benzaldehyde and
    citral, whether it is trained with hexanol or with benzaldehyde.
  source: Results, A Hebbian neural network, paragraph 4; Figure 10d and 10e
  quote: Note that both hexanol and benzaldehyde learning resulted in increased PORs to hex and iaa ,
    and no responses to bza and cit , consistent with our experimental data
  depends_on:
  - fig10c-odor-ensembles
  criterion: The model of the Methods, Hebbian neural network model. X is trial-averaged activity of 89
    PNs in 50 ms bins before, during and after the four odorants; W1 and W2 are the least-squares
    weights of Equations 4 and 5; learning adds 0.25 times the activity, during the rewarded odorant,
    of ensemble 1 neurons that respond to it (Equations 6 and 7); DN2's threshold is half the maximum
    of its input; a POR occurs when DN1 exceeds DN2. Three details are open. DN1's threshold is only
    said to be above any value before learning; readings are (a) just above the maximum and (b) 10%
    above it. The update is a sum over bins as the matrix form implies, or a mean. The input is
    counts per bin or Hz. Reproduced when, under one combination, no odorant gives a POR before
    learning, and after learning with either odorant hexanol and isoamyl acetate give one and
    benzaldehyde and citral do not. Partially reproduced when this holds for one training odorant.
    The combinations that fail are reported.
- id: supp7-chemical-features
  statement: The NMR and infrared spectra of the odorants do not predict their innate preference (R2 =
    0.0041 and 0.0009).
  source: Discussion, paragraph 3; Supplementary Figure 7
  quote: chemical features such as those extracted by nuclear magnetic resonance spectra or infrared
    spectra did not have good correlations with the overall appetitive preferences for different
    chemicals on the odor panel
  data: with_inputs
  criterion: The regression of fig4b-on-regressor, with the spectra as inputs (Supplementary Figure 7
    legend), for 16 odorants with NMR and 17 with IR spectra. The published R2 values are 0.0041 and
    0.0009; a tolerance of 10% has no meaning so near zero. Reproduced when both are at most 0.1, the
    value the paper calls "a very poor correlation" (Supplementary Figure 1b). The spectra come from
    an outside source (reference 53 of the supplement, not listed in the text supplied); which
    odorants, and how the spectra were sampled, is not said, so without the authors' inputs the
    method is underspecified.
- id: supp8-por-follows-neural-similarity
  statement: The time course of learned palp opening follows the similarity, over time, between the
    neural response to the test odorant and that to the training stimulus.
  source: Discussion, paragraph 7; Supplementary Figure 8
  quote: such nuanced differences in POR dynamics still correlated with the neural response similarity
    between the test odorant and the conditioned stimulus
  statistics:
  - about: hexanol-ON training, hexanol test (legend; the figure prints p = 2.3*10-14)
    test: correlation, t-statistic with n-2 degrees of freedom
    statistic: R2 = 0.78 in the legend, R = 0.73 in the figure
    p: 8.4e-18
  expected:
  - quantity: R, hexanol-ON training, hexanol test
    value: 0.73
    tolerance: 0.073
  - quantity: R, isoamyl acetate-ON training, hexanol test
    value: 0.85
    tolerance: 0.085
  - quantity: R, benzaldehyde-OFF training, isoamyl acetate test
    value: 0.82
    tolerance: 0.082
  - quantity: R, benzaldehyde-ON training, isoamyl acetate test
    value: 0.55
    tolerance: 0.055
  criterion: Over the 8 s of ON and OFF periods, the correlation across 89 PNs between the training
    stimulus's response and the test odorant's response in each time bin, then the correlation of
    that curve with the mean palp separation (Supplementary Figure 8 legend and figure). The legend's
    0.78 for the first panel is a second value the paper prints; it lies within the tolerance of 0.73.
    Open is the template, (a) the mean of the training odorant's 4 s ON period (or OFF, for OFF
    training) or (b) its response in the same time bin, which would give 1 throughout when the
    training and test odorants are the same and so cannot be the first panel's. Reading (a) is used.
    The bin is open too, (i) 100 ms as for Figure 7 or (ii) 50 ms, as is the smoothing of the curves.
    Reproduced when all four values are within tolerance under one bin; partially reproduced when all
    four correlations are positive with p < 0.05.
E
python tools/claims_check.py claims/chandak-2023.yaml paper/*.txt
grep -nP "—|–|\brather\b" claims/chandak-2023.yaml; git status --short
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/chandak-2023.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/source: Discussion, paragraph 7; Supplementary Figure 8/source: Discussion, paragraph 8; Supplementary Figure 8/' claims/chandak-2023.yaml && python tools/claims_check.py claims/chandak-2023.yaml paper/*.txt; ls -la scripts | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/chandak-2023.yaml`. It passes the schema and quote checks with 0 problems, and nothing was committed.

## Text read
- **Main paper:** version of record (PMC10404252), with main text, Methods and legends.
- **Supplement:** Supplementary Information, text and figure pages for Supplementary Figs. 1 to 8.
- **Peer review file:** I read most of it, not all, and opened the pages with the figures I use. It gives early versions of several main panels.
- **Code:** not read. The paper keeps it inside the Figshare deposit, which I did not open. The author should read it first, as it may settle many of the open details below.

I installed a PDF renderer in the temp directory to view the figure pages. I also requested seven main-text figure images from the publisher's site, but got only 503 errors.

## Counts
There are 37 claims. All have quotes and criteria, 4 record statistics (5 p-values) and 22 have expected values. Two claims need outside data: vapor pressures, and NMR/IR spectra.

## Where the paper contradicts itself
- **Preference index:** the Methods subtract the median, but the printed values fit the mean. Both are readings.
- **Conditioning group sizes:** the benzaldehyde and citral group sizes look swapped in the peer review heatmap.
- **Supplementary Fig. 8a:** the legend prints R² = 0.78, the figure R = 0.73.
- **Fig. 7b:** the legend says 158 time points, but the p-values fit 100.
- **Fig. 6a:** the legend says no locust responded, but the peer review heatmap shows small non-zero fractions.

## Details left open, with the readings named
| Claims | Open detail | Readings |
|---|---|---|
| Fig. 1f | order of averaging | R² per subset, or R² of the averaged index |
| Fig. 2c, d, f | baseline; "similar tuning"; valence trend | per trial or pooled; two tuning rules; correlation or group means |
| Fig. 2e | "above 0.75" | signed or absolute |
| Fig. 3a | trajectory overlap | net angle, or a separating plane |
| Fig. 4, Supp. 2 | gradient descent settings; shuffles; error measured | zero or random start, counts or rates; one or 1000 shuffles; left-out or training error |
| Figs. 5, 6 | response window; 30 frames | odor only or odor plus 4 s; consecutive or not |
| Supp. 4 | 50% level; t-test variances | raw or baseline-subtracted; equal or unequal |
| Figs. 7, 8 | activity units; palp baseline; Fig. 8c window | Hz or two bin counts; raw or subtracted; ON or ON plus OFF |
| Fig. 9b | cluster purity | cut into two or into four |
| Fig. 9c, d | mean response | raw or baseline-subtracted |
| Supp. 5a | single PCA value | mean of three components, or the first |
| Fig. 10 | neuron ranking; threshold; update; input units | mean or peak; just above or 10% above maximum; sum or mean; counts or Hz |
| Supp. 8 | time bin | 100 or 50 ms |

**Choices the second reader should check:** these measures or cut-offs are mine, built from values or methods the paper uses elsewhere:
- "stable" and "weak" weights in Fig. 4d and 4e
- "poor" R² for vapor pressure and spectra
- repeat consistency in Supp. 1d
- manifold overlap in Supp. 6
- the training template in Supp. 8

## Missing from the paper
- **Main-text figures:** none were supplied. The Fig. 6 and 7b values therefore come from the peer review file, and the published panels may differ. The Fig. 7b table there exists only in the page's hidden text layer.
- **Values with no number in the supplied text:** R² for Fig. 1d and the correlations in Fig. 4d and 4e.
- **Outside inputs:** the vapor pressure values are not tabulated, and the source and sampling of the spectra are not given.
- **Reporting Summary:** no extractable text, so not read. No claim rests on it.

## End of run

38 turns, 6 minutes, $2.57 at API prices, result: success.
