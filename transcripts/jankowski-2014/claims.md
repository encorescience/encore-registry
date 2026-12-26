# jankowski-2014 · claims · run 51886157097

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1} /^#+ .*[Aa]uthor/{p=0} p' docs/protocol.md | head -c 29000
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
ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json; ls registry* 2>/dev/null | head; grep -rl j68v0 --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.03075.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/match/dryad-j68v0.yaml papers/datasets/jankowski-2014.yaml; grep -n -A12 -B3 j68v0 papers/manifest.yaml; which pdftotext pdftoppm; python -c "import fitz" ; head -40 claims/bonnevie-2013.yaml
```

```
total 44
drwxr-xr-x  2 runner runner  4096 Dec 26 02:58 .
drwxr-xr-x 20 runner runner  4096 Dec 26 02:59 ..
-rw-r--r--  1 runner runner 33180 Dec 26 02:58 10.7554-elife.03075.txt
# Whether each paper Dryad:j68v0 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: j68v0
date: '2026-12-26'
papers:
- doi: 10.7554/elife.03075
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
[... 69 more lines not kept]
```

**Agent**

The paper text has the Methods in full, but there is no PDF. I'll check whether eLife lists supplements or figure images, read the archive description, and look up the cited Brandon equation 4.

**Agent calls Bash**

```bash
cd $TMPDIR; for u in "https://elifesciences.org/articles/03075" "https://api.elifesciences.org/articles/3075" "https://raw.githubusercontent.com/elifesciences/elife-article-xml/master/articles/elife-03075-v2.xml" "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4115655" "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=brandon%20theta%20cycle%20skipping%20entorhinal%20AUTH:brandon&format=json&pageSize=5" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.j68v0"; do echo "== $u"; curl -sL -m 40 -o o$((++i)) -w '%{http_code} %{size_download}\n' "$u"; done; head -c 1500 o5; echo; head -c 3000 o6; grep -o 'supplementary-material[^>]*>\|graphic [^>]*\|specific-use="child-fig"' o3 o4 | head -30
```

**Agent calls Bash**

```bash
grep -n -A25 j68v0 targets/dryad.json | head -60
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

```
== https://elifesciences.org/articles/03075
200 3038
== https://api.elifesciences.org/articles/3075
200 64452
== https://raw.githubusercontent.com/elifesciences/elife-article-xml/master/articles/elife-03075-v2.xml
200 69141
== https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4115655
200 77766
== https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=brandon%20theta%20cycle%20skipping%20entorhinal%20AUTH:brandon&format=json&pageSize=5
200 4324
== https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.j68v0
200 3831
{"version":"6.9","hitCount":5,"request":{"queryString":"brandon theta cycle skipping entorhinal AUTH:brandon","resultType":"lite","cursorMark":"*","pageSize":5,"sort":"","synonym":false},"resultList":{"result":[{"id":"34647521","source":"MED","pmid":"34647521","pmcid":"PMC8516414","fullTextIdList":{"fullTextId":["PMC8516414"]},"doi":"10.7554/elife.68795","title":"Skipping ahead: A circuit for representing the past, present, and future.","authorString":"Robinson JC, Brandon MP.","journalTitle":"Elife","journalVolume":"10","pubYear":"2021","journalIssn":"2050-084x","pageInfo":"e68795","pubType":"research support, non-u.s. gov't; review-article; review; journal article; research support, n.i.h., extramural","isOpenAccess":"Y","inEPMC":"Y","inPMC":"Y","citedByCount":15,"hasReferences":"Y","hasTextMinedTerms":"Y","hasDbCrossReferences":"N","hasPDF":"Y","hasBook":"N","hasSuppl":"N","hasLabsLinks":"Y","hasTMAccessionNumbers":"Y","tmAccessionTypeList":{"accessionType":["doi"]},"firstPublicationDate":"2021-10-14","firstIndexDate":"2021-10-15"},{"id":"27427460","source":"MED","pmid":"27427460","pmcid":"PMC4976037","fullTextIdList":{"fullTextId":["PMC4976037"]},"doi":"10.1016/j.neuron.2016.06.027","title":"Multiple Running Speed Signals in Medial Entorhinal Cortex.","authorString":"Hinman JR, Brandon MP, Climer JR, Chapman GW, Hasselmo ME.","journalTitle":"Neuron","issue":"3","journalVolume":"91","pubYear":"2016","journalIssn":"0896-627
[... 9 more lines not kept]
```

Result: no output.

```
5360:   "id": "j68v0",
5361-   "name": "Nucleus reuniens of the thalamus contains head direction cells",
5362:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.j68v0",
5363:   "doi": "10.5061/dryad.j68v0",
5364-   "published_version": "577",
5365-   "version_number": 1,
5366-   "published": "2015-07-15",
5367-   "license": "https://spdx.org/licenses/CC0-1.0.html",
5368-   "asset_count": 2,
5369-   "size_gb": 0.4456,
5370-   "data_standards": [
5371-    "PDF",
5372-    "zip"
5373-   ],
5374-   "files": [
5375-    {
5376-     "path": "Dryad_NRe_cells_and_histology.zip",
5377-     "size": 445440254,
5378-     "file_id": 3260,
5379-     "sha256": null
[... 9 more lines not kept]
```

**Agent**

