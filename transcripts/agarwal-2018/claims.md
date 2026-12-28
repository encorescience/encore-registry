# agarwal-2018 · claims · run 52018744992

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -80; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
ls paper; ls claims/agar*; grep -n "^#" docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; cat schemas/claims.schema.json
```

```
10.3389-fphar.2018.00332.supp-Data_Sheet_1.pdf
10.3389-fphar.2018.00332.txt
ls: cannot access 'claims/agar*': No such file or directory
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
[... 513 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fphar.2018.00332.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are all present. Next: the archive title and description, any linked code, and the supplementary figures.

**Agent calls Bash**

```bash
ls papers | head -5; ls papers/datasets | head -5; grep -rlE "agarwal-2018|SPARC:159\b" --include=*.yaml --include=*.md --include=*.json . | head; cat papers/datasets/agarwal-2018.yaml 2>/dev/null
curl -sS -m 60 https://api.pennsieve.io/discover/datasets/159 | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('id','name','description','version','doi','tags','externalPublications'): print(k,':',d.get(k))"
grep -niE "github|gitlab|osf\.io|zenodo|code avail|data avail|sparc" paper/*.txt | head
ls -t claims | head -4; grep -ln "Wilcoxon\|Dunn" claims/*.yaml | head -5; grep -l "^checks" claims/*.yaml | tail -3
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fphar.2018.00332.supp-Data_Sheet_1.pdf",
 "pages": "2-4"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import fitz;print(fitz.__doc__)"; grep -l "SPARC\|sparc" claims/*.yaml | head; grep -il "± SEM\|one SEM\|stated SEM" claims/*.yaml | head -8; f=$(grep -l "± SEM\|one SEM\|stated SEM" claims/*.yaml | head -1); head -120 $f; grep -hn -A12 "^checks" claims/bardsley-2018.yaml claims/zhu-2026.yaml
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz;print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
claims/ali-2023.yaml
claims/bardsley-2018.yaml
claims/bayles-2018.yaml
claims/bayles-2019.yaml
claims/bender-2026.yaml
claims/elfers-2023.yaml
claims/filzmayer-2020.yaml
claims/gou-2024.yaml
claims/havton-2021.yaml
claims/hubscher-2026.yaml
claims/allen-2026.yaml
claims/armstrong-2026.yaml
claims/bayles-2018.yaml
claims/bayles-2019.yaml
claims/beinlich-2024.yaml
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && curl -sS -m 90 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0095835&type=manuscript" -o plos.xml; wc -c plos.xml; python3 -I - plos.xml <<'E'
import re,sys
t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',open(sys.argv[1],errors='replace').read()))
print(t[:300])
for m in re.finditer(r'(EC ?50|Hill|B[oö]rner|R ?min|normaliz|MDL ?12330A?)',t):
    print(m.start(), t[max(0,m.start()-120):m.start()+230]); print('--')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR" && curl -sSL -m 90 -w '%{http_code}\n' "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0095835&type=manuscript" -o plos.xml; wc -c plos.xml; python3 -I - plos.xml <<'E'
import re,sys
t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',open(sys.argv[1],errors='replace').read()))
print(t[:300])
for m in re.finditer(r'(EC ?50|Hill|B[oö]rner|R ?min|normaliz|MDL ?12330A?)',t):
    print(m.start(), t[max(0,m.start()-120):m.start()+230]); print('--')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 1,75p claims/bardsley-2018.yaml; grep -n "ambiguous\|One SEM\|one SEM\|SEM" claims/bayles-2018.yaml | head; pip list 2>/dev/null | grep -i pdf; which mutool pdftotext gs
```

```
Exit code 1
# Claims for Bardsley, Davis, Ajijola, Buckler, Ardell, Shivkumar & Paterson (2018), Scientific
# Reports, doi:10.1038/s41598-018-26651-7, tested on SPARC:139.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC5988725, JATS flattened, in
# paper/10.1038-s41598-018-26651-7.txt): main text, legends, Tables 1 and 2, Methods, and the
# supplement (41598_2018_26651_MOESM1_ESM.pdf, extracted text: Supplementary Figure 1 and
# Supplementary Tables 1 to 3). The images of the main figures were not supplied, so values printed
# only inside a figure (the top 20 genes of Fig. 2b, the Venn counts of Figs. 3b, 3c, 5 and 6b, the
# fold changes of Figs. 4b and 5b, the human expression of Fig. 4c) were not read and no number is
# expected for them. The text's reference list is empty; the Methods send the reader to reference 76
# "for details of quality control and further methodology", which was not supplied or read.
# The paper links no analysis code, so none was read. Its commands are those quoted in the Methods.
#
# The dataset, by its archive title and description only. SPARC:139 is described as stellate ganglia
# of 15 to 16 week old Wistar and spontaneously hypertensive rats analysed by RNA sequencing,
# differential analysis and gene ontology analysis (Salmon, DESeq2, clusterProfiler). While reading
# the title in targets/sparc.json the reader also saw that listing's first lines, which name one
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && python3 -I - plos.xml <<'E'
import re,sys
r=open(sys.argv[1],errors='replace').read()
i=r.find('Calculation of Cellular'); print(r[i-1800:i+1500])
E
```

```
sub> – F<sub>0</sub>)/(F<sub>i</sub> – F<sub>0</sub>)</italic> where <italic>F<sub>∞</sub></italic> is the fluorescence in the bleached area at the end of the recovery period, F<sub>0</sub> is fluorescence just after photobleaching, and <italic>F<sub>i</sub></italic> is the fluorescence before bleaching. The t<sub>1/2</sub>was calculated as the time required for the fluorescence intensity to recover to 50% of <italic>F<sub>∞</sub></italic>. All measurements were corrected for background fluorescence and any photobleaching that may have occurred during image acquisition.</p>
</sec><sec id="s5d">
<title>Calibration of Biosensors</title>
<p>Lysates of HEK293 cells expressing each cAMP biosensor were prepared following the method as described by Wachten et al. <xref ref-type="bibr" rid="pone.0095835-Wachten1">[28]</xref>. Briefly, cells were washed twice with ice-cold phosphate-buffered saline and then centrifuged at 200 g for 5 minutes. The pellet was resuspended in 5 mM Tris-HCl, 2 mM EDTA (pH 7.4) and lysed by passaging through a 21-gauge needle. The lysate was then centrifuged at 200,000 g for 20 minutes at 4°C. FRET measurements were performed in 96 well plates using a Chameleon V multitechnology plate reader (Hidex). Excitation of eCFP was achieved using a 440/20 excitation filter. Emissions of eCFP and eYFP were measured using 480/30 and 535/24 band-pass filters, respectively. The cAMP concentrations producing half-maximal responses (<italic>EC<sub>50</sub></italic>) and the Hill coefficients (<italic>n</italic>) of the relationships (<bold><xref ref-type="supplementary-material" rid="pone.0095835.s002">figure S2</xref></bold>) were determined by fitting the data to a three parameter logistic equation using SigmPlot (Systat Software).</p>
</sec><sec id="s5e">
<title>Calculation of Cellular cAMP Concentration</title>
<p>The concentrations of cAMP detected <italic>in situ</italic> were estimated using the method according to Borner et al. <xref ref-type="bibr" rid=
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && curl -sSL -m 60 -w '%{http_code} %{content_type}\n' "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0095835.e001&type=thumbnail" -o e001.png; file e001.png; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e001.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/agarwal-2018.yaml <<'E'
# Claims for Agarwal, Gratwohl, Cozad, Yang, Clancy & Harvey (2018), Frontiers in Pharmacology,
# doi:10.3389/fphar.2018.00332, "Compartmentalized cAMP Signaling Associated With Lipid Raft and
# Non-raft Membrane Domains in Adult Ventricular Myocytes", tested on SPARC:159.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC5925456, JATS flattened, in
# paper/10.3389-fphar.2018.00332.txt): main text, Materials and Methods, legends, and the supplement
# (Data_Sheet_1.pdf, extracted text, Supplementary Figures 1 to 4). No PDF of the main text was
# supplied and the supplement's pages could not be rendered, so no figure image was read. Values
# shown only as bars (Fig. 5D, Supplementary Figs. 2 to 4) have no expected number, and which pairs
# carry an asterisk is known only where the text or a legend says so.
#
# Code read: none, as the paper links none. For the cAMP concentration estimates the Methods send the
# reader to Agarwal et al. 2014 (PLoS ONE 9:e95835, doi:10.1371/journal.pone.0095835). Its Methods
# and the legend of its Figure S2 were read for that calculation and for FRAP. Its reference for the
# method, Borner et al. 2011 (Nat Protoc 6:427-438), was not read.
#
# The dataset, by its archive title and description only. SPARC:159 is "Sympathetic and
# parasympathetic effects on subcellular cAMP responses in isolated ventricular myocytes",
# described as "Measurement of compartmentalized cAMP responses to beta-adrenergic and muscarinic
# stimulation using FRET-based biosensors", and names this paper as describing it. The paper reports
# no muscarinic (parasympathetic) experiment, so the dataset may hold recordings the paper does not
# use, and it may lack some that it does (FRAP and confocal images, PGE1, forskolin, MDL, PDE
# inhibitors). The archive also links a protocol (doi:10.17504/protocols.io.ba8hiht6), not read.
#
# Data the paper used. Ventricular myocytes of adult male Sprague Dawley rats (250 to 300 g), cultured
# and transduced with one of three FRET biosensors, imaged 48 to 72 h after infection at room
# temperature. Probes: Epac2-camps (cytosolic, "Epac2"), Epac2-CAAX (non-raft membrane, "CAAX") and
# Epac2-MyrPalm (lipid raft membrane, "MyrPalm"). n/N is cells/animals, in the order Epac2, CAAX,
# MyrPalm.
# - Confocal images, peripheral to interior (P/I) fluorescence ratio, Fig. 1. 21/7, 22/8, 10/4.
# - FRAP of a 5 um circle, mobile fraction and t1/2, Fig. 2. 15/4, 7/3, 8/3. After 1 mM MbCD for 1 h
#   (Supplementary Fig. 2), CAAX 5/3 and MyrPalm 5/2.
# - FRET, 1 uM isoproterenol (Iso) then Iso plus 100 uM IBMX, Fig. 3. 8/6, 10/5, 14/5.
# - FRET, 3 nM Iso then 1 uM Iso plus 100 uM IBMX, Supplementary Fig. 3. Control 6/3, 9/3, 8/4;
#   MbCD 6/3, 7/4, 15/6.
# - FRET, 1 uM PGE1 then 1 uM Iso plus 100 uM IBMX, Fig. 4. 5/3, 5/3, 6/3.
# - FRET, adenylyl cyclase inhibitor MDL12330A (MDL), 100 uM, Fig. 5. 11/5, 10/6, 7/3. At 30 uM,
#   Supplementary Fig. 4. 8/3, 10/6, 10/4.
# - FRET, 0.1 uM then 10 uM forskolin (Fsk), Fig. 6. 8/3, 8/3, 8/3.
# - FRET, PDE inhibitors then 1 uM Iso plus 100 uM IBMX, Fig. 7. EHNA 10 uM (PDE2) 5/3, 5/3, 5/3;
#   cilostamide 10 uM (PDE3) 6/4, 7/3, 6/3; rolipram 10 uM (PDE4) 6/4, 5/3, 6/3.
# - Di-8-ANEPPS images of fresh (29/3) and 72 h cultured (37/3) cells, Supplementary Fig. 1.
#
# Methods used by the claims below.
# M1 FRET response (Methods, Fluorescence Resonance Energy Transfer). R is the background and
#    bleed-through corrected eCFP/eYFP intensity ratio over the entire cell, R0 the baseline ratio
#    before drug, dR the change from it. A response is dR/R0, in percent.
# M2 Normalized response (same section and the legends). The response as a percentage of the maximal
#    response of the same cell. The maximum is 1 uM Iso plus 100 uM IBMX in Figs. 3, 4 and 7, and 10
#    uM Fsk in Fig. 6 (Results and legends). Fig. 5 and Supplementary Figs. 3 and 4 show dR/R0 not
#    normalized to a maximum.
# M3 Statistics (Methods, Statistical Analysis). The cell is the unit, means are given with SEM, and
#    significance is p < 0.05. Two groups, Student's t-test. Several groups, one-way ANOVA with the
#    Holm-Sidak test when the data pass a normality test, otherwise Kruskal-Wallis ANOVA on ranks with
#    Dunn's test. Each claim uses the test its legend names. Dunn's test covers all three pairs of
#    probes, with p adjusted for three comparisons (Bonferroni form, a standard choice).
#
# Details the paper leaves open, cited by the claims.
# O1 Time point of a response. Neither the baseline window nor the moment the response is read is
#    stated. "Peak" is used for PGE1 and the PDE inhibitors (Results) and "average FRET responses" in
#    the legends. Readings (a) the peak change during the exposure (the trough for MDL); (b) the
#    steady level at the end of the exposure. The baseline is the stable period just before the
#    drug, a standard choice. If the deposit gives one response per cell, that value is used.
# O2 What a legend's p < 0.001 refers to when an omnibus and a pairwise test are both named (Figs. 1,
#    2 and 6). Readings (a) the omnibus test has p < 0.001 and the pairwise tests are significant at
#    0.05; (b) the pairwise p-values are themselves below 0.001. For Figs. 1 and 2 the group sizes
#    favour (a). If the groups are fully separated in the order of their means, Dunn's test on 21, 22
#    and 10 cells gives an adjusted p near 0.02 for CAAX against MyrPalm (z about 2.7), and on 15, 7
#    and 8 cells it gives z about 1.6 for the t1/2 of CAAX against MyrPalm, which is not significant.
# O3 Comparisons whose test is not named. The rule of M3 leaves the choice to a normality test the
#    paper does not name either. Readings (a) one-way ANOVA with Holm-Sidak; (b) Kruskal-Wallis with
#    Dunn's test.
# O4 cAMP concentration. The paper gives neither the equation nor the constants per probe (only "EC50,
#    0.2 to 0.4 uM"). The cited Agarwal et al. 2014 gives them. [cAMP] = EC50 x ((R - Rmin) / (Rmax -
#    R))^(1/n) (its Eq. 1), with, in its Figure S2 legend, EC50 0.31, 0.16 and 0.43 uM and Hill
#    coefficient n 0.84, 1.1 and 0.82 for Epac2, CAAX and MyrPalm. Rmin is the ratio in 100 uM MDL and
#    Rmax the ratio in 1 uM Iso plus 100 uM IBMX (this paper's Methods). Whether Rmin and Rmax are
#    those of the same cell is not stated, and no figure shows cells given both. Readings, with every
#    R as R/R0, (a) the cell's own Rmin or Rmax where it was measured, the mean of the probe
#    otherwise; (b) the mean of the probe throughout. These constants are outside data, so the
#    concentration claims are with_inputs.
# O5 FRAP. The recovery curve fitted in SigmaPlot is not named, so a single exponential is used, or
#    the plateau reached if no fit is possible (both readings to be shown). The t1/2 is "the time
#    required for the fluorescence intensity to recover to 50% of F-infinity". Readings (a) literally,
#    F = 0.5 F-infinity; (b) half of the recovery, F = (F0 + F-infinity)/2. The two agree when F0 is
#    set to zero. Background and acquisition bleaching are corrected, as in Agarwal et al. 2014,
#    which this paper cites for the protocol.
# O6 P/I ratio. The two regions of interest were drawn by hand as in Fig. 1A, with no size or
#    placement rule in words. The ratio is that of their background-subtracted mean intensities. If
#    the deposit gives neither regions nor values, a new drawing is an assumption.
#
# Tolerances. The SEM the paper prints with each mean, or 10% where it prints none (Epac2 in FRAP).
# For a claim with a test and expected means, reproduced means the test result holds and every mean is
# within tolerance; partially reproduced means the test result holds and at least one mean is outside;
# not reproduced means the test result fails. A criterion that differs says so.
#
# Notes on the text.
# - The Methods give the saturating stimulus as "IBMX or the direct activator of AC forskolin together
#   with isoproterenol". The legends give Iso plus IBMX, or 10 uM Fsk alone in Fig. 6, and are followed.
# - The text extracted from Supplementary Figs. 3 and 4 labels the axes "R/R0 (% control)". Its tick
#   marks (0 to 16, and -18 to 0) are those of a change, dR/R0 in percent.
# - The Discussion says IBMX alone saturates the response everywhere in these cells. The paper shows
#   no data for it, and it is not made a claim.
schema_version: 2
paper: doi:10.3389/fphar.2018.00332
claims:
- id: fig1b-probe-distribution
  statement: The peripheral to interior fluorescence ratio differs between the biosensors (0.94 for
    Epac2-camps, 1.3 for Epac2-CAAX, 2.9 for Epac2-MyrPalm), showing that Epac2-MyrPalm is more
    prominent in the peripheral membrane while Epac2-CAAX is more uniform, t-tubules included.
  source: Results, paragraph 2; Figure 1A and 1B
  quote: the ratio of the fluorescence intensity measured in the peripheral membrane relative to that
    measured in the interior of the cell was 0.94 ± 0.014 for Epac2-camps ( n = 21), 1.3 ± 0.034 for
    Epac2-CAAX ( n = 22), and 2.9 ± 0.19 for Epac2-MyrPalm ( n = 10)
  statistics:
  - test: Kruskal-Wallis one-way ANOVA on ranks followed by Dunn's test
    p: 0.001
    p_relation: "<"
    n: 21 Epac2-camps, 22 Epac2-CAAX and 10 Epac2-MyrPalm cells (7, 8 and 4 animals)
  expected:
  - quantity: mean P/I ratio, Epac2-camps
    value: 0.94
    tolerance: 0.014
  - quantity: mean P/I ratio, Epac2-CAAX
    value: 1.3
    tolerance: 0.034
  - quantity: mean P/I ratio, Epac2-MyrPalm
    value: 2.9
    tolerance: 0.19
  criterion: Per cell, the ratio of the average background-subtracted fluorescence of the peripheral
    and interior regions (Methods, Cell Isolation and Culture; O6). Kruskal-Wallis and Dunn's test
    (Figure 1 legend). The test result holds when the Kruskal-Wallis p is below 0.001 and Dunn's
    test separates the pairs, under either reading of O2. The legend does not say which pairs
    differ. Readings (a) all three; (b) Epac2-MyrPalm from each of the other two, the difference the
    legend's conclusion rests on.
- id: figs1-culture-preserves-morphology
  statement: The sarcolemma and t-tubular structure of the myocytes are largely intact after 72 h in
    culture, compared with freshly isolated cells.
  source: Results, paragraph 3; Supplementary Figure 1
  quote: The sarcolemma and the t-tubular structure appeared to be largely intact following cell
    culture for 72 h
  criterion: The paper judges this by eye on di-8-ANEPPS confocal images (29 fresh and 37 cultured
    cells, 3 animals each) and gives no measure or test. The only reading it allows is a visual
    comparison. Reproduced when images of cultured cells show a continuous sarcolemma and a
    regular t-tubular pattern as those of fresh cells do. A quantitative measure of t-tubule
    regularity would be the attempt's addition and does not decide the claim.
- id: fig2c-mobile-fraction
  statement: Epac2-CAAX fluorescence recovers almost completely after photobleaching (mobile
    fraction 0.89) while Epac2-MyrPalm recovers significantly less completely (0.51); cytosolic
    Epac2-camps recovers fully (1.0).
  source: Results, paragraph 3; Figure 2B and 2C
  quote: We observed a near-complete recovery of Epac2-CAAX fluorescence (mobile fraction, M f = 0.89 ±
    0.029, n = 7) ... In contrast, the recovery of Epac2-MyrPalm fluorescence was significantly less
    complete (M f = 0.51 ± 0.043) ... the t 1/2 and M f for Epac2-camps was 0.66 s and 1.0 ( n = 15),
    respectively
  statistics:
  - test: Kruskal-Wallis one-way ANOVA on ranks followed by Dunn's test
    p: 0.001
    p_relation: "<"
    n: 15 Epac2-camps, 7 Epac2-CAAX and 8 Epac2-MyrPalm cells (4, 3 and 3 animals)
  expected:
  - quantity: mean mobile fraction, Epac2-CAAX
    value: 0.89
    tolerance: 0.029
  - quantity: mean mobile fraction, Epac2-MyrPalm
    value: 0.51
    tolerance: 0.043
  - quantity: mean mobile fraction, Epac2-camps
    value: 1.0
    tolerance: 0.1
  criterion: Per cell, mobile fraction = (F-infinity - F0)/(Fi - F0) (Methods, FRAP; O5).
    Kruskal-Wallis and Dunn's test over the three probes (Figure 2 legend). The test result holds
    when the Kruskal-Wallis p is below 0.001 and Dunn's test finds Epac2-MyrPalm lower than
    Epac2-CAAX, the comparison the Results call significant, under either reading of O2.
- id: fig2d-recovery-half-time
  statement: Epac2-MyrPalm recovers markedly more slowly than Epac2-CAAX (half-time 49 s against
    10 s), and cytosolic Epac2-camps recovers fastest (0.66 s).
  source: Results, paragraph 3; Figure 2B and 2D
  quote: with a recovery haft-time (t 1/2 ) of 10 ± 0.73 s. In contrast, the recovery of Epac2-MyrPalm
    fluorescence was ... markedly slower (t 1/2 = 49 ± 3.4 s, n = 8) ... the t 1/2 and M f for
    Epac2-camps was 0.66 s
  statistics:
  - test: Kruskal-Wallis one-way ANOVA on ranks followed by Dunn's test
    p: 0.001
    p_relation: "<"
    n: 15 Epac2-camps, 7 Epac2-CAAX and 8 Epac2-MyrPalm cells (4, 3 and 3 animals)
  expected:
  - quantity: mean t1/2, Epac2-CAAX
    value: 10
    tolerance: 0.73
    unit: s
  - quantity: mean t1/2, Epac2-MyrPalm
    value: 49
    tolerance: 3.4
    unit: s
  - quantity: mean t1/2, Epac2-camps
    value: 0.66
    tolerance: 0.066
    unit: s
  criterion: Per cell, t1/2 as the Methods define it (Methods, FRAP; O5, both readings). The test
    result holds when the Kruskal-Wallis p over the three probes is below 0.001 (Figure 2 legend)
    and the mean t1/2 of Epac2-MyrPalm exceeds that of Epac2-CAAX, which exceeds that of
    Epac2-camps. The text calls the MyrPalm recovery "markedly slower" and does not say the pair is
    significant, and with these group sizes Dunn's test need not separate it (O2), so Dunn's
    pairwise results are reported and do not decide.
- id: figs2-mbcd-slows-myrpalm
  statement: Cholesterol depletion with MbCD causes a small but significant increase in the FRAP
    half-time of Epac2-MyrPalm.
  source: Results, paragraph 4; Supplementary Figure 2C
  quote: On the other hand, there was a small but significant increase in the t 1/2 of Epac2-MyrPalm
  statistics:
  - test: two-tailed Student's t-test
    p: 0.05
    p_relation: "<"
    n: 8 control and 5 MbCD-treated Epac2-MyrPalm cells (3 and 2 animals)
  criterion: Per cell t1/2 (Methods, FRAP; O5), control against MbCD (1 mM, 1 h at 37 C), two-tailed
    unpaired Student's t-test (Supplementary Figure 2 legend). Reproduced when p < 0.05 with the
    MbCD mean higher. The control cells are those of Figure 2 (same legend).
- id: figs2-mbcd-no-caax-change
  statement: MbCD treatment changes neither the half-time nor the mobile fraction of Epac2-CAAX.
  source: Results, paragraph 4; Supplementary Figure 2B and 2C
  quote: Following MβCD treatment, there was no change in either t 1/2 or M f FRAP measurements of
    Epac2-CAAX
  criterion: A claim of absence, judged on the paper's test (Supplementary Figure 2 legend), a
    two-tailed Student's t-test of control (7 cells) against MbCD-treated (5 cells) Epac2-CAAX
    cells, for t1/2 and for mobile fraction (O5). Reproduced when both have p of 0.05 or more, not
    reproduced when either is below 0.05. The size of both differences is given either way.
- id: fig3d-iso-similar-across-probes
  statement: The normalized FRET responses to 1 uM isoproterenol are robust, non-saturating and not
    significantly different between Epac2-camps (81%), Epac2-CAAX (71%) and Epac2-MyrPalm (74%).
  source: Results, paragraph 5; Figure 3D
  quote: all three probes detected robust, but non-saturating, increases in cAMP activity following
    activation of βARs with isoproterenol. The magnitude of the normalized FRET responses were not
    significantly different in cells expressing Epac2-camps (81 ± 4.4%, n = 8), Epac2-CAAX (71 ±
    9.3%, n = 10), and Epac2-MyrPalm (74 ± 7.2, n = 14)
  expected:
  - quantity: mean normalized response to 1 uM Iso, Epac2-camps
    value: 81
    tolerance: 4.4
    unit: percent of maximal
  - quantity: mean normalized response to 1 uM Iso, Epac2-CAAX
    value: 71
    tolerance: 9.3
    unit: percent of maximal
  - quantity: mean normalized response to 1 uM Iso, Epac2-MyrPalm
    value: 74
    tolerance: 7.2
    unit: percent of maximal
  criterion: A claim of absence, judged on the paper's test (Figure 3 legend), a one-way ANOVA over the
    three probes of the response normalized to 1 uM Iso plus 100 uM IBMX in the same cell (M1, M2,
    O1). The test result holds when p is 0.05 or more. The differences between the means are given
    either way.
- id: figs3c-iso3nm-similar-across-probes
  statement: The FRET responses to a submaximal concentration of isoproterenol (3 nM) also do not
    differ in magnitude between the three probes.
  source: Discussion, paragraph 3; Supplementary Figure 3C, control cells
  quote: There were no differences in the magnitude of the FRET responses detected by any of the
    probes used in the present study following activation of βARs with submaximally and maximally
    stimulating concentration of isoproterenol (see Figure 3 and Supplementary Figure 3 )
  criterion: A claim of absence over the control cells of Supplementary Figure 3C (6 Epac2-camps, 9
    Epac2-CAAX, 8 Epac2-MyrPalm), on dR/R0 as that figure shows it (M1, O1). The legend names only
    the control against MbCD t-test, so the test across probes is the one the Statistical Analysis
    section sets for several groups (M3, O3). Reproduced when the omnibus test has p of 0.05 or more
    and not reproduced when it is below. If the ANOVA and Kruskal-Wallis disagree, the one the normality of
    the data selects decides, as an assumption, since the normality test is not named. The
    differences between the means are given either way.
- id: figs3-mbcd-reduces-myrpalm-responses
  statement: Cholesterol depletion with MbCD significantly reduces the response of Epac2-MyrPalm to 3
    nM isoproterenol and to maximal stimulation with isoproterenol plus IBMX.
  source: Results, paragraph 6; Supplementary Figure 3A to 3D
  quote: However, Epac2-MyrPalm responses were significantly smaller (Supplementary Figures 3A–C ) ...
    cholesterol depletion also selectively reduced the ability of Epac2-MyrPalm to respond to maximal
    stimulation with isoproterenol plus IBMX (Supplementary Figure 3D )
  statistics:
  - about: control against MbCD, 3 nM Iso
    test: two-tailed Student's t-test
    p: 0.001
    p_relation: "<"
    n: 8 control and 15 MbCD-treated Epac2-MyrPalm cells (4 and 6 animals)
  - about: control against MbCD, 1 uM Iso plus 100 uM IBMX
    test: two-tailed Student's t-test
    p: 0.001
    p_relation: "<"
    n: 8 control and 15 MbCD-treated Epac2-MyrPalm cells (4 and 6 animals)
  criterion: Per cell dR/R0, not normalized to the maximum (Supplementary Figure 3; M1, O1),
    two-tailed unpaired Student's t-test of control against MbCD-treated Epac2-MyrPalm cells
    (legend). Reproduced when both responses are smaller after MbCD with p < 0.05, the paper's
    threshold; whether p is also below 0.001 is reported. Partially reproduced when one of the two
    holds.
- id: figs3-mbcd-spares-epac2-and-caax
  statement: MbCD treatment does not significantly change the responses of Epac2-camps or Epac2-CAAX
    to 3 nM isoproterenol, nor their responses to maximal stimulation.
  source: Results, paragraph 6; Supplementary Figure 3C and 3D
  quote: in MβCD-treated cells exposed to a submaximally stimulating concentration of isoproterenol (3
    nM) Epac2-camps and Epac2-CAAX produced FRET responses that were not significantly different from
    control cells ... cholesterol depletion also selectively reduced the ability of Epac2-MyrPalm to
    respond to maximal stimulation
  criterion: A claim of absence, judged on the paper's test (Supplementary Figure 3 legend), a
    two-tailed Student's t-test of control against MbCD-treated cells on dR/R0 (M1, O1), for
    Epac2-camps (6 against 6 cells) and Epac2-CAAX (9 against 7), at 3 nM Iso and at Iso plus IBMX.
    Reproduced when all four have p of 0.05 or more, not reproduced when any is below 0.05. The size
    of the four differences is given either way.
- id: fig4d-pge1-greater-in-nonraft
  statement: The peak response to 1 uM PGE1 is significantly greater for Epac2-CAAX (64% of maximal)
    than for Epac2-MyrPalm (31%) or Epac2-camps (27%), though all three probes sense a change.
  source: Results, paragraph 7; Figure 4D
  quote: the peak FRET response detected by Epac2-CAAX was 64 ± 3.2% ( n = 5) of maximal. This was
    significantly greater than the magnitude of the responses detected by either Epac2-MyrPalm (31 ±
    5.2%, n = 6) or Epac2-camps (27 ± 6.9%, n = 5)
  statistics:
  - about: Epac2-CAAX against Epac2-camps and against Epac2-MyrPalm
    test: one-way ANOVA followed by Holm-Sidak test
    p: 0.05
    p_relation: "<"
    corrected: Holm-Sidak
    n: 5 Epac2-camps, 5 Epac2-CAAX and 6 Epac2-MyrPalm cells (3 animals each)
  expected:
  - quantity: mean peak normalized response to PGE1, Epac2-CAAX
    value: 64
    tolerance: 3.2
    unit: percent of maximal
  - quantity: mean peak normalized response to PGE1, Epac2-MyrPalm
    value: 31
    tolerance: 5.2
    unit: percent of maximal
  - quantity: mean peak normalized response to PGE1, Epac2-camps
    value: 27
    tolerance: 6.9
    unit: percent of maximal
  criterion: Per cell, the peak response during PGE1 (the Results say "peak", so reading (a) of O1)
    normalized to that of 1 uM Iso plus 100 uM IBMX in the same cell (M1, M2; Figure 4 legend). The
    test result holds when the one-way ANOVA has p < 0.05 and the Holm-Sidak test finds Epac2-CAAX
    greater than each of the other two at p < 0.05.
- id: fig4-pge1-transient-cytosolic
  statement: The increase in cytosolic cAMP that PGE1 produces, detected by Epac2-camps, is transient.
  source: Discussion, paragraph 4; Figure 4C
  quote: PGE1 produced a transient increase in cAMP that was detected in the bulk cytosolic compartment
    of adult ventricular myocytes by Epac2-camps
  criterion: The paper gives a representative trace and no measure or test of transience. Taken as its
    plain meaning, a rise followed by a fall while PGE1 is still present, before Iso plus IBMX is
    added. How it is to be judged is open. Readings (a) the trace averaged over the Epac2-camps
    cells of Figure 4 (n = 5), aligned to PGE1 onset, peaks before the end of the exposure and is lower
    at its end; (b) the same holds in most of the individual cells. The fall as a fraction of the
    peak is reported for all three probes.
- id: pge1-camp-concentration
  statement: The estimated peak cAMP concentration during PGE1 is 840 nM at Epac2-CAAX, more than
    twice that at Epac2-camps (332 nM) or Epac2-MyrPalm (405 nM).
  source: Discussion, paragraph 4
  quote: the estimated peak concentration of cAMP detected by Epac2-CAAX (840 ± 79.2 nM) was more than
    twice that detected by Epac2-camps (332 ± 77.0 nM) or Epac2-MyrPalm (405 ± 67.5 nM)
  data: with_inputs
  expected:
  - quantity: mean peak cAMP concentration with PGE1, Epac2-CAAX
    value: 840
    tolerance: 79.2
    unit: nM
  - quantity: mean peak cAMP concentration with PGE1, Epac2-camps
    value: 332
    tolerance: 77.0
    unit: nM
  - quantity: mean peak cAMP concentration with PGE1, Epac2-MyrPalm
    value: 405
    tolerance: 67.5
    unit: nM
  criterion: The concentration at the peak of the PGE1 response of the cells of Figure 4, by O4 under
    each of its readings, with the EC50 and Hill coefficients of Agarwal et al. 2014 (Methods,
    Fluorescence Resonance Energy Transfer). Reproduced when, under one reading, all three means are
    within tolerance and the Epac2-CAAX mean is more than twice each of the others. Partially
    reproduced when only the "more than twice" holds.
- id: iso-3nm-camp-concentration
  statement: The estimated cAMP concentrations during 3 nM isoproterenol do not differ between
    Epac2-camps (711 nM), Epac2-CAAX (636 nM) and Epac2-MyrPalm (688 nM).
  source: Discussion, paragraph 3
  quote: In response to 3 nM Iso, the concentrations of cAMP detected by Epac2-camps (711 ± 74.1 nM),
    Epac2-CAAX (636 ± 79.9 nM), and Epac2-MyrPalm (688 ± 104 nM) were not statistically different from
    each other
  data: with_inputs
  expected:
  - quantity: mean cAMP concentration with 3 nM Iso, Epac2-camps
    value: 711
    tolerance: 74.1
    unit: nM
  - quantity: mean cAMP concentration with 3 nM Iso, Epac2-CAAX
    value: 636
    tolerance: 79.9
    unit: nM
  - quantity: mean cAMP concentration with 3 nM Iso, Epac2-MyrPalm
    value: 688
    tolerance: 104
    unit: nM
  criterion: The concentration during 3 nM Iso, by O4 (both readings) and O1. The cells are not named;
    the control cells of Supplementary Figure 3 are the only ones the paper reports with this
    treatment. A claim of absence whose test is not named, so the omnibus test across probes is that
    of the Statistical Analysis section (M3, O3). The test result holds when p is 0.05 or more. If
    ANOVA and Kruskal-Wallis disagree, the one the normality of the data selects decides, as an
    assumption. The differences between the means are given either way.
- id: fig5-mdl-lowers-basal-camp
  statement: Inhibiting adenylyl cyclase with 100 uM MDL12330A lowers the baseline FRET response of all
    three probes, showing that basal cAMP is raised in the cytosol and at both membrane domains.
  source: Results, paragraph 8; Figure 5A to 5D
  quote: exposure to 100 μM MDL12330A, an irreversible inhibitor of AC activity, produced a decrease in
    the FRET response of the Epac2-camps probe ( Figure 5C ). We found that exposure to MDL also
    inhibited the baseline response of the Epac2-MyrPalm and Epac2-CAAX probes ( Figures 5A,B )
  criterion: Per cell dR/R0 after 100 uM MDL (M1, O1), in 11 Epac2-camps, 10 Epac2-CAAX and 7
    Epac2-MyrPalm cells. The paper names no test of the decrease itself, though the Discussion
    (paragraph 5) calls the one in the cytosol significant. Readings (a) the mean response is below
    zero for each probe; (b) it is also significant for each probe at p < 0.05 by Student's t-test
    (M3), paired within cells, baseline against MDL. Reproduced when all three probes show
    the decrease, partially reproduced when one or two do.
- id: fig5d-mdl-greatest-in-nonraft
  statement: The decrease caused by 100 uM MDL12330A is greater for Epac2-CAAX than for Epac2-camps and
    Epac2-MyrPalm.
  source: Results, paragraph 8; Figure 5D and its legend
  quote: Epac2-CAAX response to 100 μM MDL was significantly different from Epac2-camps and
    Epac2-MyrPalm responses
  statistics:
  - about: Epac2-CAAX against Epac2-camps and against Epac2-MyrPalm
    test: Kruskal-Wallis one-way ANOVA on ranks followed by Dunn's test
    p: 0.05
    p_relation: "<"
    n: 11 Epac2-camps, 10 Epac2-CAAX and 7 Epac2-MyrPalm cells (5, 6 and 3 animals)
  criterion: Per cell dR/R0 after 100 uM MDL (M1, O1), Kruskal-Wallis and Dunn's test (Figure 5
    legend). Reproduced when the omnibus test has p < 0.05 and Dunn's test finds the Epac2-CAAX
    decrease larger than that of each other probe at p < 0.05. Partially reproduced when Epac2-CAAX
    has the largest mean decrease and only one of the two pairs is significant.
- id: basal-camp-concentration
  statement: The estimated basal cAMP concentration is significantly higher at non-raft membrane (274
    nM) than at lipid rafts (127 nM), where it is similar to that of the bulk cytosol (152 nM).
  source: Discussion, paragraphs 5 and 6
  quote: we estimated the cAMP concentration at 152 ± 34.7 nM ( n = 11) ... the basal level of cAMP
    associated with lipid raft domains 127 ± 37.5 nM ( n = 7) is similar to that found in the bulk
    cytoplasmic compartment ... the concentration of cAMP associated with non-raft domains of the
    plasma membrane was found to be significantly higher (274 ± 41.6 nM, n = 10)
  data: with_inputs
  expected:
  - quantity: mean basal cAMP concentration, Epac2-camps
    value: 152
    tolerance: 34.7
    unit: nM
  - quantity: mean basal cAMP concentration, Epac2-MyrPalm
    value: 127
    tolerance: 37.5
    unit: nM
  - quantity: mean basal cAMP concentration, Epac2-CAAX
    value: 274
    tolerance: 41.6
    unit: nM
  criterion: The concentration at the baseline ratio R0 of the cells of Figure 5 (the n are the same),
    by O4 under each of its readings. No test or p-value is given for "significantly higher", so
    both readings of O3 are run over the three probes. What the non-raft value is compared with is
    also open. Readings (a) Epac2-CAAX is higher than Epac2-MyrPalm and than Epac2-camps, each at p <
    0.05; (b) higher than Epac2-MyrPalm at p < 0.05. Under both, Epac2-MyrPalm and Epac2-camps must not
    differ (p of 0.05 or more).
- id: fig6d-forskolin-greater-in-nonraft
  statement: A submaximal concentration of forskolin (0.1 uM) produces a significantly larger share of
    the maximal response at Epac2-CAAX (54%) than at Epac2-camps (29%) or Epac2-MyrPalm (30%),
    consistent with more basal adenylyl cyclase activity in non-raft membrane.
  source: Results, paragraph 9; Figure 6D
  quote: In cells expressing Epac2-CAAX, 0.1 μM forskolin produced a FRET response that was 54 ± 3.7% of
    the maximal response ( n = 8) elicited by 10 μM forskolin. This was significantly greater than the
    size of the response that this submaximally stimulating concentration of forskolin produced in
    cells expressing either Epac2-camps (29 ± 3.6%, n = 8) or Epac2-MyrPalm (30 ± 3.8%, n = 8)
  statistics:
  - about: Epac2-CAAX against Epac2-camps and against Epac2-MyrPalm
    test: one-way ANOVA followed by Holm-Sidak test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Sidak
    n: 8 cells per probe (3 animals each)
  expected:
  - quantity: mean response to 0.1 uM Fsk, Epac2-CAAX
    value: 54
    tolerance: 3.7
    unit: percent of the response to 10 uM Fsk
  - quantity: mean response to 0.1 uM Fsk, Epac2-camps
    value: 29
    tolerance: 3.6
    unit: percent of the response to 10 uM Fsk
  - quantity: mean response to 0.1 uM Fsk, Epac2-MyrPalm
    value: 30
    tolerance: 3.8
    unit: percent of the response to 10 uM Fsk
  criterion: Per cell, the response to 0.1 uM Fsk as a percentage of that to 10 uM Fsk in the same cell
    (M1, M2, O1; Results and Figure 6 legend). One-way ANOVA and Holm-Sidak test (legend). The test
    result holds when Epac2-CAAX exceeds each other probe, under either reading of O2.
- id: figs4-mdl30-greatest-in-nonraft
  statement: A submaximal concentration of MDL12330A (30 uM) also reduces the response of Epac2-CAAX
    more than that of Epac2-camps or Epac2-MyrPalm.
  source: Results, paragraph 9; Supplementary Figure 4
  quote: we also saw a greater reduction in cAMP responses in non-raft domains as compared to lipid
    rafts or bulk cytosolic regions, following inhibition of AC activity using submaximally inhibiting
    concentration (30 μM) of MDL
  statistics:
  - about: Epac2-CAAX against Epac2-camps and against Epac2-MyrPalm
    test: Kruskal-Wallis one-way ANOVA on ranks followed by Dunn's test
    p: 0.05
    p_relation: "<"
    n: 8 Epac2-camps, 10 Epac2-CAAX and 10 Epac2-MyrPalm cells (3, 6 and 4 animals)
  criterion: Per cell dR/R0 after 30 uM MDL (M1, O1), Kruskal-Wallis and Dunn's test (Supplementary
    Figure 4 legend). Reproduced when the omnibus test has p < 0.05 and Dunn's test finds the
    Epac2-CAAX decrease larger than that of each other probe at p < 0.05. Partially reproduced when
    Epac2-CAAX has the largest mean decrease and only one of the two pairs is significant.
- id: fig7-all-pde-isoforms-detected
  statement: Selective inhibition of PDE2, PDE3 or PDE4 each produces a cAMP response that all three
    probes detect.
  source: Results, paragraph 10; Figure 7
  quote: inhibition of all three isoforms produced responses that could be detected by each of the
    probes
  criterion: The normalized response (M1, M2, O1) to 10 uM EHNA, cilostamide and rolipram for each
    probe, nine groups in all. The paper names no test of a response against no response. Readings (a)
    the mean response is above zero in each group; (b) it is also significant in each at p < 0.05 by
    Student's t-test (M3), paired within cells, baseline against inhibitor. Reproduced when all nine
    groups pass, partially reproduced when five to eight do.
- id: fig7d-pde2-greater-near-membrane
  statement: PDE2 inhibition has a greater effect on cAMP at the two membrane probes (84% of maximal
    at Epac2-CAAX, 76% at Epac2-MyrPalm) than in the bulk cytosol (30%).
  source: Results, paragraph 11; Figure 7D
  quote: inhibition of PDE2 and PDE4 had greater effects on cAMP responses detected by Epac2-CAAX and
    Epac2-MyrPalm than they had on the responses detected by Epac2-camps. Inhibition of PDE2 activity
    produced peak responses that were 30 ± 3.1% ( n = 5), 84 ± 3.4% ( n = 5), and 76 ± 11% ( n = 5) of
    maximal in the bulk cytosolic, non-raft, and lipid raft domains, respectively
  statistics:
  - test: Kruskal-Wallis one-way ANOVA on ranks followed by Dunn's test
    p: 0.05
    p_relation: "<"
    n: 5 cells per probe (3 animals each)
  expected:
  - quantity: mean peak normalized response to EHNA, Epac2-camps
    value: 30
    tolerance: 3.1
    unit: percent of maximal
  - quantity: mean peak normalized response to EHNA, Epac2-CAAX
    value: 84
    tolerance: 3.4
    unit: percent of maximal
  - quantity: mean peak normalized response to EHNA, Epac2-MyrPalm
    value: 76
    tolerance: 11
    unit: percent of maximal
  criterion: Per cell, the peak response to 10 uM EHNA (the Results say "peak") normalized to 1 uM Iso
    plus 100 uM IBMX in the same cell (M1, M2), Kruskal-Wallis and Dunn's test (Figure 7 legend). The
    test result holds when the omnibus p is below 0.05 and Dunn's test finds each membrane probe
    greater than Epac2-camps at p < 0.05. The text and legend do not say which pairs carry the
    asterisk. When only one of the two pairs is significant and both membrane means are higher, the
    claim is partially reproduced.
- id: fig7f-pde4-greater-near-membrane
  statement: PDE4 inhibition has a greater effect on cAMP at the two membrane probes (69% of maximal
    at Epac2-CAAX, 55% at Epac2-MyrPalm) than in the bulk cytosol (18%).
  source: Results, paragraph 11; Figure 7F
  quote: inhibition of PDE2 and PDE4 had greater effects on cAMP responses detected by Epac2-CAAX and
    Epac2-MyrPalm than they had on the responses detected by Epac2-camps ... Inhibition of PDE4
    activity produced FRET responses that were 18 ± 6.7% ( n = 6), 69 ± 14% ( n = 5), and 55 ± 3.7% (
    n = 6) in the same corresponding locations
  statistics:
  - test: Kruskal-Wallis one-way ANOVA on ranks followed by Dunn's test
    p: 0.05
    p_relation: "<"
    n: 6 Epac2-camps, 5 Epac2-CAAX and 6 Epac2-MyrPalm cells (4, 3 and 3 animals)
  expected:
  - quantity: mean normalized response to rolipram, Epac2-camps
    value: 18
    tolerance: 6.7
    unit: percent of maximal
  - quantity: mean normalized response to rolipram, Epac2-CAAX
    value: 69
    tolerance: 14
    unit: percent of maximal
  - quantity: mean normalized response to rolipram, Epac2-MyrPalm
    value: 55
    tolerance: 3.7
    unit: percent of maximal
  criterion: As fig7d-pde2-greater-near-membrane, for 10 uM rolipram. The Results do not say "peak"
    for this inhibitor, so both readings of O1 apply.
- id: fig7e-pde3-similar-across-probes
  statement: The responses to PDE3 inhibition do not differ significantly between the bulk cytosol (47%
    of maximal), non-raft (70%) and lipid raft (59%) domains.
  source: Results, paragraph 11; Figure 7E
  quote: Inhibition of PDE3 activity produced peak FRET responses that were 47 ± 4.6% ( n = 6), 70 ±
    7.9% ( n = 7), and 59 ± 11% ( n = 6) of maximal in bulk cytosolic, non-raft, and lipid raft
    domains, respectively. These were not significantly different from one another
  expected:
  - quantity: mean peak normalized response to cilostamide, Epac2-camps
    value: 47
    tolerance: 4.6
    unit: percent of maximal
  - quantity: mean peak normalized response to cilostamide, Epac2-CAAX
    value: 70
    tolerance: 7.9
    unit: percent of maximal
  - quantity: mean peak normalized response to cilostamide, Epac2-MyrPalm
    value: 59
    tolerance: 11
    unit: percent of maximal
  criterion: A claim of absence, judged on the paper's test (Figure 7 legend), Kruskal-Wallis ANOVA on
    ranks with Dunn's test over the three probes, on the peak response to 10 uM cilostamide
    normalized to 1 uM Iso plus 100 uM IBMX in the same cell (M1, M2). The test result holds when
    the omnibus p is 0.05 or more. The differences between the means are given either way.
- id: fig7-pde-raft-nonraft-equal
  statement: PDE2, PDE3 and PDE4 do not differ in their relative contribution to cAMP regulation
    between lipid raft and non-raft membrane domains.
  source: Results, paragraph 11; Figure 7D to 7F; Discussion, paragraph 8
  quote: all three PDE isoforms play an important role in regulating cAMP activity near the plasma
    membrane, with no difference in the relative contribution to lipid raft and non-raft domains
  criterion: A claim of absence, judged on the paper's test (Figure 7 legend), Dunn's test after the
    Kruskal-Wallis ANOVA over the three probes, for the pair Epac2-CAAX and Epac2-MyrPalm, on the
    normalized responses to each inhibitor (M1, M2, O1). Reproduced when the pair is not significant (p
    of 0.05 or more) for any of the three inhibitors, not reproduced when it is for one or more. The
    size of the three differences is given either way.
- id: fig7-pde3-dominant-in-cytosol
  statement: In the bulk cytosol PDE3 contributes more to the regulation of cAMP (47% of maximal on
    inhibition) than PDE2 (30%) or PDE4 (18%).
  source: Results, paragraph 11; Figure 7D to 7F, Epac2-camps
  quote: However, PDE3 appeared to contribute more than the other PDE isoforms in regulating cAMP in the
    bulk cytoplasmic domain
  expected:
  - quantity: mean normalized response to cilostamide, Epac2-camps
    value: 47
    tolerance: 4.6
    unit: percent of maximal
  - quantity: mean normalized response to EHNA, Epac2-camps
    value: 30
    tolerance: 3.1
    unit: percent of maximal
  - quantity: mean normalized response to rolipram, Epac2-camps
    value: 18
    tolerance: 6.7
    unit: percent of maximal
  criterion: Among Epac2-camps cells, the normalized responses to the three inhibitors (M1, M2, O1; 6, 5
    and 6 cells). The paper reports no test between inhibitors and says "appeared", so the
    comparison is of the means. Reproduced when the mean for cilostamide exceeds both others and all
    three are within tolerance, partially reproduced when the order holds and a mean is outside. The
    tests of O3 across inhibitors are reported and do not decide.
- id: fig7-transient-pde-responses
  statement: Some responses to PDE inhibition near the plasma membrane are transient, most noticeably
    with PDE3 inhibition and to some extent with PDE2 inhibition, but not with PDE4 inhibition nor in
    the bulk cytosol.
  source: Discussion, paragraph 9; Figure 7A to 7C
  quote: This was true for some responses detected near the plasma membrane, but not those in the bulk
    cytoplasmic compartment (see Figure 7 ). It was most noticeable following inhibition of PDE3, but
    also to some extent with inhibition of PDE2 ... This would explain the absence of transient
    responses following inhibition of PDE4
  criterion: The paper points to representative traces and gives no measure, threshold or test. The
    measure follows its wording, the fall from the peak to the end of the inhibitor exposure, before
    Iso plus IBMX, as a fraction of the peak. Readings (a) from the trace averaged over the cells of
    each group, aligned to drug onset; (b) the mean over cells of each cell's own fall. Reproduced
    when, for the membrane probes (Epac2-CAAX and Epac2-MyrPalm, pooled, or either one, as the paper
    says "some responses"), the fall is largest with cilostamide, smaller with EHNA and smallest
    with rolipram, and with cilostamide and EHNA it exceeds that of Epac2-camps. Partially reproduced
    when this holds for cilostamide against rolipram and against Epac2-camps only.
E
python tools/claims_check.py claims/agarwal-2018.yaml paper/10.3389-fphar.2018.00332.txt
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/agarwal-2018.yaml'))['claims']
print(len(d),*(sum(k in c for c in d) for k in('quote','statistics','expected','criterion')))
E
grep -nE "—|–|rather" claims/agarwal-2018.yaml; git status --short; rm -f /tmp/claude-1001/plos.xml /tmp/claude-1001/e001.png
python3 - <<'E'
from math import sqrt
for n,i,j,d in((53,22,10,16),(30,7,8,7.5)):
    print(d/sqrt(n*(n+1)/12*(1/i+1/j)))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/agarwal-2018.yaml`. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the Europe PMC open access full text (PMC5925456): main text, Methods and legends. I also read the extracted text of the supplement (`Data_Sheet_1.pdf`, Supplementary Figures 1 to 4).
- The main paper's PDF was not supplied, and the supplement's pages could not be rendered here. No figure image was read.
- The paper links no code. For the cAMP concentration method it cites Agarwal et al. 2014 (PLoS ONE 9:e95835). I read that paper's methods for the equation, EC50 values, Hill coefficients and FRAP corrections.
- From the archive I read only the SPARC:159 title, description, tags and linked publications.

**Counts**

| Item | Number |
|---|---|
| Claims | 26 |
| With a quote | 26 |
| With statistics | 11 |
| With expected values | 13 |
| With a criterion | 26 |

Three claims, the cAMP concentration estimates, are `with_inputs`. Tolerances are the printed SEM, or 10% where none is printed.

**Details the paper leaves open, with the readings named**
- **Time point of a FRET response:** the peak, or the steady level at the end of the exposure.
- **Meaning of "p < 0.001" (Figs. 1, 2, 6):** the omnibus test, or the pairwise tests. The group sizes in Figs. 1 and 2 favour the omnibus test.
- **Which pairs differ in Fig. 1B:** all three, or MyrPalm against each of the others.
- **Tests not named** (3 nM Iso across probes, and the concentration comparisons): ANOVA with Holm-Sidak, or Kruskal-Wallis with Dunn's.
- **MDL decrease and PDE inhibitor responses:** mean direction only, or also a paired t-test.
- **Concentration estimates:** Rmin and Rmax from the same cell where measured, or probe means throughout.
- **Basal cAMP "significantly higher":** compared with both other probes, or with lipid raft only.
- **FRAP:** the half-time taken literally as 50% of F-infinity, or as half of the recovery. The fitted curve is also unnamed, so both a single exponential and the plateau are to be shown.
- **"Transient" responses:** no measure is given, so averaged traces or individual cells.
- **P/I regions:** drawn by hand with no stated rule. If the deposit lacks them, a new drawing is an assumption.

**Missing from the paper**
- Fig. 5D and Supplementary Figures 2 to 4 give values only as bars, so those claims have no expected numbers.
- The asterisked pairs in Figs. 7D and 7F are not stated in the text or legend.
- T-tubule preservation in culture is judged by eye, with no measure.

**For the author:** the archive describes beta-adrenergic and muscarinic stimulation, but the paper reports no muscarinic experiment. The dataset may therefore cover only part of these claims.

## End of run

15 turns, 4 minutes, $1.47 at API prices, result: success.
