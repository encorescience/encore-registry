# briquet-2022 · claims · run 52046730478

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; cat schemas/claims.schema.json; ls -la paper claims | head -60; wc paper/*.txt; cat papers/*briquet* 2>/dev/null; grep -rl 6372562 --include=* . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/briquet-2022.yaml papers/match/zenodo-6372562.yaml; head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if any(str(v)=='6372562' for v in o.values()) : print(json.dumps(o,indent=1)[:3000]);return
        for k,v in o.items():
            if k=='6372562': print(json.dumps(v,indent=1)[:3000])
            else: w(v)
    elif isinstance(o,list):
        for v in o:w(v)
w(json.load(open('targets/zenodo.json')))
E
head -150 claims/barzo-2025.yaml
```

```
{
 "id": "6372562",
 "name": "Dataset Activation of Lactate Receptor HCAR1 Down-modulates Neuronal Activity in Rodent and Human Brain Tissue",
 "url": "https://zenodo.org/records/6372562",
 "doi": "10.5281/zenodo.6372562",
 "published_version": "6372562",
 "concept_id": "6372561",
 "concept_doi": "10.5281/zenodo.6372561",
 "version_ids": [
  "6372562"
 ],
 "version": null,
 "resource_type": "dataset",
 "access_right": "open",
 "published": "2022-03-21",
 "license": "cc-by-4.0",
 "description": "This dataset is related to the study:&nbsp;\n\nBriquet M, Rocher AB, Alessandri M, Rosenberg N, de Castro Abrantes H, Wellbourne-Wood J, Schmuziger C, Ginet V, Puyal J, Pralong E, Daniel RT, Offermanns S, Chatton JY. Activation of lactate receptor HCAR1 down-modulates neuronal activity in rodent and human brain tissue. J Cereb Blood Flow Metab. 2022 Mar 3:271678X221080324. doi: 10.1177/0271678X221080324. Epub ahead of print. PMID: 35240875.",
 "asset_count": 78,
 "size_gb": 0.1062,
 "data_standards": [
[... 222 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1177-0271678x221080324.supp-sj-pdf-1-jcb-10.1177_0271678X221080324.pdf",
 "pages": "3-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import fitz,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
import os
for i in (2,3,4): d[i].get_pixmap(dpi=80).save(os.environ['TMPDIR']+f'/p{i+1}.png')
print(os.environ['TMPDIR'],len(d))"
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are all here. The supplement's text layer looks clean, but I want to see its three figure and table pages, so I'm checking for any renderer already installed.

**Agent calls Bash**

```bash
which mutool gs convert magick qpdf node; python3 -c "
import importlib
for m in 'pypdf pdfplumber pdfminer pypdfium2 PIL numpy scipy'.split():
    try: importlib.import_module(m);print(m,'ok')
    except Exception as e: print(m,'no')
"
python3 - <<'E'
import re,zlib,glob,os
b=open(glob.glob('paper/*.pdf')[0],'rb').read()
for m in re.finditer(rb'/Subtype\s*/Image',b):
    s=b.rfind(b'obj',0,m.start()); print(b[s:s+350].split(b'stream')[0])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