The XML lists no supplement apart from the dataset. Next I'll fetch the three figures and Brandon et al. 2013 for its equation 4.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -o 'supplementary-material.\{0,600\}' o4 | head -3; grep -o '.\{200\}Equation 4.\{200\}' o4; grep -o 'Brandon.\{0,400\}' o4 | tail -3
python3 - <<'E'
import json,re
s=open('o2').read()
print(sorted(set(re.findall(r'https://iiif[^"]+',s)))[:20])
d=json.loads(s); print(d.get('additionalFiles'), d.keys())
E
for n in 1 2 3; do curl -sL -m 60 -o fig$n.jpg -w '%{http_code} %{size_download}\n' "https://iiif.elifesciences.org/lax/03075%2Felife-03075-fig$n-v2.tif/full/1800,/0/default.jpg"; file fig$n.jpg; done
curl -s -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22theta%20cycle%20skipping%22%20AND%20PUB_YEAR:2013&format=json" | head -c 1500; pwd
```

Result: the fetched text is not kept.

**Agent**

The eLife record includes a decision letter and author response, which may settle some method details. I'll read those with the figures.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import json,re
d=json.load(open('o2'))
def t(x):
    if isinstance(x,dict): return ' '.join(t(v) for k,v in x.items() if k in('text','content','items','title','caption','label'))
    if isinstance(x,list): return '\n'.join(t(v) for v in x)
    return str(x)
print(d['version'],d['status'])
for k in('decisionLetter','authorResponse'): print('=====',k); print(re.sub('<[^>]+>','',t(d[k])))
E
```

```
2 vor
===== decisionLetter
Thank you for sending your work entitled “Nucleus Reuniens of the Thalamus Contains Head Direction Cells” for consideration at eLife. Your article has been favorably evaluated by Eve Marder (Senior editor) and 3 reviewers, one of whom is a member of our Board of Reviewing Editors, and one of whom, Bruno Poucet, has agreed to reveal his identity.
The Reviewing editor and the other reviewers discussed their comments before we reached this decision, and the Reviewing editor has assembled the following comments to help you prepare a revised submission.
The authors report the existence of head direction (HD) cells in nucleus reuniens (NRe) of rats exploring an arena. Their conclusion is that, because this thalamic nucleus is in a strategic position between the medial prefrontal cortex (mPFC) and the hippocampus, these HD cells might provide the hippocampus with directional information that orients the hippocampal map. This is therefore an original and important finding. The paper is concise and provides most of the information required to understand and interpret the main results. It is clearly accessible and should be of interest to researchers studying the neural circuits of spatial information processing.
Major concerns:
1) Are these cells pure HD cells or are they better described as place x HD cells, which have been reported in other brain areas as well, most notably by Cacucci et al. (2004, J Neurosci). Looking at the two cells displayed in Figure 2, both cells appear to be more place x HD cells than just HD cells. This is particularly true for the cell depicted in E. Upon further perusal of the 18 cells depicted in Figure. 1A, most of them can be more described as place x HD cells than pure HD cells. The authors need to examine this possibility more critically.
2) While these results are interesting, they are difficult to place in context in terms of their functional significance. Little is known about the nucleus reuniens and it is not 
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig3.jpg"
}
```

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "Brandon Bogaard Schultheiss Hasselmo 2013 \"theta cycle skipping\" index medial entorhinal cortex equation p1 p2 peak autocorrelation 125 ms 250 ms max(p1,p2) head direction cells methods"
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p b tmpenv; curl -sL -m 60 -o b/b.pdf -w '%{http_code} %{size_download}\n' https://www.bu.edu/hasselmo/BrandonBogaardSchultheissHasselmo2013.pdf; python3 -c "import pypdf" || pip install -q --target tmpenv pypdf 2>&1 | tail -2
PYTHONPATH=tmpenv python3 - <<'E'
import pypdf,re
t='\n'.join(p.extract_text() for p in pypdf.PdfReader('b/b.pdf').pages)
open('b/b.txt','w').write(t)
for m in re.finditer(r'skipping index|\(3\)|\(4\)|equation \(|125 ?ms',t,re.I): print(m.start(), repr(t[max(0,m.start()-250):m.start()+350])); print()
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; PYTHONPATH=tmpenv python3 - <<'E'
import pypdf,re
o=[]
for i,p in enumerate(pypdf.PdfReader('b/b.pdf').pages):
    try:o.append(p.extract_text())
    except Exception as e: print(i,type(e).__name__)
t='\n'.join(o)
open('b/b.txt','w').write(t)
i=t.find('ONLINE METHODS'); 
for m in re.finditer(r'skipping index|\(4\)',t,re.I): print(m.start(), repr(t[max(0,m.start()-500):m.start()+500])); print()
E
```

```
6 LimitReachedError
7487 'ding sessions in an open field arena. \nConsistent with prior studies, we observed normal theta rhythmic-\nity (Fig. 1b), in addition to theta cycle skipping35,36, in many cells, \nwhich appeared as a larger second peak, p2 (~250 ms), than the first \npeak, p1 (~125 ms), in the spike time autocorrelation (Fig. 1c,d, \nand Supplementary Fig. 1a). To quantify theta cycle skipping, we \nfit an equation (equation (3), Online Methods) to the autocorrelo-\ngram41 and calculated the ratio of the peaks (theta skipping index, \nTS), defined as (p2 – p1)/max(p1, p2). To minimize false positive \ndetections, we designed strict criteria for identifying theta cycle \nskipping cells (Online Methods), which required a baseline theta \npower component and good fit between the model parameters and \nspike time autocorrelation measured by the coefficient of determi-\nnation (R2). Autocorrelations for 1,294 (56%) neurons were well \nfit by model parameters (R2 > 0.7), and 806 of these cells (62% of \nneurons with valid'

