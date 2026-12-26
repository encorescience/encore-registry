# riefolo-2019 · claims · run 51006670767

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; git status --short | head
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
ls -la paper claims | head -60; wc paper/*.txt; grep -n "^#" docs/protocol.md; grep -n -i "9V51\|riefolo" -r --include=* . -l 2>/dev/null | head; cat schemas/claims.schema.json
```

**Agent calls Bash**

```bash
awk '/^## .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; awk '/^#+ .*[Rr]eader/{print NR": "$0}' docs/protocol.md
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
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
[... 137 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +23500 paper/*.txt | head -c 30000; cat papers/match/ebrains-9v51-tjt.yaml papers/datasets/riefolo-2019.yaml; grep -n -B3 -A25 riefolo papers/manifest.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +53400 paper/*.txt | grep -v '^$' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -A25 "9V51" targets/ebrains.json | head -60; ls paper; python -c "
import fitz;d=fitz.open('paper/10.1021-jacs.9b03505.pdf');print(len(d))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/ebrains-9v51-tjt.yaml papers/datasets/riefolo-2019.yaml; grep -n "=== page" paper/*.txt | head -40; awk '/=== page 7 ===/{f=1} /=== page 9 ===/{f=0} f' paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "supplementary information\|github\|zenodo\|ebrains\|S4.3\|statistic\|video frames\|bradycardia\|available" paper/*.txt; which pdftoppm; ls claims | grep -v "^[a-z-]*-20" | head; grep -l "archive: ebrains" claims/*.yaml | tail -3; git log --oneline | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1021-jacs.9b03505.pdf",
 "pages": "3-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1021-jacs.9b03505.supp.pdf",
 "pages": "14-15"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1021-jacs.9b03505.supp.pdf",
 "pages": "8-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1021-jacs.9b03505.supp.pdf",
 "pages": "20-22"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool gs convert magick qpdf; python -c "import pypdfium2" ; python -c "import matplotlib" ; pip install --target "$TMPDIR/pdflib" pymupdf 2>&1 | tail -2; awk '/=== page 9 ===/{c++} c==1' paper/*.txt | sed -n '40,75p'; head -60 claims/nagelhus-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The text and supplement are complete. No PDF renderer was installed, so I put one in the temp folder to read the figures.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/img; PYTHONPATH=$TMPDIR/pdflib python - <<'E'
import pymupdf,os
T=os.environ['TMPDIR']+'/img/'
for f,ps in (('paper/10.1021-jacs.9b03505.pdf',[2,3,4,5]),('paper/10.1021-jacs.9b03505.supp.pdf',[7,8,14,19,21])):
    d=pymupdf.open(f)
    for p in ps:
        d[p].get_pixmap(dpi=170).save(T+('s' if 'supp' in f else 'm')+f'{p+1}.png')
E
ls -la $TMPDIR/img; echo $TMPDIR; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s22.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s9.png"
}
```

Result: no output.

**Agent**

Figures read. Next I'm checking a recent file's conventions, plus one oddity: the paper text may never name the dataset.

**Agent calls Bash**

```bash
grep -n -i "9v51\|25493\|knowledge graph\|kg.ebrains" paper/*.txt; head -45 claims/lensj-2024.yaml; grep -n -A8 "^schema_version" claims/lensj-2024.yaml; grep -c "" claims/lensj-2024.yaml; sed -n 767,806p paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 725,766p paper/*.txt | cut -c1-200; cat > claims/riefolo-2019.yaml <<'E'
# Claims for Riefolo, Matera, Garrido-Charles, Gomila, Sortino, Agnetta, Claro, Masgrau, Holzgrabe,
# Batlle, Decker, Guasch & Gorostiza (2019), "Optical Control of Cardiac Function with a
# Photoswitchable Muscarinic Agonist", J. Am. Chem. Soc., doi:10.1021/jacs.9b03505. Its data are in
# EBRAINS 10.25493/9V51-TJT.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: paper/10.1021-jacs.9b03505.txt, whose header calls it the version of record with its
# supplements. It holds the main text with figure legends and the Supporting Information (SI, pages
# S1 to S23), which contains all the Methods. PDF pages 3 to 6 and SI pages S8, S9, S15 and S22 were
# opened to read figures. "By eye" marks a value read from a figure; none is used as an expected
# value. Not supplied: Supporting Movie S1, an example only, on which no claim rests.
#
# Code: none. The paper links no repository. It names custom ImageJ and R scripts for the tadpole
# videos (SI 7.1) and FIJI for the calcium images (SI 4.1), without depositing them.
#
# Link to the dataset: the paper does not name the EBRAINS dataset. The archive's record names the
# paper. Only the dataset's title and description were read; they describe calcium imaging of HEK
# cells expressing M2 receptors under one-photon illumination, given as F/F0. No data were seen.
#
# Data the paper used, as it reports them.
# - One-photon (1P) calcium imaging (Fig. 3, Fig. S4.1A, Fig. S4.2). HEK tsA201 cells expressing the
#   human M2 receptor and a chimeric Gi/Gq protein (GqTOP), loaded with OGB-1 AM, one image every 4 s,
#   F/F0 per cell. Cells: 130 with 30 pM iperoxo (IPX); 8 with 30 pM trans-PAI (Fig. 3b and S4.2C);
#   356 from 5 experiments at 10 pM and 293 from 6 experiments at 30 pM (Fig. 3d); 34 with light only;
#   direct application of trans or cis PAI, 167 and 150 cells at 3 pM, 296 and 150 at 10 pM, 8 and
#   230 at 30 pM. M1 against M2 receptor cells at 10 pM trans-PAI, numbers not given.
# - Two-photon (2P) calcium imaging at 840 nm (Fig. 6), 29 cells, one image every 4 s.
# - ECG of 9 anaesthetised male Wistar rats, trans group 5 and cis group 4, one of each used only to
#   find the dose range; heart rate and PR interval as change from baseline at 7 cumulative doses.
# - Video of the hearts of 4 paralysed Xenopus tropicalis tadpoles, before and in 10 uM PAI.
# - Absorption spectra, NMR and HPLC of PAI and NAI, and docking runs.
#
# Shared details of the calcium imaging, and what the paper leaves open.
#
# Periods. SI 4.1 gives light intervals of 5 min, with flashes of 3.5 s. The times are read from the
# axes and bars of the figures. Fig. 3a and 3b: baseline 0 to 3 min, drug from 3 min, 365 nm from 10
# to 15 min, 460 nm from 15 to 20 min, no light from 20 to 25 min. Fig. S4.1A: 365 nm from 5 to 10
# min, 460 nm from 10 to 15 min. Fig. S4.2: drug from 3 min to the end at 10 min. Fig. 6a: 840 nm
# alone from 2 to 4 min, cis-PAI from 8 min, 840 nm from 11 to 13 min, wash-out from 15 to 20 min, IPX
# from about 21.6 min. If the dataset marks its own event times, those are used.
#
# F0 (open). The paper never defines it. Readings: (a) the mean fluorescence of the cell over the
# baseline before the first drug or light; (b) F/F0 as supplied, if the data are already normalised.
#
# Response size, "dF/F0" (open). The paper never says how a trace becomes one number. Readings:
# (P) per cell, the peak of F/F0 in the period, minus 1; (M) per cell, the mean of F/F0 over the
# period, minus 1; (T) the peak in the period of the average trace, minus 1, the average being over
# the cells of an experiment or over all cells.
#
# "Response" on an average trace (open). For the findings shown only as average traces the paper gives
# no test and no threshold. It displays the mean over cells with a band of +/- SEM. The rule used
# here, the registry's and not the paper's, is built on that display: a period holds a response when
# the peak of the average trace minus its SEM is above the highest value of average plus SEM in the
# baseline period. An outcome that rests on this rule rests on an assumption.
schema_version: 2
paper: doi:10.1021/jacs.9b03505
claims:
- id: scheme1-photobromination-yield
  statement: The azobenzene linker 4 was obtained from compound 3 by photochemical bromination, without
    a radical initiator, in 96% yield.
  source: Results and Discussion, Rational design, chemical synthesis and photochemical
    characterization, paragraph 2; Scheme 1
  quote: Notably, this photochemical reaction exempted us from using a radical initiator34 and gave an
    excellent yield (96%)
  expected:
    quantity: yield of linker 4
    value: 96
    tolerance: 9.6
    unit: "%"
- id: figs2-1a-absorption-peaks
  statement: PAI in water has the absorption bands typical of azobenzenes, with maxima at around 315 nm
    and 430 nm.
  source: SI section 2, paragraph 2; Fig. S2.1A (also Fig. 2b)
  quote: Maximum absorption peaks in aqueous solution were observed at around 315 nm and 430 nm
  expected:
  - quantity: wavelength of the first absorption maximum
    value: 315
    tolerance: 31.5
    unit: nm
  - quantity: wavelength of the second absorption maximum
    value: 430
    tolerance: 43
    unit: nm
- id: figs2-2-pai-photoconversion
  statement: Light at 365 nm for 10 min raises the cis fraction of PAI from 13% to about 73%, and white
    or blue light brings it back to 83% trans.
  source: Results and Discussion, Rational design, chemical synthesis and photochemical
    characterization, paragraph 3; SI section 2, paragraph 4; Fig. S2.2A
  quote: PAI can be isomerized to the cis form (about 73% conversion) by applying 365 nm light, while it
    thermally relaxes back to the trans form in several hours at room temperature. It can be also
    effectively back-isomerized to the trans form by applying white or blue (460 nm) light (83% trans)
  expected:
  - quantity: cis fraction before illumination
    value: 13
    tolerance: 1.3
    unit: "%"
  - quantity: cis fraction after 365 nm for 10 min
    value: 73
    tolerance: 7.3
    unit: "%"
  - quantity: trans fraction after white light
    value: 83
    tolerance: 8.3
    unit: "%"
  criterion: Isomer fractions from the integrals of the 1H-NMR signals of the two isomers (800 uM in
    CD3OD, Fig. S2.2A), the source of all three numbers. Reproduced when all three are within
    tolerance. The HPLC values (Fig. S2.2B, 77% cis after 365 nm) are a variant.
- id: fig2c-no-photofatigue
  statement: PAI can be switched between its isomers over several cycles of light without noticeable
    loss of photochromic behaviour.
  source: Fig. 2c and its legend; Fig. S2.1B; SI section 2, paragraph 2
  quote: The photoswitching process can be repeated over several cycles without noticeable photofatigue
  criterion: Absorbance at 315 nm after each illumination in alternating 365 nm and 460 nm light (Fig. 2c,
    Fig. S2.1B). The paper gives no test or threshold for "noticeable". Readings are (a) no downward
    trend over cycles in the absorbance after 460 nm light, and (b) the change from the first to the
    last cycle is under 10% of the difference between the two states, a standard tolerance. The one
    white-light point in the series is left out, as it is a different light. Reproduced when both
    hold.
- id: figs2-3-thermal-stability
  statement: The state of PAI reached with 365 nm light is stable for at least 2 hours in water at 37
    degrees C in the dark, and white light returns it to the trans state.
  source: SI section 2, paragraph 4; Fig. S2.3 and its legend
  quote: The PSS was relatively stable for at least 2 hours in aqueous solution at 37 °C in the dark. PAI
    could be rapidly reconverted to the trans state after illumination with white light
  criterion: Absorbance at 315 nm of 30 uM PAI after 3 min of 365 nm light, through 2 hours in the dark at
    37 degrees C, and after 15 min of white light (Fig. S2.3). The paper gives no threshold for
    "relatively stable". Reproduced when the absorbance in the dark recovers by less than 10% of the
    drop caused by 365 nm light, a standard tolerance, and white light restores most of that drop.
- id: figs2-1d-nai-refractory
  statement: NAI resists photoisomerization, with only 23% cis after 10 min at 365 nm.
  source: Results and Discussion, Rational design, chemical synthesis and photochemical
    characterization, paragraph 3; Fig. S2.1C and D
  quote: NAI resulted refractory to photoisomerization (only 23% cis after 10 min at 365 nm
  expected:
    quantity: cis fraction of NAI after 365 nm for 10 min
    value: 23
    tolerance: 2.3
    unit: "%"
- id: fig3a-ipx-response
  statement: Cells expressing M2 receptors give a sharp calcium response to 30 pM iperoxo.
  source: Fig. 3a and its legend
  quote: Cells gave a sharp response to the application of IPX
  criterion: Average F/F0 trace with SEM over the cells given 30 pM IPX (130 in the legend). Reproduced
    when the period from drug application to the first light (3 to 10 min in Fig. 3a) holds a response
    by the rule in the header. The paper gives no test. The peak and its time are reported.
- id: fig3a-ipx-light-no-effect
  statement: Pulses of UV or blue light do not alter the calcium responses to the non-photoswitchable
    agonist iperoxo.
  source: Fig. 3a and its legend
  quote: Cells gave a sharp response to the application of IPX but, as expected, the concomitant
    application of pulses of UV or blue light did not alter calcium responses
  criterion: A claim of absence for which the paper names no test, so it is judged on the display of
    Fig. 3a, the average F/F0 trace with SEM over the cells given 30 pM IPX. The effect looked for is
    the one light has with PAI, a fall under 365 nm and a new rise under 460 nm. The means of the
    average trace over the 365 nm period (10 to 15 min) and the 460 nm period (15 to 20 min) are each
    compared with the level before the light. That level is open, with readings (a) the last minute
    before the light and (b) from the end of the initial peak to the light (about 5 to 10 min by
    eye). Reproduced when the 365 nm mean is not below that level by more than the SEM and the peak
    under 460 nm is not above the 365 nm level by more than the SEM. The slow rise under 365 nm
    visible in Fig. 3a is reported with its size. The outcome rests on an assumption.
- id: fig3bc-trans-pai-activates
  statement: Trans-PAI, the dark-adapted form, induces calcium responses in cells expressing M2
    receptors, at 10 and 30 pM.
  source: Results and Discussion, PAI allows reversible photo-activation of M2 mAChRs, paragraph 1;
    Fig. 3b and 3c
  quote: The application of trans-PAI (dark-adapted state) induced cytosolic calcium oscillations
    indicative of M2 agonism
  criterion: Average F/F0 trace with SEM, for the cells given 30 pM trans-PAI (8 cells in Fig. 3b) and
    for those given 10 pM (single cells in Fig. 3c, average in Fig. S4.2B). Reproduced when the period
    from application to the first light holds a response by the rule in the header at both
    concentrations, and partially reproduced when it does at one. The paper gives no test and no way
    of counting oscillations or responding cells.
- id: fig3bcd-uv-reduces
  statement: Converting PAI to its cis form with 365 nm light reduces the calcium responses.
  source: Results and Discussion, PAI allows reversible photo-activation of M2 mAChRs, paragraph 1;
    Fig. 3b, 3c and 3d
  quote: which were reduced by converting PAI to its cis form upon illumination with UV light (365 nm)
    (Fig. 3bc) ... Quantification of photoresponses (ΔF/F0) to PAI application and 365 nm illumination
    shows a reduction in the calcium signal induced by UV light pulses
  criterion: As in Fig. 3d, the mean dF/F0 of the period after PAI application and before light ("trans-PAI")
    against the 365 nm period ("cis-PAI"), at 10 pM (356 cells, 5 experiments) and 30 pM (293 cells, 6
    experiments). Reproduced when the mean is lower under 365 nm at both concentrations, partially
    reproduced when at one. The paper gives no test for this panel, only bars with SEM. Open are the
    response size, with readings P, M and T of the header, F0, with its two readings, and the unit of
    the mean and SEM, with readings (i) cells and (ii) experiments. The legend counts both units. The
    SEMs of Fig. 3d (by eye about 0.02 on means of about 0.04) are large for hundreds of cells, which
    favours (ii), and the small bars under 365 nm (by eye about 0.01) favour M or T over P, which
    cannot fall below the noise peaks. The best supported reading is therefore M over experiments. By
    eye the bars are about 0.046 and 0.007 at 10 pM and 0.038 and 0.013 at 30 pM; the computed values
    are shown beside them and are not part of the outcome.
- id: fig3bc-blue-restores
  statement: Calcium responses return when PAI is switched back to its trans form with 460 nm light.
  source: Results and Discussion, PAI allows reversible photo-activation of M2 mAChRs, paragraph 1;
    Fig. 3b and 3c
  quote: Calcium oscillations could be restored after back-isomerizing PAI to the trans configuration
    using blue light (460 nm)
  criterion: Average F/F0 trace with SEM, for the cells given 30 pM PAI (Fig. 3b) and 10 pM PAI (Fig. 3c).
    Reproduced when, at both concentrations, the response size in the 460 nm period is above that in
    the 365 nm period, and the peak of the average trace under 460 nm minus its SEM is above the mean
    level under 365 nm. Partially reproduced when this holds at one. The paper gives no test and
    leaves the response size open, with readings P, M and T of the header. T is the best supported, as
    the paper shows this finding as traces only.
- id: fig3c-diverse-time-courses
  statement: Individual cells respond to trans-PAI with diverse time courses, including oscillatory
    waves, transient peaks and step responses.
  source: Results and Discussion, PAI allows reversible photo-activation of M2 mAChRs, paragraph 1;
    Fig. 3c
  quote: The time course of calcium responses during activation with trans-PAI displayed a diversity of
    behaviours in individual cells (Fig. 3c), including oscillatory waves, transient peaks, and step
    responses
  criterion: Judged on single-cell F/F0 traces at 10 pM trans-PAI, as in Fig. 3c. The paper defines none of
    the three types and gives no counts. Reproduced when traces of each type can be shown among the
    cells, before light or under 460 nm light, reading the words as (a) oscillatory, two or more
    separate peaks in a period; (b) transient, one peak that returns to baseline within the period;
    (c) step, a rise that stays above baseline to the end of the period. The numbers of cells are
    reported. The outcome rests on these readings, an assumption.
- id: picomolar-potency
  statement: PAI activates M2 receptors at picomolar concentrations, similarly to the superagonist
    iperoxo.
  source: Results and Discussion, PAI allows reversible photo-activation of M2 mAChRs, paragraph 1;
    Fig. 3a to 3d
  quote: PAI activated M2 mAChRs in the range of picomolar concentrations, similarly to the super-agonist
    Iperoxo
  depends_on:
  - fig3a-ipx-response
  - fig3bc-trans-pai-activates
  criterion: The similarity is of the concentration range, not of response size. The paper gives no
    dose-response curve or EC50 for either compound. Reproduced when trans-PAI at 10 and 30 pM and IPX
    at 30 pM each hold a response, as judged in the two claims this one depends on, and partially
    reproduced when IPX and one PAI concentration do. The peaks of the average traces at 30 pM are
    reported side by side.
- id: figs4-1a-light-alone-no-response
  statement: Without PAI, cells expressing M2 receptors do not respond to illumination at 365 nm or 460 nm.
  source: SI section 4.2; Fig. S4.1A
  quote: No responses were observed under illumination at 365 nm and 460 nm which excludes any response
    artifacts due to light stimuli alone
  criterion: A claim of absence for which the paper names no test, so it is judged on the display of
    Fig. S4.1A, the average F/F0 trace with SEM over transfected cells without PAI (34 in the legend).
    Reproduced when neither the 365 nm period (5 to 10 min) nor the 460 nm period (10 to 15 min) holds
    a transient calcium response. The trace drifts slowly by about 0.01 by eye, and with 34 cells the
    SEM can be smaller than that, so the rule in the header has two readings here, (a) applied to the
    trace as it is and (b) applied after removing a straight-line drift within each period. Reading
    (b) is the better supported, as the paper shows the drift and calls it no response. The largest
    change in each period is reported against the PAI response of Fig. 3. The outcome rests on an
    assumption.
- id: figs4-2a-3pm-no-response
  statement: Direct application of 3 pM PAI gives no visible calcium response in either isomer.
  source: Fig. S4.2A
  inferred: Read from the traces of Fig. S4.2A, which stay flat or drift slightly down after application.
    The text and the legend do not comment on the 3 pM result.
  criterion: Average F/F0 traces with SEM for 3 pM trans-PAI (167 cells) and cis-PAI (150 cells).
    Reproduced when neither holds a response, by the rule in the header, from application at 3 min to
    the end at 10 min. The paper names no test, so the outcome rests on an assumption.
- id: figs4-2b-cis-half-at-10pm
  statement: Applied directly at 10 pM, cis-PAI induces a response 50% lower than trans-PAI.
  source: SI section 4.3 (Receptor activation efficacy); Fig. S4.2B
  quote: Direct cis-PAI isomer application at 10 pM induce a response 50% lower than direct application of
    trans-PAI isomer
  expected:
    quantity: response to cis-PAI as a fraction of the response to trans-PAI, 10 pM
    value: 0.5
    tolerance: 0.05
  criterion: Response size from application at 3 min to the end at 10 min, cis (150 cells) over trans (296
    cells). The measure is open, with readings P, M and T of the header. T is the best supported, as
    the paper shows only average traces, though by eye the peaks of Fig. S4.2B are further apart than
    50%. Reproduced when the ratio is within tolerance under any reading, partially reproduced when
    cis is lower than trans under all readings but no ratio fits.
- id: figs4-2c-cis-tenfold-at-30pm
  statement: Applied directly at 30 pM, cis-PAI induces a response 10-fold lower than trans-PAI.
  source: SI section 4.3 (Receptor activation efficacy); Fig. S4.2C
  quote: Application of the cis isomer at 30 pM induced a response 10-fold lower compared to the trans
    isomer response at the same concentration
  expected:
    quantity: response to trans-PAI over the response to cis-PAI, 30 pM
    value: 10
    tolerance: 1
  criterion: Response size from application at 3 min to the end at 10 min, trans (8 cells) over cis (230
    cells). The measure is open, with readings P, M and T of the header. T is the best supported, as
    the paper shows only average traces, though by eye the peaks of Fig. S4.2C differ by less than
    10-fold. Reproduced when the ratio is within tolerance under any reading, partially reproduced
    when cis is lower than trans under all readings but no ratio fits.
- id: si43-m2-over-m1
  statement: At 10 pM trans-PAI, cells expressing M2 receptors respond more than cells expressing M1
    receptors, 33% against 8% of the maximum response to iperoxo.
  source: SI section 4.3 (Receptor subtype selectivity)
  quote: M2 mAChR transfected cells gave a significantly higher response than M1 mAChR expressing cells (8%
    for M1 against 33% for M2)
  statistics:
  - about: M2 against M1 receptor cells, normalised calcium response
    test: t-test of two samples assuming equal variances
    p: 0.00158
  expected:
  - quantity: normalised response of M2 receptor cells
    value: 33
    tolerance: 3.3
    unit: "% of maximum IPX response"
  - quantity: normalised response of M1 receptor cells
    value: 8
    tolerance: 0.8
    unit: "% of maximum IPX response"
  criterion: Amplitude of the calcium response to 10 pM trans-PAI, normalised over the maximum response to
    30 pM IPX (SI 4.3), M2-GqTOP against M1 cells with a t-test assuming equal variances. Reproduced
    when M2 is higher at p < 0.05 and both values are within tolerance, partially reproduced when only
    the test holds. Open are the amplitude, with readings P and T of the header; the IPX maximum, with
    readings (a) of the same cell and (b) the mean maximum of cells of that receptor type; the unit of
    the test, cells or experiments, as no n is given; and the number of tails, two-tailed being the
    standard choice.
- id: figs5-1-docking-pose
  statement: In docking to the active human M2 receptor, trans-PAI takes a dualsteric pose like that of
    iperoxo, with its iperoxo moiety in the orthosteric site, while cis-PAI prefers a flipped
    orientation with the phthalimide in the orthosteric site.
  source: Results and Discussion, PAI allows reversible photo-activation of M2 mAChRs, paragraph 1; SI
    section 5.2; Fig. S5.1
  quote: Our results suggested that trans-PAI can bind to the M2 mAChR in a typical dualsteric pose
    compatible with receptor activation (SI, Fig. S5.1a).37 In contrast, a flipped orientation is
    favoured in the case of the cis-isomer
  data: with_inputs
  criterion: Docking as in SI 5.1, with AutoDock Vina in PyRx 0.8 on PDB 4MQT chain A, side chains of Tyr-104,
    Tyr-403 and Tyr-426 remodelled to open the tyrosine lid, the grid box given there, exhaustiveness
    8, three runs per isomer, best pose per run. Reproduced when the iperoxo moiety of the best trans
    pose and the phthalimide of the best cis pose lie in the orthosteric site. The rotamers chosen are
    not given, so the receptor model is open unless the authors' model is available.
- id: tables1-docking-affinity
  statement: The best docking poses have predicted affinities of -11.6, -11.6 and -11.3 kcal/mol for
    trans-PAI and -12.0, -11.8 and -11.6 kcal/mol for cis-PAI.
  source: SI Table S1
  inferred: Numbers from SI Table S1; no sentence states them.
  data: with_inputs
  expected:
  - quantity: predicted affinity of trans-PAI, mean of the three runs
    value: -11.5
    tolerance: 1.15
    unit: kcal/mol
  - quantity: predicted affinity of cis-PAI, mean of the three runs
    value: -11.8
    tolerance: 1.18
    unit: kcal/mol
  criterion: Docking as in figs5-1-docking-pose. Reproduced when both means are within tolerance. The means
    are computed here from the three values of each column, as the runs have no order to match.
- id: fig4-dose-dependent-effects
  statement: In anaesthetised rats, both isomers of PAI slow the heart and lengthen the PR interval in a
    dose-dependent manner.
  source: Results and Discussion, Trans-PAI is more effective than cis-PAI, paragraph 1; Fig. 4
  quote: The intraperitoneal administration of PAI induced progressive bradycardia and PR lengthening in a
    dose-dependent manner in both configurations
  criterion: Change from baseline in heart rate and PR interval, from the stable ECG between 5 min 30 s and 6
    min 30 s after each cumulative dose (0.1, 0.3, 1, 3, 10, 30 and 100 umol/kg), without the PR values
    of the two rats with atrioventricular block (SI 6.1). Two-way ANOVA with Isomer, Dose and their
    interaction, as in SI 6.1; the paper prints no result for the Dose factor. Reproduced when Dose has
    p < 0.05 for both measures and, in each isomer, the mean heart rate falls and the mean PR interval
    rises from the lowest to the highest dose. Open is whether Dose is a repeated measure, with
    readings (a) an ordinary two-way ANOVA, as the SI words it, and (b) a repeated-measures one, as the
    doses are cumulative in each rat. The SI doses run up to 1e-4 M/kg while the axis of Fig. 4 runs
    from -10 to -7 in log M/kg; the SI and text doses are followed.
- id: fig4-low-doses-similar
  statement: At doses up to 3 umol/kg the two isomers have similar, small effects on heart rate and PR
    interval.
  source: Results and Discussion, Trans-PAI is more effective than cis-PAI, paragraph 1; Fig. 4
  quote: At low doses (≤ 3 μM/kg), both isomers yielded a similar small effect, but remarkably differed at
    intermediate and high doses
  criterion: A claim of absence, judged on the paper's test (SI 6.1), a two-way ANOVA with Isomer, Dose and
    their interaction, followed by LSD comparisons of the isomers at each dose, on the change from
    baseline. Reproduced when no comparison at 0.1, 0.3, 1 or 3 umol/kg has p < 0.05 for either measure.
    The ANOVA is ordinary, as the SI words it; a repeated-measures one is a variant. The differences
    are reported.
- id: fig4-pr-longer-trans
  statement: At 10 umol/kg and higher doses, the PR interval is significantly more prolonged by trans-PAI
    than by cis-PAI.
  source: Results and Discussion, Trans-PAI is more effective than cis-PAI, paragraph 1; Fig. 4, right
    panel
  quote: At 10 μM/kg PAI and higher doses, the PR interval was significantly more prolonged in trans
  statistics:
  - about: trans against cis, 10 umol/kg
    test: two-way ANOVA (Isomer, Dose, interaction), LSD test
    p: 0.05
    p_relation: "<"
  - about: trans against cis, 30 umol/kg
    test: two-way ANOVA (Isomer, Dose, interaction), LSD test
    p: 0.001
    p_relation: "<"
  - about: trans against cis, 100 umol/kg
    test: two-way ANOVA (Isomer, Dose, interaction), LSD test
    p: 0.001
    p_relation: "<"
  criterion: Change from baseline in the PR interval, measured as in fig4-dose-dependent-effects, without the
    two rats with atrioventricular block. Two-way ANOVA with Isomer, Dose and their interaction, then
    LSD comparisons at each dose if the interaction is significant (SI 6.1). Reproduced when trans is
    longer at p < 0.05 at 10, 30 and 100 umol/kg, partially reproduced when at one or two of them. Open
    are (a) an ordinary or (b) a repeated-measures ANOVA, and whether the two rats are left out (i) at
    the dose of the block and above or (ii) at all doses.
- id: fig4-hr-lower-trans
  statement: At 30 umol/kg and higher doses, heart rate is lower with trans-PAI than with cis-PAI.
  source: Results and Discussion, Trans-PAI is more effective than cis-PAI, paragraph 1; Fig. 4, left
    panel
  quote: at 30 μM and higher doses, heart rate was also lower in trans
  statistics:
  - about: trans against cis, 30 umol/kg
    test: two-way ANOVA (Isomer, Dose, interaction), LSD test
    p: 0.05
    p_relation: "<"
  - about: trans against cis, 100 umol/kg
    test: two-way ANOVA (Isomer, Dose, interaction), LSD test
    p: 0.001
    p_relation: "<"
  criterion: Change from baseline in heart rate, measured as in fig4-dose-dependent-effects. Two-way ANOVA with
    Isomer, Dose and their interaction, then LSD comparisons at each dose if the interaction is
    significant (SI 6.1). Reproduced when trans is lower at p < 0.05 at both 30 and 100 umol/kg,
    partially reproduced when at one. Open is (a) an ordinary or (b) a repeated-measures ANOVA.
- id: fig4-trans-deaths
  statement: Three rats of the trans group died of extreme bradycardia after the 100 umol/kg dose.
  source: Fig. 4 legend
  quote: Three rats in the trans-group died because of extreme bradycardia after the 100 μM/kg dose
  expected:
    quantity: rats of the trans group that died after 100 umol/kg
    value: 3
    tolerance: 0
  criterion: A count, so it must match exactly.
- id: rat-no-photoswitching
  statement: In rats the effects of PAI could not be switched with blue or UV light.
  source: Results and Discussion, Trans-PAI is more effective than cis-PAI, paragraph 1
  quote: The effects of PAI could not be photoswitched either with blue or with UV light
  criterion: The paper shows no data and names no protocol, measure or test for this finding. It can be judged
    only if recordings with light applied to the rats are available. Then heart rate and PR interval
    before and during the light are compared, and the choice of test is an assumption.
- id: figs6-1-atropine-reverses
  statement: Atropine (2 mg) completely reverses the bradycardia and PR lengthening caused by PAI in both
    groups.
  source: Results and Discussion, Trans-PAI is more effective than cis-PAI, paragraph 1; Fig. S6.1
  quote: Only the administration of atropine (2 mg) completely reverted bradycardia, PR lengthening and
    systemic parasympathetic effects in both groups
  criterion: Heart rate and PR interval over the experiment in the one rat per group given two 1 mg doses of
    atropine (SI 6.1, Fig. S6.1). The paper gives no test. "Completely" is open, with readings (a) back
    to within 10% of the baseline value, a standard tolerance, and (b) back to within the range of the
    values recorded at baseline. Reproduced when both measures return in both rats.
- id: figs7-2-control-rate-constant
  statement: Without PAI, the heart rate of tadpoles stays nearly constant, 2.3 beats/s under UV light and
    2.10 beats/s in the dark.
  source: Results and Discussion, PAI enables reversible photocontrol of cardiac activity, paragraph 2;
    Fig. S7.2
  quote: In the absence of PAI, the cardiac rate of tadpoles remained nearly constant at 2.3 ± 0.1 beats·s-1
    during control illumination with UV light and at 2.10 ± 0.01 beats·s-1 in the dark
  expected:
  - quantity: heart rate under UV light without PAI
    value: 2.3
    tolerance: 0.1
    unit: beats/s
  - quantity: heart rate in the dark without PAI
    value: 2.1
    tolerance: 0.01
    unit: beats/s
  criterion: Heart rate from the number of maxima of the grey level signal, averaged over the last 30 s of each
    period and over the 4 tadpoles (SI 7.1). The tolerances are the stated spreads, taken as SEM as in
    Fig. 5 and S7.2. Reproduced when both values match. "In the dark" is dim red light, and is open
    between (a) the period before UV and (b) the period after it. The averaging window is also open,
    the last 30 s (SI 7.1) or the last minute (Fig. 5 legend). The rate under visible light, about 2.5
    by eye in Fig. S7.2, is reported.
- id: fig5-trans-reduces-rate
  statement: Trans-PAI at 10 uM strongly reduces the heart rate of tadpoles, to 0.41 beats/s, in comparison
    with controls.
  source: Results and Discussion, PAI enables reversible photocontrol of cardiac activity, paragraph 2;
    Fig. 5f and legend
  quote: Upon administration of 10 μM trans-PAI, heart rate decreased dramatically (0.41 ± 0.02 beats·s-1
  statistics:
  - about: trans-PAI against control
    test: two-way repeated measures ANOVA, uncorrected Fisher's LSD
    p: 0.001
    p_relation: "<"
    n: 4 tadpoles
  expected:
    quantity: heart rate with trans-PAI
    value: 0.41
    tolerance: 0.02
    unit: beats/s
  criterion: Heart rate per period from the number of maxima (SI 7.1), control against trans-PAI under white
    light, with a two-way repeated measures ANOVA and uncorrected Fisher's LSD. Reproduced when trans
    is lower at p < 0.05 and the mean is within tolerance, partially reproduced when only the test
    holds. The tolerance is the stated SEM. Open are the window, the last 30 s of each period (SI 7.1,
    followed for the main result) or the last minute (Fig. 5 legend); the control period, dim red light
    (grey in Fig. 5f, the best supported) or all periods without PAI; and which white-light periods are
    used in tadpoles with several, the first or all. The two ANOVA factors, named in the SI as heart
    rate and PAI, are read as illumination and PAI. The text ties 0.41 to a trace of Fig. 5e, but it
    matches the bar of Fig. 5f by eye.
- id: fig5-cis-recovers-rate
  statement: UV light, which turns PAI to its cis form, partly restores the heart rate, to 1.28 beats/s,
    significantly above the rate under visible light.
  source: Results and Discussion, PAI enables reversible photocontrol of cardiac activity, paragraph 2;
    Fig. 5f and legend
  quote: The heart rate was significantly higher under UV illumination compared to visible light (p-value <
    0.05)
  statistics:
  - about: cis-PAI (UV) against trans-PAI (visible light)
    test: two-way repeated measures ANOVA, uncorrected Fisher's LSD
    p: 0.05
    p_relation: "<"
    n: 4 tadpoles
  expected:
    quantity: heart rate with cis-PAI
    value: 1.28
    tolerance: 0.02
    unit: beats/s
  criterion: Test, windows and open readings as in fig5-trans-reduces-rate, on cis-PAI under UV light against
    trans-PAI under white light, with the choice of the first or all UV periods open in the same way.
    Reproduced when the rate is higher under UV at p < 0.05 and the mean is within tolerance (the stated
    SEM), partially reproduced when only the test holds.
- id: fig5-cis-below-control
  statement: Cis-PAI also reduces the heart rate significantly in comparison with controls.
  source: Fig. 5 legend; Fig. 5f
  quote: Both isomers produced a significant reduction of heart rate in comparison to controls (p-value <
    0.001)
  statistics:
  - about: cis-PAI against control
    test: two-way repeated measures ANOVA, uncorrected Fisher's LSD
    p: 0.001
    p_relation: "<"
    n: 4 tadpoles
  criterion: Test, windows and open readings as in fig5-trans-reduces-rate, on cis-PAI under UV light against
    control. Reproduced when the rate is lower with cis-PAI at p < 0.05, the paper's level (Fig. 5
    legend). The panel marks this comparison with two stars and the legend prints p < 0.001; the p-value
    found is reported against both.
- id: fig5e-reversible-cycles
  statement: White light with PAI causes cardiac arrest in all 4 tadpoles and UV light restores the
    heartbeat in all of them, with similar effects over repeated cycles in some animals.
  source: Fig. 5e and its legend
  quote: White light converts PAI to the trans isomer, causing cardiac arrest in all 4 animals. UV light
    restores heartbeat in all animals, some displaying an unstable rate. Several white/UV light cycles
    were repeated in some animals, showing similar effects
  criterion: Heart rate per tadpole every 15 s (SI 7.1, Fig. 5e). Arrest is read as a rate of 0 in at least one
    15 s interval during or directly after a white-light period, and restored heartbeat as a rate above
    0 in the UV period that follows. Reproduced when both occur in all 4 tadpoles in the first cycle,
    and in the later cycles of the animals that have them. Partially reproduced for 2 or 3 tadpoles.
    The paper gives no definition of arrest, so this is an assumption.
- id: fig5e-dark-stable
  statement: After UV light, the recovered heart rate is not altered in the dark, as thermal relaxation of
    PAI is slow.
  source: Results and Discussion, PAI enables reversible photocontrol of cardiac activity, paragraph 2;
    Fig. 5e
  quote: Heart beating recovered progressively upon UV illumination (cisisomerisation, 1.28 ± 0.02
    beats·s-1, Fig. 5f), and was not altered in the dark since thermal relaxation is slow
  criterion: A claim of absence. The paper's test for illumination periods is the two-way repeated measures
    ANOVA with uncorrected Fisher's LSD (SI 7.1), though it prints no result for this comparison.
    Reproduced when the rate in the last 30 s of the dim red period after the first UV period in PAI
    does not differ from that in the last 30 s of the UV period at p < 0.05. The size of the change in
    each tadpole is reported. The last minute (Fig. 5 legend) is a variant.
- id: figs7-3-variability-score
  statement: The variability score of the heartbeat is about 8 without PAI, higher under UV light with PAI
    (17.4 against 8.30 in controls), and very high under visible light with PAI (374).
  source: Results and Discussion, PAI enables reversible photocontrol of cardiac activity, paragraph 2;
    Fig. S7.3
  quote: (V.S. of 17.4 ± 0.2 and 8.30 ± 0.02, respectively; SI, Fig. S7.3). Subsequent illumination of the
    animals with visible light (cis-to-trans isomerization) again reduced cardiac rate and eventually
    interrupted heart beating (V.S. of 374 ± 47.7
  expected:
  - quantity: variability score without PAI
    value: 7.97
    tolerance: 0.07
  - quantity: variability score under UV light with PAI
    value: 17.4
    tolerance: 0.2
  - quantity: variability score under UV light, control
    value: 8.3
    tolerance: 0.02
  - quantity: variability score under visible light with PAI
    value: 374
    tolerance: 47.7
  criterion: The score is the number of video frames between heartbeats (SI 7.1), averaged every 15 s (Fig. S7.3
    legend). The tolerances are the stated spreads. Reproduced when all four values match, partially
    reproduced when the order holds, visible with PAI above UV with PAI above both controls. Open are
    the periods and animals averaged, with readings (a) all 4 tadpoles and (b) the one tadpole of
    Fig. S7.3, the part of each period used, with readings (i) all of it and (ii) the last 30 s, and
    the light of the 7.97 control, which the text does not say. A period with no heartbeat has no
    interval, and the paper does not say how it is scored.
- id: fig6-2p-alone-no-response
  statement: Two-photon excitation at 840 nm alone, without PAI, elicits no calcium response.
  source: Fig. 6a and its legend; Fig. S4.1 legend, panel B
  quote: Neither 2P excitation alone (red panel) nor cis-PAI elicited calcium responses
  criterion: A claim of absence for which the paper names no test, so it is judged on the display of Fig. 6a,
    the average F/F0 trace with SEM over the 29 cells. Reproduced when 840 nm light before PAI (2 to 4
    min) brings no transient calcium response. The trace drifts up by about 0.05 by eye in this period,
    so the rule in the header has two readings, (a) applied to the trace as it is and (b) applied after
    removing a straight-line drift within the period, the better supported, as the paper calls this
    trace no response. The outcome rests on an assumption.
- id: fig6c-cis-equals-control
  statement: The response to cis-PAI (30 pM, irradiated at 365 nm beforehand) is comparable to the control
    under 840 nm light alone.
  source: Results and Discussion, Activation of PAI with near infrared (NIR) light, paragraph 1; Fig. 6c
  quote: The responses (ΔF/F0) obtained for cis-PAI (1P pre-irradiation at 365 nm) are comparable to controls
  criterion: A claim of absence, judged on the paper's test (Fig. 6 legend), a one-way ANOVA over control, cis-PAI,
    trans-PAI and IPX with Sidak's post hoc test, 29 cells. The panel marks this pair "ns" without a
    p-value. Reproduced when the adjusted p for cis-PAI against control is 0.05 or more, the level the
    paper uses in Fig. 5. Response size is reading P of the header, the best supported, because the
    bar for trans-PAI (by eye about 0.31) is more than twice the peak of the average trace (by eye about
    0.14), which rules out M and T. Periods are control 2 to 4 min, cis-PAI 8 to 11 min, trans-PAI 11 to
    13 min and IPX from 21.6 min. The ANOVA is ordinary, as written, with the three pairs drawn in Fig.
    6c as the Sidak family. Variants are a repeated-measures ANOVA, as the same cells give all four
    values, all six pairs as the family, and trans-PAI taken up to 15 min, the end of the red bar.
- id: fig6c-2p-activates-pai
  statement: Two-photon excitation at 840 nm in the presence of cis-PAI induces calcium responses larger than
    those to cis-PAI and to 840 nm light alone.
  source: Results and Discussion, Activation of PAI with near infrared (NIR) light, paragraph 1; Fig. 6a,
    6b and 6c
  quote: Cells gave a sharp response upon application of pulsed NIR light (840 nm) in the presence of PAI as a
    consequence of its photoisomerization to the trans- active form
  statistics:
  - about: trans-PAI (840 nm with PAI) against control (840 nm alone)
    test: one-way ANOVA with Sidak post hoc test
    p: 0.0001
    p_relation: "<"
    corrected: Sidak
    n: 29 cells
  - about: trans-PAI (840 nm with PAI) against cis-PAI
    test: one-way ANOVA with Sidak post hoc test
    p: 0.0001
    p_relation: "<"
    corrected: Sidak
    n: 29 cells
  criterion: Response size, periods, test and open details as in fig6c-cis-equals-control. Reproduced when trans-PAI
    is above both control and cis-PAI at adjusted p < 0.05, partially reproduced when above one. The
    open choices are readings here, an ordinary or a repeated-measures ANOVA, a Sidak family of three or
    six pairs, and the trans-PAI period ending at 13 or 15 min.
- id: fig6c-2p-near-ipx
  statement: Switching PAI to trans with two-photon excitation gives calcium responses nearly as high as those
    to iperoxo.
  source: Results and Discussion, Activation of PAI with near infrared (NIR) light, paragraph 1; Fig. 6c
  quote: 2P-induced isomerization to trans-PAI achieves calcium responses nearly as high as perfusion of
    iperoxo
  criterion: Mean response size over the 29 cells, measured as in fig6c-cis-equals-control, trans-PAI over IPX. The
    paper prints no number or test for this pair; by eye the bars are about 0.31 and 0.38, a ratio of
    about 0.8. "Nearly as high" is read as a mean below that of IPX and at least 0.7 of it, which is the
    ratio by eye with a margin of about 10%. The limit is an assumption.
E
python tools/claims_check.py claims/riefolo-2019.yaml paper/10.1021-jacs.9b03505.txt; grep -n -i "\brather\b\|—" claims/riefolo-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/riefolo-2019.yaml'
s=open(p).read()
a="""# cells expressing M2 receptors under one-photon illumination, given as F/F0. No data were seen.
"""
assert a in s
s=s.replace(a,"""# cells expressing M2 receptors under one-photon illumination, given as F/F0. The registry's record of
# the dataset (targets/ebrains.json) also printed its three file names and sizes. No file was opened
# and nothing here rests on those names.
""")
s=s.replace("# paper. Only the dataset's title and description were read; they describe","# paper. The dataset's title and description were read; they describe")
open(p,'w').write(s)
import yaml
c=yaml.safe_load(s)['claims']
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')})
print([x['id'] for x in c if 'criterion' not in x])
E
python tools/claims_check.py claims/riefolo-2019.yaml paper/10.1021-jacs.9b03505.txt; sed -n 15,24p claims/riefolo-2019.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/riefolo-2019.yaml`, and it passes the checker with 0 problems. Nothing was committed.

**Text read**
- I read the version of record with its Supporting Information (S1 to S23), which holds all the Methods. I also opened the PDF pages for Figs. 2 to 6, S2, S4 and S7.
- The paper links no code. It mentions custom ImageJ and R scripts but does not deposit them.
- I did not open any dataset file. The registry record I opened for the description also printed the dataset's three file names. The file's header says so.

**Counts**

| | Claims |
|---|---|
| Total | 38 |
| With quotes | 36 |
| Inferred (Fig. S4.2A at 3 pM, Table S1) | 2 |
| With statistics (11 p-values) | 7 |
| With expected values | 13 |
| With criteria | 35 |

The three claims without a criterion rest on their expected values alone.

**Open details and the readings named**
- **Calcium response size (ΔF/F0):** never defined. The readings are the peak per cell, the mean per cell, or the peak of the average trace. The figures support the peak per cell for Fig. 6c.
- **F0:** either the baseline mean or F/F0 as supplied.
- **Unit in Fig. 3d:** cells or experiments. The large SEMs favour experiments.
- **What counts as a "response" on an average trace:** the paper gives no test. I used a rule based on its mean ± SEM display, marked as the registry's assumption.
- **M1 against M2 cells:** the normalisation, the unit of the test and the number of tails are open.
- **Fig. 6c ANOVA:** the main reading is an ordinary ANOVA with three Sidak pairs. Repeated measures or six pairs are the alternatives.
- **Rats:** an ordinary or repeated-measures ANOVA, and how the two rats with heart block are left out.
- **Tadpoles:** the last 30 s (SI) or the last minute (Fig. 5 legend) of each period, plus which periods are averaged.
- **Vague words:** "noticeable", "relatively stable", "completely" and "nearly as high" have no thresholds in the paper. Each has a stated standard or assumed limit.

**Missing from the paper**
- It gives no test for Fig. 3 and no p-value for the "ns" pair in Fig. 6c.
- It gives no cell numbers for M1 against M2.
- It shows no data for the failed photoswitching in rats.
- Fig. S4.1B has a legend but no panel. Movie S1 was not supplied, and no claim rests on it.

**For the second reader**
- **Dataset link:** the paper never names EBRAINS 9V51-TJT. `papers/match/ebrains-9v51-tjt.yaml` says it does, but the only occurrence in the text is the supplement's file name. The dataset's description does fit the one-photon experiments (Fig. 3).
- **Likely scope:** the description covers one-photon calcium imaging only, so the rat, tadpole, two-photon, chemistry and docking claims may not be testable on it.
- **Inconsistencies in the paper:**
  - The dose axis in Fig. 4 does not match the doses in the text.
  - Fig. 5f shows two stars where its legend prints p < 0.001.
  - By eye, the traces in Fig. S4.2 do not show the stated 50% and 10-fold differences.

## End of run

28 turns, 4 minutes, $1.69 at API prices, result: success.