from scipy import stats as s, __version__
import math
def one(m,sd,n): t=(m-100)/(sd/math.sqrt(n)); return round(t,3), s.t.sf(abs(t),n-1)*2
for k in [('ms sF WT',63.97,16.79,5),('KO',103,12.58,9),('sA WT',99.22,12.72,5),('KO',100.1,16.07,9),('mF WT',46.5,13.42,5),('KO',103.9,19.55,6),('mA',96.34,15.52,5),('KO',108.1,25.1,6),('rat F',72.77,35.96,13),('rat A',103.2,18.38,13),('hu F',62.54,10.89,7),('hu A',87.65,20.2,7)]: print(k,one(*k[1:]))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'scipy'
```

**Agent**

Two supplementary figures are embedded as plain bitmaps, so I can extract them with the standard library. I'll also check the paper's one-sample t values from its printed means and SDs.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,zlib,glob,os,struct,math
b=open(glob.glob('paper/*.pdf')[0],'rb').read()
k=0
for m in re.finditer(rb'/Subtype/Image/Width (\d+)/Height (\d+).*?Length (\d+)>>\s*stream\r?\n',b,re.S):
    w,h,l=map(int,m.groups()); d=zlib.decompress(b[m.end():m.end()+l]); 
    raw=b''.join(b'\0'+d[i*w*3:(i+1)*w*3] for i in range(h))
    c=lambda t,x: struct.pack('>I',len(x))+t+x+struct.pack('>I',zlib.crc32(t+x))
    k+=1; p=os.environ['TMPDIR']+f'/s{k}.png'
    open(p,'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+c(b'IDAT',zlib.compress(raw))+c(b'IEND',b'')); print(p)
def p(t,v):
    f=lambda x: math.gamma((v+1)/2)/math.sqrt(v*math.pi)/math.gamma(v/2)*(1+x*x/v)**(-(v+1)/2)
    n=20000;h=t/n
    return 1-2*h*(sum(f(i*h) for i in range(1,n))+(f(0)+f(t))/2)
for q in [('ms sF WT',63.97,16.79,5),('KO',103,12.58,9),('sA WT',99.22,12.72,5),('KO',100.1,16.07,9),('mF WT',46.5,13.42,5),('KO',103.9,19.55,6),('mA',96.34,15.52,5),('KO',108.1,25.1,6),('rat F',72.77,35.96,13),('rat A',103.2,18.38,13),('hu F',62.54,10.89,7),('hu A',87.65,20.2,7)]:
    t=abs(q[1]-100)/(q[2]/math.sqrt(q[3])); print(q,round(t,3),round(p(t,q[3]-1),5))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/briquet-2022.yaml <<'E'
# Claims for Briquet, Rocher, Chatton et al. (2022), Journal of Cerebral Blood Flow & Metabolism,
# "Activation of lactate receptor HCAR1 down-modulates neuronal activity in rodent and human brain
# tissue", on Zenodo record 6372562.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md. The writer did not open any of the dataset's files or see
# any of its values. Its title and description on the archive were read. While reading the
# registry's own records (papers/match and targets/zenodo.json) the writer also saw part of the
# record's list of file names, which are named by figure panel; no criterion uses them.
#
# Text read: the published article, full text as served by Europe PMC (PMC9441721, open access
# JATS), with the Methods, Results and figure legends, and the supplement (supplementary methods on
# organotypic cultures, Supplementary Tables 1 and 2, Supplementary Figures 1 and 2; the two figures
# were also viewed as images). The main article's PDF was not available, so no panel of Figures 1 to
# 6 was seen; their values are from the legends and the Results.
#
# Code read: none. The paper links no code and has no data availability statement. It names pCLAMP
# and Clampfit, MiniAnalysis (Synaptosoft), Metafluor, ImageJ, an unnamed "custom image analysis
# software" for calcium imaging, and GraphPad Prism for statistics (versions not given).
#
# Data the paper used.
# - qRT-PCR. Mouse (C57BL/6N) hemi-brains at P7 (n=3), P14 (n=3) and P31 (n=6); P31 cerebellum,
#   hippocampus, brainstem and cortex; HCAR1 KO brain. Human, 17 resected cortical samples from
#   pharmacoresistant epileptic patients (frontal 5, insular 2, parietal 1, temporal 9; median age
#   18 years). HCAR1 relative to GAPDH (mouse) or beta-actin (human).
# - Images. mRFP reporter mice (mRFP under the HCAR1 promoter), 2-photon and confocal; RNAscope in
#   C57BL/6N mice (three animals).
# - Whole-cell recordings before and during 40 uM 3Cl-HBA, a non-metabolized HCAR1 agonist. Dentate
#   granule cells (GCs) of WT and HCAR1 KO mice (sEPSC n=5 and 9, mEPSC n=5 and 6, firing n=7 and 8
#   cells) and of Sprague Dawley rats (n=13); human cortical pyramidal cells (sEPSC 7 cells from 5
#   patients, firing 6 cells from 5 patients). Variables are event intervals, frequency, amplitude,
#   action potential (AP) counts, injected current, rheobase, resting potential, input resistance.
# - Calcium imaging, baseline, 3Cl-HBA, washout. Human neurons (27 cells, 5 patients) and mouse
#   organotypic hippocampal slices (107 cells, 5 experiments).
#
# Methods fixed by the paper, used by the criteria below.
# M1 Significance is P < 0.05 (Methods, Experimental design). Tests are paired and two-tailed unless
#    otherwise specified (same place). The unit is the cell (n in the legends).
# M2 Synaptic event frequency and amplitude. Per cell, the value under 3Cl-HBA as a percentage of
#    the same cell's baseline, tested against 100 with a one sample t test (Methods, Experimental
#    design, "one sample t test (when compared to the percentage of baseline)"; Figure 4, 5 and 6
#    legends). Events recorded at -70 mV for 3 min in rodents and -80 mV for 2 min in human cells,
#    per condition (Methods, electrophysiology sections). mEPSCs in 1 uM TTX and 100 uM picrotoxin.
# M3 Interevent intervals. Cumulative distributions, baseline against 3Cl-HBA, compared with a
#    Kolmogorov-Smirnov (K-S) test (legends); a lower frequency is a rightward shift of the
#    interevent distribution (Results).
# M4 Excitability of rodent GCs. Current steps in 30 pA increments until neuronal accommodation; per
#    cell and condition, the maximum number of APs and the current that produced it; paired t test
#    (Methods, Mouse and Rat Electrophysiology; Results on Figure 4(h); Figure 4 and 5 legends).
# M5 Excitability of human neurons. Number of APs evoked by the 540 pA, 2 s step; paired t test
#    (Methods, Human Electrophysiology; Figure 6 legend).
# M6 Passive properties. Rheobase, the minimal current that evokes an AP (3 s steps from 0 pA, 50 pA
#    increments); input resistance, the slope of the current-voltage plot over 2 s steps from -120 to
#    0 pA in 30 pA increments; resting membrane potential (Methods, Human Electrophysiology; the
#    rodent sections refer back to it). Supplementary Table 2 names a one sample t test.
# M7 qRT-PCR. Triplicates; those differing by more than 2% [(SD/mean)*100] eliminated; Cq rescaled to
#    the lowest Cq of the gene; relative quantity = (1 + efficiency)^(Cq internal control - Cq
#    sample) (the exponent is flattened in the text); mean of triplicates; HCAR1 divided by the
#    reference gene (Methods, qRT-PCR).
# M8 Calcium spiking. Per cell, baseline, 3Cl-HBA and washout, compared with a one-way ANOVA (Figure 6
#    and Supplementary Figure 2 legends); the Methods list the one-way ANOVA as repeated measure, with
#    post hoc correction for multiple comparisons after it.
#
# Open details and the readings named for them. A criterion that cites one of these is judged under
# every reading listed; the outcome rests on an assumption where the readings disagree. For a claim
# of absence the paper's test decides and the other readings are shown as variants.
# O1 What the K-S test is run on. (a) the interevent intervals of all cells pooled, baseline against
#    3Cl-HBA; (b) the values of the cumulative distribution curve plotted for each condition (the
#    legends speak of "cumulative distributions of sEPSCs frequency"), pooled or averaged over cells.
#    Whether each cell gave the same number of events is not said; under (a) all events are used.
# O2 Event detection. MiniAnalysis, "manually analyzed" (human) or "verified by eye" (rodent), with no
#    amplitude or area threshold. The paper allows only the authors' own event lists or per-cell
#    values. Detection from raw traces would add a choice the paper does not make. The wait after
#    drug application and the length of the mEPSC recordings are not given either.
# O3 Form of the calcium ANOVA. (a) one-way repeated measures, sphericity assumed; (b) the same with
#    the Geisser-Greenhouse correction; (c) an ordinary one-way ANOVA, as the legends word it.
# O4 Post hoc test after the ANOVA. Not named. (a) Dunnett against 3Cl-HBA (the legends mark
#    significance "versus 3Cl-HBA application"); (b) Tukey on all pairs; (c) Bonferroni on all pairs.
# O5 Calcium spiking unit. Neither legend gives the time base of the spiking value, nor how a spike is
#    detected. The per-cell values are taken as the authors tabulated them.
# O6 Current that reaches the maximum firing. When several steps give the same maximum, (a) the
#    smallest of them ("necessary current injected to produce this maximum firing"); (b) the largest.
# O7 Human firing value. The legend calls it a frequency "calculated from the number of AP" in 2 s.
#    (a) the AP count; (b) the count divided by 2 s. The paired t test is the same under both.
# O8 One sample t test of Supplementary Table 2. (a) per cell, 3Cl-HBA as a percentage of baseline
#    against 100, as M2; (b) the per-cell difference against 0, which is a paired t test. The paper's
#    description of the one sample test supports (a); (b) is a variant. Its table prints no units and
#    no n; pA, mV and MOhm are read from the definitions in M6.
# O9 qRT-PCR detection limit. Not given. A transcript counts as found when the sample has a Cq, so a
#    relative quantity above zero. No other reading is offered by the paper.
# O10 Normality. Parametric or non-parametric tests were chosen by Shapiro-Wilk (Methods). The legends
#    name the test used for each panel, and that test is followed.
# O11 Image findings (Figures 2 and 3) are shown as example images, with no cell counts, intensity
#    threshold or colocalization measure. The only reading is inspection of the images.
#
# Places where the paper disagrees with itself. The P values were recomputed from the printed mean,
# SD and n of the one sample t tests.
# - Figure 4(f), WT mEPSC frequency. P = 0.0009 in the legend, 0.009 in the Results. The printed
#   values give 0.0009.
# - Figure 5(d), rat sEPSC amplitude. P = 0.54 in the Results, 0.0049 in the legend (which also says
#   not significant). The printed values give 0.54; 0.0049 is the P of Figure 5(f).
# - Figure 5(e), rat maximum firing. n = 7 in the legend, 13 for the other rat panels. The printed
#   means times 13 are whole numbers of APs (672 and 611) and times 7 are not, so n is probably 13.
# - Figure 6(f), human sEPSC amplitude. P = 0.13 as printed; the printed values give 0.16.
# - The Results cite Figure 4(l) and Figure 6(l) where the legends have 4(i) and 6(i).
#
# Tolerances are 10% of the reported value. The printed SDs are the spread of cells or samples, not
# an uncertainty of the means. Any other tolerance is explained in its claim. For claims that have
# both a test and expected values, "partially reproduced" means the test holds and a value does not.
schema_version: 2
paper: doi:10.1177/0271678x221080324
claims:
- id: fig1a-mrna-mouse-regions
  statement: HCAR1 mRNA is present in the hippocampus, cortex, brain stem and cerebellum of 1-month-old
    wild-type mice.
  source: Results, Characterization of HCAR1 brain expression, paragraph 2; Figure 1(a)
  quote: HCAR1 mRNA was found in hippocampus, cortex, brain stem, and cerebellum of wild-type mice
  criterion: HCAR1 relative to GAPDH, computed as M7. Reproduced when HCAR1 is found (O9) in samples of
    all four regions. Partially reproduced when it is found in two or three. The mean and SD per region
    are reported; the paper prints none in its text and gives n in the graph only.
- id: fig1b-mrna-no-age-effect
  statement: HCAR1 transcript levels in mouse hemi-brains do not differ between P7, P14 and P31.
  source: Results, Characterization of HCAR1 brain expression, paragraph 2; Figure 1(b)
  quote: Hemi-brain samples prepared from mice at different ages (P7, P14, and P31) displayed the same
    levels of HCAR1 transcripts, which indicates that HCAR1 transcription is not age-dependent
  statistics:
  - test: one-way ANOVA
    p: 0.95
    n: 3 mice at P7, 3 at P14 and 6 at P31 (Methods, qRT-PCR)
  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA across the three ages of
    HCAR1 relative to GAPDH (M7), one value per mouse. The mice differ between ages, so the ANOVA is
    not a repeated measures one. Reproduced when P is 0.05 or more (M1), not reproduced when it is
    below. The three group means are reported either way.
- id: suppfig1-no-mrna-in-ko
  statement: HCAR1 mRNA is detected in wild-type mouse brain (2.8 relative to GAPDH) and not in HCAR1 KO
    brain (0).
  source: Supplementary Figure 1; Results, Characterization of HCAR1 brain expression, paragraph 2
  quote: Results showed no expression of HCAR1 mRNA transcript in HCAR1 KO samples (WT 2.8±0.68; KO 0)
  expected:
  - quantity: mean HCAR1 relative to GAPDH, WT
    value: 2.8
    tolerance: 0.28
  criterion: HCAR1 relative to GAPDH (M7), 3 samples per genotype in the graph. Reproduced when the WT
    mean is within tolerance and every KO sample is 0 or has no HCAR1 amplification (O9). Partially
    reproduced when the KO condition holds and the WT mean is outside tolerance. The paper reports no
    test.
- id: fig2a-mrfp-two-photon
  statement: In fresh slices of HCAR1 reporter mice, endogenous mRFP signal is found in the granule cell
    layer and hilus of the dentate gyrus, in CA3, and in the cerebellum (Purkinje cell layer).
  source: Results, Characterization of HCAR1 brain expression, paragraph 3; Figure 2(a)
  quote: we found expression of mRFP in the granule cell (GC) layer and the hilus of the DG, in the CA3
    region, and in the cerebellum
  criterion: Judged by inspection of the 2-photon images (O11). Reproduced when mRFP-positive cells are
    visible in each of the four places. Partially reproduced when they are visible in some of them.
- id: fig2b-mrfp-immunostaining
  statement: By anti-mRFP immunostaining, HCAR1 reporter expression in the hippocampus is highest in the
    hilus and in CA3 pyramidal cells, and in the cerebellum in the Purkinje cell and molecular layers.
  source: Results, Characterization of HCAR1 brain expression, paragraph 3; Figure 2(b)
  quote: Hippocampal expression is highest in the hilar area of the DG and in the pyramidal cells from CA3
    ... In the cerebellum, the Purkinje cell (PC) layer and the molecular layer have the strongest
    expression
  criterion: Judged by inspection of the confocal images (O11). Reproduced when mRFP signal is visible in
    the hilus, CA3, Purkinje cell layer and molecular layer, and looks stronger there than in the other
    layers of the same images. Partially reproduced when that holds for the hippocampus or the
    cerebellum only. The legend also lists the inner molecular layer of the dentate gyrus and the
    cerebellar granule cell layer as positive; signal there does not count against the claim.
- id: fig2c-rnascope
  statement: By in situ hybridization, HCAR1 transcripts are found throughout the dentate gyrus, more
    abundantly in the hilus, and in CA3, and in the granule cell and Purkinje cell layers of the
    cerebellum.
  source: Results, Characterization of HCAR1 brain expression, paragraph 3; Figure 2(c)
  quote: HCAR1 transcripts were observed throughout the DG, while more abundantly expressed in the hilus
    and in the CA3 region. In the cerebellum, HCAR1 transcript was found in the GC and the PC layers
  criterion: Judged by inspection of the RNAscope images (O11). Reproduced when HCAR1 puncta are visible
    in the dentate granule cell layer, the hilus, CA3 and both cerebellar layers, and look denser in the
    hilus and CA3 than in the rest of the dentate gyrus. Partially reproduced when the places hold and
    the relative density does not.
- id: fig3a-neurons-not-gabaergic-or-glial
  statement: mRFP-positive cells of the dentate gyrus are neurons (NeuN positive) and do not colocalize
    with the GABAergic marker GAD67 or the astroglial marker GFAP.
  source: Figure 3(a); Results, Characterization of HCAR1 brain expression, paragraph 3
  quote: These cells colocalized with the neuronal marker NeuN, but not with the GABAergic cell marker
    GAD67, nor with the glial GFAP marker
  criterion: Judged by inspection of the co-stained images (O11). Reproduced when mRFP-positive cells are
    labelled by NeuN and none is seen labelled by GAD67 or GFAP. Partially reproduced when this holds
    for only some of the three markers.
- id: fig3b-mossy-cells
  statement: In the hilus, mRFP-positive cells colocalize with GluR2/3, a marker of mossy cells.
  source: Results, Characterization of HCAR1 brain expression, paragraph 3; Figure 3(b)
  quote: HCAR1-positive cells of the hilus colocalized with GluR2/3, a specific marker for the mossy cells
    (MCs) in the DG
  criterion: Judged by inspection of the co-stained images (O11). Reproduced when hilar mRFP-positive
    cells are seen labelled by GluR2/3. The share of cells is not given by the paper.
- id: suppfig2-organotypic-calcium
  statement: In mouse organotypic hippocampal slices 3Cl-HBA lowers spontaneous calcium spiking by 42%
    (means 44.41 at baseline, 25.99 with the agonist), and it returns to 44.44 on washout.
  source: Supplementary Figure 2; Results, HCAR1 influences synaptic events at GCs synapses in the mouse
    brain, paragraph 1
  quote: we observed a down-modulation of neuronal activity by 42% (Supplementary Figure 2; n = 107 cells,
    P < 0.0001, one-way ANOVA) after HCAR1 activation by 3Cl-HBA
  statistics:
  - test: one-way ANOVA
    p: 0.0001
    p_relation: "<"
    n: 107 cells from 5 experiments
  expected:
  - quantity: mean calcium spiking, baseline
    value: 44.41
    tolerance: 4.44
  - quantity: mean calcium spiking, 3Cl-HBA
    value: 25.99
    tolerance: 2.6
  - quantity: mean calcium spiking, washout
    value: 44.44
    tolerance: 4.44
  - quantity: decrease of the mean from baseline to 3Cl-HBA
    value: 42
    tolerance: 4.2
    unit: "%"
  criterion: One-way ANOVA over the three conditions (M8), under each reading of O3; units as O5.
    Reproduced when P < 0.05 and the four values are within tolerance. The post hoc comparisons (O4)
    are reported, with baseline against 3Cl-HBA expected significant and baseline against washout not,
    as the figure marks them. Partially reproduced when the ANOVA is significant with the 3Cl-HBA mean
    the lowest, and a value is outside tolerance.
- id: fig4b-sepsc-interval-wt
  statement: In granule cells of WT mice 3Cl-HBA shifts the cumulative distribution of sEPSC interevent
    intervals to the right.
  source: Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain, paragraph 2;
    Figure 4(b)
  quote: HCAR1 activation significantly altered the frequency of events, as indicated by a rightward shift
    in interevent cumulative probability distributions
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
    n: 5 cells (Figure 4(c)); number of events not given
  criterion: K-S test of baseline against 3Cl-HBA (M3), under each reading of O1, on the authors' events
    (O2). Reproduced when P < 0.05 and the median interval is longer with 3Cl-HBA.
- id: fig4b-sepsc-interval-ko
  statement: In granule cells of HCAR1 KO mice 3Cl-HBA does not change the distribution of sEPSC
    interevent intervals.
  source: Figure 4(b) legend; Results, HCAR1 influences synaptic events at GCs synapses in the mouse
    brain, paragraph 2
  quote: Importantly, this modulation was not observed in cells from HCAR1 KO mice ( Figure 4(b) , P = 0.18,
    K-S test
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.18
    n: 9 cells (Figure 4(c)); number of events not given
  criterion: A claim of absence, judged on the paper's K-S test (M3). Reproduced when P is 0.05 or more,
    not reproduced when it is below. What the test is run on is open (O1); (a), the pooled intervals, is
    the main reading, as the Results speak of interevent distributions, and (b) is shown as a variant.
    The K-S distance and the median intervals are reported.
- id: fig4c-sepsc-frequency-wt
  statement: 3Cl-HBA lowers the sEPSC frequency of WT mouse granule cells by 36%, to 63.97% of baseline.
  source: Figure 4(c) legend; Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain,
    paragraph 2
  quote: Summary of recorded cells showing a decreased frequency of sEPSC by 36% induced by 3Cl-HBA compared
    to baseline (one sample t, n = 5, mean = 63.97 ± 16.79, P = 0.0087)
  statistics:
  - test: one sample t test against 100% of baseline
    p: 0.0087
    n: 5 cells
  expected:
  - quantity: mean sEPSC frequency with 3Cl-HBA, WT mouse
    value: 63.97
    tolerance: 6.4
    unit: "% of baseline"
  criterion: M2, on the authors' events or per-cell values (O2). Reproduced when P < 0.05 and the mean is
    within tolerance. Partially reproduced when P < 0.05 with a mean below 100 that is outside
    tolerance.
- id: fig4c-sepsc-frequency-ko
  statement: 3Cl-HBA does not change the sEPSC frequency of HCAR1 KO granule cells (103% of baseline).
  source: Figure 4(c) legend
  quote: HCAR1 KO recorded cells showed no significant decrease in sEPSC frequency after 3Cl-HBA (one sample
    t, n = 9, mean = 103 ± 12.58, P = 0.5)
  statistics:
  - test: one sample t test against 100% of baseline
    p: 0.5
    n: 9 cells
  expected:
  - quantity: mean sEPSC frequency with 3Cl-HBA, KO mouse
    value: 103
    tolerance: 10.3
    unit: "% of baseline"
  criterion: A claim of absence, judged on the paper's one sample t test (M2, O2). Reproduced when P is
    0.05 or more and the mean is within tolerance. Partially reproduced when only the test holds. Not
    reproduced when P < 0.05.
- id: fig4d-sepsc-amplitude-mouse
  statement: 3Cl-HBA does not change sEPSC amplitude in WT (99.22% of baseline) or HCAR1 KO (100.1%) mouse
    granule cells.
  source: Figure 4(d) legend; Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain,
    paragraph 2
  quote: sEPSC amplitude showed no statistically significant changes between baseline and 3Cl-HBA
    application in both WT and HCAR1 KO
  statistics:
  - about: WT
    test: one sample t test against 100% of baseline
    p: 0.9
    n: 5 cells
  - about: HCAR1 KO
    test: one sample t test against 100% of baseline
    p: 0.98
    n: 9 cells
  expected:
  - quantity: mean sEPSC amplitude with 3Cl-HBA, WT mouse
    value: 99.22
    tolerance: 9.92
    unit: "% of baseline"
  - quantity: mean sEPSC amplitude with 3Cl-HBA, KO mouse
    value: 100.1
    tolerance: 10.01
    unit: "% of baseline"
  criterion: A claim of absence, judged on the paper's one sample t test in each genotype (M2, O2).
    Reproduced when P is 0.05 or more in both and the means are within tolerance. Partially reproduced
    when both tests hold and a mean is outside tolerance. Not reproduced when P < 0.05 in either.
- id: fig4e-mepsc-interval-wt
  statement: In granule cells of WT mice 3Cl-HBA shifts the cumulative distribution of mEPSC interevent
    intervals towards longer intervals.
  source: Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain, paragraph 3;
    Figure 4(e)
  quote: We found a similar effect consisting in a shift of the cumulative probability distributions
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
    n: 5 cells (Figure 4(f)); number of events not given
  criterion: K-S test of baseline against 3Cl-HBA (M3), under each reading of O1, on the authors' events
    (O2). Reproduced when P < 0.05 and the median interval is longer with 3Cl-HBA. The direction is
    read from "similar effect", which refers to the rightward shift of Figure 4(b).
- id: fig4e-mepsc-interval-ko
  statement: In granule cells of HCAR1 KO mice 3Cl-HBA does not change the distribution of mEPSC
    interevent intervals.
  source: Figure 4(e) legend
  quote: Cumulative distributions of mEPSCs frequency in WT and HCAR1 KO were analyzed by using
    Kolmogorov-Smirnov test. ... HCAR1 KO ... P = 0.14 versus HCAR1 activation
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.14
    n: 6 cells (Figure 4(f)); number of events not given
  criterion: A claim of absence, judged on the paper's K-S test (M3). Reproduced when P is 0.05 or more,
    not reproduced when it is below. Of the readings of O1, (a) is the main one, for the reason given
    for Figure 4(b), and (b) is shown as a variant. The K-S distance and the median intervals are
    reported.
- id: fig4f-mepsc-frequency-wt
  statement: 3Cl-HBA lowers the mEPSC frequency of WT mouse granule cells by 53%, to 46.5% of baseline.
  source: Figure 4(f) legend; Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain,
    paragraph 3
  quote: Summary of recorded cells showing a decreased frequency of mEPSC by 53% induced by 3Cl-HBA compared
    to baseline (one sample t, n = 5, mean = 46.5 ± 13.42, P = 0.0009)
  statistics:
  - about: P as in the legend; the Results print 0.009 for the same test
    test: one sample t test against 100% of baseline
    p: 0.0009
    n: 5 cells
  expected:
  - quantity: mean mEPSC frequency with 3Cl-HBA, WT mouse
    value: 46.5
    tolerance: 4.65
    unit: "% of baseline"
  criterion: M2, on the authors' events or per-cell values (O2). Reproduced when P < 0.05 and the mean is
    within tolerance. Partially reproduced when P < 0.05 with a mean below 100 that is outside
    tolerance. Which of the two printed P values the data give is reported.
- id: fig4f-mepsc-frequency-ko
  statement: 3Cl-HBA does not change the mEPSC frequency of HCAR1 KO granule cells (103.9% of baseline).
  source: Figure 4(f) legend
  quote: HCAR1 KO recorded cells showed no significant decrease in mEPSC frequency after 3Cl-HBA (one sample
    t, n = 6, mean = 103.9 ± 19.55, P = 0.64)
  statistics:
  - test: one sample t test against 100% of baseline
    p: 0.64
    n: 6 cells
  expected:
  - quantity: mean mEPSC frequency with 3Cl-HBA, KO mouse
    value: 103.9
    tolerance: 10.39
    unit: "% of baseline"
  criterion: A claim of absence, judged on the paper's one sample t test (M2, O2). Reproduced when P is
    0.05 or more and the mean is within tolerance. Partially reproduced when only the test holds. Not
    reproduced when P < 0.05.
- id: fig4g-mepsc-amplitude-mouse
  statement: 3Cl-HBA does not change mEPSC amplitude in WT (96.34% of baseline) or HCAR1 KO (108.1%) mouse
    granule cells.
  source: Figure 4(g) legend; Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain,
    paragraph 3
  quote: mEPSC amplitude showed no statistically significant changes between baseline and 3Cl-HBA
    application both in WT and HCAR1 KO
  statistics:
  - about: WT
    test: one sample t test against 100% of baseline
    p: 0.63
    n: 5 cells
  - about: HCAR1 KO
    test: one sample t test against 100% of baseline
    p: 0.47
    n: 6 cells
  expected:
  - quantity: mean mEPSC amplitude with 3Cl-HBA, WT mouse
    value: 96.34
    tolerance: 9.63
    unit: "% of baseline"
  - quantity: mean mEPSC amplitude with 3Cl-HBA, KO mouse
    value: 108.1
    tolerance: 10.81
    unit: "% of baseline"
  criterion: A claim of absence, judged on the paper's one sample t test in each genotype (M2, O2).
    Reproduced when P is 0.05 or more in both and the means are within tolerance. Partially reproduced
    when both tests hold and a mean is outside tolerance. Not reproduced when P < 0.05 in either.
- id: fig4h-max-firing-wt
  statement: 3Cl-HBA lowers the maximum number of action potentials evoked in WT mouse granule cells by
    about 20% (36 to 29).
  source: Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain, paragraph 4;
    Figure 4(h)
  quote: Result showed that the maximum firing frequency was decreased by about 20% under HCAR1 activation
  statistics:
  - test: paired t test
    p: 0.019
    n: 7 cells
  expected:
  - quantity: mean maximum number of APs, baseline, WT mouse
    value: 36
    tolerance: 3.6
  - quantity: mean maximum number of APs, 3Cl-HBA, WT mouse
    value: 29
    tolerance: 2.9
  criterion: M4. Reproduced when the paired t test gives P < 0.05 and both means are within tolerance.
    Partially reproduced when P < 0.05 with a lower mean under 3Cl-HBA and a value is outside tolerance.
    The decrease of the mean in percent is reported.
- id: fig4i-current-at-max-wt
  statement: The current needed to reach the maximum firing of WT mouse granule cells is not changed by
    3Cl-HBA (184.3 against 162.9 pA).
  source: Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain, paragraph 4 (cited
    there as Figure 4(l)); Figure 4(h, i) legend
  quote: HCAR1 activation did not alter neuronal accommodation since the current injected to reach the
    maximum firing frequency was similar in both conditions
  statistics:
  - test: paired t test
    p: 0.14
    n: 7 cells
  expected:
  - quantity: mean current at maximum firing, baseline, WT mouse
    value: 184.3
    tolerance: 18.43
    unit: pA
  - quantity: mean current at maximum firing, 3Cl-HBA, WT mouse
    value: 162.9
    tolerance: 16.29
    unit: pA
  criterion: A claim of absence, judged on the paper's paired t test (M4), with the smallest current that
    gives the maximum (O6, reading a) and reading b as a variant. Reproduced when P is 0.05 or more and
    both means are within tolerance. Partially reproduced when only the test holds. Not reproduced when
    P < 0.05. The legend prints no unit; pA is from the Methods.
- id: fig4jk-firing-ko
  statement: In HCAR1 KO granule cells 3Cl-HBA changes neither the maximum number of action potentials
    (36.75 against 38.75) nor the current that reaches it (202.5 against 198.8 pA).
  source: Figure 4(j, k) legend; Results, HCAR1 influences synaptic events at GCs synapses in the mouse
    brain, paragraph 4
  quote: In HCAR1 KO, activation of HCAR1 did not change the maximum number of AP compared to baseline ...
    nor the current injected to reach the maximum firing frequency
  statistics:
  - about: maximum number of APs
    test: paired t test
    p: 0.62
    n: 8 cells
  - about: current at maximum firing
    test: paired t test
    p: 0.82
    n: 8 cells
  expected:
  - quantity: mean maximum number of APs, baseline, KO mouse
    value: 36.75
    tolerance: 3.68
  - quantity: mean maximum number of APs, 3Cl-HBA, KO mouse
    value: 38.75
    tolerance: 3.88
  - quantity: mean current at maximum firing, baseline, KO mouse
    value: 202.5
    tolerance: 20.25
    unit: pA
  - quantity: mean current at maximum firing, 3Cl-HBA, KO mouse
    value: 198.8
    tolerance: 19.88
    unit: pA
  criterion: A claim of absence, judged on the paper's paired t tests (M4; O6 reading a, with b as a
    variant). Reproduced when P is 0.05 or more in both and the means are within tolerance. Partially
    reproduced when both tests hold and a mean is outside tolerance. Not reproduced when P < 0.05 in
    either.
- id: supptable2-passive-mouse
  statement: 3Cl-HBA does not change the rheobase, resting membrane potential or input resistance of mouse
    granule cells.
  source: Results, HCAR1 influences synaptic events at GCs synapses in the mouse brain, paragraph 4;
    Supplementary Table 2, Mouse
  quote: intracellular passive properties values of GCs showed no significant differences between baseline
    and HCAR1 activation (Supplementary Table 2)
  expected:
  - quantity: mean rheobase, baseline, mouse
    value: 52.2
    tolerance: 5.22
    unit: pA
  - quantity: mean rheobase, 3Cl-HBA, mouse
    value: 55.1
    tolerance: 5.51
    unit: pA
  - quantity: mean resting membrane potential, baseline, mouse
    value: -74.2
    tolerance: 7.42
    unit: mV
  - quantity: mean resting membrane potential, 3Cl-HBA, mouse
    value: -70.6
    tolerance: 7.06
    unit: mV
  - quantity: mean input resistance, baseline, mouse
    value: 235.9
    tolerance: 23.59
    unit: MOhm
  - quantity: mean input resistance, 3Cl-HBA, mouse
    value: 235.9
    tolerance: 23.59
    unit: MOhm
  criterion: A claim of absence, judged on the one sample t test named by the table (M6; O8 reading a,
    with b as a variant), for each property. Reproduced when P is 0.05 or more for all three and the
    means are within tolerance. Partially reproduced when the tests hold and a mean is outside
    tolerance. Not reproduced when P < 0.05 for any. The paper prints no P value. The table does not
    say which genotype its mouse cells are; the Results place it with the WT cells.
- id: fig5b-sepsc-interval-rat
  statement: In rat granule cells 3Cl-HBA changes the cumulative distribution of sEPSC interevent
    intervals, towards longer intervals.
  source: Results, HCAR1 activation in rat brain tissue modulates MC-GC synapses, paragraph 1; Figure 5(b)
  quote: We found that HCAR1 activation by 3Cl-HBA significantly altered the frequency of events, as
    indicated by the cumulative probability distributions
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
    n: 13 cells (Figure 5(c)); number of events not given
  criterion: K-S test of baseline against 3Cl-HBA (M3), under each reading of O1, on the authors' events
    (O2). Reproduced when P < 0.05 and the median interval is longer with 3Cl-HBA. The direction is
    read from the lower mean frequency of Figure 5(c), given in the next sentence.
- id: fig5c-sepsc-frequency-rat
  statement: 3Cl-HBA lowers the sEPSC frequency of rat granule cells by 27%, to 72.77% of baseline.
  source: Figure 5(c) legend; Results, HCAR1 activation in rat brain tissue modulates MC-GC synapses,
    paragraph 1
  quote: Summary of recorded cells showing a decreased frequency of sEPSC by 27% induced by 3Cl-HBA compared
    to baseline (one sample t, n = 13, mean = 72.77 ± 35.96, P = 0.018)
  statistics:
  - test: one sample t test against 100% of baseline
    p: 0.018
    n: 13 cells
  expected:
  - quantity: mean sEPSC frequency with 3Cl-HBA, rat
    value: 72.77
    tolerance: 7.28
    unit: "% of baseline"
  criterion: M2, on the authors' events or per-cell values (O2). Reproduced when P < 0.05 and the mean is
    within tolerance. Partially reproduced when P < 0.05 with a mean below 100 that is outside
    tolerance.
- id: fig5d-sepsc-amplitude-rat
  statement: 3Cl-HBA does not change the sEPSC amplitude of rat granule cells (103.2% of baseline).
  source: Results, HCAR1 activation in rat brain tissue modulates MC-GC synapses, paragraph 1; Figure 5(d)
  quote: while no change in amplitude was observed ( Figure 5(d) ; P = 0.54, one sample t test)
  statistics:
  - about: P as in the Results; the legend prints 0.0049 for the same panel
    test: one sample t test against 100% of baseline
    p: 0.54
    n: 13 cells
  expected:
  - quantity: mean sEPSC amplitude with 3Cl-HBA, rat
    value: 103.2
    tolerance: 10.32
    unit: "% of baseline"
  criterion: A claim of absence, judged on the paper's one sample t test (M2, O2). Reproduced when P is
    0.05 or more and the mean is within tolerance. Partially reproduced when only the test holds. Not
    reproduced when P < 0.05. Which of the two printed P values the data give is reported.
- id: fig5e-max-firing-rat
  statement: 3Cl-HBA does not significantly change the maximum number of action potentials of rat granule
    cells (51.69 against 47).
  source: Results, HCAR1 activation in rat brain tissue modulates MC-GC synapses, paragraph 2; Figure 5(e)
  quote: Whereas the maximum firing frequency was not significantly different ( Figure 5(e) ; P = 0.13,
    paired t-test)
  statistics:
  - test: paired t test
    p: 0.13
    n: 7 cells in the legend, probably a misprint for 13
  expected:
  - quantity: mean maximum number of APs, baseline, rat
    value: 51.69
    tolerance: 5.17
  - quantity: mean maximum number of APs, 3Cl-HBA, rat
    value: 47
    tolerance: 4.7
  criterion: A claim of absence, judged on the paper's paired t test (M4) over all rat cells with firing
    data in both conditions. The legend's n of 7 conflicts with the 13 of Figure 5(f), and the paper
    gives no rule that would select 7 of 13. Reproduced when P is 0.05 or more and both means are
    within tolerance. Partially reproduced when only the test holds. Not reproduced when P < 0.05. The
    number of cells is reported.
- id: fig5f-current-at-max-rat
  statement: 3Cl-HBA lowers the current at which rat granule cells reach their maximum firing (327.7 to 270
    pA).
  source: Results, HCAR1 activation in rat brain tissue modulates MC-GC synapses, paragraph 2; Figure 5(f)
  quote: neuronal accommodation was reached at lower injected current steps during HCAR1 activation
  statistics:
  - test: paired t test
    p: 0.0049
    n: 13 cells
  expected:
  - quantity: mean current at maximum firing, baseline, rat
    value: 327.7
    tolerance: 32.77
    unit: pA
  - quantity: mean current at maximum firing, 3Cl-HBA, rat
    value: 270
    tolerance: 27
    unit: pA
  criterion: M4, under each reading of O6. Reproduced when the paired t test gives P < 0.05 and both means
    are within tolerance. Partially reproduced when P < 0.05 with a lower mean under 3Cl-HBA and a value
    is outside tolerance.
- id: supptable2-passive-rat
  statement: 3Cl-HBA does not change the rheobase, resting membrane potential or input resistance of rat
    granule cells.
  source: Results, HCAR1 activation in rat brain tissue modulates MC-GC synapses, paragraph 2;
    Supplementary Table 2, Rat
  quote: basic electrophysiological properties of GCs did not show significant differences between baseline
    or HCAR1 activation (Supplementary Table 2)
  expected:
  - quantity: mean rheobase, baseline, rat
    value: 92.9
    tolerance: 9.29
    unit: pA
  - quantity: mean rheobase, 3Cl-HBA, rat
    value: 89.4
    tolerance: 8.94
    unit: pA
  - quantity: mean resting membrane potential, baseline, rat
    value: -74.3
    tolerance: 7.43
    unit: mV
  - quantity: mean resting membrane potential, 3Cl-HBA, rat
    value: -74.5
    tolerance: 7.45
    unit: mV
  - quantity: mean input resistance, baseline, rat
    value: 207.8
    tolerance: 20.78
    unit: MOhm
  - quantity: mean input resistance, 3Cl-HBA, rat
    value: 222.6
    tolerance: 22.26
    unit: MOhm
  criterion: A claim of absence, judged on the one sample t test named by the table (M6; O8 reading a,
    with b as a variant), for each property. Reproduced when P is 0.05 or more for all three and the
    means are within tolerance. Partially reproduced when the tests hold and a mean is outside
    tolerance. Not reproduced when P < 0.05 for any. The paper prints no P value.
- id: fig6a-mrna-all-human-samples
  statement: HCAR1 mRNA is present in all 17 cortical samples from epileptic patients.
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 2; Figure 6(a)
  quote: HCAR1 mRNA transcripts were found in all 17 brain samples from patients that we tested
  criterion: HCAR1 relative to beta-actin (M7). Reproduced when 17 samples are present and HCAR1 is found
    in each (O9). Partially reproduced when it is found in every sample but their number is not 17. Not
    reproduced when any sample lacks it.
- id: fig6a-three-high-temporal-samples
  statement: Three of the 17 human samples have HCAR1 levels on average about nine fold higher than the
    average, and all three come from the temporal region.
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 2; Figure 6(a)
  quote: Three of them showed levels that were on average about nine fold higher than the average. ...
    Interestingly, these three samples originated from the temporal region
  expected:
  - quantity: mean of the three highest samples over the average
    value: 9
    tolerance: 0.9
    unit: fold
  criterion: HCAR1 relative to beta-actin (M7), the mean of the three highest samples divided by the
    average. The average can be read as that of (a) the other 14 samples or (b) all 17. Under (b) the
    ratio of three non-negative values to an average that includes them cannot exceed 17/3, about 5.7,
    so only (a) can give nine. Reproduced when the ratio is within tolerance and the three samples are
    temporal. Partially reproduced when only one of the two holds. If the data do not give each
    sample's region, the regional part is reported as not testable.
  depends_on:
  - fig6a-mrna-all-human-samples
- id: fig6a-no-correlation-age-gender
  statement: HCAR1 mRNA level in the human samples does not correlate with the patients' gender or age.
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 2
  quote: We did not find a correlation with either gender or age in the samples, or with any other patient's
    parameters available
  criterion: A claim of absence for which the paper names no test and prints no value. What "correlation"
    allows is, for age, (a) Pearson or (b) Spearman correlation with the HCAR1 level relative to
    beta-actin (M7), and for gender a two-group comparison by (a) an unpaired t test or (b) a
    Mann-Whitney test, the choice between parametric and non-parametric being made by the Shapiro-Wilk
    test (Methods, Experimental design). Reproduced when the tests so chosen give P of 0.05 or more
    for both age and gender, not reproduced when either is below. The other tests are shown as
    variants. The other patient parameters are not named and are left out.
  depends_on:
  - fig6a-mrna-all-human-samples
- id: fig6d-sepsc-interval-human
  statement: In human cortical pyramidal neurons 3Cl-HBA shifts the cumulative distribution of sEPSC
    interevent intervals to the right.
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 4; Figure 6(d)
  quote: Results indicate a rightward shift of the interevent interval cumulative probability
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.0005
    n: 7 cells from 5 patients (Figure 6(e)); number of events not given
  criterion: K-S test of baseline against 3Cl-HBA (M3), under each reading of O1, on the authors' events
    (O2). Reproduced when P < 0.05 and the median interval is longer with 3Cl-HBA.
- id: fig6e-sepsc-frequency-human
  statement: 3Cl-HBA lowers the sEPSC frequency of human cortical pyramidal neurons by about 40%, to 62.54%
    of baseline.
  source: Figure 6(e) legend; Results, HCAR1 activation in epileptic human brain neurons, paragraph 4
  quote: Summary of recorded cells showing a decreased frequency of sEPSC by ∼40% induced by 3Cl-HBA compared
    to baseline (one sample t, n cells/patients = 7/5, mean = 62.54 ± 10.89, P < 0.0001)
  statistics:
  - test: one sample t test against 100% of baseline
    p: 0.0001
    p_relation: "<"
    n: 7 cells from 5 patients
  expected:
  - quantity: mean sEPSC frequency with 3Cl-HBA, human
    value: 62.54
    tolerance: 6.25
    unit: "% of baseline"
  criterion: M2, on the authors' events or per-cell values (O2). Reproduced when P < 0.05 and the mean is
    within tolerance. Partially reproduced when P < 0.05 with a mean below 100 that is outside
    tolerance.
- id: fig6f-sepsc-amplitude-human
  statement: 3Cl-HBA does not significantly change the sEPSC amplitude of human cortical pyramidal neurons
    (87.65% of baseline).
  source: Figure 6(f) legend; Results, HCAR1 activation in epileptic human brain neurons, paragraph 4
  quote: sEPSC amplitude showed no statistically significant changes between baseline and 3Cl-HBA
    application (one sample t, n cells/patients = 7/5, mean = 87.65 ± 20.2, P = 0.13)
  statistics:
  - test: one sample t test against 100% of baseline
    p: 0.13
    n: 7 cells from 5 patients
  expected:
  - quantity: mean sEPSC amplitude with 3Cl-HBA, human
    value: 87.65
    tolerance: 8.77
    unit: "% of baseline"
  criterion: A claim of absence, judged on the paper's one sample t test (M2, O2). Reproduced when P is
    0.05 or more and the mean is within tolerance. Partially reproduced when only the test holds. Not
    reproduced when P < 0.05.
- id: sepsc-kinetics-human
  statement: 3Cl-HBA does not significantly change the kinetics of sEPSCs in human cortical pyramidal
    neurons.
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 4 (no panel)
  quote: No significant change in amplitude ( Figure 6(f) , P = 0.13, one sample t) or kinetics of sEPSCs was
    observed
  criterion: A claim of absence. The paper shows no kinetics data and defines no measure. Kinetics can be
    read as (a) the rise time or (b) the decay time of the events; the test is taken to be the one
    sample t test on the percentage of baseline that the same sentence gives for amplitude (M2).
    Reproduced when P is 0.05 or more for both measures, not reproduced when either is below. If only
    one can be measured, that one is reported and the claim is judged on it as an assumption.
- id: fig6h-firing-human
  statement: 3Cl-HBA lowers the number of action potentials evoked by a 540 pA step in human cortical
    neurons by about 12% (26.67 to 23.5).
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 4; Figure 6(h)
  quote: excitability of these cells was decreased by about 12% compared to baseline after 3Cl-HBA
    application
  statistics:
  - test: paired t test
    p: 0.035
    n: 6 cells from 5 patients
  expected:
  - quantity: mean firing at 540 pA, baseline, human
    value: 26.67
    tolerance: 2.67
  - quantity: mean firing at 540 pA, 3Cl-HBA, human
    value: 23.5
    tolerance: 2.35
  criterion: M5. Reproduced when the paired t test gives P < 0.05 and both means are within tolerance under
    one reading of O7 (AP count, or count per second). Partially reproduced when P < 0.05 with a lower
    mean under 3Cl-HBA and no reading puts both means within tolerance. The decrease of the mean in
    percent is reported.
- id: fig6j-calcium-human
  statement: 3Cl-HBA reversibly lowers spontaneous calcium spiking of human cortical neurons (means 2.6 at
    baseline, 1.04 with the agonist, 2.21 on washout).
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 5; Figure 6(j)
  quote: We observed that HCAR1 agonist 3Cl-HBA caused a significant and reversible reduction in calcium
    spiking activity in these neurons
  statistics:
  - test: one-way ANOVA
    p: 0.013
    n: 27 cells from 5 patients
  expected:
  - quantity: mean calcium spiking, baseline, human
    value: 2.6
    tolerance: 0.26
  - quantity: mean calcium spiking, 3Cl-HBA, human
    value: 1.04
    tolerance: 0.1
  - quantity: mean calcium spiking, washout, human
    value: 2.21
    tolerance: 0.22
  criterion: One-way ANOVA over the three conditions (M8), under each reading of O3; units as O5.
    Reproduced when P < 0.05 and the three means are within tolerance, which also places the 3Cl-HBA
    mean below both others. Partially reproduced when the ANOVA is significant with the 3Cl-HBA mean the
    lowest, and a mean is outside tolerance. The post hoc comparisons are reported under O4; the text
    prints no post hoc result, so they do not decide the claim.
- id: discussion-calcium-increase-in-some-cells
  statement: About 20% of the human neurons imaged show a moderate increase of calcium activity under
    3Cl-HBA.
  source: Discussion, paragraph beginning "To our knowledge, we present here the first report"
  quote: we observed that among all cells analyzed after calcium imaging, 20% of them showed a moderate
    increased activity under application of the HCAR1 agonist 3Cl-HBA
  expected:
  - quantity: share of human neurons with higher calcium spiking under 3Cl-HBA than at baseline
    value: 20
    tolerance: 3.7
    unit: "%"
  criterion: Over the 27 human cells of Figure 6(j), as the paragraph is on human slices, the share whose
    calcium spiking under 3Cl-HBA is above their own baseline. The paper gives no threshold for
    "moderate increased", so any increase counts. The tolerance is one cell in 27 (3.7 points), as
    10% of the value would be less than one cell. Reproduced when the share is within tolerance.
  depends_on:
  - fig6j-calcium-human
- id: supptable2-passive-human
  statement: 3Cl-HBA does not change the rheobase, resting membrane potential or input resistance of human
    cortical pyramidal neurons.
  source: Results, HCAR1 activation in epileptic human brain neurons, paragraph 4; Supplementary Table 2,
    Human
  quote: No change in intracellular passive properties values of human pyramidal neurons between control and
    3Cl-HBA bath application was detected (Supplementary Table 2)
  expected:
  - quantity: mean rheobase, baseline, human
    value: 351
    tolerance: 35.1
    unit: pA
  - quantity: mean rheobase, 3Cl-HBA, human
    value: 357.2
    tolerance: 35.72
    unit: pA
  - quantity: mean resting membrane potential, baseline, human
    value: -73.8
    tolerance: 7.38
    unit: mV
  - quantity: mean resting membrane potential, 3Cl-HBA, human
    value: -74.4
    tolerance: 7.44
    unit: mV
  - quantity: mean input resistance, baseline, human
    value: 68.2
    tolerance: 6.82
    unit: MOhm
  - quantity: mean input resistance, 3Cl-HBA, human
    value: 72.1
    tolerance: 7.21
    unit: MOhm
  criterion: A claim of absence, judged on the one sample t test named by the table (M6; O8 reading a,
    with b as a variant), for each property. Reproduced when P is 0.05 or more for all three and the
    means are within tolerance. Partially reproduced when the tests hold and a mean is outside
    tolerance. Not reproduced when P < 0.05 for any. The paper prints no P value.
E
python tools/claims_check.py claims/briquet-2022.yaml paper/10.1177-0271678x221080324.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/briquet-2022.yaml'))['claims']
for k in('quote','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print(len({x['id'] for x in c}))
E
grep -nE '—|–|[Rr]ather' claims/briquet-2022.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/briquet-2022.yaml';s=open(p).read()
a="""  quote: Results showed no expression of HCAR1 mRNA transcript in HCAR1 KO samples (WT 2.8±0.68; KO 0)
"""
assert a in s
s=s.replace(a,"""  quote: "Results showed no expression of HCAR1 mRNA transcript in HCAR1 KO samples (WT: 2.8±0.68; KO: 0)"
""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/briquet-2022.yaml paper/10.1177-0271678x221080324.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/briquet-2022.yaml` with 40 claims, and the quote checker reports 0 problems. I did not commit it.