8221 ' and good fit between the model parameters and \nspike time autocorrelation measured by the coefficient of determi-\nnation (R2). Autocorrelations for 1,294 (56%) neurons were well \nfit by model parameters (R2 > 0.7), and 806 of these cells (62% of \nneurons with valid fits) surpassed the threshold for theta rhythmic-\nity. These cells represent the qualifying set of neurons for which the \ntheta cycle skipping metric was valid; among them, 118 exceeded \nthe threshold for theta cycle skipping (theta skipping index > 0.1), \nof which 13 were removed by visual inspection (as a result of a poor \nfit to equation (3)) to give 105 theta cycle skipping neurons.\nOf the 105 theta cycle skipping neurons in our data set, 82 (78%) \nwere head direction cells with mean resultant lengths greater than \n0.2 (Online Methods)42. To estimate the percentage of head direction \ncells that exhibited theta cycle skipping, we used two methods that \navoid
[... 53 more lines not kept]
```

**Agent**

Brandon's equation 4 is settled: p1 and p2 are the model values at one and two full cycles. The last thing to read from the figures is the rate-map pixel size, so I'll measure that before writing.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 -o full1.jpg "https://iiif.elifesciences.org/lax/03075%2Felife-03075-fig1-v2.tif/full/full/0/default.jpg"; python3 -c "import PIL,numpy" || pip install -q --target tmpenv pillow numpy; PYTHONPATH=tmpenv python3 - <<'E'
from PIL import Image
im=Image.open('full1.jpg').convert('RGB');print(im.size)
s=im.size[0]/1800
im.crop([int(v*s) for v in(15,65,150,200)]).resize((1200,1200),0).save('c1.png')
im.crop([int(v*s) for v in(280,1425,405,1550)]).resize((1200,1200),0).save('c2.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c2.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent**

Rate-map pixels come out at about 2 cm in both arenas. I have what I need to write the file.

**Agent calls Bash**

```bash
cat > claims/jankowski-2014.yaml <<'E'
# Claims for Jankowski, Islam, Wright, Vann, Erichsen, Aggleton & O'Mara (2014), "Nucleus reuniens
# of the thalamus contains head direction cells", eLife 3, e03075.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record, all of it (main text, legends, Materials and methods), as
# flattened from the PubMed Central XML (PMC4115655). No PDF was supplied, so Figures 1 to 3 were
# read from the images on the eLife site (version 2), and so were the decision letter and author
# response, which the supplied text leaves out. The paper refers to "online material (OM)" and to
# "supplementary figures". The published XML lists no supplement apart from the dataset, and the
# calculations the text sends to OM (the spatial analyses and the autocorrelation fit) are in the
# Materials and methods, so nothing was taken to be missing. The Methods define the theta skipping
# index by reference to equation 4 of Brandon et al. (2013, doi:10.1038/nn.3383); that equation was
# read in that paper.
#
# Code. The paper links none ("Matlab scripts and Axona software").
#
# Data the paper describes. Male Lister-Hooded rats, eleven used, of which 3 gave the units counted
# in nucleus reuniens (NRe) and the adjacent anteromedial nucleus. Tetrodes on a movable microdrive.
# Pellet chasing in a circular arena (diameter 96 cm) and a square arena (60 x 60 cm), sessions of
# typically 20 min, in sequences light-dark-light, circle-square-circle or circle-square, some units
# followed over days (up to day 16). Variables are spike times and waveforms of sorted units and the
# tracked positions of the head LEDs, which give position and head direction (HD). The dataset's
# title and abstract on Dryad were read, and its two file names were seen in the registry's record
# (an archive of NRe cells and histology, and a README). Neither file was opened.
#
# The paper's numbers do not all agree. The class counts add to 482, not 483. 13 of 483 is 2.7%, not
# the printed 2.2%. The maps of Figure 1A cell 1 and Figure 2A light 1 carry the same peak (51.4 Hz)
# but their polar plots carry 102.1 and 88.8 Hz; Figure 1A cell 16 and Figure 1D day 1 share a map
# peak of 16.3 Hz with polar peaks of 22.7 and 25.7 Hz.
#
# SHARED DEFINITIONS, named by letter in the criteria. "Methods" is Materials and methods.
# A. Tuning curve (Methods, Head direction analyses). HD per tracker sample from the relative
#    position of the LEDs; 5 degree bins; rate is spikes over time in the bin; a session is used only
#    if every bin was sampled. The same section later divides by the number of visits to the bin; as
#    a visit is not defined, time is the main form and tracker samples per bin give the same curve
#    up to a constant. Smoothing is not mentioned, though the plotted curves look smooth. OPEN;
#    readings (a) no smoothing, as the Methods are written, (b) a light smoothing of the curve
#    (width is not given; state the one used).
# B. Preferred direction. The paper uses "mean head direction" and "peak head direction" without
#    formulas. Peak head direction is the bin with the highest rate and peak firing rate is that
#    rate. OPEN for the mean; readings (a) the circular mean of the tuning curve, bins weighted by
#    rate, (b) the circular mean of the head directions at the spikes.
# C. Distributive prediction (legend of Figure 1, green outline). The rates by direction expected
#    from where the rat was and which way it faced there. The paper prints no formula. The standard
#    form is, for each direction, the sum over pixels of pixel rate times time in that pixel facing
#    that direction, divided by the total time facing that direction.
# D. Rate map. Pixel size and smoothing are not in the text. The maps of Figure 1 are about 49 pixels
#    across the 96 cm circle and about 31 across the 60 cm square, so pixels of about 2 cm, and look
#    smoothed over a few pixels (about 5 x 5).
# E. HD cell. The paper gives no threshold or test for calling a cell an HD cell. OPEN; readings
#    (a) the authors' own labels, where the data carry them, (b) the comparison the paper displays, a
#    single main lobe whose observed peak rate is well above the distributive prediction (C); in
#    every plot of Figure 1A the observed peak is more than twice the largest predicted rate, and
#    twice is used as the bound. That bound is read from the figure and not stated by the paper.
schema_version: 2
paper: doi:10.7554/elife.03075
claims:
- id: fig1a-hd-cells
  statement: Nucleus reuniens of the freely moving rat contains cells that signal head direction in
    the horizontal plane; 18 representative cells are shown, each with one preferred direction.
  source: Figure 1A; Introduction, paragraph 1
  quote: We have found an unexpected population of NRe cells signalling head direction (HD) in the
    horizontal plane, independent of location within the test arena.
  criterion: For each cell presented as an HD cell, the tuning curve (definition A, Methods, Head
    direction analyses) of a light session in the circular arena, and the distributive prediction
    (definition C, legend of Figure 1). The paper gives no test for directionality, so the
    measure is the display of Figure 1A as definition E(b) states it. Reproduced when every cell
    of Figure 1A that can be identified, or every labelled HD cell when the figure's cells
    cannot be, has an observed peak rate more than twice the largest predicted rate. Partially
    reproduced when more than half do. The bound comes from the figure, so the outcome rests on an
    assumption. The mean vector length of each curve is reported beside it, without a threshold.
