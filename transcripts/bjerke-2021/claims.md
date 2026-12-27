# bjerke-2021 · claims · run 52167594988

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat claims/fouke-2025.yaml | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; cat tools/claims_check.py | head -80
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
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 49000 paper/10.1016-j.isci.2020.101906.txt | tail -c 25000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +49001 paper/10.1016-j.isci.2020.101906.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/bjerke-2021.yaml; cat schemas/claims.schema.json; ls papers | head; grep -rln "bjerke-2021\|BT8X-FN9" --include=*.yaml --include=*.md --include=*.json . | head; grep -ln "^  datasets:" claims/*.yaml | head -3
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.isci.2020.101906
title: Densities and numbers of calbindin and parvalbumin positive neurons across the rat and mouse brain
datasets:
- archive: ebrains
  id: bt8x-fn9
  relation: primary
- archive: ebrains
  id: kr92-c33
  relation: primary
- archive: ebrains
  id: tt2y-23n
  relation: primary
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
[... 365 more lines not kept]
```

**Agent**

The supplement is present as a PDF and a spreadsheet. I'll read both, plus the archive titles and descriptions.

**Agent calls Bash**

```bash
which pdftotext; pdftotext -layout paper/*mmc1.pdf $TMPDIR/s.txt || python -c "
import pypdf,glob,os
r=pypdf.PdfReader(glob.glob('paper/*mmc1.pdf')[0]);open(os.environ['TMPDIR']+'/s.txt','w').write('\n=====\n'.join(p.extract_text() for p in r.pages))"
wc $TMPDIR/s.txt; head -c 45000 $TMPDIR/s.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json,re
s=open('targets/ebrains.json').read()
d=json.loads(s)
def w(o):
    if isinstance(o,dict):
        if re.search('BT8X-FN9|KR92-C33|TT2Y-23N',json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}),re.I): print(json.dumps(o)[:3500],'\n'); return
        [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
w(d)
E
grep -n -i -A12 "bt8x-fn9\|kr92-c33\|tt2y-23n" targets/ebrains_choices.yaml | head -60
python -c "import openpyxl" && python - <<'E'
import openpyxl,glob
w=openpyxl.load_workbook(glob.glob('paper/*.xlsx')[0],data_only=True)
for s in w:
    print('##',s.title,s.dimensions)
    for r in s.iter_rows(values_only=True):
        r=[(round(x,4) if isinstance(x,float) else x) for x in r]
        if any(x is not None for x in r): print('|'.join('' if x is None else str(x) for x in r))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pypdf openpyxl pymupdf 2>&1 | tail -3; $TMPDIR/v/bin/python - <<'E'
import fitz,glob,os
r=fitz.open(glob.glob('paper/*mmc1.pdf')[0]);print(len(r))
open(os.environ['TMPDIR']+'/s.txt','w').write('\n'.join(f'\n===== page {i+1}\n'+p.get_text() for i,p in enumerate(r)))
E
wc $TMPDIR/s.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/s.txt
```

```
===== page 1
iScience, Volume 24
Supplemental Information
Densities and numbers of calbindin
and parvalbumin positive neurons
across the rat and mouse brain
Ingvild E. Bjerke, Sharon C. Yates, Arthur Laja, Menno P. Witter, Maja A. Puchades, Jan G.
Bjaalie, and Trygve B. Leergaard


===== page 2
Supplemental Figure 1. Comparison of manual and QUINT counts of parvalbumin positive profiles 
across the medial entorhinal cortex. Related to Transparent Methods, “Validity of segmentations”. 
 
The graph shows manual counts (red bars) and QUINT counts (blue bars) from horizontal sections 
throughout the medial entorhinal cortex. Bottom row shows example of manual and ilastik segmentations 
overlayed to the parvalbumin stained material. Scale bar: 100 µm. 


===== page 3
[... 1765 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/s.txt | paste -sd'|' | sed 's/|===== /\n===== /g' | head -c 29500
```

```
Adobe Photoshop or similar software, and correction of section |parts were therefore only applied to the downscaled images. | |DATA ANALYSIS |We used the QuickNII-ilastik-Nutil (QUINT) workflow to extract and quantify labelled cells from microscopic |images of calbindin- and parvalbumin stained sections (Yates et al., 2019). Through this workflow, images |are spatially registered to atlas using QuickNII; objects-of-interest (in our case, cells) are segmented from |the images using ilastik; and the segmented objects are quantified using Nutil. To extrapolate estimates for |total numbers and volumetric densities, we further post-processed the QUINT results. Lastly, we performed |a comparative analysis of parvalbumin neurons in the rat and mouse hippocampal region. The detailed |methods of each step of the QUINT workflow, the post-processing of the results, and the comparative |analysis is described below. |Atlas registration |Serial section images were spatially registered to common 3-D brain reference atlases using the QuickNII |software v2.2 (RRID:SCR_016854; Puchades et al., 2019), bundled with the Allen Mouse Common |Coordinate Framework, version 3 of the template, 2017 edition of the delineations (Wang et al., 2020; here |referred to as CCFv3-2017) and the Waxholm Space atlas of the Sprague-Dawley rat brain, version 1.01 |of the template and version 2 of the delineations (Papp et al., 2014; Kjonigsen et al., 2015; here referred to |as WHSv2). First, section images were registered using QuickNII to identify section positions and deviations |from the standard planes. For coronally oriented sections, the anatomically distinct landmarks were the ||
===== page 15|genu of the corpus callosum, the crossing of the anterior commissure, and the rostral appearance of |structures such as nucleus accumbens, caudoputamen, and dorsal hippocampus. The superior and inferior |colliculus, as well as the inferior olive, provided important anatomical landmarks in more posteriorly loc
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import openpyxl,glob
w=openpyxl.load_workbook(glob.glob('paper/*.xlsx')[0],data_only=True)
for s in w:
    print('##',s.title,s.dimensions)
    for r in s.iter_rows(values_only=True):
        r=[(round(x,4) if isinstance(x,float) else x) for x in r]
        if any(x is not None for x in r): print('|'.join('' if x is None else str(x) for x in r))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - 2>/dev/null <<'E'
import pymupdf,os
d=pymupdf.open(os.environ['OLDPWD']+'/paper/10.1016-j.isci.2020.101906.supp-mmc1.pdf')
for p in (6,7,8):
    pg=d[p]
    ls=[]
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=' '.join(s['text'] for s in l['spans']).strip()
            if t: ls.append((round((l['bbox'][1]+l['bbox'][3])/2,1),l['bbox'][0],t))
    ls.sort(); rows=[]
    for y,x,t in ls:
        if rows and abs(rows[-1][0]-y)<2.5: rows[-1][1].append((x,t))
        else: rows.append([y,[(x,t)]])
    print('PAGE',p+1,pg.rotation)
    for y,r in rows: print(' | '.join(t for x,t in sorted(r)))
    pg.get_pixmap(dpi=110).save(f'p{p+1}.png')
d[1].get_pixmap(dpi=90).save('p2.png');d[2].get_pixmap(dpi=90).save('p3.png')
E
cd - ; grep -n -B12 -A3 "^  datasets:" claims/anderson-2025.yaml | head -40; grep -n -A4 "data: elsewhere" claims/anderson-2025.yaml claims/arbabi-2023.yaml claims/balakrishnan-2025.yaml| head -30; grep -rhn "where: .*[Ss]uppl" claims | head; ls ~/.. >/dev/null; ls papers/datasets | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import openpyxl,glob,re
w=openpyxl.load_workbook(glob.glob('paper/*.xlsx')[0],data_only=True)
for name,k in(('Interrater_reliability',6),('Intrarater_reliability',3)):
    on=0;R={}
    for r in w[name].iter_rows(values_only=True):
        if 'Summary' in str(r[:2]): on=1;continue
        if on and isinstance(r[2],(int,float)): R[r[1] if r[1] else r[0]]=r[2:2+k]
    for a,v in R.items(): print(a,[round(100*(x-v[0])/v[0],1) for x in v[1:]])
    n=len(R)
    print('mean abs vs first',[round(sum(abs(v[i]-v[0])/v[0]*100 for v in R.values())/n,1) for i in range(1,k)])
    def cv(v):
        m=sum(v)/len(v);return (sum((x-m)**2 for x in v)/(len(v)-1))**.5/m*100
    print('CV',{a:(round(cv(v),1),round(cv(v[:5]),1)) for a,v in R.items()})
    print('net',[round(100*(sum(v[i] for v in R.values())/sum(v[0] for v in R.values())-1),1) for i in range(1,k)])
E
for f in fig2 ; do :; done
sed -n '/Supplemental Table 2/,/Supplemental Table 3/p' $TMPDIR/s.txt | grep -cE '^(129/Sv|C57BL/6J?|Other) *$'
sed -n '/^## References/,/^## Suppl/p' paper/*.txt | head; ls claims | grep -c .; python tools/claims_check.py --help 2>&1 | head -3; grep -h "tolerance" -B2 claims/arbabi-2023.yaml | head -12
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml
PV,RAT,CB='ebrains-bt8x-fn9','ebrains-kr92-c33','ebrains-tt2y-23n'
HEAD='''\
# Claims for Bjerke, Yates, Laja, Witter, Puchades, Bjaalie & Leergaard (2021), iScience 24, 101906,
# tested on three EBRAINS datasets of derived data.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC7770605, open access JATS, flattened to
# text); Document S1 (supp-mmc1.pdf, 31 pages, with the Transparent Methods, Figures S1 to S4 and
# Tables S1 to S4); Data S1 (supp-mmc2.xlsx, the reliability counts). The main figures were not
# supplied as images, only their legends. No claim takes a value from a main figure.
# Quotes are from the article. Methods cited as "Methods" are the Transparent Methods of Document S1.
#
# Code. The paper links no analysis code. It names the tools (QuickNII 2.2, VisuAlign 0.8, ilastik
# 1.3.3, Nutil Quantifier 0.4.02, Excel) and says that the post-processing was done in spreadsheets
# shared with the derived datasets. No repository was read. No data file was opened. The titles and
# descriptions of the three datasets on the archive were read.
#
# Data the paper used, as it reports them.
# - ebrains-bt8x-fn9, mouse parvalbumin (PV). Four male PVCre X Rosa26eYFP mice, 6 months old,
#   horizontal sections of 30 um, every fourth section stained (n = 4 throughout).
# - ebrains-kr92-c33, rat PV. Four female Sprague-Dawley rats, 3 months old, horizontal sections of
#   40 um, every fourth section stained (n = 4). Rat 25205 is the one used for validation.
# - ebrains-tt2y-23n, mouse calbindin (CB). C57Bl6/J mice, 4 months old, coronal sections of 40 um,
#   every sixth section stained. The Methods list six mice (four female, two male), the Results give
#   n = 5, and the archive's description says four sets of sections.
# The primary datasets (the original TIFF images) are separate EBRAINS deposits. The derived ones
# hold, by the paper's Data and code availability, segmentations, atlas maps, NUT files, Nutil
# reports and the final results per region.
#
# Regions. Mouse regions are the paper's custom groups of the CCFv3-2017 (Figure 1, Table S1), under
# the abbreviations of Table S1. Rat regions are those of the Waxholm Space atlas, version 2 (WHSv2).
# Cerebellum (both stains) and the reticular thalamic nucleus (PV) are excluded, as in the paper.
#
# Shared method N (numbers and densities; Methods, Quantification of segmented objects and
# Post-processing of Nutil Quantifier results).
#   1. Objects per region and section from Nutil Quantifier, objects of at least 4 pixels, object
#      splitting off (Discussion, paragraph 4).
#   2. Sections with damage or poor staining corrected. With one side affected, the intact side is
#      doubled; with both affected, the mean of the neighbouring sections is used. Which sections
#      were corrected was decided by eye and is stated to be in the datasets' metadata.
#   3. Corrected counts summed over sections, per region and animal (n). N = n * T / (T + D), with T
#      the section thickness (30 um mouse PV, 40 um rat PV, 40 um mouse CB) and D the mean profile
#      diameter (11.3, 12.7 and 7.9 um), times the sampling factor (4, 4 and 6). N is bilateral.
#   4. Density = N / volume of the atlas region in mm3 (mouse volumes in Table S1; all volumes are
#      stated to be in the datasets' spreadsheets).
#   5. Mean and SEM over animals (Methods, Quantification and statistical analysis).
# The numbers are to be recomputed from the counts per section, not copied from the final results.
#
# Open in method N.
#   - The CB sample. The paper does not say which of the six mice is missing from n = 5. The readings
#     are (a) the five mice in the dataset's final results; (b) any five of the six, if six are held.
#     The number of animals found is reported.
#   - The SEM divisor. Taken as the sample standard deviation (n - 1) over the root of n, a standard
#     choice. It does not affect any mean.
#   - Results without the corrections of step 2 are a variant, not a reading.
#
# Shared method G (dorsoventral gradients; Methods, Spatial distribution analysis). For each region,
# section and animal, the Abercrombie-corrected count is divided by the region's area in the section
# (pixels times pixel scale) and by the section thickness. Sections are sorted by dorsoventral level
# and the density is averaged over animals per level. The paper colour-coded each region's row from its
# lowest to its highest value and inspected it "for cases of clear dorsoventral gradients". There was
# no test.
# Open in method G.
#   - What counts as a clear gradient. The readings are (a) a monotone trend, taken as a Spearman
#     correlation of the level averages with level, two-sided p < 0.05; (b) a difference between the
#     ends, taken as the mean density of the dorsal half of the levels against the ventral half, with
#     a difference of at least 10% of the larger counted as a gradient. Neither statistic nor limit is
#     in the paper. Both stand in for its inspection by eye, so an outcome rests on an assumption. The
#     colour-coded row is shown too.
#   - How levels are matched between animals. The readings are (a) by serial position of the section;
#     (b) by the section's dorsoventral position in the atlas (Figure 6 gives approximate Bregma levels).
#   - The Methods print the pixel scale as "8.6 pixels per um2". Whether it is that or um2 per pixel
#     changes every density by one factor and no gradient.
#
# Tolerances. For a mean the paper gives with an SEM, the tolerance is that SEM, the paper's stated
# spread. For other numbers it is 10% of the value. For a range, each bound is widened by 10%.
#
# The paper reports no statistical test, so no claim has a statistics field.
#
# Inconsistencies inside the paper, found by comparing its text with its own supplement.
#   - CB density of the midbrain trigeminal nucleus is 2209 +/- 863 in the text, 1585 +/- 289 in
#     Table S1. SEM for the primary somatosensory trunk region is 275 in the text, 181 in Table S1.
#   - The text gives "<500 PV in 10 out of 11 nuclei" and ">2000 CB in 8 out of 11" for "the thalamus
#     and hypothalamus". In Table S1 only the hypothalamus has 11 regions, and it gives both counts.
#   - CB counts of 905 and 961 in the anterior cingulate cortex differ by 6%, not the printed 16%.
#   - Unilateral totals of 14,836 and 15,535 for the rat medial entorhinal cortex do not follow from
#     3,400 and 3,560 profiles with the stated T, D and sampling factor (they give 10,323 and 10,809).
#
# Left out: the counts of ilastik annotations per researcher (a method detail), and comparisons with
# Tables S3 and S4, for which the Results state no finding. The abstract's "complementary patterns" is
# covered by the claims on PV against CB numbers.
'''
C=[]
def c(id,statement,source,quote,ds,exp=None,crit=None,**k):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if ds: d['datasets']=ds
    d.update({x:k[x] for x in('data','where','depends_on') if x in k})
    if exp: d['expected']=[dict(zip(('quantity','value','tolerance','unit'),e)) for e in exp]
    if crit: d['criterion']=crit
    C.append(d)
def dens(cell,L): return [(f'{cell} density, {n}',v,s,'per mm3') for n,v,s in L]
def num(cell,L): return [(f'{cell} total number, {n}',v,s,'neurons (bilateral)') for n,v,s in L]
def pct(L): return [(q,v,round(abs(v)*.1,2),'%') for q,v in L]
VAL='Reproduced when every expected value is within tolerance and the stated order holds; partially reproduced when the order holds and at least half of the values are within tolerance.'
PA='Results, Parvalbumin neuron densities across the mouse brain'
CA='Results, Calbindin neuron densities across the mouse brain'
DI='Results, Different patterns of parvalbumin and calbindin neuron numbers in the mouse brain'
HI='Results, Comparative analysis of parvalbumin neurons in the rat and mouse hippocampal region'
# --- PV mouse
c('fig2a-pv-densest-isocortex-retrohippocampal','In the mouse brain, PV neurons are most densely packed in the isocortex and in the retrohippocampal region.',PA+', paragraph 1; Figure 2A; Table S1',
 'Parvalbumin neurons were most densely packed in isocortical areas and in the retrohippocampal region.',[PV],None,
 'Densities by method N. Regions are grouped as in Table S1 into isocortex, olfactory areas, hippocampal region, retrohippocampal region, cortical subplate, striatum, pallidum, thalamus, hypothalamus, midbrain, pons and medulla. The paper does not say how a group is summarised. The readings are (a) the mean of the mean densities of its regions, as the bars of Figure 2A would be read; (b) the summed number over the summed volume of its regions. Reproduced when isocortex and retrohippocampal region rank first and second, in either order, under one reading.')
c('fig2a-pv-isocortex-extremes','Among isocortical areas, PV density is highest in the anteromedial visual area and lowest in the perirhinal area.',PA+', Isocortex; Table S1',
 'Among isocortical areas, the highest parvalbumin neuron density was seen in the anteromedial visual area (2376 ± 496), whereas the most sparse distribution was seen in the perirhinal area (666 ± 165).',[PV],
 dens('PV',[('anteromedial visual area (VISam)',2376,496),('perirhinal area (PERI)',666,165)]),
 'Mean densities by method N, over all isocortical regions of Table S1. The order is that VISam has the highest and PERI the lowest. '+VAL)
c('fig2a-pv-sensory-above-association','PV densities are slightly higher in auditory, visual and somatosensory areas than in gustatory, visceral and prefrontal areas.',PA+', Isocortex; Figure 2A; Table S1',
 'Auditory, visual, and somatosensory areas generally showed slightly higher densities than gustatory, visceral, and prefrontal areas.',[PV],None,
 'Mean densities by method N. Groups are those of Table S1, with somatosensory (SSp subregions and SSs), auditory (AUDd, AUDp, AUDpo, AUDv) and visual (VISal, VISam, VISl, VISp, VISpl, VISpm, VISli, VISpor) against gustatory and visceral (GU, VISC) and prefrontal (PL, ILA, ORB, AGA; the frontal pole is listed outside this group). How a group is summarised is open. The readings are (a) the mean over its regions; (b) summed number over summed volume. Reproduced when each of the three sensory groups exceeds both other groups under one reading.')
c('fig2a-pv-olfactory','Among olfactory areas, PV density is highest in the dorsal peduncular area and very low in the accessory olfactory bulb.',PA+', Olfactory areas; Table S1',
 'The dorsal peduncular area showed the highest density of the olfactory areas (1493 ± 394), in contrast to a very low density in the accessory olfactory bulb (100 ± 48).',[PV],
 dens('PV',[('dorsal peduncular area (DP)',1493,394),('accessory olfactory bulb (AOB)',100,48)]),
 'Mean densities by method N, over the olfactory regions of Table S1. The order is that DP has the highest density and exceeds AOB. '+VAL)
c('fig2a-pv-parasubiculum-highest','The parasubiculum has the highest PV density of all mouse brain regions.',PA+', Hippocampal formation; Table S1',
 'with the parasubiculum showing the highest parvalbumin neuron density of all mouse brain regions (2614 ± 269)',[PV],
 dens('PV',[('parasubiculum (PAR)',2614,269)]),
 'Mean densities by method N, over all regions of Table S1. The order is that PAR has the highest density. '+VAL)
c('fig2a-pv-posterior-amygdalar','Among cortical subplate regions, the posterior amygdalar nucleus stands out with a relatively high PV density.',PA+', Cortical subplate; Table S1',
 'The posterior amygdalar nucleus stood out among the cortical subplate regions with a relatively high density (1349 ± 499).',[PV],
 dens('PV',[('posterior amygdalar nucleus (PA)',1349,499)]),
 'Mean densities by method N, over the cortical subplate regions of Table S1 (CLA, EP, LA, BLA, BMA, PA). The order is that PA has the highest density. '+VAL)
c('fig2a-pv-striatum-pallidum','PV density is higher in the dorsal striatum (caudoputamen) than in the ventral striatum, and the medial region is the densest of the pallidum.',PA+', Cerebral nuclei; Table S1',
 'In the striatum, the dorsal (caudoputamen) part showed a higher density of parvalbumin neurons (577 ± 20) than the ventral (nucleus accumbens and fundus of striatum) region (327 ± 43). Among regions of the pallidum, the medial region showed the highest density (701 ± 238).',[PV],
 dens('PV',[('caudoputamen (CP)',577,20),('striatum ventral region (STRv)',327,43),('pallidum, medial region (PALm)',701,238)]),
 'Mean densities by method N. The order is CP above STRv, and PALm above GPe, GPi, PALv and BST. '+VAL)
c('fig2a-pv-thalamus-hypothalamus','In the thalamus, where PV densities are generally low, the ventral geniculate group is relatively dense; in the hypothalamus, the mammillary body is the densest region.',PA+', Thalamus and hypothalamus; Table S1',
 'The geniculate group of the ventral thalamus also showed a relatively high density (539 ± 225). The mammillary body showed the highest density among the hypothalamic regions (888 ± 172).',[PV],
 dens('PV',[('geniculate group, ventral thalamus (GENv)',539,225),('mammillary body (MBO)',888,172)]),
 'Mean densities by method N, with the reticular nucleus left out as in the paper. The order is that MBO is the highest hypothalamic region, and GENv the highest of the remaining thalamic regions ("relatively high" is taken from Table S1, where it ranks first). '+VAL)
c('fig2a-pv-midbrain','In the superior colliculus PV density is higher in the superficial, sensory related part than in the deeper, motor related layers; the inferior colliculus and pretectal region are also relatively dense.',PA+', Midbrain; Table S1',
 'In the superior colliculus, a higher density was seen in the superficial (sensory related) part (1768 ± 257) than in deeper (motor related) layers (704 ± 238). The inferior colliculus (1352 ± 320) and the pretectal region (663 ± 209) also showed relatively high densities compared with other midbrain regions.',[PV],
 dens('PV',[('superior colliculus, sensory related (SCs)',1768,257),('superior colliculus, motor related (SCm)',704,238),('inferior colliculus (IC)',1352,320),('pretectal region (PRT)',663,209)]),
 'Mean densities by method N. The order is SCs above SCm, and IC and PRT each above the median of the midbrain regions of Table S1 (the paper does not define "relatively high"; the median is a stand-in). '+VAL)
c('fig2a-pv-pons-medulla-sensory','In the pons and medulla, sensory related parts have higher PV densities than motor and behavioral state related parts.',PA+', Pons and medulla; Table S1',
 'sensory related parts showed higher densities than the motor and behavioral state related ones (pons, sensory related: 1324 ± 126; medulla, sensory related: 1690 ± 140)',[PV],
 dens('PV',[('pons, sensory related (P-sen)',1324,126),('medulla, sensory related (MY-sen)',1690,140)]),
 'Mean densities by method N. The order is P-sen above P-mot and P-sat, and MY-sen above MY-mot and MY-sat. '+VAL)
# --- CB
c('fig2b-cb-isocortex','CB density is especially high in the infralimbic area and much lower in the frontal pole.',CA+', Isocortex; Table S1',
 'Of the isocortical areas, the infralimbic area showed an especially high density (3506 ± 249), whereas the frontal pole showed a much more sparser distribution of calbindin neurons (532 ± 219).',[CB],
 dens('CB',[('infralimbic area (ILA)',3506,249),('frontal pole (FRP)',532,219)]),
 'Mean densities by method N. The order is that ILA has the highest density of the isocortical regions of Table S1 and exceeds FRP. '+VAL)
c('fig2b-cb-somatosensory','Within the primary somatosensory area, CB density is highest in the trunk region and lowest in the mouth region.',CA+', Isocortex; Table S1',
 'Within the primary somatosensory area, the trunk region showed the highest density (1582 ± 275), whereas the mouth region showed the lowest (782 ± 120).',[CB],
 dens('CB',[('primary somatosensory area, trunk (SSp-tr)',1582,181),('primary somatosensory area, mouth (SSp-m)',782,120)]),
 'Mean densities by method N, over the primary somatosensory regions of Table S1. The order is SSp-tr highest and SSp-m lowest. The SEM for SSp-tr is 275 in the text and 181 in Table S1; the smaller is the tolerance. In Table S1 the lower limb region (1578) is almost equal to the trunk, so the margin is reported. '+VAL)
c('fig2b-cb-retrosplenial','Among retrosplenial areas, CB density is lowest in the ventral part, higher in the dorsal part and highest in the lateral agranular part.',CA+', Isocortex; Table S1',
 'with the ventral part having a lower density (306 ± 55) than the dorsal part (803 ± 130). The lateral agranular part of the retrosplenial cortex showed a higher density than both of these (1512 ± 218).',[CB],
 dens('CB',[('retrosplenial area, ventral part (RSPv)',306,55),('retrosplenial area, dorsal part (RSPd)',803,130),('retrosplenial area, lateral agranular part (RSPagl)',1512,218)]),
 'Mean densities by method N. The order is RSPv below RSPd below RSPagl. '+VAL)
c('fig2b-cb-olfactory','Among olfactory areas, CB density is especially high in the dorsal peduncular area and very low in the accessory olfactory bulb.',CA+', Olfactory areas; Table S1',
 'Olfactory areas showed a relatively high density of calbindin neurons, with an especially high density seen in the dorsal peduncular area (3324 ± 156). The accessory olfactory bulb, however, showed a very sparse distribution of calbindin neurons (164 ± 48).',[CB],
 dens('CB',[('dorsal peduncular area (DP)',3324,156),('accessory olfactory bulb (AOB)',164,48)]),
 'Mean densities by method N, over the olfactory regions of Table S1. The order is DP highest and AOB lowest. '+VAL)
c('fig2b-cb-hippocampal','CB densities are low in the hippocampal region, where the dentate gyrus is the densest, and in the retrohippocampal region, except for the lateral entorhinal area and the hippocampo-amygdalar transition area.',CA+', Hippocampal formation; Table S1',
 'The hippocampal areas showed quite low calbindin neuron densities, with the dentate gyrus showing the highest density (876 ± 136). Retrohippocampal regions also generally showed low densities, except for the entorhinal area, lateral part with a moderate density (1659 ± 197), and the hippocampo-amygdalar transition area, which showed a relatively high calbindin neuron density (2519 ± 303).',[CB],
 dens('CB',[('dentate gyrus (DG)',876,136),('entorhinal area, lateral part (ENTl)',1659,197),('hippocampo-amygdalar transition area (HATA)',2519,303)]),
 'Mean densities by method N. The order is DG highest of the hippocampal region (CA1, CA2, CA3, DG, FC, IG), and HATA first and ENTl second of the retrohippocampal regions of Table S1. '+VAL)
c('fig2b-cb-cortical-subplate','In the cortical subplate, CB density is considerably higher in the posterior amygdalar nucleus than in any other region, and the lateral amygdalar nucleus is the exception with a lower density.',CA+', Cortical subplate; Table S1',
 'as did all amygdalar areas, except for the lateral amygdalar nucleus (986 ± 154). The density in the posterior amygdalar nucleus was considerably higher than all other subregions (5745 ± 589) of the cortical subplate.',[CB],
 dens('CB',[('posterior amygdalar nucleus (PA)',5745,589),('lateral amygdalar nucleus (LA)',986,154)]),
 'Mean densities by method N, over CLA, EP, LA, BLA, BMA and PA. The order is PA highest and LA lowest. The ratio of PA to the next region is reported. '+VAL)
c('fig3b-cb-caudoputamen-most-numerous','The caudoputamen has the highest total number of CB neurons of all brain regions, at a density not considerably above that of other regions; the olfactory tubercle is the sparse exception in the striatum.',CA+', Cerebral nuclei; Figure 3B; Table S1',
 'Striatal regions generally showed relatively high densities of calbindin neurons, except for the olfactory tubercle that was very sparsely populated (418 ± 48). The caudoputamen had the highest total number of calbindin neurons of all brain regions (48064 ± 7665), but due to the large size of this region, the density was not considerably higher than other regions (1847 ± 295).',[CB],
 num('CB',[('caudoputamen (CP)',48064,7665)])+dens('CB',[('caudoputamen (CP)',1847,295),('olfactory tubercle (OT)',418,48)]),
 'Numbers and densities by method N, over all regions of Table S1. The order is that CP has the highest total number, CP does not have the highest density, and OT has the lowest density of the striatal regions (CP, STRv, OT, LSX, sAMY). '+VAL)
c('fig2b-cb-pallidum','CB density is low in both segments of the globus pallidus and higher in the ventral and medial pallidum, especially the medial.',CA+', Cerebral nuclei; Table S1',
 'In the pallidum, quite low density was seen in the globus pallidus, both external (223 ± 24) and internal (57 ± 16) segments, whereas the ventral and medial regions of the pallidum showed a higher density, especially the latter (2492 ± 471).',[CB],
 dens('CB',[('globus pallidus, external segment (GPe)',223,24),('globus pallidus, internal segment (GPi)',57,16),('pallidum, medial region (PALm)',2492,471)]),
 'Mean densities by method N. The order is PALm above PALv, and PALv above both GPe and GPi. '+VAL)
c('fig2b-cb-thalamus-hypothalamus','CB densities are especially high in the subparafascicular nucleus and area of the thalamus and in the ventromedial and medial preoptic nuclei of the hypothalamus.',CA+', Thalamus and hypothalamus; Table S1',
 'In the thalamus, especially high densities were seen in the subparafascicular nucleus (2474 ± 474) and the subparafascicular area (4964 ± 1526) ... particularly the ventromedial hypothalamic nucleus (6298 ± 736) and medial preoptic nucleus (8003 ± 975).',[CB],
 dens('CB',[('subparafascicular nucleus (SPF)',2474,474),('subparafascicular area (SPA)',4964,1526),('ventromedial hypothalamic nucleus (VMH)',6298,736),('medial preoptic nucleus (MPN)',8003,975)]),
 'Mean densities by method N. The order is MPN first and VMH second of the hypothalamic regions, and SPF and SPA above the median of the thalamic regions of Table S1 ("especially high" is not defined; the median is a stand-in, and the paper does not say they rank first). '+VAL)
c('fig2b-cb-superior-colliculus','CB neurons are densely packed in the sensory related superior colliculus and sparse in the motor related part.',CA+', Midbrain; Table S1',
 'was densely packed with calbindin neurons (3345 ± 430). This was in contrast to a relatively sparse distribution in the motor-related superior colliculus (480 ± 148).',[CB],
 dens('CB',[('superior colliculus, sensory related (SCs)',3345,430),('superior colliculus, motor related (SCm)',480,148)]),
 'Mean densities by method N. The order is SCs above SCm. '+VAL)
c('fig2b-cb-midbrain-dense-areas','CB densities are low in most of the midbrain, but some areas stand out as dense, namely the midbrain trigeminal nucleus, ventral tegmental area, paranigral area, periaqueductal gray and midbrain raphe nuclei.',CA+', Midbrain; Table S1',
 'This included the midbrain trigeminal nucleus (2209 ± 863), ventral tegmental area (4339 ± 914), paranigral area (2951 ± 620), periaqueductal gray (1270 ± 262), and midbrain raphe nuclei (1872 ± 371).',[CB],
 dens('CB',[('midbrain trigeminal nucleus (MEV)',2209,863),('ventral tegmental area (VTA)',4339,914),('paranigral area (PN)',2951,620),('periaqueductal gray (PAG)',1270,262),('midbrain raphe nuclei (RAmb)',1872,371)]),
 'Mean densities by method N. The order is that each of the five exceeds every other midbrain region of Table S1 apart from SCs. For MEV the text gives 2209 (SEM 863) and Table S1 gives 1585 (SEM 289). The readings are (a) the text; (b) the table, and a value within the stated SEM of either counts as a match. Which one matches is reported. '+VAL)
# --- PV vs CB
SIDE='Mean bilateral numbers per region by method N, PV over its mice and CB over its mice, compared region by region. '
B=[PV,CB]
c('fig3-pv-exceeds-cb-isocortex-retrohippocampal','PV neurons generally outnumber CB neurons in isocortical and retrohippocampal areas.',DI+', paragraph 1; Figure 3; Table S1',
 'parvalbumin neurons generally outnumber calbindin neurons in isocortical and retrohippocampal areas',B,None,
 SIDE+'"Generally" is not defined. The readings are (a) more PV than CB in more than half of the regions of the group; (b) more PV than CB in the group\'s summed number. Reproduced when both groups satisfy one reading. The number of regions on each side is reported.')
c('fig3-cb-exceeds-pv-striatum-olfactory-subplate','CB neurons generally outnumber PV neurons in striatal, olfactory and cortical subplate areas.',DI+', paragraph 1; Figure 3; Table S1',
 'the striatal, olfactory, and cortical subplate areas generally had higher numbers of calbindin neurons',B,None,
 SIDE+'"Generally" is not defined. The readings are (a) more CB than PV in more than half of the regions of the group; (b) more CB than PV in the group\'s summed number. Reproduced when all three groups satisfy one reading. The number of regions on each side is reported.')
c('fig3-hypothalamus-sparse-pv-dense-cb','PV neurons are sparse (below 500 per mm3 in 10 of 11 nuclei) and CB neurons dense (above 2000 per mm3 in 8 of 11 nuclei) in the thalamus and hypothalamus.',DI+', paragraph 1; Figures 2 and 3; Table S1',
 'Striking differences were seen in the thalamus and hypothalamus, where parvalbumin neurons were sparse ... whereas calbindin neurons showed high numbers in most subregions',B,
 [('Nuclei with PV density below 500 per mm3, of 11',10,0,'nuclei'),('Nuclei with CB density above 2000 per mm3, of 11',8,0,'nuclei')],
 'Mean densities by method N against the two limits the sentence gives. The text does not say which 11 nuclei it means. The readings are (a) the 11 hypothalamic regions of Table S1 (PVZ, PVR, AHN, MBO, MPN, PM, PVH, VMH, PH, LZ, ME), the only one of the two groups with 11; (b) the thalamic regions, of which Table S1 has 13, or 12 with PV values; (c) both together. Only (a) can give the printed counts out of 11; the counts under (b) and (c) are reported. The tolerance is zero because these are counts of regions against fixed limits. Partially reproduced when either count is off by one.')
c('fig4-sensorimotor-pv-prefrontal-cb','Within the isocortex, PV neurons are relatively more abundant in somatosensory and motor areas, while the balance shifts to CB neurons in prelimbic, infralimbic, agranular insular, gustatory and visceral areas.',DI+', paragraph 2; Figure 4; Table S1',
 'parvalbumin neurons were relatively more abundant in isocortical areas, particularly in somatosensory and motor cortical areas. However, in prefrontal cortices, e.g. prelimbic (PL), infralimbic (ILA), and agranular insular (AGA) areas, the balance was shifted toward more calbindin neurons. Calbindin neurons were also more numerous in gustatory (GU) and visceral (VISC) cortices',B,None,
 SIDE+'Reproduced when PV exceeds CB in MOp, MOs, SSs and every SSp region, and CB exceeds PV in PL, ILA, AGA, GU and VISC. Partially reproduced when at least 12 of these 15 regions are on the stated side.')
c('fig4-hippocampal-pv-with-exceptions','PV neurons outnumber CB neurons in the hippocampal and retrohippocampal regions, except in the dentate gyrus, lateral entorhinal area and hippocampo-amygdalar transition area.',DI+', paragraph 2; Figure 4; Table S1',
 'Areas of the hippocampal and retrohippocampal regions also showed higher parvalbumin than calbindin neuron numbers, with the exceptions of the dentate gyrus (DG), lateral entorhinal area (ENTl), and hippocampo-amygdalar transition areas (HATA).',B,None,
 SIDE+'Over the 15 hippocampal and retrohippocampal regions of Table S1, reproduced when CB exceeds PV in DG, ENTl and HATA and PV exceeds CB in the other 12. Partially reproduced when at least 12 of 15, including the three exceptions, are on the stated side.')
c('fig4-pallidum','The globus pallidus has about equal (external segment) or more PV (internal segment) neurons, whereas the ventral and medial pallidum have more CB neurons.',DI+', paragraph 2; Figure 4; Table S1',
 'The dorsal pallidal regions had relatively equal (GPe) or higher parvalbumin numbers (GPi), whereas the ventral and medial pallidum showed higher numbers of calbindin neurons.',B,
 num('PV',[('GPe',337,220),('GPi',108,49)])+num('CB',[('GPe',350,38),('GPi',24,7)]),
 SIDE+'Expected values are from Table S1. Reproduced when the GPe means differ by less than the larger of their two SEMs ("relatively equal" is not defined; this is a stand-in), PV exceeds CB in GPi, CB exceeds PV in PALv and PALm, and the expected values are within tolerance. Partially reproduced when the comparisons hold and some values are outside.')
c('fig4-thalamus-hypothalamus-all-cb','Every nucleus of the thalamus and hypothalamus has more CB than PV neurons.',DI+', paragraph 2; Figure 4; Table S1',
 'All nuclei of the thalamus and hypothalamus showed a higher number of calbindin than parvalbumin neurons.',B,None,
 SIDE+'Over all thalamic and hypothalamic regions of Table S1, without the reticular nucleus, for which the paper reports no PV number. Reproduced when CB exceeds PV in every region; partially reproduced when one or two regions fail.')
c('fig4-midbrain-hindbrain-pv-with-exceptions','PV neurons are generally more abundant than CB neurons in the midbrain, pons and medulla, except in seven midbrain regions with more CB neurons.',DI+', paragraph 2; Figure 4; Table S1',
 'In the midbrain, pons, and medulla, parvalbumin neurons were generally more abundant than calbindin neurons. However, the pedunculopontine nucleus (PPN), sensory superior colliculus (SCs), paranigral area (PN), ventral tegmental area (VTA), midbrain trigeminal nucleus (MEV), periaqueductal gray (PAG), and raphe nuclei (RAmb) stood out with high calbindin neuron numbers relative to parvalbumin neurons.',B,None,
 SIDE+'Over the midbrain, pons and medulla regions of Table S1. Reproduced when CB exceeds PV in the seven named regions and PV exceeds CB in more than half of the others ("generally"). Partially reproduced when five or six of the seven hold.')
c('fig3-inferior-colliculus-parabigeminal','In the midbrain, the excess of PV over CB neurons is most notable in the inferior colliculus and parabigeminal nucleus.',DI+', paragraph 1; Figure 3; Table S1',
 'In midbrain areas, and most notably in the inferior colliculus and parabigeminal nucleus, the number of parvalbumin neurons exceeded that of calbindin neurons.',B,
 num('PV',[('inferior colliculus (IC)',6011,1424),('parabigeminal nucleus (PBG)',26,11)])+num('CB',[('inferior colliculus (IC)',450,65),('parabigeminal nucleus (PBG)',3,2)]),
 SIDE+'Expected values are from Table S1. "Most notably" is read as the ratio of PV to CB numbers. The order is that IC and PBG have the two highest ratios of the midbrain regions. '+VAL)
# --- rat / mouse hippocampal
MAP='Mouse regions are grouped to WHSv2 regions as in the Methods, Comparative analysis of parvalbumin neurons (Sub = SUB + ProS; PrS = PRE + POST; PaS = PAR; PER35 = PERI; PER36 = ECT; POR = VISpor + VISpl; MEC = ENTm; LEC = ENTl), with numbers and volumes summed before the density is taken. '
RR='The rat regions are CA1, CA2, CA3, DG, FC, Sub, PrS, PaS, MEC (named entorhinal cortex in the files), LEC, PER35, PER36 and POR. '
c('fig5c-rat-pv-numbers','In the rat hippocampal regions, the total number of PV neurons is highest in the medial entorhinal cortex, followed by CA1, presubiculum and subiculum.',HI+', paragraph 2 (Quantitative estimates); Figure 5C',
 'the total number of parvalbumin neurons was highest in the medial entorhinal cortex (MEC; 20348 ± 4279), followed by cornu ammonis 1 (CA1; 18397 ± 1173), presubiculum (PrS; 15720 ± 1249), and subiculum (Sub; 13,804 ± 973)',[RAT],
 num('Rat PV',[('MEC',20348,4279),('CA1',18397,1173),('PrS',15720,1249),('Sub',13804,973)]),
 'Numbers by method N. '+RR+'The order is MEC, CA1, PrS, Sub as the first four. '+VAL)
c('fig5d-rat-pv-densities','In the rat hippocampal regions, PV density is highest in the presubiculum and parasubiculum and lowest in the lateral entorhinal cortex and dentate gyrus.',HI+', paragraph 2 (Quantitative estimates); Figure 5D',
 'The highest density of parvalbumin neurons was seen in the PrS (1690 ± 134) and the parasubiculum (PaS; 1185 ± 125). The lateral entorhinal cortex (LEC) and dentate gyrus (DG) showed the lowest density of all subregions (LEC: 288 ± 62; DG: 231 ± 10).',[RAT],
 dens('Rat PV',[('PrS',1690,134),('PaS',1185,125),('LEC',288,62),('DG',231,10)]),
 'Densities by method N, with WHSv2 volumes. '+RR+'The order is PrS then PaS highest, and LEC then DG lowest. '+VAL)
c('fig5c-mouse-pv-numbers','In the mouse hippocampal regions, as in the rat, the medial entorhinal cortex has the most PV neurons, followed by CA1 and subiculum.',HI+', paragraph 2 (Quantitative estimates); Figure 5C',
 'As in the rat, the mouse MEC had the highest number of parvalbumin neurons of all the hippocampal regions (8384 ± 940), followed by the CA1 (6631 ± 1221) and Sub (5898 ± 544).',[PV],
 num('Mouse PV',[('MEC',8384,940),('CA1',6631,1221),('Sub',5898,544)]),
 'Numbers by method N. '+MAP+'The order is MEC, CA1, Sub as the first three of the 13 regions. '+VAL)
c('fig5d-mouse-pv-densities','In the mouse hippocampal regions, PV density is highest in the parasubiculum and presubiculum and lowest in the lateral entorhinal cortex and dentate gyrus.',HI+', paragraph 2 (Quantitative estimates); Figure 5D',
 'was highest in the PaS (2614 ± 269) and PrS (2306 ± 346). The least dense parvalbumin neuron population was seen in the LEC (607 ± 75) and DG (178 ± 56).',[PV],
 dens('Mouse PV',[('PaS',2614,269),('PrS',2306,346),('LEC',607,75),('DG',178,56)]),
 'Densities by method N. '+MAP+'The order is PaS then PrS highest, and LEC then DG lowest of the 13 regions. '+VAL)
X=[PV,RAT]
c('fig5c-rat-numbers-above-mouse','The number of PV neurons is higher in the rat than in the mouse in every hippocampal region.',HI+', paragraph 3; Figure 5C',
 'the estimated number of parvalbumin neurons was higher across all hippocampal regions of the rat brain as compared with the mouse',X,None,
 'Mean bilateral numbers by method N. '+MAP+'Reproduced when the rat mean exceeds the mouse mean in all 13 regions; partially reproduced when one or two fail.')
c('fig5d-hippocampal-formation-density-difference','Within the hippocampal formation, PV density in rats is 11% to 35% lower than in mice in CA1 to CA3, 30% higher in the dentate gyrus and 25% lower in the fasciola cinereum.',HI+', paragraph 3; Figure 5D',
 'compared with mice, rats showed 11%–35% lower density in regions of Ammon\'s horn (CA1-3), 30% higher density in the DG, and 25% lower in the fasciola cinereum (FC)',X,
 pct([('Rat minus mouse PV density over mouse, DG',30),('Rat minus mouse PV density over mouse, FC',-25)]),
 'Mean densities by method N. '+MAP+'The difference is (rat - mouse) / mouse, the form "compared with mice" implies and the one that gives 30% for the printed DG densities (231 and 178). Reproduced when DG and FC are within tolerance and the reductions in CA1, CA2 and CA3 all lie in 9.9% to 38.5% (the printed range widened by 10% of each bound). Partially reproduced when all five differences have the stated sign.')
c('fig5d-parahippocampal-density-difference','Species differences in PV density are larger in the parahippocampal region, with rats 46% to 55% lower than mice in the parasubiculum, postrhinal cortex and entorhinal cortices.',HI+', paragraph 3; Figure 5D',
 'Larger differences were seen in the parahippocampal regions, particularly in the PaS, the POR, and the entorhinal cortices, with rats having 46%–55% lower density as compared with the mice.',X,None,
 'Mean densities by method N, difference as (rat - mouse) / mouse. '+MAP+'Reproduced when the reductions in PaS, POR, MEC and LEC all lie in 41.4% to 60.5% (the printed range widened by 10% of each bound) and their mean exceeds the mean reduction in CA1 to CA3. Partially reproduced when all four are lower in the rat and two or three lie in the range.')
c('fig5d-hippocampal-formation-order-retained','The relative PV density among regions of the hippocampal formation is the same in both species, highest in the subiculum, then similar across CA1 to CA3, and lowest in the dentate gyrus.',HI+', paragraph 4; Figure 5D',
 'The relative density among regions in the hippocampal formation (including in CA1-3, DG, Sub, and the FC) was retained across species, with the highest density seen in Sub, followed by relatively similar densities in CA1-3, and noticeably lower density in the DG.',X,None,
 'Mean densities by method N. '+MAP+'Reproduced when, in each species, Sub is above CA1, CA2, CA3 and FC, and DG is below all of them. The sentence names FC but gives it no place, so its rank in each species is reported and not judged beyond that. The spread of CA1 to CA3 (largest over smallest) and the Spearman correlation of the six densities between species are reported. Partially reproduced when the order holds in one species.')
c('fig5d-parahippocampal-order-retained','In both species the presubiculum and parasubiculum have the highest PV densities of all hippocampal regions, followed by the medial entorhinal cortex, perirhinal areas and postrhinal cortex.',HI+', paragraph 4; Figure 5D',
 'The same was true for the parahippocampal regions, where the PrS and PaS regions showed the highest density of parvalbumin neurons of all hippocampal regions, followed by the MEC, perirhinal areas, and POR.',X,None,
 'Mean densities by method N. '+MAP+'The sentence can be read as (a) a strict order, PrS and PaS, then MEC, then PER35 and PER36, then POR; (b) PrS and PaS first, with the other named regions below them in no stated order among themselves and LEC lowest. Reproduced when, under one reading, both species agree with it. Partially reproduced when PrS and PaS are the two densest of all 13 regions in only one species.')
GQ=HI+', paragraph 5 (Distribution of parvalbumin); Figure 6'
c('fig6-rat-dorsoventral-decrease','In the rat, PV density decreases from dorsal to ventral in the postrhinal, medial entorhinal and lateral entorhinal cortices and in the parasubiculum.',GQ+'A',
 'indicated that the density of parvalbumin neurons decreases from dorsal to ventral levels in the POR, MEC, LEC, and PaS of the rat',[RAT],None,
 'Method G, with its open details and readings. Reproduced when all four regions show a decrease from dorsal to ventral; partially reproduced for two or three. When the readings of method G differ, each is shown and the outcome is marked as resting on an assumption. The panel letter for the rat is inferred from the order of the legend.')
c('fig6-rat-no-gradient-prs-per','In the rat there is no clear dorsoventral PV density gradient in the presubiculum or the perirhinal areas.',GQ+'A',
 'We did not observe clear dorsoventral density gradients in the rat PrS or in the PER regions.',[RAT],None,
 'A claim of absence that the paper judged by eye, with no test or threshold. Method G for PrS, PER35 and PER36. As the paper has no test, the Spearman test of reading (a) of method G stands in for it and decides. Reproduced when none of the three regions has p < 0.05, not reproduced when any does. The correlation and the dorsal to ventral ratio are reported for each. The outcome rests on this assumption.')
c('fig6-mouse-dorsoventral-decrease','In the mouse, PV density decreases from dorsal to ventral in the medial and lateral entorhinal cortices, with a similar tendency in perirhinal area 35.',GQ+'B',
 'In the mouse parahippocampal areas, the distribution of parvalbumin neurons decreased in the MEC and LEC, and a similar tendency was seen in perirhinal area 35 (PER35).',[PV],None,
 'Method G. '+MAP+'Reproduced when MEC and LEC show a decrease and PER35 has a lower density in its ventral half than in its dorsal half (a "tendency", so no test is asked of it). Partially reproduced when MEC and LEC hold and PER35 does not, or when one of MEC and LEC holds.')
c('fig6-mouse-no-gradient-pas','In the mouse there is no dorsoventral PV density gradient in the parasubiculum, nor a clear one in the presubiculum and perirhinal area 36.',GQ+'B',
 'No gradient was seen in the mouse PaS ... In remaining areas, no clear gradients were observed',[PV],None,
 'A claim of absence that the paper judged by eye, with no test or threshold. Method G for PaS, PrS and PER36 (the areas of Figure 6 not named elsewhere for the mouse). '+MAP+'The Spearman test of reading (a) of method G stands in for the inspection and decides. Reproduced when none of the three has p < 0.05, not reproduced when any does. The correlation and the dorsal to ventral ratio are reported for each. The outcome rests on this assumption.')
c('fig6-mouse-por-increase','In the mouse postrhinal cortex PV density increases from dorsal to ventral, and this gradient disappears when the posterolateral visual area is left out.',GQ+'B',
 'a dorsoventral increase in parvalbumin neuron density was observed in the mouse POR. However, this gradient was not seen when excluding the posterolateral visual area',[PV],None,
 'Method G for POR = VISpor + VISpl, and again for VISpor alone. Reproduced when the first shows an increase from dorsal to ventral and the second does not. For the second part, an absence, the Spearman test of reading (a) of method G stands in for the paper\'s inspection. Partially reproduced when only the increase holds.')
# --- comparison
KI='Results, Comparison of findings to earlier published data'
KD='The Kim et al. (2017) densities (their published tables, male mice only, n = 5; Methods, Comparison of findings with previous reports) are outside data to be pinned by the author, mapped to the custom regions of Table S1. The paper does not print the mapping; regions with the same name in both are used, and the list is given. '
c('fig7-pv-lower-than-kim','The PV densities are generally lower than those of Kim et al. (2017), by on average 57% in isocortical areas, 41% in olfactory areas, 38% in hippocampal regions, 35% in the cortical subplate and 21% in the striatum.',KI+'; Figure 7A to 7C',
 'our parvalbumin density estimates are generally lower than the ones provided by Kim et al. (2017) . Differences between our estimates and those provided by Kim et al. (2017) were on average 57% in isocortical areas, 41% in olfactory areas, 38% in hippocampal regions, 35% in the cortical subplate, and 21% in the striatum.',[PV],
 pct([('Mean difference from Kim et al., isocortical areas',57),('Mean difference from Kim et al., olfactory areas',41),('Mean difference from Kim et al., hippocampal regions',38),('Mean difference from Kim et al., cortical subplate',35),('Mean difference from Kim et al., striatum',21)]),
 'Densities by method N. '+KD+'The base of the percentage is not stated. The readings are (a) (Kim - this study) / Kim; (b) (Kim - this study) / this study; (c) the difference over the mean of the two. For each, the average is taken (i) over the regions of the group, signed; (ii) over the regions, absolute; (iii) from the group\'s mean densities. "Hippocampal regions" can be the hippocampal formation or the hippocampal region alone. Reproduced when, under one reading, the five values are within tolerance and this study is lower in more than half of all regions compared. Partially reproduced when only the last part holds, or at least three values match.',data='with_inputs')
c('fig7-similar-trends-to-kim','Despite the difference in level, the relative PV densities across regions follow similar trends in this study and in Kim et al. (2017).',KI+'; Figure 7A and 7B; Discussion, paragraph 6',
 'Still, many similar trends in the relative densities across regions can be seen in the datasets.',[PV],None,
 'Densities by method N. '+KD+'The paper shows the similarity by the two bar charts and names no measure. The readings are (a) a Spearman correlation of the two studies\' mean densities over all regions compared; (b) the same over the means of the major groups (isocortex, olfactory, hippocampal, cortical subplate, striatum, pallidum, thalamus, hypothalamus, midbrain, pons, medulla). Reproduced when the correlation is positive with p < 0.05 under both. The measure and limit are stand-ins, and the outcome rests on them.',data='with_inputs')
c('fig7-literature-comparison','Of 32 PV density estimates from 17 earlier studies, 19 agree relatively well with this study and 13 are considerably higher.',KI+'; Figure 7; Table S2',
 'Thirty-two estimates of parvalbumin densities were compared with our findings. The majority of these (19 of 32 estimates), mainly from hippocampal and striatal brain regions, were relatively well aligned with our density estimates, whereas the remaining ones (13 of 32 estimates) were considerably higher than the here reported estimates.',[PV],
 [('Estimates relatively well aligned, of 32',19,1.9,'estimates'),('Estimates considerably higher, of 32',13,1.3,'estimates')],
 'Densities by method N against the literature densities printed in Table S2, each for the closest region. Table S2 has 39 rows and includes two studies (Sanchez-Mejias et al. and Trujillo-Estrada et al.) that are not among the 17 of the Figure 7 legend; the paper does not say which 32 rows were plotted. The rows of the 17 studies are the closest reading, and the number they give is reported. The limit between "relatively well aligned" and "considerably higher" is not stated and decides the counts. No reading of it is given by the text, so the ratio and difference of every estimate are shown, with the count at each limit. Reproduced when a single limit on the difference (the measure of Figure 7C) or on the ratio separates 19 from 13 with most of the 19 in hippocampal and striatal regions; the limit found is reported, and the outcome rests on it.',data='with_inputs')
# --- validity
VP='Results, Validity of QUINT results, Parvalbumin-stained material'
VC='Results, Validity of QUINT results, Calbindin-stained material'
VN='The QUINT counts are those of the ilastik segmentation before erroneous objects were removed by hand (that step was added for the main analysis), so counts from the final segmentations may be lower. '
def cnt(L): return [(q,v,round(v*.1,1),'neurons') for q,v in L]
c('validity-pv-one-section','In one hemisphere of one PV section, QUINT counts exceed manual counts by 9% in the neocortex, 3% in the hippocampal and parahippocampal regions and 15% in the striatal and pallidal regions.',VP+', paragraph 1',
 'QUINT gave 9% higher counts in the neocortex (manual count = 2,175; QUINT count = 2379), 3% higher counts in the hippocampal and parahippocampal regions (manual count = 540, QUINT count = 555), and 15% higher counts in striatal and pallidal regions (manual count = 295, QUINT count = 340)',[RAT],
 cnt([('Manual count, neocortex',2175),('QUINT count, neocortex',2379),('Manual count, hippocampal and parahippocampal',540),('QUINT count, hippocampal and parahippocampal',555),('Manual count, striatal and pallidal',295),('QUINT count, striatal and pallidal',340)]),
 'Rat 25205, section s028, one hemisphere (Methods, Validity of segmentations). Both sets of marks are counted per region with Nutil on the same atlas map. '+VN+'The hemisphere is not named; the readings are left and right. Reproduced when the counts are within tolerance and QUINT exceeds manual in all three groups, under one reading. The percentages, (QUINT - manual) / manual, are reported.')
c('validity-pv-mec-total','Over 23 sections of the rat medial entorhinal cortex QUINT gives a 5% higher total count than manual counting, and unilateral total estimates of 15,535 against 14,836.',VP+', paragraph 2',
 'QUINT provided a 5% higher total number of parvalbumin-positive neurons counted (manual count = 3,400; QUINT count = 3,560). Using Abercrombie\'s formula to correct for double-counting and multiplying by the section interval, the total number estimates in the unilateral medial entorhinal cortex were 14,836 using manual counts and 15,535 using QUINT counts.',[RAT],
 cnt([('Manual count, MEC, 23 sections',3400),('QUINT count, MEC, 23 sections',3560),('Unilateral total from manual counts',14836),('Unilateral total from QUINT counts',15535)]),
 'Rat 25205, sections s019 to s044 (Methods, Validity of segmentations; Figure S1 shows the 23 used), WHSv2 entorhinal cortex on one side. '+VN+'Totals by Abercrombie\'s formula times the section interval. With the stated rat values (T = 40 um, D = 12.7 um, interval 4) the printed counts give 10,323 and 10,809, not the printed totals. The Methods values are the main result. The printed totals imply a factor of 4.36 per profile, and any other combination of the paper\'s stated values that gives it is shown as a variant. Reproduced when all four values are within tolerance; partially reproduced when the two counts are and QUINT exceeds manual.')
c('figs1-pv-mec-per-section','Per section of the medial entorhinal cortex, QUINT and manual counts differ by 5.5% on average (0% to 16%), and QUINT is higher in 21 of 23 sections.',VP+', paragraph 3; Figure S1',
 'we found the difference between QUINT counts and manual counts to be on average 5.5% (ranging from 0%–16% difference) between the two approaches. QUINT counts were generally higher than manual counts (in 21 of 23 sections)',[RAT],
 [('Mean difference between QUINT and manual counts per section',5.5,0.55,'%'),('Largest difference in a section',16,1.6,'%'),('Sections with QUINT count above manual, of 23',21,2.1,'sections')],
 'Sections and counts as in validity-pv-mec-total. The form of the percentage is not stated. The readings are (a) absolute difference over the manual count; (b) over the QUINT count; (c) over their mean; each as absolute or signed. Reproduced when all three values are within tolerance under one reading.',depends_on=['validity-pv-mec-total'])
c('figs1-pv-training-sections-no-effect','The difference between QUINT and manual counts does not depend on whether a section was used to train the classifier (5% in training sections, 6% in the others).',VP+', paragraph 3',
 'the degree of difference was not associated with whether or not sections were used to train the ilastik segmentation algorithm (on average 5% difference in training sections and 6% difference in non-included sections)',[RAT],
 pct([('Mean difference, training sections',5),('Mean difference, other sections',6)]),
 'Per-section differences as in figs1-pv-mec-per-section, with the same readings. Training sections are every fifth image from s003 to s053 (Methods, Documentation for segmentation, Training images). A claim of absence for which the paper gives two means and no test. Reproduced when both means, rounded to a whole percent as printed, are within one point of 5 and 6. The difference between the means is reported.',depends_on=['figs1-pv-mec-per-section'])
c('validity-cb-one-section','In one hemisphere of one CB section, QUINT counts are 10% higher than manual counts in cortical and in striatal and pallidal regions, 2% lower in the hypothalamus and 44% higher in olfactory regions.',VC,
 'QUINT counts were 10% higher in cortical regions (manual count = 654, QUINT count = 719) as well as in striatal and pallidal regions (manual count = 1,371, QUINT count = 1,513), whereas 2% lower in the hypothalamus (manual count = 98, QUINT count = 96). In olfactory regions, QUINT counts were 44% higher than the manual counts (manual count = 63, QUINT count = 91).',[CB],
 cnt([('Manual count, cortical',654),('QUINT count, cortical',719),('Manual count, striatal and pallidal',1371),('QUINT count, striatal and pallidal',1513),('Manual count, hypothalamus',98),('QUINT count, hypothalamus',96),('Manual count, olfactory',63),('QUINT count, olfactory',91)]),
 'Mouse 10, section s151, one hemisphere (Methods, Validity of segmentations). '+VN+'The hemisphere is not named; the readings are left and right. Reproduced when the counts are within tolerance and QUINT exceeds manual in the cortical, striatal and pallidal, and olfactory groups, with the largest percentage in the olfactory group, under one reading. The percentages, (QUINT - manual) / manual, are reported.')
c('validity-cb-anterior-cingulate','In the anterior cingulate cortex, QUINT counts of CB neurons are higher than manual counts (961 against 905), a difference the paper prints as 16%.',VC,
 'We finally compared QUINT and manual counts of calbindin neurons in the anterior cingulate cortex and found that QUINT counts were 16% higher than manual counts (manual count = 905, QUINT count = 961).',[CB],
 cnt([('Manual count, anterior cingulate cortex',905),('QUINT count, anterior cingulate cortex',961)]),
 'Mouse 10, sections s103 to s175, anterior cingulate area (ACAd and ACAv; Methods, Validity of segmentations). '+VN+'The printed counts differ by 6%, so the 16% and the counts cannot both be right. The readings are (a) the counts are right; (b) the 16% is right and one count is misprinted. Reproduced when both counts are within tolerance and QUINT exceeds manual, or when the difference is 14.4% to 17.6% and one of the counts is within tolerance. Which reading matches is reported.')
# --- reliability
W='Data S1 of the article (supp-mmc2.xlsx, PMC7770605, doi:10.1016/j.isci.2020.101906), object counts per WHSv2 region for each segmentation of rat 25205'
RN='Counts per major brain region from Data S1, with the regions of its sheet of definitions. '
c('figs2-intrarater-reliability','Three segmentations of the same rat by one researcher differ little, from 0.2% to 3% in the neocortex and hippocampal areas to 14% in the substantia nigra.','Results, Reliability of QUINT results, Intrarater reliability; Figure S2; Data S1',
 'Variability was very low in the hippocampus and parahippocampal areas (1%–3% difference) and neocortex (0.2%–2% difference); relatively low in the striatum (3%–10% difference), globus pallidus (1%–8% difference), and hypothalamus (10%–11% difference); and slightly higher in the substantia nigra (8–14% difference) and basal forebrain (3–13% difference).',None,None,
 RN+'Counts at T1, T2 and T3. The paper does not define the difference. The readings are (a) T2 and T3 each against T1; (b) all three pairs, over the earlier count of the pair. The hippocampus and parahippocampal areas can be (i) two regions, as in Data S1, or (ii) one summed region. Reproduced when, under one reading, the smallest and largest absolute difference, rounded as printed, equal the printed bounds within 10% of each bound or one unit of the last printed digit for all seven groups. Partially reproduced when at least five groups match.',data='elsewhere',where=W)
c('figs3-interrater-reliability','Five researchers given the same material and instructions differ from the original segmentation by 8% to 29% across major brain regions.','Results, Reliability of QUINT results, Interrater reliability, paragraph 1; Figure S3; Data S1',
 'Interrater reliability for these regions ranged from 8%–29% for the different researchers',None,
 pct([('Smallest difference among the researchers',8),('Largest difference among the researchers',29)]),
 RN+'Counts of R1 to R6, where R1 made the original segmentation and R2 to R6 are the five other researchers (Methods, Reliability of segmentations; the legend of Figure S3 names only R2 to R5). The measure is not defined. The readings are (a) for each researcher, the mean over regions of the absolute difference from R1 over R1, and the range over researchers; (b) for each region, the mean over researchers of the same, and the range over regions; (c) for each region, the coefficient of variation over all segmentations, and the range over regions. Regions are the 14 of the summary in Data S1, or the 12 plotted in Figures S2 and S3. Reproduced when both ends are within tolerance under one reading.',data='elsewhere',where=W)
c('figs3-interrater-consistent-direction','Each researcher\'s segmentation consistently over- or underestimates the number of objects relative to the original, except for two regions from one researcher.','Results, Reliability of QUINT results, Interrater reliability, paragraph 2; Figure S3; Data S1',
 'The segmentations generated by each researcher either consistently over- or underestimated the number of objects relative to the original segmentations that were used to produce the instructions, with the exception of two regions from one of the researchers.',None,
 [('Regions against the researcher\'s usual direction',2,0,'regions')],
 RN+'The sign of each researcher\'s count (R2 to R6) minus that of R1, per region. Reproduced when four researchers have one sign in every region and the fifth has exactly two regions of the opposite sign. The tolerance is zero because it is a count of signs.',data='elsewhere',where=W)

def fix(o):
    if isinstance(o,dict): return {k:fix(v) for k,v in o.items()}
    if isinstance(o,list): return [fix(v) for v in o]
    if isinstance(o,float) and o==int(o): return int(o)
    return o
body=yaml.safe_dump(fix({'schema_version':2,'paper':'doi:10.1016/j.isci.2020.101906','claims':C}),sort_keys=False,allow_unicode=True,width=98)
open('claims/bjerke-2021.yaml','w').write(HEAD+body)
print(len(C),sum('quote' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
E
python $TMPDIR/gen.py && python tools/claims_check.py claims/bjerke-2021.yaml paper/*.txt; grep -niE "rather|—" claims/bjerke-2021.yaml; git status --short | head; sed -n 105,150p claims/bjerke-2021.yaml
sed -n '/Supplemental Table 2/,/Supplemental Table 3/p' $TMPDIR/s.txt | grep -nE "^(Sanchez|Trujillo|129/Sv|C57BL|Other)" | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent**

The file validates and every quote is found. One last check: whether any repo rule requires `datasets` on claims marked `elsewhere`.

**Agent calls Bash**

```bash
grep -rn "elsewhere" tools/*.py | grep -i dataset | head; grep -rn "datasets" tools/*.py | grep -i claim | head -12
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/bjerke-2021.yaml'))['claims']
from collections import Counter
print(Counter((tuple(c.get('datasets',[])),c.get('data','dataset')) for c in d))
E
```

```
tools/build_site.py:770:    ("elsewhere"), and the registry's checks that the dataset is the paper's data ("link"), which are
tools/build_site.py:3882:    "with_labels": "The test uses the dataset with names for its own codes taken from elsewhere. It counts as the "
tools/build_site.py:3885:    "elsewhere": "The test uses data the paper deposited in another archive, which the dataset does not hold. It "
tools/build_site.py:5564:    links = "".join(f"<p>{report_link(data, k, root)}</p>" for k in elsewhere[:DATASET_LINKS])
tools/build_site.py:5565:    if len(elsewhere) > DATASET_LINKS:
tools/build_site.py:6351:            # For a page elsewhere about the dataset (docs/badges.md); null when there is nothing to show.
tools/entry.py:311:                report.error(where, "claims take names for the dataset's codes from elsewhere (`with_labels`), so "
tools/agent_run.py:114:        reader = (f" The paper's data are in {len(usable)} datasets ({folders}): give each claim `datasets:`, the "
tools/agent_run.py:117:        several = (f" The paper's data are in {len(usable)} datasets: use every one of them that a claim needs, "
tools/agent_run.py:118:                   f"as each claim's `datasets` says.")
tools/agent_run.py:277:                    f"for the paper, `{details['claims']}`, across all its datasets, from the full text; reuse those "
tools/build_site.py:27:    api/datasets/<archive>/<id>.json  one dataset's results and claims, for other sites
tools/build_site.py:292:    """A kind of record (claims, questions) with the datasets each is about: a paper's own file,
tools/build_site.py:1262:    return {"papers": paper_rows(data), "datasets": dandisets, "claims": claims, "findings": findings,
tools/build_site.py:1518:    papers' claims summed, and the datasets they are a contributor of."""
tools/build_site.py:1624:    dataset's badge counts them (claims on the datasets, reproduced in full, in current attempts an independent
tools/build_site.py:1745:    counts them (claims 
[... 3 more lines not kept]
```

**Agent**

I wrote `claims/bjerke-2021.yaml` with 56 claims. The checker validates it and finds every quote (0 problems).

**Text read**
- I read the article as served by PubMed Central (PMC7770605), Document S1 (Transparent Methods, Figures S1 to S4, Tables S1 to S4) and Data S1 (reliability counts).
- The paper links no analysis code; it names tools and says the post-processing spreadsheets are in the datasets.
- I read only the titles and archive descriptions of the three datasets and opened no data files.

**Claims**

| | Count |
|---|---|
| Claims with a quote | 56 |
| Claims with a criterion | 56 |
| Claims with expected values | 37 |
| Claims with statistics | 0 (the paper reports no test) |

| Data the claim uses | Claims |
|---|---|
| Mouse parvalbumin (BT8X-FN9) alone | 18 (3 also need outside data) |
| Mouse calbindin (TT2Y-23N) alone | 13 |
| Rat parvalbumin (KR92-C33) alone | 8 |
| Mouse parvalbumin and mouse calbindin | 9 |
| Mouse and rat parvalbumin | 5 |
| Data S1 only (`data: elsewhere`, no `datasets`) | 3 |

**Details the paper leaves open, with the readings named**
- **Calbindin sample:** the Methods list six mice, the Results give n = 5, and the archive says four sets. Readings are the five in the final results, or any five of six.
- **Clear dorsoventral gradient:** the paper judged this by eye. Readings are a Spearman trend, or the dorsal half against the ventral half. Levels are matched by section order or by atlas position. The two absence claims rest on the Spearman stand-in.
- **"Generally" and group summaries:** a majority of regions or summed numbers; the mean of regional densities or pooled number over volume.
- **Percentage differences** (Kim et al., per-section validation, reliability): the base is not stated, so the possible bases and averages are listed.
- **Literature comparison (19 of 32):** neither the "well aligned" limit nor the 32 rows used are given. Table S2 has 39 rows. The outcome rests on the limit found.
- **Stand-in limits:** "relatively high", "especially high" and "relatively equal" are undefined, and each criterion says so.
- **Validation hemisphere:** not named, so left and right are both readings.

**Inconsistencies inside the paper, recorded in the file**
- Calbindin density in the midbrain trigeminal nucleus is 2209 in the text and 1585 in Table S1.
- The standard error for the somatosensory trunk region is 275 in the text and 181 in Table S1.
- The "10 of 11" and "8 of 11" nuclei counts fit the hypothalamus alone, not the thalamus and hypothalamus together.
- Cingulate counts of 905 and 961 differ by 6%, not the printed 16%.
- The entorhinal totals of 14,836 and 15,535 do not follow from the stated parameters, which give 10,323 and 10,809.

**Missing**
- Main figures were supplied as legends only; no claim takes a value from one.
- The Kim et al. (2017) tables and the paper's region mapping to them are not supplied. Two claims need them, and the author must pin them.
- The archive descriptions do not mention the manual counts that the six validation claims need.

## End of run

19 turns, 6 minutes, $2.04 at API prices, result: success.