**Text read**
- I read the published article's full text from Europe PMC (PMC9441721), including the Methods and legends, plus the whole supplement. I also viewed Supplementary Figures 1 and 2 as images.
- The main article's PDF was not supplied, so I saw no panels of Figures 1 to 6. Their values come from the legends and Results.
- The paper links no code.

**Counts**

| Item | Claims |
|---|---|
| Total | 40 |
| With a quote | 40 |
| With statistics | 25 (28 P values) |
| With a criterion | 40 |
| With expected values | 24 |

**Details the paper leaves open, with the readings named**
- **K-S test input:** pooled interevent intervals, or the values of the plotted cumulative curve.
- **Calcium ANOVA:** repeated measures, the same with Geisser-Greenhouse correction, or ordinary.
- **Post hoc test:** Dunnett, Tukey or Bonferroni.
- **Current at maximum firing, when steps tie:** the smallest or the largest.
- **Human firing value:** action potential count, or count per second.
- **One-sample t test in Supplementary Table 2:** on percent of baseline, or on the paired difference (as a variant).
- **"Nine fold" human samples:** compared with the other 14 samples or all 17. Only the first can arithmetically give nine.
- **Correlation with age and gender:** no test is named, so I list Pearson or Spearman, and t test or Mann-Whitney.
- **sEPSC kinetics:** rise time or decay time.
- **One reading only:** event detection, the calcium spiking unit, the qRT-PCR detection limit and the image findings. The paper gives no thresholds or counts for these.

**Where the paper contradicts itself**
- **Figure 4(f), WT:** P is 0.0009 in the legend and 0.009 in the Results. The printed mean and SD give 0.0009.
- **Figure 5(d):** P is 0.54 in the Results and 0.0049 in the legend. The printed values give 0.54.
- **Figure 5(e):** the legend says n = 7, but the means fit 13 cells.
- **Figure 6(f):** P is printed as 0.13, but the printed values give about 0.16.

**Missing from the paper**
- Figure 1(a) values and n appear only in the graph.
- K-S event counts are not given.
- Supplementary Table 2 has no P values, n or units.
- No kinetics data are shown.

**Exposure to the dataset:** I opened no data files and saw no values. While looking up the archive description in the registry's records, I did see part of the file-name list, which is labelled by figure panel. No criterion uses it, and the opening comment says so.

## End of run

17 turns, 4 minutes, $1.48 at API prices, result: success.