- id: fig1a-peak-rates
  statement: The peak directional firing rates of the 18 representative HD cells range from 5.3 to
    102.1 Hz.
  source: Figure 1A, numbers beside the polar plots
  inferred: The rates are printed only in the figure, beside each polar plot; no sentence states
    them.
  expected:
  - {quantity: peak directional rate, cell 1, value: 102.1, tolerance: 10.2, unit: Hz}
  - {quantity: peak directional rate, cell 2, value: 41.3, tolerance: 4.1, unit: Hz}
  - {quantity: peak directional rate, cell 3, value: 88.0, tolerance: 8.8, unit: Hz}
  - {quantity: peak directional rate, cell 4, value: 54.0, tolerance: 5.4, unit: Hz}
  - {quantity: peak directional rate, cell 5, value: 49.3, tolerance: 4.9, unit: Hz}
  - {quantity: peak directional rate, cell 6, value: 46.7, tolerance: 4.7, unit: Hz}
  - {quantity: peak directional rate, cell 7, value: 15.1, tolerance: 1.5, unit: Hz}
  - {quantity: peak directional rate, cell 8, value: 30.6, tolerance: 3.1, unit: Hz}
  - {quantity: peak directional rate, cell 9, value: 27.0, tolerance: 2.7, unit: Hz}
  - {quantity: peak directional rate, cell 10, value: 9.6, tolerance: 0.96, unit: Hz}
  - {quantity: peak directional rate, cell 11, value: 5.3, tolerance: 0.53, unit: Hz}
  - {quantity: peak directional rate, cell 12, value: 19.8, tolerance: 2.0, unit: Hz}
  - {quantity: peak directional rate, cell 13, value: 54.9, tolerance: 5.5, unit: Hz}
  - {quantity: peak directional rate, cell 14, value: 92.6, tolerance: 9.3, unit: Hz}
  - {quantity: peak directional rate, cell 15, value: 85.9, tolerance: 8.6, unit: Hz}
  - {quantity: peak directional rate, cell 16, value: 22.7, tolerance: 2.3, unit: Hz}
  - {quantity: peak directional rate, cell 17, value: 25.1, tolerance: 2.5, unit: Hz}
  - {quantity: peak directional rate, cell 18, value: 15.1, tolerance: 1.5, unit: Hz}
  criterion: The highest rate of the tuning curve (definition A) in the session plotted. The paper
    does not name the session of each panel, so cells are matched only by the data's own labels
    or by the panel's map and direction, never by the rate being tested. Both smoothing readings
    of definition A are run. Reproduced when, under one reading, all the cells that can be matched
    are within tolerance; partially reproduced when more than half are.
- id: hd-cell-prevalence
  statement: Of 483 cells assigned to nucleus reuniens after histology, 42 (8.7%) were head direction
    cells.
  source: Materials and methods, Recording and statistical analysis, paragraph 2
  quote: After post-mortem histological verification, 483 cells were assigned to NRe. ... The numbers
    and percentages of cells recorded in NRe were ... 42 HD cells (8.7%)
  expected:
  - {quantity: HD cells in NRe, value: 42, tolerance: 4.2, unit: cells}
  - {quantity: cells assigned to NRe, value: 483, tolerance: 48.3, unit: cells}
  - {quantity: HD cells as a share of NRe cells, value: 8.7, tolerance: 0.87, unit: "%"}
  criterion: Needs all the NRe units, not a selection of them. HD cells are counted by the two
    readings of definition E. Units followed over days are one cell, matched on spike amplitude,
    height and duration (Methods, Spatial analyses). Reproduced when the three values are within
    tolerance under one reading. A count of labelled cells alone confirms the deposit and not
    the classification, and is to be reported as that.
- id: theta-skipping-prevalence
  statement: Theta cycle skipping cells were 19 of the 483 NRe cells (3.9%).
  source: Materials and methods, Recording and statistical analysis, paragraph 2
  quote: 19 theta cycle skipping cells (3.9%; these cells characteristically appeared in NRe,
    electrophysiologically co-localised with HD cells)
  expected:
  - {quantity: theta cycle skipping cells in NRe, value: 19, tolerance: 1.9, unit: cells}
  - {quantity: theta cycle skipping cells as a share of NRe cells, value: 3.9, tolerance: 0.39, unit: "%"}
  criterion: Needs all the NRe units. The paper states no threshold for calling a cell theta
    skipping. OPEN; readings (a) the authors' labels, where the data carry them, (b) a positive
    index TS from the fit described under theta-skipping-index, as the Methods (Autocorrelation
    histograms, paragraph 3) say a second peak larger than the first gives a positive TS, (c) the
    rule of Brandon et al. (2013), whose index the paper adopts (TS above 0.1 and r2 of the fit
    above 0.7). Reproduced when both values are within tolerance under one reading.
