# buffolo-2021 · claims · run 52051850171

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt; ls CLAUDE.md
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
awk '/^## Reader/{p=1} /^## Author/{p=0} p' docs/protocol.md | head -c 28000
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
ls -la paper claims; ls tools schemas papers | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat schemas/claims.schema.json; cat papers/datasets/buffolo-2021.yaml; grep -rn "17805854" --include=*.yaml --include=*.md --include=*.json . | head -c 4000
```

**Agent calls Bash**

```bash
head -c 30000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +30001 paper/*.txt | head -c 30000
```

**Agent calls Bash**

```bash
tail -c +60001 paper/*.txt | head -c 30000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

The full text and supplement legends are here. The dataset's title and description, the 2023 correction and the figures (for which panels carry which significance marks) still need looking up.

**Agent calls Bash**

```bash
curl -sS -m 60 https://zenodo.org/api/records/17805854 | python3 -I -c "
import json,sys,re
m=json.load(sys.stdin)['metadata']
for k in('title','description','related_identifiers','publication_date','version','notes'): print(k,':',re.sub('<[^>]+>',' ',str(m.get(k))))"
echo; curl -sSL -m 60 https://www.nature.com/articles/s41419-023-05805-0 -o $TMPDIR/corr.html; python3 -I - $TMPDIR/corr.html <<'E'
import sys,re,html
t=open(sys.argv[1]).read();print(len(t))
t=re.sub(r'(?s)<(script|style).*?</\1>','',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
i=t.find('Correction to'); print(t[i:i+5000])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3 4 5 6; do curl -sSL -m 60 -o f$i.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41419-021-03465-6/MediaObjects/41419_2021_3465_Fig${i}_HTML.png" -w "%{http_code} %{size_download}\n"; done; file f*.png; mkdir -p docx; cd docx; python3 -I -c "
import zipfile,sys
z=zipfile.ZipFile(sys.argv[1])
for n in z.namelist():
  if 'media/' in n: open(n.split('/')[-1],'wb').write(z.read(n)); print(n)" paper/*.docx; file *; pwd
```

**Agent calls Bash**

```bash
cd  ls -t claims | wc -l; grep -l "archive: zenodo" papers/datasets/*.yaml | head; grep -ln "western\|qRT-PCR\|mEPSC" claims/*.yaml | head
```

Result: the fetched text is not kept.

```
637
papers/datasets/alagapan-2016.yaml
papers/datasets/briquet-2022.yaml
papers/datasets/buffolo-2021.yaml
papers/datasets/carrier-2026.yaml
papers/datasets/ofner-2019.yaml
papers/datasets/powell-2021.yaml
papers/datasets/uhlmann-2020.yaml
claims/bakalar-2023.yaml
claims/bardsley-2018.yaml
claims/briquet-2022.yaml
claims/chen-2026.yaml
claims/hristova-2025.yaml
claims/kalogriopoulos-2024.yaml
claims/lenz-2023.yaml
claims/locatelli-2021.yaml
claims/modi-2019.yaml
claims/soda-2019.yaml
```

**Agent**

Springer returned 503. I'll check what that page says, then try Europe PMC, the source the stored text names.

**Agent calls Bash**

```bash
cd $TMPDIR; sed 's/<[^>]*>/ /g' f1.png | tr -s ' \n' | head -c 600; echo; echo ----; curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41419-023-05805-0&format=json&resultType=core" | python3 -I -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('title'),r.get('pmcid'),r.get('isOpenAccess'),r.get('abstractText'))"
curl -sS -m 120 -o supp.zip -w "%{http_code} %{size_download} %{content_type}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7884694/supplementaryFiles?includeInlineImage=true"; python3 -I -c "
import zipfile
for i in zipfile.ZipFile('supp.zip').infolist(): print(i.filename,i.file_size)"
```

**Agent calls Bash**

```bash
cd $TMPDIR/docx; python3 -c "
from PIL import Image
for i in ('image1.tiff','image2.png','image3.tiff'):
  im=Image.open(i).convert('RGB'); im.thumbnail((1500,1900)); im.save(i.split('.')[0]+'_s.png'); print(im.size)" || which convert ffmpeg tiffcp
```

Result: the fetched text is not kept.

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Bash**

```bash
cd $TMPDIR; (curl -sS -m 50 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10167359/fullTextXML" -o corr.xml -w "corr %{http_code} %{size_download}\n") & 
for i in 1 2 3 4 5 6; do (curl -sSL -m 50 -o e$i.jpg "https://europepmc.org/articles/PMC7884694/bin/41419_2021_3465_Fig${i}_HTML.jpg" -w "fig$i %{http_code} %{size_download} %{content_type}\n") & done
(python3 -m venv v && v/bin/pip -q install pillow 2>&1 | tail -2) & wait
sed 's/<[^>]*>/ /g' corr.xml | tr -s ' \n' | head -c 4000; file e*.jpg
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; (curl -sS -m 50 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC7884694" | sed 's/<Key>/\n/g;s/<\/Key>/ \n/g' | grep '^PMC') & 
(cd docx && ../v/bin/python -c "
from PIL import Image
for i in ('image1.tiff','image2.png','image3.tiff'):
  im=Image.open(i).convert('RGB'); im.thumbnail((1200,1600)); im.save(i.split('.')[0]+'_s.png'); print(im.size)") & wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3 4 5 6; do curl -sS -m 50 -o g$i.jpg "https://pmc-oa-opendata.s3.amazonaws.com/PMC7884694.1/41419_2021_3465_Fig${i}_HTML.jpg" & done; curl -sS -m 50 -o p.pdf https://pmc-oa-opendata.s3.amazonaws.com/PMC7884694.1/PMC7884694.1.pdf & wait; file g*.jpg p.pdf; which pdftoppm; echo $TMPDIR; v/bin/pip -q install pymupdf 2>&1 | grep -v notice; v/bin/python -c "
import fitz
d=fitz.open('p.pdf'); print(len(d)); print([ (i,len(p.get_images())) for i,p in enumerate(d)])"
```

Result: the fetched text is not kept.

**Agent**

Low-resolution JPEGs, so I'll render the PDF figure pages larger.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -W ignore -c "
import pymupdf
d=pymupdf.open('p.pdf')
for i in range(6,12):
  for im in d[i].get_images():
    r=d[i].get_image_rects(im[0])[0]; print(i,im[2:4],r)
    d[i].get_pixmap(clip=r,dpi=230).save(f'pg{i}.png')
"
```

```
6 (1650, 2163) Rect(99.66600036621094, 94.16705322265625, 495.666015625, 613.1900634765625)
7 (1350, 922) Rect(135.66600036621094, 94.16702270507812, 459.666015625, 315.3260192871094)
8 (1400, 1206) Rect(129.65699768066406, 94.16705322265625, 465.676025390625, 383.4710388183594)
9 (1350, 1836) Rect(135.66600036621094, 94.16705322265625, 459.666015625, 534.7840576171875)
10 (1400, 1762) Rect(129.65699768066406, 94.16702270507812, 465.676025390625, 516.926025390625)
11 (1400, 1462) Rect(129.65699768066406, 94.16702270507812, 465.676025390625, 445.0390319824219)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image1_s.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image2_s.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/image3_s.png"
}
```

Result: no output.

**Agent**

I've now read every figure mark that the text leaves out. Next is the claims file, built from a small generator so that the shared method wording stays the same across claims.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml, sys
HEADER = '''# Claims for Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, on ZENODO:17805854.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record, full text with Methods and figure legends (Europe PMC JATS,
# PMC7884694), and the supplement (41419_2021_3465_MOESM1_ESM.docx, Supplementary Figures 1 to 3
# with legends). The significance marks are printed only in the figures, so Figures 1 to 6 were read
# in the PMC open-access PDF and Supplementary Figures 1 to 3 in the docx. The correction of
# 2023-05-08 (doi:10.1038/s41419-023-05805-0) was read too: it changes the funding statement only.
# The paper links no analysis code, so none was read. It names Minianalysis, Prism 7, SigmaStat 13
# and ImageJ. Of the dataset only the title and description on Zenodo were read; they say that it is
# the dataset of this paper, without listing experiments.
#
# The data the paper used, as it reports them (all in vitro, mouse):
# - N2a neuroblastoma cells, differentiated 3 days in retinoic acid, 24 h in supernatant of activated
#   (Stim) or non-activated (NS) T cells (Figure 1a to 1d), or treated with IL-1beta (Suppl. Figure 1).
# - Primary cortical neurons, C57BL/6J, embryonic day 17. T cell supernatant from 7 to 8 DIV
#   (Figure 1e to 1h); contactless co-culture for 24 h with LPS-activated or vehicle-treated microglia
#   from 14 DIV (Figure 2); TNF-alpha, IL-1beta, IFN-gamma, IL-6 or their mix, 20 ng/ml each, from
#   7 DIV for 24 h, and IL-1beta for 20 min to 72 h (Figure 3; Figure 4a to 4c); IL-1beta or vehicle
#   for 20 min at 7 DIV, recorded or stained at 14 DIV (Figure 4d to 4f; Suppl. Figure 2).
# - Cortical neurons of REST GTi/GTi mice, P0 to P1, infected at 1 DIV with lentivirus coding for
#   active Cre (Cre-REST, REST knockout) or inactive Cre (deltaCre-REST, control), each with vehicle
#   or IL-1beta for 20 min at 7 DIV, studied at 14 DIV (Figures 5 and 6; Suppl. Figure 3).
# - Measures: mRNA by qRT-PCR (REST, REST4, Scn2a, Syn1) and protein by western blot (REST, REST4,
#   nSR100, beta-catenin, pCREB), relative to control; nuclear beta-catenin immunofluorescence (a.u.);
#   mEPSC and mIPSC frequency (Hz) and amplitude (pA) per neuron, at -70 mV in TTX; excitatory
#   (VGLUT1/Homer1) and inhibitory (VGAT/Gephyrin) boutons per 30 um of dendrite; frequency of Fura-2
#   calcium peaks; propidium iodide over Hoechst counts.
# - Sample sizes printed: Figure 4e, 4f vehicle 23 and IL-1beta 22 neurons; Figure 5 mEPSCs 16, 18, 13
#   and 15, mIPSCs 27, 29, 30 and 26 neurons (deltaCre vehicle, deltaCre IL-1beta, Cre vehicle, Cre
#   IL-1beta); Suppl. Figure 2, 8 samples from 3 preparations. Elsewhere only "at least" 2 or 3
#   independent experiments, with every data point plotted.
#
# The paper prints no means, effect sizes or exact p-values in words, so no claim has expected values.
# Bar heights quoted in some criteria were read by eye from the figures; they are to be shown beside
# the result and decide nothing.
#
# Conventions of all criteria. Significance is p < 0.05, two-tailed (Methods, Statistical analysis).
# The unit is the plotted data point, because the printed sample sizes (Figures 4e, 4f and 5) count
# those points; averages per independent experiment are a variant wherever the dataset names the
# experiment. Where a criterion names several readings of an open detail, all are run and the outcome
# is the one they all give; if they differ, the protocol's rule applies (the reading the paper best
# supports, as an assumption, or methods_underspecified).
'''
T = ("The Figure 1 legend names 'Mann-Whitney U test/unpaired two-tailed Student's t test' and not "
 "which panel had which. Methods, Statistical analysis, give the rule, the t test when the "
 "Kolmogorov-Smirnov test finds both groups normal and Mann-Whitney otherwise. Open are the form of the "
 "Kolmogorov-Smirnov test and whether the Mann-Whitney p is exact. The readings are (a) the "
 "Student's t test; (b) Mann-Whitney, exact and by normal approximation; the Methods' rule picks the "
 "reading the paper best supports. ")
ST = "Unpaired two-tailed Student's t test, as the legend names. "
Q = ("Values are transcript levels normalised to Actin, Gapdh and Hprt1 (Methods, RNA isolation and "
 "real-time PCR analysis) relative to the control mean, which the figure puts at 1. If the dataset "
 "holds only Ct values, how the three genes are combined and the formula are open; the readings are (a) "
 "2^-ddCt on the mean Ct of the three genes and (b) 2^-ddCt on each gene alone. ")
W = ("Values are band intensities over calnexin, the loading control (figure legend), relative to "
 "control. The paper does not describe the densitometry, so blot images without values leave the "
 "measure open. ")
B = ("Values are the nuclear beta-catenin immunofluorescence per data point (a.u., control mean 1 in the "
 "figure). The paper does not say how nuclei were outlined or the signal measured (Methods, "
 "Immunofluorescence), so images without values leave the measure open. ")
A1 = ("One-way ANOVA with Bonferroni's tests (Figure 3 legend) over the control and all treatments of the "
 "panel. The control is drawn only as a line at 1, and the family of comparisons is not given. The "
 "readings are (a) each treatment against control and (b) all pairs, each with (i) the control "
 "replicates as deposited and (ii) controls set to 1 when each value is normalised to its own control. ")
A2 = ("Two-way ANOVA (virus by treatment) with Bonferroni's tests on the four groups, as the figure legend "
 "names. The family of comparisons is not given. The readings are (a) all six pairs; (b) the three "
 "comparisons the text discusses (IL-1β against vehicle within each virus, and Cre against ΔCre "
 "under vehicle); (c) comparisons within each factor level, two per factor. ")
E = ("One value per neuron, its mEPSC %s (recorded at -70 mV in TTX with D-AP5, bicuculline and "
 "CGP58845; cells with leak above 100 pA discarded; Methods, Patch-clamp electrophysiology). The "
 "Minianalysis detection threshold and the recording length are not given, so raw traces without event "
 "lists or per-cell values leave the measure open; the only hint is that the cumulative amplitude "
 "curves leave zero near 5 pA. ")
I = E.replace("mEPSC","mIPSC").replace("D-AP5, bicuculline and CGP58845","D-AP5 and CNQX") % "frequency and mean amplitude"
S = ("Values are double-positive boutons counted on 30 μm of dendrite from the cell body (Methods, "
 "Immunofluorescence; Figure 6 legend). Counting was manual, so images without counts leave the "
 "measure open. ")
C = ("Values are the number of peaks of the 340/380 ratio at least 2% from baseline, over the recording time "
 "(Methods, Calcium imaging). The legend says that points come from independent coverslips. How baseline was "
 "taken is not given, so raw traces without counts leave the measure open; so is the unit, printed as Hz "
 "in the figure, and only the relative difference is judged. ")
UP="Reproduced when the mean is higher in %s than in %s with p < 0.05; not reproduced otherwise."
NO="A claim of absence. Reproduced when p >= 0.05; not reproduced when p < 0.05. The difference of means and its 95%% confidence interval are given either way.%s"
MW="Mann-Whitney U test/unpaired two-tailed Student's t test (panel not specified)"
t="unpaired two-tailed Student's t test"; a1="one-way ANOVA/Bonferroni's tests"; a2="two-way ANOVA/Bonferroni's tests"
def s(test,p,rel="<",about=None,n=None):
    d={}
    if about: d["about"]=about
    d["test"]=test; d["p"]=p; d["p_relation"]=rel
    if "Bonferroni" in test: d["corrected"]="Bonferroni"
    if n: d["n"]=n
    return d
L=[]
def c(id,st,src,quote,crit,stats=None,inferred=None,dep=None):
    d=dict(id=id,statement=st,source=src)
    if quote: d["quote"]=quote
    if inferred: d["inferred"]=inferred
    if stats: d["statistics"]=stats
    d["criterion"]=crit
    if dep: d["depends_on"]=dep
    L.append(d)
R1="Results, Exposure to supernatant from activated T cells, paragraph 1; "
R1b="Results, Exposure to supernatant from activated T cells, last paragraph; "
R2="Results, Exposure to stimulated microglia-conditioned medium, paragraph 1; "
R3="Results, Expression of REST is selectively regulated by IL-1β, paragraph 1; "
R4a="Results, IL-1β increases β-catenin nuclear translocation, paragraph 1; "
R4b="Results, IL-1β increases β-catenin nuclear translocation, last paragraph; "
R5a="Results, The IL-1β-dependent downscaling, paragraph 1; "
R5b="Results, The IL-1β-dependent downscaling, paragraph 2; "
R5c="Results, The IL-1β-dependent downscaling, last paragraph; "
R6="Results, IL-1β decreases the density of excitatory synapses, paragraph 1; "
UPS=UP%("Stim","NS"); UPI=UP%("IL-1β","vehicle")
NM=" No mark or p-value is printed for this comparison."
c("fig1a-n2a-rest-mrna-up","Supernatant from activated T cells raises REST mRNA in differentiated N2a cells.",R1+"Figure 1a, left",
 "In N2a cells, the treatment induced an increase in REST and REST4 mRNA levels",Q+T+UPS,[s(MW,.05)])
c("fig1a-n2a-rest-protein-unchanged","In N2a cells the same treatment does not significantly change full-length REST protein.","Figure 1a, right",None,
 W+T+NO%NM,inferred="Read from Figure 1a, right, where the two bars are close to 1 and carry no significance mark. The Results report a protein increase for REST4 only and do not mention REST protein in N2a cells.")
c("fig1b-n2a-rest4-mrna-up","Supernatant from activated T cells raises REST4 mRNA in N2a cells.",R1+"Figure 1b, left",
 "In N2a cells, the treatment induced an increase in REST and REST4 mRNA levels",Q+T+UPS,[s(MW,.05)])
c("fig1b-n2a-rest4-protein-up","Supernatant from activated T cells raises REST4 protein in N2a cells.",R1+"Figure 1b, right",
 "with a concomitant increase of REST4 protein expression",W+T+UPS,[s(MW,.001)])
SM=" With three points per group, as plotted, an exact two-tailed Mann-Whitney test cannot go below p = 0.1, which speaks for the t test here."
c("fig1c-n2a-nsr100-up","Supernatant from activated T cells raises nSR100 protein, a regulator of REST/REST4 splicing, in N2a cells.",R1+"Figure 1c",
 "a significantly increased expression of nSR100, one of the factors involved in regulating REST/REST4 splicing 23 , was observed",W+T+UPS+SM,[s(MW,.05)])
c("fig1d-n2a-nuclear-bcatenin-up","Supernatant from activated T cells raises nuclear β-catenin in N2a cells.",R1b+"Figure 1d",
 "Upon treatment with supernatant from activated T cells, nuclear β-catenin levels increased in both N2a cells and primary neurons, as compared to control conditions",B+T+UPS+SM,[s(MW,.01)])
c("fig1e-neuron-rest-mrna-trend","In primary cortical neurons the supernatant gives only a trend for an increase in full-length REST mRNA, which is not significant.",R1+"Figure 1e, left",
 "exposure to supernatant from activated T cells induced a trend for an increase in full-length REST mRNA",
 Q+T+"Reproduced when the mean is higher in Stim than in NS and p >= 0.05 ('ns' in the figure). Partially reproduced when p < 0.05 with Stim higher. Not reproduced when the Stim mean is not higher.",[s(MW,.05,">")])
c("fig1e-neuron-rest-protein-up","In primary cortical neurons the supernatant significantly raises REST protein.",R1+"Figure 1e, right",
 "that was associated with a significant increase in REST protein expression",W+T+UPS,[s(MW,.05)])
c("fig1f-neuron-rest4-unchanged","In primary cortical neurons the supernatant does not change REST4 mRNA or protein.",R1+"Figure 1f",
 "in the absence of changes in the expression of REST4 at both mRNA and protein levels",
 "For mRNA. "+Q+"For protein. "+W+T+"A claim of absence. Reproduced when p >= 0.05 for both mRNA and protein, partially reproduced when for one, not reproduced when for neither. The differences are given either way. Only the mRNA panel is marked 'ns'; the protein panel has no mark. The NS mRNA bar (about 0.3) lies below what the mean of its plotted points looks like, although the legend says that bars are means, so mean and median are both shown.",
 [s(MW,.05,">",about="REST4 mRNA, Stim against NS")])
c("fig1g-neuron-nsr100-unchanged","In primary cortical neurons the supernatant does not change nSR100 protein.",R1+"Figure 1g",
 "with unaltered nRS100 protein levels",W+T+NO%NM)
c("fig1h-neuron-nuclear-bcatenin-up","Supernatant from activated T cells raises nuclear β-catenin in primary cortical neurons.",R1b+"Figure 1h",
 "Upon treatment with supernatant from activated T cells, nuclear β-catenin levels increased in both N2a cells and primary neurons, as compared to control conditions",B+T+UPS,[s(MW,.01)])
c("fig2c-lps-activates-microglia","LPS for 24 h activates the primary microglia, seen as increased Iba1 immunoreactivity.",R2+"Figure 2c",
 "Primary microglial cells on transwells were activated by exposure to LPS for 24 h, as shown by increased Iba1 immunoreactivity",
 "The paper shows one example image per condition and gives no measure, count or test of Iba1 signal. No reading of a measure can be taken from it, so the claim is testable only if the dataset itself holds a quantification of Iba1; reproduced when that is higher with LPS than with vehicle.")
c("fig2d-microglia-rest-mrna-up","Contactless co-culture with LPS-activated microglia for 24 h raises REST mRNA in cortical neurons.",R2+"Figure 2d",
 "the secretory activity of activated microglia brought about an increase in REST expression in the underlying neurons",
 Q+"Mann-Whitney U test (Figure 2 legend) on the three preparations per group. The legend does not say how p was obtained, and it matters, since an exact two-tailed test on 3 against 3 cannot go below p = 0.1. The readings are (a) exact two-tailed; (b) normal approximation without continuity correction; (c) the same with the correction. The Student's t test that the Methods prescribe for normal data is shown as a variant. Reproduced when the Stim mean is higher with p < 0.05. Partially reproduced when all Stim values exceed all NS values but the adopted reading gives p >= 0.05. Not reproduced otherwise.",
 [s("Mann-Whitney U test",.05,n="three independent preparations")])
SEL="Reproduced when IL-1β is above control with p < 0.05 and TNF-α, IFN-γ, IL-6 and the mix are not significant; partially reproduced when IL-1β is raised and another treatment is significant too; not reproduced when IL-1β is not significantly raised. The figure plots as few as two points for some treatments, so their differences from control are given as well. "
c("fig3a-il1b-selective-rest-mrna","Among TNF-α, IL-1β, IFN-γ, IL-6 and their mix (24 h, 20 ng/ml), only IL-1β significantly raises REST mRNA in 7 DIV cortical neurons.",R3+"Figure 3a",
 "Among the various treatments, REST mRNA and REST protein were significantly upregulated selectively upon IL-1β treatment in 7 DIV neurons",Q+A1+SEL.strip(),[s(a1,.01,about="IL-1β against control")])
c("fig3b-il1b-selective-rest-protein","Among the same treatments only IL-1β significantly raises REST protein in 7 DIV cortical neurons.",R3+"Figure 3b",
 "Among the various treatments, REST mRNA and REST protein were significantly upregulated selectively upon IL-1β treatment in 7 DIV neurons",W+A1+SEL.strip(),[s(a1,.01,about="IL-1β against control")])
c("fig3c-il1b-rest-mrna-fast","IL-1β raises REST mRNA in cortical neurons at short times, already at 20 min; the figure also marks 24 h, and not 48 h or 72 h.",R3+"Figure 3c",
 "REST transcription markedly increased at shorter times",
 Q+A1+"Reproduced when REST mRNA is above control with p < 0.05 at 20 min and the mean at 20 min is the highest of the four times. Partially reproduced when only one of the two holds. The results at 24, 48 and 72 h are reported against the marks in the figure.",
 [s(a1,.01,about="IL-1β 20 min against control"),s(a1,.01,about="IL-1β 24 h against control")])
c("fig3d-il1b-rest-protein-24h","IL-1β raises REST protein after 24 h and not yet significantly after 20 min.",R3+"Figure 3d",
 "while 24 h were needed to detect an effect at the translational level",
 W+A1+"Reproduced when REST protein is above control with p < 0.05 at 24 h and p >= 0.05 at 20 min; partially reproduced when both times are significant; not reproduced when 24 h is not.",[s(a1,.05,about="IL-1β 24 h against control")])
c("fig3e-il1b-rest4-mrna-unchanged","IL-1β for 24 h does not change REST4 mRNA in cortical neurons.",R3+"Figure 3e",
 "exposure to IL-1β did not alter either REST4 mRNA or REST4 protein levels",Q+ST+NO%NM)
c("fig3f-il1b-rest4-protein-unchanged","IL-1β for 24 h does not change REST4 protein in cortical neurons.",R3+"Figure 3f",
 "exposure to IL-1β did not alter either REST4 mRNA or REST4 protein levels",W+ST+"The vehicle bar is drawn at 1 without points, so if vehicle values are all 1 the test is run on them as they are, and a one-sample t test against 1 is shown as a variant. "+NO%NM)
c("fig3g-il1b-target-genes-down","IL-1β lowers the mRNA of two REST target genes, Scn2a (NaV1.2) and synapsin I, in cortical neurons.",R3+"Figure 3g",
 "the mRNA levels of two well-known REST target genes, namely, the sodium channel Na V 1.2 (Scn2a) and synapsin I (SynI) 15 , were decreased",
 Q+ST+"Reproduced when both genes are lower with IL-1β at p < 0.05, partially reproduced when one is, not reproduced when neither is. The treatment time is not stated for this panel.",
 [s(t,.05,about="Scn2a, IL-1β against vehicle"),s(t,.05,about="SynI, IL-1β against vehicle")])
c("figs1-n2a-il1b-rest-rest4-up","IL-1β raises both REST and REST4 mRNA in N2a cells.",R3+"Supplementary Figure 1",
 "treatment with IL-1β induced an increase in both REST and REST4 mRNAs in N2a cells",
 Q+"Mann-Whitney U test (Supplementary Figure 1 legend). Reproduced when both transcripts are higher with IL-1β at p < 0.05, partially reproduced when one is, not reproduced when neither is. The dose and duration for N2a cells are not stated.",
 [s("Mann-Whitney U-test",.001,about="REST mRNA"),s("Mann-Whitney U-test",.001,about="REST4 mRNA")])
c("fig4a-il1b-nuclear-bcatenin-up","IL-1β for 24 h raises nuclear β-catenin immunofluorescence in cortical neurons.",R4a+"Figure 4a",
 "we found a significant increase in nuclear β-catenin levels in primary neurons upon IL-1β treatment",B+ST+UPI,[s(t,.05)])
c("fig4b-il1b-bcatenin-nuclear-fraction-up","IL-1β for 24 h raises β-catenin in the nuclear fraction of cortical neurons on western blots.",R4a+"Figure 4b",
 "When we analyzed β-catenin nuclear translocation by quantitative immunocytochemistry and western blotting of nuclear/cytoplasmic fractions, we found a significant increase in nuclear β-catenin levels in primary neurons upon IL-1β treatment",
 "Values are β-catenin levels in the nuclear fraction relative to the respective vehicle samples (Figure 4 legend). The legend uses Lamin B1 and GAPDH to check purity and does not say whether β-catenin was divided by them; the readings are (a) as deposited or undivided and (b) divided by Lamin B1. "+ST+"The figure draws vehicle as a line at 1, so if vehicle values are all 1 the test is run on them as they are, with a one-sample t test against 1 as a variant. "+UPI+" The figure also marks the cytosolic fraction as raised (p < 0.01), which the text does not mention; it is reported and not judged.",
 [s(t,.05,about="nuclear fraction, IL-1β against vehicle")])
c("fig4c-il1b-pcreb-up","IL-1β for 20 min raises Ser133-phosphorylated CREB in cortical neurons.",R4a+"Figure 4c",
 "we found a significant increase in Ser-133-phosphorylated CREB",W+ST+UPI,[s(t,.001)])
DN="Reproduced when the mean is lower with IL-1β than with vehicle at p < 0.05; not reproduced otherwise."
n4="23 vehicle and 22 IL-1β neurons"
c("fig4e-il1b-mepsc-frequency-down","IL-1β for 20 min at 7 DIV lowers mEPSC frequency in wild-type cortical neurons at 14 DIV.",R4b+"Figure 4e",
 "we observed a significant decrease of both miniature excitatory postsynaptic potential (mEPSP) frequency (Fig. 4d, e ) and amplitude",
 E%"frequency"+ST+DN+" The bars read about 8 and 3 Hz.",[s(t,.001,n=n4)])
c("fig4f-il1b-mepsc-amplitude-down","IL-1β for 20 min at 7 DIV lowers mEPSC amplitude in wild-type cortical neurons at 14 DIV.",R4b+"Figure 4f",
 "we observed a significant decrease of both miniature excitatory postsynaptic potential (mEPSP) frequency (Fig. 4d, e ) and amplitude",
 E%"mean amplitude"+ST+DN+" The bars read about 25 and 16 pA.",[s(t,.01,n=n4)])
c("figs2-il1b-no-cell-death","IL-1β for 20 min at 7 DIV does not affect the viability of cortical neurons at 14 DIV.",R4b+"Supplementary Figure 2",
 "in the absence of any effect of IL-1β on neuronal viability",
 "Values are propidium iodide over Hoechst 33342 positive cells per sample, from at least 5 random fields, normalised to vehicle (Methods, Cell viability). "+ST+NO%"",
 [s(t,.05,">",n="8 samples from 3 independent cell preparations")])
c("figs3-cre-lowers-rest","Cre lowers REST mRNA and protein in REST GTi cortical neurons, compared with inactive ΔCre.",R5a+"Supplementary Figure 3b, 3c",
 "Quantitative real-time PCR and western blotting analysis confirmed the effective downregulation of REST mRNA and protein, respectively",
 "mRNA is normalised to Actin, Gusb and Gapdh and protein to calnexin (Supplementary Figure 3 legend), relative to ΔCre. From Ct values alone, the combination of the reference genes is open; the readings are 2^-ddCt on their mean Ct and on each gene alone. The densitometry is not described. "+ST+"Reproduced when both mRNA and protein are lower with Cre at p < 0.05, partially reproduced when one is, not reproduced when neither is.",
 [s(t,.001,about="REST mRNA, Cre against ΔCre",n="5 to 9 points per group, as the legend gives for the whole figure"),s(t,.05,about="REST protein, Cre against ΔCre",n="5 to 9 points per group, as the legend gives for the whole figure")])
nE="16 ΔCre vehicle and 18 ΔCre IL-1β neurons"; nK="13 Cre vehicle and 15 Cre IL-1β neurons"; nG="16 ΔCre vehicle and 13 Cre vehicle neurons"
q5="ΔCre-REST-transduced neurons treated with IL-1β showed a decrease in mEPSP frequency and amplitude similar to that observed in wild-type neurons"
DC="Reproduced when the mean is lower with IL-1β than with vehicle in ΔCre neurons at p < 0.05; not reproduced otherwise."
c("fig5b-control-mepsc-frequency-down","In ΔCre (REST-expressing) neurons IL-1β lowers mEPSC frequency, as in wild-type neurons.",R5b+"Figure 5b",q5,E%"frequency"+A2+DC+" The bars read about 2 and 0.6 Hz.",[s(a2,.001,n=nE)])
c("fig5c-control-mepsc-amplitude-down","In ΔCre (REST-expressing) neurons IL-1β lowers mEPSC amplitude, as in wild-type neurons.",R5b+"Figure 5c",q5,E%"mean amplitude"+A2+DC+" The bars read about 11 and 7.5 pA.",[s(a2,.01,n=nE)])
c("fig5bc-rest-ko-mepsc-upscaling","REST deletion alone raises both the frequency and the amplitude of mEPSCs.",R5b+"Figure 5b, 5c",
 "Untreated REST-knockout (REST-KO) neurons displayed an upscaling of excitatory synaptic transmission characterized by a significant increase in both frequency and amplitude of mEPSCs",
 E%"frequency and mean amplitude"+A2+"Reproduced when both measures are higher in Cre vehicle than in ΔCre vehicle at p < 0.05, partially reproduced when one is, not reproduced when neither is.",
 [s(a2,.001,about="mEPSC frequency, Cre against ΔCre, vehicle",n=nG),s(a2,.001,about="mEPSC amplitude, Cre against ΔCre, vehicle",n=nG)])
IX=" The interaction term of the same ANOVA, which the paper does not report, is shown beside it and does not decide."
OC="A claim of absence. Reproduced when IL-1β against vehicle within Cre neurons gives p >= 0.05; not reproduced when p < 0.05. The difference is given either way, next to that in ΔCre neurons."+IX
c("fig5b-rest-ko-occludes-frequency","In REST-knockout neurons IL-1β does not significantly change mEPSC frequency.",R5b+"Figure 5b",
 "treatment of these REST-KO neurons with IL-1β did not significantly alter the effects of REST deletion on mEPSC frequency",E%"frequency"+A2+OC,[s(a2,.05,">",n=nK)],dep=["fig5b-control-mepsc-frequency-down"])
c("fig5c-rest-ko-occludes-amplitude","In REST-knockout neurons IL-1β does not significantly change mEPSC amplitude.",R5b+"Figure 5c",
 "treatment of these REST-KO neurons with IL-1β did not significantly alter the effects of REST deletion on mEPSC frequency (Fig. 5a, b ) and amplitude",E%"mean amplitude"+A2+OC,[s(a2,.05,">",n=nK)],dep=["fig5c-control-mepsc-amplitude-down"])
AB="A claim of absence. Reproduced when p >= 0.05 for both frequency and amplitude, partially reproduced when for one, not reproduced when for neither. The differences are given either way."
c("fig5ef-il1b-spares-mipsc-control","IL-1β does not change mIPSC frequency or amplitude in ΔCre (REST-expressing) neurons.",R5c+"Figure 5e, 5f",
 "the results showed that IL-1β did not affect either frequency or amplitude of mIPSCs in control neurons transduced with ΔCre",I+A2+"The comparison is IL-1β against vehicle in ΔCre neurons. "+AB,
 [s(a2,.05,">",about="mIPSC frequency",n="27 vehicle and 29 IL-1β neurons"),s(a2,.05,">",about="mIPSC amplitude",n="27 vehicle and 29 IL-1β neurons")])
c("fig5ef-rest-ko-spares-mipsc","REST deletion alone does not change mIPSC frequency or amplitude.",R5c+"Figure 5e, 5f",
 "The same phenomenon was observed when REST was knocked out in neurons transduced with active Cre-recombinase, leaving mIPSC frequency and amplitude unchanged with respect to untreated REST-expressing neurons",
 I+A2+"The comparison is Cre vehicle against ΔCre vehicle. "+AB+" The figure prints no mark for this comparison.")
c("fig5ef-il1b-spares-mipsc-rest-ko","IL-1β does not change mIPSC frequency or amplitude in REST-knockout neurons.",R5c+"Figure 5e, 5f",
 "when the IL-1β treatment was applied in neurons knocked out for REST, no further change in mIPSC frequency or amplitude was observed with respect to untreated REST-KO neurons",I+A2+"The comparison is IL-1β against vehicle in Cre neurons. "+AB,
 [s(a2,.05,">",about="mIPSC frequency",n="30 vehicle and 26 IL-1β neurons"),s(a2,.05,">",about="mIPSC amplitude",n="30 vehicle and 26 IL-1β neurons")])
c("fig6b-control-excitatory-density-down","In ΔCre neurons IL-1β lowers the density of excitatory (VGLUT1/Homer1) synapses.",R6+"Figure 6b",
 "the treatment with IL-1β significantly and specifically decreased the density of excitatory synapses in control neurons transduced with ΔCre",S+A2+DC+" The legend of panel b says 'inhibitory synapses' once; the panel and the text show that it is excitatory.",[s(a2,.05)])
c("fig6bd-rest-ko-synapse-density-up","REST deletion raises the density of excitatory synapses and, to a lesser extent, of inhibitory synapses.",R6+"Figure 6b, 6d",
 "Cre-mediated REST deletion was followed by an increase in excitatory (Fig. 6a, b ) and, to a lesser extent, inhibitory (Fig. 6c, d ) synaptic puncta",
 S+A2+"The comparison is Cre vehicle against ΔCre vehicle. The paper does not say how the two extents are compared; the readings are (a) the difference in boutons per 30 μm and (b) the percentage increase. Reproduced when both densities are higher with Cre at p < 0.05 and the excitatory increase is the larger one. Partially reproduced when only one density is significantly higher, or both are and the excitatory increase is not larger.",
 [s(a2,.05,about="excitatory synapses, Cre against ΔCre, vehicle"),s(a2,.05,about="inhibitory synapses, Cre against ΔCre, vehicle")])
c("fig6b-rest-ko-occludes-excitatory-density","In REST-knockout neurons IL-1β no longer lowers the density of excitatory synapses.",R6+"Figure 6b",
 "when REST-KO neurons were subjected to IL-1β treatment, the decrease in the number of excitatory synapses observed in control neurons was virtually abolished",S+A2+OC,[s(a2,.05,">")],dep=["fig6b-control-excitatory-density-down"])
c("fig6d-il1b-spares-inhibitory-density","IL-1β does not change the density of inhibitory (VGAT/Gephyrin) synapses, in ΔCre or in REST-knockout neurons.",R6+"Figure 6d",
 "no effects of IL-1β on the density of inhibitory synapses were observed ... IL-1β treatment did not modify the density of inhibitory synaptic puncta in neurons in which REST was knocked out",
 S+A2+"A claim of absence. Reproduced when IL-1β against vehicle gives p >= 0.05 in both ΔCre and Cre neurons, partially reproduced when in one, not reproduced when in neither. The differences are given either way.",
 [s(a2,.05,">",about="ΔCre neurons"),s(a2,.05,">",about="Cre neurons")])
c("fig6e-control-calcium-frequency-down","In ΔCre neurons IL-1β lowers the frequency of spontaneous calcium transients.",R6+"Figure 6e",
 "IL-1β decreased the frequency of spontaneous calcium transients in normal neurons",C+A2+DC,[s(a2,.05)])
c("fig6e-rest-ko-occludes-calcium","In REST-knockout neurons IL-1β does not change the frequency of spontaneous calcium transients.",R6+"Figure 6e",
 "while it failed to affect calcium oscillations in neurons that had been knocked out for REST",C+A2+OC,[s(a2,.05,">")],dep=["fig6e-control-calcium-frequency-down"])
body=yaml.safe_dump(dict(schema_version=2,paper="doi:10.1038/s41419-021-03465-6",claims=L),sort_keys=False,allow_unicode=True,width=98)
open(sys.argv[1],"w").write(HEADER+body)
print(len(L),sum('quote'in x for x in L),sum('statistics'in x for x in L),sum('criterion'in x for x in L))
E
python $TMPDIR/gen.py claims/buffolo-2021.yaml && python tools/claims_check.py claims/buffolo-2021.yaml paper/10.1038-s41419-021-03465-6.txt; grep -niE "rather|—" claims/buffolo-2021.yaml; grep -nE "^[^#]*: .*: " claims/buffolo-2021.yaml; git status --short; sed -n 45,100p claims/buffolo-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. I'll make three small precision edits and re-check.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('B+T+UPS,[s(MW,.01)])','B+T+UPS+" With four points per group, as plotted, an exact two-tailed Mann-Whitney test cannot go below p = 0.029, so the mark for p < 0.01 speaks for the t test here.",[s(MW,.01)])')
r("the mean at 20 min is the highest of the four times. Partially","the mean at 20 min is the highest of the four times, as the figure shows. Partially")
r("# supports, as an assumption, or methods_underspecified).\n","# supports, as an assumption, or methods_underspecified). Claims of absence are judged on the paper's\n# test alone, which for Figure 1 is the one the Methods' normality rule picks.\n")
open(p,'w').write(s)
E
python $TMPDIR/gen.py claims/buffolo-2021.yaml && python tools/claims_check.py claims/buffolo-2021.yaml paper/10.1038-s41419-021-03465-6.txt; grep -niE "rather|—" claims/buffolo-2021.yaml; ls -la scripts; git diff --stat; python -c "
import yaml
d=yaml.safe_load(open('claims/buffolo-2021.yaml'));ids=[c['id'] for c in d['claims']]
assert len(set(ids))==len(ids); print([x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])
print([c['id'] for c in d['claims'] if 'statistics' not in c])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/buffolo-2021.yaml` with 42 claims. `tools/claims_check.py` finds 0 problems. Nothing is committed.

**Text read**
- **Main text:** the version of record (Europe PMC JATS, PMC7884694), including the Methods and legends, plus the supplement docx (Supplementary Figures 1 to 3 with legends).
- **Figures:** the significance marks are printed only in the figures, and `paper/` holds no PDF. I read Figures 1 to 6 from the article PDF in PMC's public open-access bucket, after Springer returned a 503 error and Europe PMC a 403.
- **Correction:** the 2023 correction (doi:10.1038/s41419-023-05805-0) changes only the funding statement.
- **Code and dataset:** the paper links no analysis code. Of the dataset I read only the Zenodo title and description.

**Counts**
- **Quotes:** 41 claims have one. The other, unchanged REST protein in N2a cells (Figure 1a), is `inferred` from the figure.
- **Statistics:** 36 claims have them, 45 entries in all. The other six have no printed mark or p-value.
- **Criteria:** all 42 claims have one.
- **Expected values:** none, because the paper prints no means, effect sizes or exact p-values.

**Details the paper leaves open, and the readings named**
- **Test per panel, Figure 1:** t test or Mann-Whitney (exact or approximate). The Methods' normality rule is the best-supported choice.
- **Mann-Whitney p, Figure 2d:** exact, or normal approximation with or without continuity correction. With 3 against 3, an exact two-tailed test cannot go below p = 0.1, yet the figure marks p < 0.05.
- **ANOVA in Figure 3a to 3d:** Bonferroni against control only or all pairs, with control replicates as deposited or set to 1.
- **ANOVA in Figures 5 and 6:** Bonferroni over all six pairs, the three comparisons discussed, or within factor levels.
- **qPCR from Ct values:** mean Ct of the reference genes, or each gene alone.
- **β-catenin in the nuclear fraction, Figure 4b:** undivided, or divided by Lamin B1.
- **"To a lesser extent", Figure 6:** absolute or percentage increase.

**Missing from the paper**

These matter only if the dataset holds raw images or traces without per-sample values. No reading could be named for them:
- the densitometry and nuclear-signal methods
- the mPSC detection threshold and recording length
- the calcium baseline
- any measure of Iba1 (Figure 2c is an example image only)

**Oddities recorded in the criteria**
- The control bar for REST4 mRNA in Figure 1f looks lower than the mean of its points.
- The Figure 6b legend says "inhibitory" for excitatory synapses.
- Figure 4b also marks a cytosolic β-catenin increase that the text does not mention.

## End of run

29 turns, 6 minutes, $1.52 at API prices, result: success.