- id: other-cell-classes
  statement: The other NRe cells were 55 theta modulated (11.3%), 23 fast firing (4.7%), 21 weakly
    theta modulated (4.3%), 13 other spatially tuned (2.2%) and 309 unidentified low firing units
    (63.9%), of which 53 had a maximum frequency below 1 Hz.
  source: Materials and methods, Recording and statistical analysis, paragraph 2
  quote: 55 other theta modulated cells (11.3%); 23 fast firing cells (4.7%); 21 weakly-theta
    modulated cells (4.3%); 13 other spatially-tuned cells (2.2%). 309 cells (63.9%) were classified
    as unidentified low firing units ... Among unidentified low firing units 53 cells fired with
    maximum frequency lower than 1 Hz.
  expected:
  - {quantity: other theta modulated cells, value: 55, tolerance: 5.5, unit: cells}
  - {quantity: fast firing cells, value: 23, tolerance: 2.3, unit: cells}
  - {quantity: weakly theta modulated cells, value: 21, tolerance: 2.1, unit: cells}
  - {quantity: other spatially tuned cells, value: 13, tolerance: 1.3, unit: cells}
  - {quantity: unidentified low firing units, value: 309, tolerance: 30.9, unit: cells}
  - {quantity: unidentified units with maximum frequency below 1 Hz, value: 53, tolerance: 5.3, unit: cells}
  criterion: The paper defines none of these classes beyond their names, so they can be counted only
    from the authors' labels, on all the NRe units. Reproduced when all six counts are within
    tolerance. The counts are used and not the percentages, as 13 of 483 is 2.7% and not the
    printed 2.2%.
- id: units-recorded
  statement: In total 758 well-isolated units were recorded in 3 rats in nucleus reuniens and the
    adjacent anteromedial thalamic nucleus.
  source: Materials and methods, Recording and statistical analysis, paragraph 2
  quote: In total, 758 well-isolated units were recorded in 3 rats in NRe and the adjacent anteromedial
    thalamic nucleus (AM).
  expected:
  - {quantity: well-isolated units, value: 758, tolerance: 75.8, unit: units}
  - {quantity: rats, value: 3, tolerance: 0, unit: rats}
- id: fig1c-recording-sites
  statement: The electrode track and the estimated positions of the recorded HD cells lie in nucleus
    reuniens, predominantly in its lateral portion.
  source: Figure 1C; Materials and methods, Recording and statistical analysis, paragraph 2
  quote: Electrode tracks were localised predominantly in the lateral portion of NRe.
  criterion: Judged from histological sections, with cell positions estimated from the electrode depth
    of each session, the reconstructed track and the atlas of Paxinos and Watson (Methods,
    Histological analyses, paragraph 2). Reproduced when the sections and depths place the track
    and the HD cells within the NRe borders. The paper gives no number for this and says that
    tissue distortion was allowed for without saying how.
- id: fig1-light-dark
  statement: Turning the lights off and on again (light, dark, light, 20 min each) did not change the
    head directional activity of NRe cells, tested in 10 cells.
  source: Results, Changing visual conditions from light to dark to light does not affect HD cells;
    Results, Arena shape does not affect HD cells, paragraph 2 (the test); Figures 1D, 2A and 2D
  quote: Lighting conditions were systematically varied across foraging sessions for 10 cells. The
    animal foraged during light-dark-light sessions (each 20 min). Light removal did not affect NRe
    head directional activity
  criterion: &conditions A claim of absence, judged on the paper's test (Results, Arena shape does
    not affect HD cells, paragraph 2), paired two-sample t-tests for means over cells with
    Bonferroni correction. The measures are the five it lists, which are mean head direction, mean
    head direction for clockwise and for counter-clockwise movement (split at 120 degrees/s,
    Methods, Head direction analyses), peak head direction and peak firing rate, by definitions A
    and B. The paper does not state the significance level; 0.05 is the standard choice.
    Reproduced when no corrected test is significant, not reproduced when one is. OPEN are (1) the
    family for the correction, with readings (a) the five measures within one pair of conditions,
    (b) the five measures times all the pairs of conditions compared; and (2) the treatment of
    angles, with readings (a) degrees as they stand, as a t-test for means is written, (b) the
    difference between conditions taken the short way round the circle, needed for cells whose
    preferred direction is near 0/360 (as in Figure 2D). All are run. The mean and the largest
    change of each measure are reported either way.
- id: fig2-arena-shape
  statement: Changing the arena from circle to square (and back) had no effect on any of the 10 HD
    cells tested.
  source: Results, Arena shape does not affect HD cells, paragraphs 1 and 2; Figures 1D, 2A and 2D
  quote: There was no effect of environmental shape changes on any HD cells (n = 10).
  criterion: A claim of absence, judged as in fig1-light-dark, with the same test, measures, level
    and open readings, on the circle and square sessions of the same cells. Pairs are circle
    against square, and square against the second circle where there was one. When a cell has
    several circle sessions before the square, the paper does not say which is compared; readings
    (a) the last light session before the square, (b) the first light session of the sequence.
    Not reproduced when a corrected test is significant.
- id: fig2ad-example-peak-rates
  statement: Two example HD cells keep their tuning through light, dark, light and square sessions,
    with peak directional rates of 88.8, 91.4, 93.0 and 109.8 Hz in one and 40.3, 61.2, 49.5 and
    47.8 Hz in the other.
  source: Figure 2A and 2D, numbers beside the polar plots
  inferred: The rates are printed only in the figure, beside each polar plot; no sentence states
    them.
  expected:
  - {quantity: Figure 2A light 1 peak directional rate, value: 88.8, tolerance: 8.9, unit: Hz}
  - {quantity: Figure 2A dark peak directional rate, value: 91.4, tolerance: 9.1, unit: Hz}
  - {quantity: Figure 2A light 2 peak directional rate, value: 93.0, tolerance: 9.3, unit: Hz}
  - {quantity: Figure 2A square peak directional rate, value: 109.8, tolerance: 11.0, unit: Hz}
  - {quantity: Figure 2D light 1 peak directional rate, value: 40.3, tolerance: 4.0, unit: Hz}
  - {quantity: Figure 2D dark peak directional rate, value: 61.2, tolerance: 6.1, unit: Hz}
  - {quantity: Figure 2D light 2 peak directional rate, value: 49.5, tolerance: 5.0, unit: Hz}
  - {quantity: Figure 2D square peak directional rate, value: 47.8, tolerance: 4.8, unit: Hz}
  criterion: The highest rate of the tuning curve (definition A) in each session, under both smoothing
    readings. The cells are matched by the data's labels or by the direction and map of the panel,
    not by the rate. Reproduced when, under one reading, every value that can be matched is within
    tolerance; partially reproduced when more than half are.
- id: stable-across-days-counts
  statement: 22 HD cells were recorded on at least 2 consecutive days, 15 of them on three or more days
    and three on 14 or more days.
  source: Results, HD cells do not remap across days
  quote: 22 cells were recorded across at least 2 consecutive days (15 were recorded for three or more
    days, and three were stably recorded for 14 or more days.
  expected:
  - {quantity: cells recorded on at least 2 consecutive days, value: 22, tolerance: 2.2, unit: cells}
  - {quantity: cells recorded for three or more days, value: 15, tolerance: 1.5, unit: cells}
  - {quantity: cells recorded for 14 or more days, value: 3, tolerance: 0.3, unit: cells}
  criterion: Units on successive days are the same cell when their spike amplitude, height and duration
    match (Methods, Spatial analyses); the paper gives no bound for a match, so the authors' own
    matching is used where the data carry it. "Recorded for 14 or more days" can mean (a) days on
    which the cell was recorded, (b) the span from first to last day, as Figure 1D shows 8 recording
    days over a span of 16. Reproduced when the three counts are within tolerance under one reading.
- id: no-remapping-across-days
  statement: The preferred direction of NRe HD cells stayed stable across days, even in long
    recordings.
  source: Results, HD cells do not remap across days
  quote: Initial head direction remained stable across days, even for extended recordings), indicating no
    effect of time or sleep/wake cycle on their preferred directionality.
  criterion: For each cell recorded on two or more days, the preferred direction (definition B) in
    the first light, circular session of each day, and its change from the first day, taken the
    short way round the circle. The paper names no test or bound for stability across days. OPEN;
    readings (a) the paired t-test the paper uses between conditions, first against last day over
    cells, not significant at 0.05, (b) every cell within 22.5 degrees of its first day, half the
    45 degree extent that the legend of Figure 2 uses for one direction. Reproduced when both hold.
    When they differ, the author adopts the reading the paper best supports. The bound in (b) is
    borrowed from another analysis, so the outcome rests on an assumption.
- id: fig1d-sixteen-day-cell
  statement: One HD cell was recorded from day 1 to day 16, through light and dark sessions and
    circular and square arenas, with the same waveform and the same preferred direction.
  source: Figure 1D
  quote: representative recordings showing multi-day stability of HD cells ... a representative cell
    recorded on each day of 16 days (multiple transitions from light-dark-light, and environmental
    transformations from circle to square to circle).
  criterion: For the cell of Figure 1D (days 1, 2, 4, 11, 13, 14, 15 and 16 are shown), the preferred
    direction (definition B) and the mean waveform of each session shown. Reproduced when every
    session's preferred direction is within 22.5 degrees of day 1 (bound as in
    no-remapping-across-days, reading b, an assumption) and the spike amplitude, height and
    duration (the Methods' matching variables) are reported to be alike, with day 1 plus or minus
    its SD, the spread drawn in the figure, as the comparison. The peak directional rates printed
    in the figure vary widely (25.7, 80.8, 68.3, 102.1, 91.9, 15.4, 3.9 and 6.0 Hz) and are no
    part of the claim.
- id: fig2cf-first-minute
  statement: Head directional firing is present from the first minute of exposure to the arena,
    whatever its shape.
  source: Results, Temporal development of HD cells; Figure 2C and 2F
  quote: demonstrating head directional activity is present from the first minute of exposure to the
    environment (irrespective of environment shape).
  criterion: For the two cells of Figure 2, session light 1, with the windows of the legend, cumulative
    (0-1, 0-2, 0-4, 0-8, 0-16 and 0-20 min) and independent (0-1, 1-2, 2-4, 4-8, 8-16 and 16-20
    min). The paper shows trajectories and spikes and gives no measure. OPEN; readings (a) in the
    window 0-1 min the rate while the head is within 22.5 degrees of the preferred direction of the
    whole session (the 45 degree extent of the legend) is higher than the rate outside it, (b) the
    circular mean of the directions at the spikes of 0-1 min lies within 22.5 degrees of that
    preferred direction. The rule that all bins be sampled is not applied to single windows. Reproduced
    when both hold for both cells. The share of all HD cells for which they hold, and the same for
    first minutes in the square arena, are reported, as the text says "irrespective of environment
    shape" while the panels show the circle only.
- id: cw-ccw-separation-half
  statement: A separation angle, an offset between the tuning for clockwise and counter-clockwise head
    movements, is present in about 50% of the HD cells.
  source: Results, Separation angle (clockwise vs counter-clockwise) is present
  quote: Separation angle (the offset in mean peak firing rate for clockwise vs counter-clockwise head
    movements) is present in about 50% of recorded HD cells.
  expected:
  - {quantity: share of HD cells with a separation angle, value: 50, tolerance: 10, unit: "%"}
  criterion: Tuning curves (definition A) from samples with angular head velocity at or above 120
    degrees/s in the clockwise direction, and the same counter-clockwise (Methods, Head direction
    analyses). The tolerance is 10 points as the paper says "about". OPEN are (1) the offset, with
    readings (a) between the peak bins of the two curves, (b) between their mean directions
    (definition B); (2) when an offset counts as present, for which the paper gives no bound, with
    the reading of at least one 5 degree bin, the resolution of the curves; (3) how angular
    velocity is computed, with readings (a) between successive tracker samples, (b) from smoothed
    head direction (state the width). Reproduced when the share is within tolerance under one
    combination of (1) and (3). As (2) decides the share and is not stated, the share is also
    shown as a function of the bound, and the outcome rests on an assumption.
- id: cw-ccw-mean-direction
  statement: Over the whole population of NRe HD cells the mean head direction did not differ between
    clockwise and counter-clockwise movement.
  source: Results, Separation angle (clockwise vs counter-clockwise) is present
  quote: There were no significant differences between mean head direction measured in degrees for
    clockwise and counter-clockwise movement in the t test for paired two samples for means in the
    whole population of HD cells recorded in NRe.
  criterion: A claim of absence, judged on the paper's test, a paired two-sample t-test for means over
    all HD cells of mean head direction in degrees (definition B) for clockwise against
    counter-clockwise movement, split at 120 degrees/s (Methods, Head direction analyses).
    Reproduced when it is not significant at 0.05 (level not stated, standard choice), not
    reproduced when it is. OPEN is the treatment of angles; readings (a) degrees as they stand, the
    test as written, (b) the difference taken the short way round the circle. Angular velocity is
    open as in cw-ccw-separation-half. The mean difference is reported either way.
- id: fig2be-no-spatial-modulation
  statement: No NRe HD cell showed spatial or place cell modulation of its firing.
  source: Results, Spatial analyses; Figure 2B and 2E
  quote: All described HD cells were analysed to test for spatial/place cell modulation (OM). In no case
    was any spatial modulation of the HD cell signal detected
  criterion: The measures are those of Methods, Spatial analyses, on rate maps by definition D, which
    are spatial information in bits per spike, a place field as nine neighbouring pixels sharing a
    side above 20% of the peak rate, its size in pixels, and selectivity as the peak pixel rate over
    the mean rate. The eight maps of 45 degrees of head direction each (Figure 2B and 2E) are shown
    too. The paper gives no bound or null distribution for any of these. As its field rule is also
    met by a cell that fires all over the arena, the rule alone cannot decide. OPEN; readings
    (a) no spatial modulation means that the largest field is not confined, covering more than half
    of the visited pixels, after the author response, which says that the activity covers the
    entire arena or most of it, in the whole-session map, (b) the same in the map restricted to the
    45 degrees around the preferred direction, where the author response makes that argument. "More
    than half" stands for "most" and is an assumption. Reproduced when no HD cell is modulated,
    not reproduced when any is, with the number of cells given. If the readings differ and neither
    is defensible, the claim is methods_underspecified. The reviewers judged several cells to be
    place by HD cells, and the authors answered that a residual place representation is possible
    but not detected.
- id: fig3-theta-skipping-cells
  statement: NRe contains cells that skip theta cycles, with autocorrelations in which low and high
    peaks alternate at theta intervals; 12 are shown.
  source: Figure 3A and 3B; Results, Theta-cycle skipping cells do not carry a head-directional signal
  quote: found units firing in a fixed synchronous or anti-synchronous relationship with alternate theta
    cycles. We find a similar population of cells in NRe
  criterion: For each cell presented as theta skipping, the fit and index of theta-skipping-index.
    Reproduced when the second peak after the centre peak is larger than the first (TS above 0, the
    meaning the Methods give a positive index, Autocorrelation histograms, paragraph 3) in every
    such cell. The values printed in Figure 3 for cells 1 to 12 are 0.36, 0.38, 0.41, 0.37, 0.42,
    0.30, 0.32, 0.33, 0.33, 0.40, 0.14 and 0.12, and are compared where the cells can be matched.
- id: theta-skipping-index
  statement: In theta skipping cells the theta skipping index is always positive, 0.334 with SD 0.127,
    and the jump factor is 0.367 with SD 0.075.
  source: Results, Theta-cycle skipping cells do not carry a head-directional signal
  quote: The theta skipping index is always positive ([mean ± SD] 0.334 ± 0.127; jump factor ... 0.367 ±
    0.075
  expected:
  - {quantity: theta skipping index mean over cells, value: 0.334, tolerance: 0.127}
  - {quantity: jump factor mean over cells, value: 0.367, tolerance: 0.075}
  criterion: Per Methods, Autocorrelation histograms. The autocorrelogram of spike times at lags of
    -1000 to +1000 ms in 1 ms bins, not normalised, fitted with Equation 1 inside the parameter
    ranges given there (first frequency 12 pi to 24 pi, second 6 pi to 12 pi, which are 6 to 12 Hz
    and 3 to 6 Hz in rad/s; decay constants in ms). TS is equation 4 of Brandon et al. (2013),
    (p2 - p1) / max(p1, p2), where p1 and p2 are the fitted curve one and two theta cycles from the
    centre peak. The jump factor is a2 / (a1 + a2). Tolerances are the SDs the paper gives.
    Reproduced when both means are within tolerance and every cell has TS above 0; partially
    reproduced when one of these three fails. OPEN are (1) where a theta cycle is read, with
    readings (a) at the period of the fitted first frequency, as Brandon et al. do, (b) at the
    first two side peaks of the fitted curve, as the Methods word it ("the second peak after the
    centre peak"); (2) the cells averaged, with readings (a) all 19, (b) the 12 of Figure 3; (3)
    the session, when a cell has several, with readings (a) its first light session, (b) all its
    sessions pooled. The fitting routine and start values are not given; bounded nonlinear least
    squares from several starts is a standard choice.
- id: theta-skipping-frequencies
  statement: The two oscillations fitted to theta skipping cells have a frequency ratio of 2.00 (SD
    0.018), with a higher frequency of 8.670 Hz (SD 0.259) and a lower one of 4.334 Hz (SD 0.112).
  source: Results, Theta-cycle skipping cells do not carry a head-directional signal
  quote: frequency ratio ... of 2.00 ± 0.018). Frequencies (mean ± SD) of the higher and lower
    oscillations were 8.670 ± 0.259 Hz and 4.334 ± 0.112 Hz, respectively.
  expected:
  - {quantity: frequency ratio mean over cells, value: 2.0, tolerance: 0.018}
  - {quantity: higher frequency mean over cells, value: 8.67, tolerance: 0.259, unit: Hz}
  - {quantity: lower frequency mean over cells, value: 4.334, tolerance: 0.112, unit: Hz}
  criterion: From the fit of theta-skipping-index (Methods, Autocorrelation histograms), the two fitted
    frequencies, free of each other as the Methods say Equation 1 does not assume that one is half
    the other, and their ratio per cell. Tolerances are the SDs the paper gives. The cells and the
    session are open as in theta-skipping-index. Reproduced when the three means are within
    tolerance under one reading; partially reproduced when one or two are.
- id: fig3a-skipping-cells-no-hd
  statement: The theta cycle skipping cells of NRe do not carry a head direction signal.
  source: Results, Theta-cycle skipping cells do not carry a head-directional signal; Figure 3A
  quote: These cells, which do not carry a HD signal, are found only in NRe
  criterion: A claim of absence for which the paper names no test; it shows polar plots of two cells
    that follow the distributive prediction (green outline, Figure 3A). For each theta skipping
    cell, the tuning curve (definition A) and the prediction (definition C), judged by the same
    comparison as fig1a-hd-cells. Reproduced when no theta skipping cell has an observed peak rate
    more than twice the largest predicted rate, not reproduced when any has. The bound is
    definition E(b), so the outcome rests on an assumption. Mean vector lengths of theta skipping
    and HD cells are reported side by side.
- id: skipping-cells-only-in-nre
  statement: Theta cycle skipping cells were found only in nucleus reuniens and not in the surrounding
    nuclei, which makes them a marker of electrode depth.
  source: Results, Theta-cycle skipping cells do not carry a head-directional signal; Materials and
    methods, Recording and statistical analysis, paragraph 2
  quote: are found only in NRe, providing a physiological marker for electrode depth.
  criterion: Needs the units recorded outside NRe, such as the 275 of the 758 units not assigned to
    it. Reproduced when none of them is theta skipping by the readings of theta-skipping-prevalence
    and some NRe units are, not reproduced when any is. The Methods also use the co-localisation of
    HD and theta skipping cells to choose the animals for analysis, so within those animals the
    co-localisation is a selection rule and is not tested as a finding.
E
sed -i 's/criterion: &conditions A claim/criterion: A claim/' claims/jankowski-2014.yaml
python tools/claims_check.py claims/jankowski-2014.yaml paper/10.7554-elife.03075.txt
grep -niE '—|rather' claims/jankowski-2014.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/jankowski-2014.yaml'))['claims']
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c),[x['id'] for x in c if k not in x][:4])
for x in c[:3]:print(x.get('expected'))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i -E 's/quantity: peak directional rate, cell ([0-9]+),/quantity: peak directional rate of cell \1,/' claims/jankowski-2014.yaml
python - <<'E'
p='claims/jankowski-2014.yaml';s=open(p).read()
a="    tolerance under one reading; partially reproduced when one or two are.\n"
assert s.count(a)==1
s=s.replace(a,a+"  depends_on:\n  - theta-skipping-index\n");open(p,'w').write(s)
E
python tools/claims_check.py claims/jankowski-2014.yaml paper/10.7554-elife.03075.txt; grep -c . claims/jankowski-2014.yaml; grep -niE '—|rather' claims/jankowski-2014.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/jankowski-2014.yaml`, and the checker finds 0 problems. I didn't commit it or open any of the dataset's files.

**Text read**
- I read the version of record in full (PMC4115655), including the Methods. No PDF was supplied, so I read Figures 1 to 3 from the images on the eLife site, along with the decision letter and author response.
- The paper mentions "online material" and "supplementary figures", but the published XML lists no supplement apart from the dataset. The calculations it sends there are in the Methods, so I treated nothing as missing.
- The paper links no code. It defines its theta skipping index by citing equation 4 of Brandon et al. 2013, so I read that equation in [their paper](https://www.bu.edu/hasselmo/BrandonBogaardSchultheissHasselmo2013.pdf).

**Claims: 22**

| Field | Claims |
|---|---|
| Quotes | 20 (the other 2 are marked `inferred`, as their peak rates are printed only in Figures 1A and 2) |
| Expected values | 10 |
| Criteria | 21 (`units-recorded` rests on its numbers alone) |
| Statistics | 0, because the paper names its paired t-tests but prints no p-values, test statistics or intervals |

**Details the paper leaves open, with the readings named**
- **What counts as a head direction (HD) cell:** the authors' labels, or a peak rate more than twice the prediction from the rat's position. The twofold bound is my reading of Figure 1A.
- **Tuning curves:** with or without smoothing. The mean direction comes from the tuning curve or from the directions at the spikes.
- **Light/dark and arena shape tests:**
  - Bonferroni correction over five measures, or over five measures times all condition pairs.
  - Angles as raw degrees, or as the shortest way round the circle.
  - Which circle session is compared with the square one.
- **Clockwise/counter-clockwise separation ("about 50%"):** no bound is given for when it is present. I used at least one 5° bin. The offset is between peak bins or mean directions, and angular velocity is raw or smoothed.
- **Stability across days:** the paired t-test, or every cell within 22.5° of its first day. "14 or more days" means days recorded or total span.
- **First-minute firing:** a higher rate near the preferred direction, or the mean spike direction within 22.5° of it.
- **No spatial modulation:** no bound is given, and the paper's place-field rule can't decide alone. The largest field must cover more than half the visited pixels, in the whole map or in the preferred-direction map. This claim may end as `methods_underspecified`.
- **Theta skipping:**
  - Cells are chosen by label, by a positive index, or by Brandon's thresholds.
  - The peaks are read at the fitted period or at the first two side peaks.
  - The average is over 19 or 12 cells, from the first session or all sessions pooled.

**Missing or inconsistent in the paper**
- It gives no significance level (I used 0.05), rate-map pixel size (about 2 cm, measured from the figure), fitting routine, or definitions for the other cell classes.
- The cell class counts add to 482, not 483, and 13 of 483 is 2.7%, not the printed 2.2%.
- Two pairs of panels show the same map peak but different directional peaks (102.1 and 88.8 Hz; 22.7 and 25.7 Hz).
- The prevalence claims need all 483 nucleus reuniens units. The claim that theta skipping cells occur only there also needs the units recorded outside it.

## End of run

23 turns, 4 minutes, $1.54 at API prices, result: success.
