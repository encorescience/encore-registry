# dominguez-alvaro-2020 · claims · run 52155168748

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt; grep -rl "3GMJ-FEZ" --include=* . | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims | grep -i -E "dominguez|cano|montero|santuy"; ls papers papers/datasets | grep -i -E "dominguez|keys"; grep -n -i -A12 "dominguez-alvaro" papers/keys.yaml | head -60; cat papers/datasets/dominguez-alvaro-2020.yaml; grep -rl "3GMJ-FEZ" papers docs 2>/dev/null | head; ls tools docs
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -120
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhaa233.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhaa233.txt",
 "offset": 331
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/d; cd $TMPDIR/d && unzip -o -q $OLDPWD/paper/*.docx; ls -la word/media; cd $OLDPWD; python3 -I - "$TMPDIR/d/word/document.xml" <<'E'
import sys,re
import xml.etree.ElementTree as E
w='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
b=E.parse(sys.argv[1]).getroot().find(w+'body')
t=lambda p:''.join(x.text or '' for x in p.iter(w+'t'))
for e in b:
    if e.tag==w+'tbl':
        for r in e.iter(w+'tr'): print(' | '.join(' '.join(t(p) for p in c.iter(w+'p')) for c in r.findall(w+'tc')))
        print('---')
    else: print(t(e))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls claims/dominguez-alvaro* claims/cano* claims/*ebrains* 2>/dev/null; grep -l "archive: ebrains" claims/*.yaml | head; cat docs/archives/ebrains* 2>/dev/null | head -60; grep -n -i ebrains docs/archives.md | head
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def walk(o):
    if isinstance(o,dict):
        if '3gmj-fez' in json.dumps({k:v for k,v in o.items() if isinstance(v,str)}).lower():
            print({k:v for k,v in o.items() if k in('id','title','name','description','species','approaches','techniques','version')})
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
E
curl -s "https://api.datacite.org/dois/10.25493/3GMJ-FEZ" | python3 -c "
import json,sys
a=json.load(sys.stdin)['data']['attributes']; print(a['titles'],a['descriptions'])"
python3 - <<'E'
try:
    from scipy.stats import mannwhitneyu as mw, chi2_contingency as c, ttest_ind as t, f_oneway
except Exception as e: print(e); raise SystemExit
print('dens',mw([.41,.38,.38,.43],[.44,.44,.43,.41]),mw([406/986,436/1139,398/1059,450/1037],[457/1049,481/1089,496/1143,443/1090]))
A2=[101766,109320,113399,116757];A3=[116843,132252,121736,125900]
S2=[58790,71082,53681,80435];S3=[60978,67083,65338,76379]
P2=[1551,1605,1770,1598];P3=[1673,1859,1991,1779];Q2=[1252,1593,1331,1440];Q3=[1220,1444,1578,1354]
for n,a,b in [('AS/SS2',A2,S2),('AS/SS3',A3,S3),('per2',P2,Q2),('per3',P3,Q3),('ASlay',A2,A3),('SSlay',S2,S3),('ASperlay',P2,P3),('SSperlay',Q2,Q3)]: print(n,mw(a,b).pvalue,t(a,b).pvalue)
def ch(n,T):
    print(n,'yates',c(T).pvalue,'none',c(T,correction=False).pvalue)
ch('ratio',[[1553,137],[1747,130]])
ch('hs2',[[51,21],[1549-51,137-21]]);ch('hs3',[[58,22],[1746-58,129-22]])
ch('4x2 2',[[1285,200,51,13],[100,15,21,1]]);ch('4x2 3',[[1326,347,58,15],[85,20,22,2]])
ch('perf lay',[[200,1349],[347,1399]]);ch('mac lay',[[1285,264],[1326,420]]);ch('shape lay',[[1285,200,51,13],[1326,347,58,15]])
ch('perf2 as/ss',[[200,1349],[15,122]])
ch('head2',[[567,590],[13,111]]);ch('head3',[[639,728],[16,104]])
ch('shaft2',[[582,575],[109,15]]);ch('shaft3',[[716,651],[101,19]])
ch('AS sp/sh lay',[[575,582],[651,716]]);ch('SS',[[15,109],[19,101]])
ch('AS 3cat',[[567,8,582],[639,12,716]]);ch('AS4',[[567,8,284,298],[639,12,281,435]]);ch('SS4',[[13,2,31,78],[16,3,27,74]]);ch('SS3',[[13,2,109],[16,3,101]])
ch('ASheadshaft',[[567,582],[639,716]]);ch('SShs',[[13,109],[16,101]])
n=2760+0
print('allmac',(1285+1326+100+85)/(1549+137+1746+129),'AS mac',(1285+1326)/3295)
print(582/1281,567/1281,109/1281,13/1281,8/1281,2/1281,'|',716/1487,639/1487,101/1487,16/1487,12/1487,3/1487, 639/655,716/817,1367/1487,1157/1281)
E
```

**Agent calls Bash**

```bash
cp $TMPDIR/d/word/media/*.png $TMPDIR/; echo $TMPDIR; which libreoffice; ls claims/nagelhus-2023.yaml && head -40 claims/nagelhus-2023.yaml
```

Result: the fetched text is not kept.

```
/tmp/claude-1001
claims/nagelhus-2023.yaml
# Claims for Nagelhus, Andersson, Gonzalo Cogno, Moser & Moser (2023), "Object-centered population
# coding in CA1 of the hippocampus", Neuron 111, 2091-2104, on EBRAINS dataset 10.25493/Q0FG-1X8.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-20, protocol
# as stated in docs/protocol.md (pilot-10).
#
# Text read: the version of record (open access, CC BY), from the PDF supplied by a person, as
# extracted to paper/10.1016-j.neuron.2023.04.008.txt: main text, figure legends, STAR Methods and
# the Supplemental information (Supplementary Figures 1 to 8 and Supplementary Table 1). The legend
# of Supplementary Figure 7 is an image in the PDF and is missing from the text; it was read from
# PDF page 46. The CA3 p-values of Supplementary Figure 3F were read from PDF page 35. Supplementary
# Table 1 is garbled in the text (exponents of some p-values are lost); its values were read from PDF
# page 49.
#
# Code read: the paper's code on Zenodo (doi:10.5281/zenodo.7797252, "v1.0"), a snapshot of GitHub
# sebasoa/Object-centered-population-coding at tag v1.0, commit 4e4f5ac. It holds MATLAB functions
# for the object-tuning score (objectTuningScore.m, templateMatchingScore.m,
# shuffledTemplateMatchingScore.m, rateMapData.m, compareThreshold.m) and for the distance decoder
# (distanceDecoder.m, divideTrainingTesting.m, binningSpikeMatrix.m, equalDistanceEdges.m,
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
pip install --quiet --target $TMPDIR/py scipy 2>&1 | tail -2; PYTHONPATH=$TMPDIR/py python3 - <<'E'
from scipy.stats import mannwhitneyu as mw, chi2_contingency as c, ttest_ind as t
print('dens',mw([.41,.38,.38,.43],[.44,.44,.43,.41]),mw([406/986,436/1139,398/1059,450/1037],[457/1049,481/1089,496/1143,443/1090]))
A2=[101766,109320,113399,116757];A3=[116843,132252,121736,125900]
S2=[58790,71082,53681,80435];S3=[60978,67083,65338,76379]
P2=[1551,1605,1770,1598];P3=[1673,1859,1991,1779];Q2=[1252,1593,1331,1440];Q3=[1220,1444,1578,1354]
for n,a,b in [('AS/SS2',A2,S2),('AS/SS3',A3,S3),('per2',P2,Q2),('per3',P3,Q3),('ASlay',A2,A3),('SSlay',S2,S3),('ASperlay',P2,P3),('SSperlay',Q2,Q3)]: print(n,round(mw(a,b).pvalue,4),round(t(a,b).pvalue,4))
def ch(n,T):
    print(n,'yates %.3g'%c(T).pvalue,'none %.3g'%c(T,correction=False).pvalue)
ch('ratio',[[1553,137],[1747,130]])
ch('hs2',[[51,21],[1498,116]]);ch('hs3',[[58,22],[1688,107]])
ch('4x2 2',[[1285,200,51,13],[100,15,21,1]]);ch('4x2 3',[[1326,347,58,15],[85,20,22,2]])
ch('perf lay',[[200,1349],[347,1399]]);ch('mac lay',[[1285,264],[1326,420]]);ch('shape lay',[[1285,200,51,13],[1326,347,58,15]])
ch('SSshape lay',[[100,15,21,1],[85,20,22,2]])
ch('head2',[[567,590],[13,111]]);ch('head3',[[639,728],[16,104]])
ch('shaft2',[[582,575],[109,15]]);ch('shaft3',[[716,651],[101,19]])
ch('AS sp/sh lay',[[575,582],[651,716]]);ch('SS',[[15,109],[19,101]])
ch('AS 3cat',[[567,8,582],[639,12,716]]);ch('AS4',[[567,8,284,298],[639,12,281,435]]);ch('SS4',[[13,2,31,78],[16,3,27,74]]);ch('SS3',[[13,2,109],[16,3,101]])
ch('ASheadshaft',[[567,582],[639,716]]);ch('SShs',[[13,109],[16,101]])
print('allmac',(1285+1326+100+85)/(1549+137+1746+129),'AS mac',(1285+1326)/3295)
print([round(x*100,1) for x in (582/1281,567/1281,109/1281,13/1281,8/1281,2/1281,716/1487,639/1487,101/1487,16/1487,12/1487,3/1487, 567/580,582/691,639/655,716/817,1367/1487,1157/1281,575/1157,651/1367)])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image4.png"
}
```

```
dens MannwhitneyuResult(statistic=np.float64(2.0), pvalue=np.float64(0.10375367752098565)) MannwhitneyuResult(statistic=np.float64(2.0), pvalue=np.float64(0.11428571428571428))
AS/SS2 0.0286 0.0006
AS/SS3 0.0286 0.0
per2 0.0571 0.0418
per3 0.0286 0.0055
ASlay 0.0286 0.0234
SSlay 0.8857 0.8398
ASperlay 0.0571 0.0562
SSperlay 1.0 0.9637
ratio yates 0.203 none 0.181
hs2 yates 1.06e-10 none 2.41e-11
hs3 yates 5.15e-13 none 9.54e-14
4x2 2 yates 1.12e-09 none 1.12e-09
4x2 3 yates 3.27e-12 none 3.27e-12
perf lay yates 1.07e-07 none 8.28e-08
mac lay yates 9.11e-07 none 7.31e-07
shape lay yates 2.17e-06 none 2.17e-06
SSshape lay yates 0.562 none 0.562
head2 yates 5.72e-16 none 2.61e-16
head3 yates 3.11e-12 none 1.56e-12
[... 12 more lines not kept]
```

Result: no output.

Result: no output.

## Prompt

[Image: original 1792x2037, displayed at 1759x2000. Multiply coordinates by 1.02 to map to original image.]

Result: no output.

**Message**

[Image: original 2437x1755, displayed at 2000x1440. Multiply coordinates by 1.22 to map to original image.]

Result: no output.

**Message**

[Image: original 1881x2580, displayed at 1458x2000. Multiply coordinates by 1.29 to map to original image.]

**Agent calls Bash**

```bash
cat > claims/dominguez-alvaro-2020.yaml <<'E'
# Claims for Dominguez-Alvaro et al. (2020), "3D Ultrastructural Study of Synapses in the Human
# Entorhinal Cortex", Cerebral Cortex, doi:10.1093/cercor/bhaa233, on EBRAINS dataset 3GMJ-FEZ.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text served by PubMed Central (PMC7727377, open access JATS, flattened to
# paper/10.1093-cercor-bhaa233.txt): main text, Methods, legends and Tables 1 to 5. Supplement read
# from the .docx beside it: Supplementary Tables 1 to 4 and Supplementary Figures 1 to 4 with their
# legends. Main figures were read from their legends only (no PDF was supplied).
#
# Code: the paper links no analysis code. It names its software: EspINA 2.1.9 (segmentation, counting
# frame, SAS), R with the spatstat package (spatial analysis) and GraphPad Prism 7.00 (statistics).
# No repository was read.
#
# Data the paper used. Neuropil of the medial entorhinal cortex (EC), layers II and III, from
# autopsies of 4 men: AB1 (45 y), AB3 (53 y), IF10 (66 y; the Discussion says 65) and M16 (40 y).
# FIB/SEM image stacks, 5 nm/pixel in xy, 20 nm sections, 2048 x 1536 pixels; 3 stacks per case and
# layer, 12 per layer, 24 in all. Each synapse was segmented in 3D with EspINA. Variables per synapse:
# type (AS, asymmetric, excitatory; SS, symmetric, inhibitory), centroid, area and perimeter of the
# synaptic apposition surface (SAS), shape (macular, perforated, horseshoe, fragmented), and
# postsynaptic target (spine head, spine neck, spiny shaft, aspiny shaft, or not determined), and
# single or multiple synapses on a spine. Per stack: the counting frame (CF) volume.
#
# Points that apply to several claims.
# 1. Shrinkage. The Methods divide the values after processing by those before, giving factors of
#    0.90 (volume), 0.93 (area) and 0.97 (linear), and the tables are corrected. A corrected value is
#    thus the measured one divided by its factor. CF volumes are also corrected for fixation artifact
#    (3 to 16% of a stack). The paper cannot say whether deposited values are corrected. Where a
#    criterion says "shrinkage readings", they are (a) values as deposited and (b) values divided by
#    the factor; documentation in the dataset that says which applies settles it.
# 2. Unit of the size and density tests. The Methods do not state it. The paper's tables do for the
#    averages: the Table 3 means are the means of the four case means of Supplementary Table 2, and
#    the printed MW P = 0.03 is the exact two-sided P (0.0286) of two fully separated groups of four.
#    So Mann-Whitney (MW) tests of averages are on case means, n = 4 per group. The
#    Kolmogorov-Smirnov (KS) tests are of frequency distributions, whose P < 0.0001 cannot come from
#    four values, so they are on individual synapses pooled over cases.
# 3. The unit of the ANOVAs, and any post hoc test, are not stated and cannot be recovered. They are
#    open, and the criteria name the readings.
# 4. Normality and homoscedasticity decide between tests (Statistical Analysis), but the paper does
#    not name the tests of them. Each criterion uses the test the Results name.
# 5. The chi-square continuity correction is not stated. From the printed counts, the uncorrected
#    test gives the printed P = 0.18 (AS:SS by layer) and P = 0.30 (AS targets by layer), and the
#    corrected one does not. The uncorrected test is used.
# 6. Significance threshold: the paper states none. It reports P = 0.03 as a difference and P > 0.05
#    as none, so 0.05 is used, except where it prints "P > 0.01" for a KS test.
# 7. Tolerances are 10% of the reported value; for percentages below 0.5%, half of the last printed
#    digit (0.05), which is larger.
#
# Inconsistencies in the paper, for the author to know.
# - 3561 synapses (Abstract) is the total of the shape table (Table 4). Table 2 sums to 3567.
# - Supplementary Table 4 gives 100 layer II SS with a known target (8 on heads, 1 on a neck, 30 on
#   aspiny and 61 on spiny shafts); Table 5 and the text give 124 (13, 2, 31, 78).
# - The Results (Synaptic Size) report AS larger in layer III, and later (Synaptic Size and Shape) "no
#   differences" between layers; see as-size-by-shape-layers-similar.
# - The Discussion puts axospinous AS at 45 to 48%; Table 5 gives 49.7% (II) and 47.6% (III).
# - The layer II spine neck ANOVA is P < 0.0001 in the Results, p < 0.001 in Supplementary Figure 4.
schema_version: 2
paper: doi:10.1093/cercor/bhaa233
claims:
- id: synapse-counts
  statement: In layer II 2310 synapses were reconstructed in 3D and 1690 analyzed inside a counting
    frame volume of 4221 cubic micrometres; in layer III 2580 were reconstructed and 1877 analyzed
    in 4371 cubic micrometres.
  source: Results, Synaptic Density, paragraph 2; Table 2
  quote: In the layer II samples, a total of 2310 synapses were identified and reconstructed in 3D, of
    which 1690 synapses were analyzed ... in a total volume of 4221 μm 3 . Similarly, in the layer III
    samples, a total of 2580 synapses were identified and reconstructed in 3D, of which 1877 synapses
    were analyzed in a total volume of 4371 μm 3
  expected:
  - {quantity: "synapses reconstructed, layer II", value: 2310, tolerance: 231, unit: synapses}
  - {quantity: "synapses analyzed in the counting frame, layer II", value: 1690, tolerance: 169, unit: synapses}
  - {quantity: "counting frame volume, layer II", value: 4221, tolerance: 422.1, unit: um3}
  - {quantity: "synapses reconstructed, layer III", value: 2580, tolerance: 258, unit: synapses}
  - {quantity: "synapses analyzed in the counting frame, layer III", value: 1877, tolerance: 187.7, unit: synapses}
  - {quantity: "counting frame volume, layer III", value: 4371, tolerance: 437.1, unit: um3}
  criterion: Counts over the 12 stacks of each layer. Analyzed synapses are those left after
    discarding incomplete synapses and those touching the exclusion edges of the counting frame
    (Results, Synaptic Density, paragraph 2). Volumes are corrected for fixation artifact and
    shrinkage (Table 2 note); shrinkage readings as in header point 1, with factor 0.90.
    Reproduced when all six values are within tolerance, partially reproduced when some are.
- id: density-values
  statement: The mean synaptic density is 0.40 synapses per cubic micrometre in EC layer II (cases
    0.38 to 0.43) and 0.43 in layer III (cases 0.41 to 0.44).
  source: Results, Synaptic Density, paragraph 3; Table 2; Supplementary Table 1
  quote: The average synaptic density of the EC layer II was 0.40 synapses/μm 3 (with a range of
    0.38–0.43 synapses/μm 3 ... In layer III, synaptic density was 0.43 synapses/μm 3 (with a range of
    0.41–0.44 synapses/μm 3
  expected:
  - {quantity: "mean synaptic density, layer II", value: 0.40, tolerance: 0.04, unit: synapses/um3}
  - {quantity: "mean synaptic density, layer III", value: 0.43, tolerance: 0.043, unit: synapses/um3}
  criterion: Density is the number of synapses included in the counting frame divided by its volume
    (Results, Synaptic Density, paragraph 1), averaged over the four cases of a layer (Supplementary
    Table 1). Whether a case's density is its pooled count over its pooled volume, or the mean of its
    three stacks (Supplementary Table 1 gives a mean and SD per case), is not stated; both are
    readings. Shrinkage readings as in header point 1, with factor 0.90 on volume. The case ranges are
    reported and do not decide.
- id: density-layers-similar
  statement: Synaptic density does not differ between layers II and III.
  source: Results, Synaptic Density, paragraph 3; Supplementary Figure 1
  quote: No differences in synaptic density between layers were observed (MW, P = 0.18).
  statistics:
  - test: Mann-Whitney U-test
    p: 0.18
    n: 4 cases per layer (points of Supplementary Figure 1)
  criterion: A claim of absence, judged on the paper's test, an unpaired two-sided Mann-Whitney test
    (Statistical Analysis) of the densities of density-values between layers, one value per case (the
    points of Supplementary Figure 1, whose legend gives the test). Reproduced when P is 0.05 or
    more, not reproduced below. The difference of the layer means is given either way.
- id: as-ss-proportion
  statement: About 92% of synapses are asymmetric and 8% symmetric in layer II, and 93% and 7% in
    layer III.
  source: Results, Proportion of Excitatory and Inhibitory Synapses, paragraph 2; Table 2
  quote: In layer II of the EC, the proportion of AS:SS was 92:8, and in layer III this ratio was 93:7
  expected:
  - {quantity: "percentage AS, layer II", value: 91.90, tolerance: 9.19, unit: "%"}
  - {quantity: "percentage SS, layer II", value: 8.10, tolerance: 0.81, unit: "%"}
  - {quantity: "percentage AS, layer III", value: 92.84, tolerance: 9.284, unit: "%"}
  - {quantity: "percentage SS, layer III", value: 7.16, tolerance: 0.716, unit: "%"}
  criterion: Over the synapses analyzed in the counting frame. Table 2 gives mean and SD, and its
    values are the means of the four case percentages of Supplementary Table 1; the percentage of
    pooled counts is a second reading.
- id: as-ss-ratio-layers-similar
  statement: The ratio of asymmetric to symmetric synapses does not differ between layers II and III.
  source: Results, Proportion of Excitatory and Inhibitory Synapses, paragraph 2
  quote: chi-square (χ 2 ) tests were applied to 2 × 2 contingency tables, considering the two layers
    versus the two types of synapses, and no significant differences were found between layers (χ 2 ,
    P = 0.18)
  statistics:
  - test: chi-square test on a 2 x 2 table
    p: 0.18
    n: 1690 synapses in layer II and 1877 in layer III
  criterion: A claim of absence, judged on the paper's test, a chi-square test on the 2 x 2 table of
    layer by type, counts of the counting frame pooled over cases (Table 2), without continuity
    correction (header point 5). Reproduced when P is 0.05 or more, not reproduced below. The two
    ratios are given either way.
- id: spatial-random
  statement: In the stacks of both layers the synapse centroids fit complete spatial randomness, by
    the F, G and K functions.
  source: Results, Three-Dimensional Spatial Synaptic Distribution; Supplementary Figure 2
  quote: In the image stacks analyzed (12 from EC layer II and 12 from EC layer III), the three spatial
    statistics functions resembled the theoretical curve that simulates the random spatial
    distribution pattern, which indicated that synapses fitted a random spatial distribution model
  criterion: For each of the 24 stacks, the 3D F, G and K functions of the synapse centroids, with
    spatstat (Methods, Spatial Distribution Analysis of Synapses), against the envelope of 99
    simulations of a homogeneous Poisson process, over distances of 0 to 2000 nm (Supplementary
    Figure 2, legend and axes). The legend excuses the dead space of G at short distances, where
    synapses cannot overlap; it is taken as the distances at which the observed G is still zero.
    The paper leaves four details open. Points and window, (a) all synapses reconstructed in the stack
    in the stack's box, or (b) those of the counting frame in the counting frame's box. Edge
    correction, any that spatstat offers for the 3D functions, its first or default one for the main
    result and the others as readings. Rule for a fit, (a) the function stays inside the envelope at
    every distance, or (b) it leaves the envelope over no larger a share of distances than 95% of
    further Poisson simulations of the same stack do, since a pointwise envelope is left by chance.
    Number of stacks, for which the paper names no exception; the registry's usual 10% is allowed.
    Reproduced when all three functions fit in at least 22 of the 24 stacks, partially reproduced
    when they do in 12 to 21, not reproduced below. Rule (b) is the one better suited to the paper's
    word "resembled", when the two differ.
- id: as-area-larger-than-ss-layer2
  statement: In layer II the mean SAS area of asymmetric synapses (110,311 nm2) is larger than that of
    symmetric synapses (65,997 nm2), and the area distributions differ.
  source: Results, Synaptic Size, paragraph 2; Table 3
  quote: In layer II, the average area of the SAS for the AS was 110 311 nm 2 and 65 997 nm 2 in the case
    of SS ... it was found that the area of the AS was significantly larger than the area of the SS (MW,
    P = 0.03). This difference was also found in the frequency distribution of the area (KS, P <
    0.0001)
  statistics:
  - about: mean area, AS against SS
    test: Mann-Whitney U-test
    p: 0.03
  - about: frequency distribution of area, AS against SS
    test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
    n: 1553 AS and 137 SS
  expected:
  - {quantity: "mean SAS area of AS, layer II", value: 110311, tolerance: 11031.1, unit: nm2}
  - {quantity: "mean SAS area of SS, layer II", value: 65997, tolerance: 6599.7, unit: nm2}
  criterion: Means of the four case means (header point 2), over the synapses of the counting frame
    (Table 3 counts). Shrinkage readings as in header point 1, with factor 0.93. Two-sided
    Mann-Whitney test on case means, and two-sample KS test on pooled synapses. Reproduced when both
    means are within tolerance under one reading and both tests have P < 0.05 with AS larger;
    partially reproduced when AS are larger by the tests but a mean is outside, or only one test
    holds.
- id: as-larger-than-ss-layer3
  statement: In layer III both the SAS area (124,183 against 67,445 nm2) and the SAS perimeter (1826
    against 1399 nm) are larger in asymmetric than in symmetric synapses, in mean and in
    distribution.
  source: Results, Synaptic Size, paragraph 3; Table 3
  quote: In layer III, the average area of the SAS for AS was 124 183 nm 2 and 67 445 nm 2 in the case of
    SS ... it was found that both the area and the perimeter of the AS were significantly larger than
    the same parameters in the SS (MW, P = 0.03). These differences were also found in the frequency
    distributions of the area and perimeter (KS, P < 0.0001)
  statistics:
  - about: mean area and mean perimeter, AS against SS
    test: Mann-Whitney U-test
    p: 0.03
  - about: frequency distributions of area and perimeter, AS against SS
    test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
    n: 1747 AS and 130 SS
  expected:
  - {quantity: "mean SAS area of AS, layer III", value: 124183, tolerance: 12418.3, unit: nm2}
  - {quantity: "mean SAS area of SS, layer III", value: 67445, tolerance: 6744.5, unit: nm2}
  - {quantity: "mean SAS perimeter of AS, layer III", value: 1826, tolerance: 182.6, unit: nm}
  - {quantity: "mean SAS perimeter of SS, layer III", value: 1399, tolerance: 139.9, unit: nm}
  criterion: As for as-area-larger-than-ss-layer2, for area (factor 0.93) and perimeter (factor 0.97).
    Reproduced when the four means are within tolerance under one shrinkage reading and the four
    tests have P < 0.05 with AS larger; partially reproduced when AS are larger by at least one test
    but a mean is outside or another test fails.
- id: perimeter-layer2-values
  statement: In layer II the mean SAS perimeter is 1631 nm for asymmetric and 1404 nm for symmetric
    synapses.
  source: Table 3
  inferred: Numbers from Table 3; no sentence of the Results states them, and the text reports a test
    of the area only for layer II.
  expected:
  - {quantity: "mean SAS perimeter of AS, layer II", value: 1631, tolerance: 163.1, unit: nm}
  - {quantity: "mean SAS perimeter of SS, layer II", value: 1404, tolerance: 140.4, unit: nm}
  criterion: Means of the four case means (header point 2). Shrinkage readings as in header point 1,
    with factor 0.97.
- id: as-larger-in-layer3
  statement: Asymmetric synapses are larger in layer III than in layer II, in mean SAS area and in the
    distributions of area and perimeter.
  source: Results, Synaptic Size, paragraph 4; Figure 4A to 4C
  quote: Statistical comparisons between layers showed differences in the average size of the AS area
    (MW, P = 0.03; Fig. 4 A ). This statistical difference between layers was also found in the
    frequency distribution of the area and perimeter of AS (KS, P < 0.0001; Fig. 4 B , C ). In summary,
    AS in layer III were larger than in layer II
  statistics:
  - about: mean AS area, layer II against layer III
    test: Mann-Whitney U-test
    p: 0.03
    n: 4 cases per layer (points of Figure 4A)
  - about: frequency distributions of AS area and perimeter, layer II against layer III
    test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
    n: 1553 AS in layer II and 1747 in layer III
  criterion: Two-sided Mann-Whitney test of the case means of AS area between layers, and two-sample KS
    tests of AS area and of AS perimeter on pooled synapses (header point 2). Reproduced when all
    three have P < 0.05 with layer III larger; partially reproduced when one or two do.
- id: ss-size-layers-similar
  statement: The size of symmetric synapses does not differ between layers II and III.
  source: Results, Synaptic Size, paragraph 4
  quote: AS in layer III were larger than in layer II, whereas no differences were found for SS
  criterion: A claim of absence, judged on the paper's test for the same comparison in AS, a two-sided
    Mann-Whitney test of case means between layers (Results, Synaptic Size, paragraph 4; Statistical
    Analysis), for SS area and SS perimeter. The paper gives no P for SS. Reproduced when both P are
    0.05 or more, not reproduced when either is below. KS tests on pooled SS, which the paper used for
    AS, are shown as a variant. The differences of the means are given either way.
- id: shape-proportions-layer2
  statement: In layer II most asymmetric synapses are macular (83.0%), then perforated (12.9%),
    horseshoe (3.3%) and fragmented (0.8%); most symmetric synapses are macular (73%), then horseshoe
    (15.3%), perforated (11%) and fragmented (0.7%).
  source: Results, Synaptic Shape, paragraph 2; Figure 5A; Table 4
  quote: In layer II, a total of 1549 AS were identified and reconstructed in 3D, with 83% presenting a
    macular morphology, followed by 12.9% perforated, 3.3% horseshoe, and 0.8% fragmented ... with the
    majority presenting a macular morphology (73%). Of the remaining SS, 15.3% were horseshoe-shaped,
    11% were perforated, and 0.7% were fragmented
  expected:
  - {quantity: "macular, % of AS", value: 83.0, tolerance: 8.3, unit: "%"}
  - {quantity: "perforated, % of AS", value: 12.9, tolerance: 1.29, unit: "%"}
  - {quantity: "horseshoe, % of AS", value: 3.3, tolerance: 0.33, unit: "%"}
  - {quantity: "fragmented, % of AS", value: 0.8, tolerance: 0.08, unit: "%"}
  - {quantity: "macular, % of SS", value: 73.0, tolerance: 7.3, unit: "%"}
  - {quantity: "perforated, % of SS", value: 11.0, tolerance: 1.1, unit: "%"}
  - {quantity: "horseshoe, % of SS", value: 15.3, tolerance: 1.53, unit: "%"}
  - {quantity: "fragmented, % of SS", value: 0.7, tolerance: 0.07, unit: "%"}
  criterion: Percentages of counts pooled over cases, among synapses with a shape (Table 4 counts,
    1549 AS and 137 SS). Reproduced when all eight are within tolerance; partially reproduced when
    the order of the four shapes holds in AS and in SS but a percentage is outside.
- id: shape-proportions-layer3
  statement: In layer III most asymmetric synapses are macular (75.9%), then perforated (19.9%),
    horseshoe (3.3%) and fragmented (0.9%); most symmetric synapses are macular (65.9%), then
    horseshoe (17%), perforated (15.5%) and fragmented (1.6%).
  source: Results, Synaptic Shape, paragraph 3; Figure 5C; Table 4
  quote: Of these, the majority presented a macular morphology (75.9%), followed by perforated (19.9%)
    and horseshoe (3.3%), and only a small percentage of the AS presented a fragmented morphology
    (0.9%) ... Of a total of 129 SS, 65.9% had a macular morphology, 15.5% had a perforated shape, 17%
    were horseshoe-shaped, and 1.6% had a fragmented morphology
  expected:
  - {quantity: "macular, % of AS", value: 75.9, tolerance: 7.59, unit: "%"}
  - {quantity: "perforated, % of AS", value: 19.9, tolerance: 1.99, unit: "%"}
  - {quantity: "horseshoe, % of AS", value: 3.3, tolerance: 0.33, unit: "%"}
  - {quantity: "fragmented, % of AS", value: 0.9, tolerance: 0.09, unit: "%"}
  - {quantity: "macular, % of SS", value: 65.9, tolerance: 6.59, unit: "%"}
  - {quantity: "perforated, % of SS", value: 15.5, tolerance: 1.55, unit: "%"}
  - {quantity: "horseshoe, % of SS", value: 17.0, tolerance: 1.7, unit: "%"}
  - {quantity: "fragmented, % of SS", value: 1.6, tolerance: 0.16, unit: "%"}
  criterion: As for shape-proportions-layer2, with the Table 4 counts of layer III (1746 AS and 129
    SS).
- id: horseshoe-more-ss-layer2
  statement: In layer II symmetric synapses make up 29.2% of horseshoe-shaped synapses, more than
    their general share (about 7%, as in macular synapses).
  source: Results, Synaptic Shape, paragraph 2; Figure 5B
  quote: while it changed significantly in the case of the horseshoe synapses, where 70.8% were AS and
    29.2% were SS (χ 2 , p < 0.0001). Thus, SS showing a horseshoe shape were more frequent than
    expected according to the general proportion of SS (7%)
  statistics:
  - test: chi-square test
    p: 0.0001
    p_relation: "<"
  expected:
  - {quantity: "SS, % of horseshoe synapses, layer II", value: 29.2, tolerance: 2.92, unit: "%"}
  - {quantity: "SS, % of macular synapses, layer II", value: 7.2, tolerance: 0.72, unit: "%"}
  criterion: Counts pooled over cases. A chi-square test on a contingency table of type by shape
    (Statistical Analysis). The table is not stated; the readings are (a) horseshoe against all other
    shapes, 2 x 2, and (b) all four shapes, 4 x 2. Reproduced when the percentages are within
    tolerance and P < 0.05 with SS over-represented among horseshoe synapses; partially reproduced
    when the test holds but a percentage is outside.
- id: horseshoe-more-ss-layer3
  statement: In layer III symmetric synapses make up 27.5% of horseshoe-shaped synapses, more than
    their general share (6% of macular synapses).
  source: Results, Synaptic Shape, paragraph 3; Figure 5D
  quote: 94% of the macular morphology synapses were AS, whereas 6% were SS ... this changed
    significantly in the case of horseshoe-shaped synapses, where 72.5% were AS and 27.5% were SS (χ 2
    , p < 0.0001)
  statistics:
  - test: chi-square test
    p: 0.0001
    p_relation: "<"
  expected:
  - {quantity: "SS, % of horseshoe synapses, layer III", value: 27.5, tolerance: 2.75, unit: "%"}
  - {quantity: "SS, % of macular synapses, layer III", value: 6, tolerance: 0.6, unit: "%"}
  criterion: As for horseshoe-more-ss-layer2, in layer III.
- id: as-shape-layers-differ
  statement: Asymmetric synapses of layer III are less often macular and more often perforated than
    those of layer II.
  source: Results, Synaptic Shape, paragraph 3; Figure 5A and 5C
  quote: A significantly lower number of macular AS and a significantly higher number of perforated AS
    were found compared with layer II (χ 2 , P < 0.0001)
  statistics:
  - test: chi-square test
    p: 0.0001
    p_relation: "<"
    n: 1549 AS in layer II and 1746 in layer III
  criterion: Chi-square test on AS counts pooled over cases, layer by shape (Statistical Analysis). The
    table is not stated; the readings are (a) two 2 x 2 tables, macular against the rest and
    perforated against the rest, and (b) one table of the four shapes by layer. Reproduced when
    P < 0.05 with the macular share lower and the perforated share higher in layer III; partially
    reproduced when only one of the two shapes differs.
- id: macular-as-smaller
  statement: In both layers macular asymmetric synapses have a smaller SAS area and perimeter than
    perforated, horseshoe or fragmented ones.
  source: Results, Synaptic Size and Shape, paragraph 2; Supplementary Figure 3B to 3E
  quote: in both layer II and III samples, the area and perimeter of the macular AS were significantly
    smaller than the area and the perimeter of the perforated, horseshoe or fragmented AS (ANOVA, P <
    0.001
  statistics:
  - test: ANOVA
    p: 0.001
    p_relation: "<"
  criterion: One-way ANOVA (Statistical Analysis) of AS area and of AS perimeter over the four shapes,
    in each layer, four ANOVAs. Two details are open. Unit, (a) individual synapses or (b) the mean
    per case and shape. Comparison of macular with each other shape, (a) the ANOVA with the order of
    the means, or (b) pairwise tests after it; no post hoc test is named, and Tukey's is used as a
    standard choice. Reproduced when all four ANOVAs have P < 0.05 and macular has the smallest mean
    (and, under (b), differs from each other shape at 0.05); partially reproduced when that holds for
    one to three of them.
- id: ss-shape-size-not-significant
  statement: Macular symmetric synapses also tend to be smaller than those of other shapes, but not
    significantly.
  source: Results, Synaptic Size and Shape, paragraph 2
  quote: This tendency was also observed in SS (but no significant differences were found).
  criterion: The paper names no separate test for SS; it is the test of the same paragraph, as in
    macular-as-smaller, on SS area and perimeter in each layer, with the same open unit, (a)
    individual synapses or (b) case means. A shape with fewer than two values (one fragmented SS in
    layer II, Table 4) cannot give a variance; it is kept in the ANOVA, and the result without it is
    shown. The absence is judged on the ANOVA. Reproduced when no ANOVA has P < 0.05 and
    the macular mean is below the mean of the other shapes together for area and perimeter in both
    layers; partially reproduced when no ANOVA is significant but the tendency fails somewhere; not
    reproduced when an ANOVA is significant. If the units disagree, case means are the better
    supported (header point 2).
- id: as-size-by-shape-layers-similar
  statement: In the analysis by synaptic shape, the area and perimeter of asymmetric synapses do not
    differ between the two layers, in average or in distribution.
  source: Results, Synaptic Size and Shape, paragraph 3
  quote: No differences were found in the synaptic size (measured as the average of the AS area and
    perimeter) between the two layers (MW, P > 0.05). No differences were found in the frequency
    distribution of the area and perimeter of AS (KS, P > 0.01).
  statistics:
  - about: average AS area and perimeter, layer II against layer III
    test: Mann-Whitney U-test
    p: 0.05
    p_relation: ">"
  - about: frequency distributions of AS area and perimeter, layer II against layer III
    test: Kolmogorov-Smirnov test
    p: 0.01
    p_relation: ">"
  criterion: As worded, for all AS, the sentence contradicts Results, Synaptic Size, paragraph 4
    (as-larger-in-layer3). It stands in the section that analyzes size "according to synaptic
    shape", so it is read as a comparison of each shape between layers. A claim of absence, judged
    on the paper's tests, for each of the four AS shapes, on area and perimeter, with a two-sided
    Mann-Whitney test of case means (threshold 0.05) and a two-sample KS test of pooled synapses
    (threshold 0.01, as printed). Reproduced when none finds a difference, not reproduced when any
    does; every P and difference is listed. The test on all AS pooled is shown for comparison and does
    not decide.
- id: targets-layer2
  statement: In layer II, of 1157 asymmetric synapses with a known target 50.3% are on dendritic shafts
    (25.8% spiny, 24.5% aspiny), 49.0% on spine heads and 0.7% on spine necks; of 124 symmetric ones
    88% are on shafts (63% spiny, 25% aspiny), 10.4% on heads and 1.6% on necks.
  source: Results, Study of the Postsynaptic Elements, paragraph 2; Table 5
  quote: 50.3% of the AS were established on dendritic shafts (25.8% on dendritic shafts with spines and
    24.5% on dendritic shafts without spines), 49.0% of the AS were established on spine heads and
    0.7% on spine necks. In the case of SS, 88% were established on dendritic shafts (63% on dendritic
    shafts with spines and 25% on dendritic shafts without spines), whereas 10.4% were established on
    spine heads, and the remaining 1.6% were on spine necks
  expected:
  - {quantity: "AS on spine heads", value: 49.0, tolerance: 4.9, unit: "%"}
  - {quantity: "AS on spine necks", value: 0.7, tolerance: 0.07, unit: "%"}
  - {quantity: "AS on aspiny shafts", value: 24.5, tolerance: 2.45, unit: "%"}
  - {quantity: "AS on spiny shafts", value: 25.8, tolerance: 2.58, unit: "%"}
  - {quantity: "SS on spine heads", value: 10.4, tolerance: 1.04, unit: "%"}
  - {quantity: "SS on spine necks", value: 1.6, tolerance: 0.16, unit: "%"}
  - {quantity: "SS on aspiny shafts", value: 25.0, tolerance: 2.5, unit: "%"}
  - {quantity: "SS on spiny shafts", value: 63.0, tolerance: 6.3, unit: "%"}
  criterion: Percentages of counts pooled over cases (Table 5), among synapses whose target was
    determined; truncated elements are discarded (Methods, Synaptic Three-Dimensional Analysis,
    paragraph 3). Reproduced when all eight are within tolerance; partially reproduced when the AS
    values are and the SS ones are not, or when SS are mostly on shafts and AS split about equally
    but values are outside. For SS, Supplementary Table 4 sums to 100 synapses, not 124 (header); the
    result is compared with both and the match is said, but Table 5 decides.
- id: targets-layer3
  statement: In layer III, of 1367 asymmetric synapses with a known target 52.4% are on dendritic
    shafts (31.8% spiny, 20.6% aspiny), 46.7% on spine heads and 0.9% on necks; of 120 symmetric ones
    61.7% are on spiny and 22.5% on aspiny shafts, 13.3% on heads and 2.5% on necks.
  source: Results, Study of the Postsynaptic Elements, paragraph 5; Table 5
  quote: 52.4% of the AS were located on dendritic shafts (20.6% on dendritic shafts without spines,
    31.8% on dendritic shafts with spines), whereas 46.7% of AS were established on spine heads and
    0.9% on necks. Most of the SS were established on dendritic shafts (61.7% on dendritic shafts with
    spines and 22.5% on dendritic shafts without spines), whereas 13.3% were found on spine heads and
    2.5% on necks
  expected:
  - {quantity: "AS on spine heads", value: 46.7, tolerance: 4.67, unit: "%"}
  - {quantity: "AS on spine necks", value: 0.9, tolerance: 0.09, unit: "%"}
  - {quantity: "AS on aspiny shafts", value: 20.6, tolerance: 2.06, unit: "%"}
  - {quantity: "AS on spiny shafts", value: 31.8, tolerance: 3.18, unit: "%"}
  - {quantity: "SS on spine heads", value: 13.3, tolerance: 1.33, unit: "%"}
  - {quantity: "SS on spine necks", value: 2.5, tolerance: 0.25, unit: "%"}
  - {quantity: "SS on aspiny shafts", value: 22.5, tolerance: 2.25, unit: "%"}
  - {quantity: "SS on spiny shafts", value: 61.7, tolerance: 6.17, unit: "%"}
  criterion: As for targets-layer2, in layer III, where Table 5 and Supplementary Table 4 agree.
- id: target-preference-layer2
  statement: In layer II asymmetric synapses prefer spine heads and symmetric synapses prefer dendritic
    shafts. The AS:SS ratio is 98:2 on spine heads and 84:16 on shafts, against 92:8 overall.
  source: Results, Study of the Postsynaptic Elements, paragraph 3; Figure 6A
  quote: Considering all types of synapses established on the spine heads, the proportion of AS:SS was
    98:2, whereas in those established on dendritic shafts, this proportion was 84:16 ... the AS showed
    a preference for the spine heads, whereas the SS showed a preference for the dendritic shafts (χ 2
    , P <0.0001
  statistics:
  - test: chi-square test
    p: 0.0001
    p_relation: "<"
  expected:
  - {quantity: "SS, % of synapses on spine heads, layer II", value: 2, tolerance: 0.5, unit: "%"}
  - {quantity: "SS, % of synapses on dendritic shafts, layer II", value: 16, tolerance: 1.6, unit: "%"}
  criterion: Counts pooled over cases, among synapses with a known target. The tolerance on 2% is the
    rounding of the printed ratio, which is wider than 10%. A chi-square test on a contingency table
    of type by target (Statistical Analysis). The table is not stated; the readings are (a) heads
    against shafts, 2 x 2, (b) each target against the rest, and (c) heads, necks and shafts, 3 x 2.
    Reproduced when both percentages are within tolerance and P < 0.05 with AS over-represented on
    heads and SS on shafts; partially reproduced when the test holds but a percentage is outside.
- id: target-preference-layer3
  statement: In layer III asymmetric synapses prefer spine heads and symmetric synapses prefer
    dendritic shafts. The AS:SS ratio is 98:2 on spine heads and 88:12 on shafts, against 92:8
    overall.
  source: Results, Study of the Postsynaptic Elements, paragraphs 6 and 7; Figure 6C
  quote: Analysis of synapses established on spine heads showed an AS:SS ratio of 98:2, whereas in
    dendritic shafts, the AS:SS ratio was 88:12 ... it could be concluded that the AS presented
    preference for the spine heads and the SS for the dendritic shafts (χ 2 , P < 0.0001
  statistics:
  - test: chi-square test
    p: 0.0001
    p_relation: "<"
  expected:
  - {quantity: "SS, % of synapses on spine heads, layer III", value: 2, tolerance: 0.5, unit: "%"}
  - {quantity: "SS, % of synapses on dendritic shafts, layer III", value: 12, tolerance: 1.2, unit: "%"}
  criterion: As for target-preference-layer2, in layer III.
- id: joint-type-target-layer2
  statement: Of all layer II synapses with a known target, 45.4% are asymmetric on shafts, 44.3%
    asymmetric on spine heads, 8.5% symmetric on shafts, 1.0% symmetric on heads, and 0.6% and 0.2%
    asymmetric and symmetric on necks.
  source: Results, Study of the Postsynaptic Elements, paragraph 4; Figure 6B
  quote: 45.4% of layer II synapses were AS established on dendritic shafts, closely followed by AS on
    spine heads (44.3%), whereas 8.5% were SS on dendritic shafts, and 1.0% were SS on spine heads. The
    two least frequent types of synapses were AS and SS established on spine necks (0.6% and 0.2%,
    respectively
  expected:
  - {quantity: "AS on shafts", value: 45.4, tolerance: 4.54, unit: "%"}
  - {quantity: "AS on spine heads", value: 44.3, tolerance: 4.43, unit: "%"}
  - {quantity: "SS on shafts", value: 8.5, tolerance: 0.85, unit: "%"}
  - {quantity: "SS on spine heads", value: 1.0, tolerance: 0.1, unit: "%"}
  - {quantity: "AS on spine necks", value: 0.6, tolerance: 0.06, unit: "%"}
  - {quantity: "SS on spine necks", value: 0.2, tolerance: 0.05, unit: "%"}
  criterion: Percentages of all synapses with a known target in the layer, AS and SS together, pooled
    over cases. The printed values follow from the Table 5 counts this way (582 of 1281 is 45.4%).
    Reproduced when all six are within tolerance; partially reproduced when the order of the six
    holds but a value is outside.
- id: joint-type-target-layer3
  statement: Of all layer III synapses with a known target, 48.1% are asymmetric on shafts, 43.0%
    asymmetric on spine heads, 6.8% symmetric on shafts, 1.1% symmetric on heads, and 0.8% and 0.2%
    asymmetric and symmetric on necks.
  source: Results, Study of the Postsynaptic Elements, paragraph 8; Figure 6D
  quote: 48.1% were AS on dendritic shafts, followed by AS on spine heads (43.0%), whereas 6.8% were SS on
    dendritic shafts, and 1.1% were SS on spine heads. The less frequent types of synapses were AS and
    SS established on spine necks (0.8% and 0.2%, respectively
  expected:
  - {quantity: "AS on shafts", value: 48.1, tolerance: 4.81, unit: "%"}
  - {quantity: "AS on spine heads", value: 43.0, tolerance: 4.3, unit: "%"}
  - {quantity: "SS on shafts", value: 6.8, tolerance: 0.68, unit: "%"}
  - {quantity: "SS on spine heads", value: 1.1, tolerance: 0.11, unit: "%"}
  - {quantity: "AS on spine necks", value: 0.8, tolerance: 0.08, unit: "%"}
  - {quantity: "SS on spine necks", value: 0.2, tolerance: 0.05, unit: "%"}
  criterion: As for joint-type-target-layer2, in layer III.
- id: targets-layers-similar
  statement: The split of asymmetric and of symmetric synapses between spines and dendritic shafts does
    not differ between layers II and III.
  source: Results, Study of the Postsynaptic Elements, paragraph 9
  quote: Statistical comparisons of the proportion of AS (χ 2 , P = 0.30) and SS (χ 2 , P = 0.46)
    established on spines and dendritic shafts did not show differences between layers II and III.
  statistics:
  - about: AS on spines against shafts, layer II against layer III
    test: chi-square test
    p: 0.3
    n: 1157 AS in layer II and 1367 in layer III
  - about: SS on spines against shafts, layer II against layer III
    test: chi-square test
    p: 0.46
    n: 124 SS in layer II and 120 in layer III
  criterion: A claim of absence, judged on the paper's test, a chi-square test on the 2 x 2 table of
    layer by target, spines (heads and necks) against dendritic shafts, for AS and for SS, counts
    pooled over cases, without continuity correction (header point 5; this table gives the printed
    P = 0.30 for AS from the Table 5 counts, while for SS it gives 0.40, not 0.46). Reproduced when
    both P are 0.05 or more, not reproduced when either is below. The table with spiny and aspiny
    shafts apart is shown as a variant and does not decide, since the sentence names spines and shafts
    only.
- id: spine-head-multiplicity
  statement: Most spine heads with a synapse carry a single asymmetric synapse (90.3% in layer II,
    89.6% in layer III), then two asymmetric (5.5%, 6.1%), then one asymmetric and one symmetric
    (3.8%, 3.7%); a single symmetric synapse is rare (0.4%, 0.3%), as are two symmetric in layer III
    (0.3%).
  source: Results, Study of the Postsynaptic Elements, paragraph 10; Figure 7
  quote: In layer II, the most frequent finding was a single AS per head (90.3%), followed by two AS
    (5.5%), whereas 3.8% had one AS and one SS on a head, and the frequency of a single SS per head was
    very low (0.4%; Fig. 7 ). Likewise, in layer III, the most frequent finding was the presence of a
    single AS on a head (89.6%), followed by two AS (6.1%), whereas only 3.7% had one AS and one SS on
    the same head
  expected:
  - {quantity: "one AS, layer II", value: 90.3, tolerance: 9.03, unit: "%"}
  - {quantity: "two AS, layer II", value: 5.5, tolerance: 0.55, unit: "%"}
  - {quantity: "one AS and one SS, layer II", value: 3.8, tolerance: 0.38, unit: "%"}
  - {quantity: "one SS, layer II", value: 0.4, tolerance: 0.05, unit: "%"}
  - {quantity: "one AS, layer III", value: 89.6, tolerance: 8.96, unit: "%"}
  - {quantity: "two AS, layer III", value: 6.1, tolerance: 0.61, unit: "%"}
  - {quantity: "one AS and one SS, layer III", value: 3.7, tolerance: 0.37, unit: "%"}
  - {quantity: "one SS, layer III", value: 0.3, tolerance: 0.05, unit: "%"}
  - {quantity: "two SS, layer III", value: 0.3, tolerance: 0.05, unit: "%"}
  criterion: Per layer, pooled over cases, with synapses on necks left out (Figure 7 legend). The
    denominator is not stated. The readings are (a) spine heads, which the wording "per head"
    supports, and (b) synapses on spine heads; each with other combinations left out of the
    denominator (Figure 7 legend) or kept in it. Reproduced when all nine are within tolerance under
    one reading; partially reproduced when the order one AS, two AS, one AS with one SS holds in both
    layers but a value is outside.
- id: neck-as-smaller-layer2
  statement: In layer II asymmetric synapses on spine necks are smaller than those on spine heads or
    dendritic shafts.
  source: Results, Postsynaptic Elements and Synaptic Size, paragraph 2; Supplementary Figure 4A and 4C
  quote: In layer II, AS established on spine necks were smaller than AS established on dendritic heads or
    shafts (ANOVA, P < 0.0001
  statistics:
  - test: ANOVA
    p: 0.0001
    p_relation: "<"
    n: 1157 AS (567 on heads, 8 on necks, 582 on shafts; Table 5)
  criterion: One-way ANOVA (Statistical Analysis) of AS size over three targets, heads, necks and
    shafts (Supplementary Figure 4), for area and for perimeter (paragraph 1 of the section names
    both). Two details are open. Unit, (a) individual synapses or (b) the mean per case and target.
    Comparison of necks with the others, (a) the ANOVA with the order of the means, or (b) pairwise
    tests after it; no post hoc test is named, and Tukey's is used as a standard choice. Reproduced
    when for both measures the ANOVA has P < 0.05 and necks have the smallest mean (and, under (b),
    differ from heads and from shafts at 0.05); partially reproduced when that holds for one measure.
- id: target-as-size-similar-layer3
  statement: In layer III the size of asymmetric synapses does not differ between spine heads, spine
    necks and dendritic shafts.
  source: Results, Postsynaptic Elements and Synaptic Size, paragraph 2; Supplementary Figure 4B and 4D
  quote: in the samples from layer III, no statistically significant differences were found in the size of
    the AS established on spine heads, spine necks, or dendritic shafts (ANOVA, P > 0.05
  statistics:
  - test: ANOVA
    p: 0.05
    p_relation: ">"
    n: 1367 AS (639 on heads, 12 on necks, 716 on shafts; Table 5)
  criterion: A claim of absence, judged on the paper's test, the one-way ANOVA of
    neck-as-smaller-layer2 in layer III, for area and for perimeter. Reproduced when both P are 0.05
    or more, not reproduced when either is below. The unit is open, (a) individual synapses or (b)
    the mean per case and target; both are run, and if they disagree case means are the better
    supported (header point 2), as an assumption. The group means are given either way.
- id: target-size-layers-similar
  statement: The mean size of synapses on a given postsynaptic element does not differ between layers.
  source: Results, Postsynaptic Elements and Synaptic Size, paragraph 3
  quote: The comparison between layers regarding the size of the synapses according to the postsynaptic
    element did not show any difference (MW, p > 0.05).
  statistics:
  - test: Mann-Whitney U-test
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test, a two-sided Mann-Whitney test of case
    means (header point 2) between layers, for area and perimeter, on spine heads, spine necks and
    dendritic shafts (the elements of Supplementary Figure 4). It is judged on AS, since the
    paragraph before says that SS were too few to test; SS are shown. Reproduced when no P is below
    0.05, not reproduced when any is. A case with no synapse on an element is left out of that test
    and counted. The differences are given either way.
- id: shaft-as-perimeter-distribution
  statement: Among asymmetric synapses on dendritic shafts the distribution of SAS perimeter differs
    between layers, with larger synapses more frequent in layer III.
  source: Results, Postsynaptic Elements and Synaptic Size, paragraph 3
  quote: we found differences between layers regarding the frequency distribution of the SAS perimeter of
    the AS established on dendritic shafts (KS, p = 0.0005)—larger synapses were more frequent on the
    dendritic shafts in layer III
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.0005
    n: 582 AS on shafts in layer II and 716 in layer III (Table 5)
  criterion: Two-sample, two-sided KS test (Statistical Analysis) of the SAS perimeter of individual AS
    on dendritic shafts, spiny and aspiny together, pooled over cases, layer II against layer III.
    Reproduced when P < 0.05 and the median perimeter is larger in layer III; not reproduced
    otherwise.
- id: overall-macular-as-even-targets
  statement: Taking both layers together, 78% of synapses are macular and 21% have a complex shape, and
    synapses are split almost equally between dendritic shafts and spines.
  source: Discussion, paragraph 1; Discussion, Shape and Size of the Synapses, paragraph 3
  quote: regardless of the layer, most synapses are AS and display a macular shape—and there is an almost
    equal split between the targeting of dendritic shafts and spines ... Most EC synapses presented a
    macular shape (taking both layers together, 78% were macular), whereas 21% were the more
    complex-shaped synapses
  expected:
  - {quantity: "macular synapses, both layers", value: 78, tolerance: 7.8, unit: "%"}
  - {quantity: "perforated, horseshoe and fragmented synapses, both layers", value: 21, tolerance: 2.1, unit: "%"}
  criterion: Shape percentages of all synapses with a shape, AS and SS and both layers pooled (Table 4
    counts); AS alone is a second reading. For the split, the paper gives no bound for "almost
    equal", and which synapses are meant is open, (a) AS (Table 5 gives 50.3% and 52.4% on shafts) or
    (b) all synapses with a known target (Figure 6, 53.9% and 54.9% from the printed percentages).
    The split holds when, in each layer, the share on shafts is within 10% of the paper's own
    value for that reading. Reproduced when the shape percentages and the split hold, partially
    reproduced when one does.
E
python tools/claims_check.py claims/dominguez-alvaro-2020.yaml paper/10.1093-cercor-bhaa233.txt
grep -n -i "rather\|—" claims/dominguez-alvaro-2020.yaml
python3 -c "
import yaml;c=yaml.safe_load(open('claims/dominguez-alvaro-2020.yaml'))['claims']
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')})"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/dominguez-alvaro-2020.yaml`. The quote checker reports 0 problems, and nothing is committed.

**Text read**
- **Main text:** the full PubMed Central text (PMC7727377), with Methods, legends and Tables 1 to 5.
- **Supplement:** Supplementary Tables 1 to 4 and Supplementary Figures 1 to 4, from the `.docx`.
- **Code:** the paper links no analysis code. It only names EspINA, spatstat and GraphPad Prism.
- **Dataset:** I read only its title and description.

**Claims:** 32 in total. 31 have quotes and 1 is inferred (layer II perimeters, which appear only in Table 3). 17 have statistics, 18 have expected values, and all 32 have criteria. All use the dataset itself.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Whether deposited sizes and volumes are shrinkage-corrected | as deposited, or divided by 0.90 (volume), 0.93 (area) or 0.97 (length) |
| Density per case | pooled count over pooled volume, or mean of the three stacks |
| AS and SS percentages by layer | mean of the case percentages, or pooled counts |
| ANOVA unit | individual synapses, or case means |
| ANOVA follow-up | order of the means, or pairwise tests (Tukey as a standard choice) |
| Chi-square tables for shape and target preference | 2 x 2, or the full table; for targets, also each target against the rest |
| Spatial randomness | which points and window, edge correction, and what counts as a fit |
| Synapses per spine head | denominator of heads or of synapses, with rare combinations kept or left out |
| "Almost equal split" between shafts and spines | AS only, or all synapses |

- **Spatial randomness threshold:** the paper gives no number of stacks that must fit. I set 22 of 24, using the registry's 10% tolerance.
- **Mann-Whitney unit:** the Methods do not state it. The paper's tables point to four case means per group, so the criteria use that.
- **Chi-square correction:** two of the printed P values (0.18 and 0.30) match only the uncorrected test, so the criteria use that.

**Inconsistencies in the paper (all but the last are listed in the file's header)**
- The abstract's 3561 synapses is the total of the shape table; the density table sums to 3567.
- Layer II SS with a known target total 124 in Table 5, but 100 in Supplementary Table 4.
- The Results say AS are larger in layer III, then later report no size difference between layers. I read the later sentence as a comparison within each shape, and its criterion says so.
- The Discussion gives 45 to 48% of AS on spines; Table 5 gives 49.7% and 47.6%.
- The layer II spine neck ANOVA is P < 0.0001 in the Results but p < 0.001 in the supplement.
- The printed P = 0.46 for SS targets by layer does not follow from Table 5, which gives 0.40. This is noted in that claim's criterion.

**Missing:** nothing that blocked a claim. No PDF was supplied, so I read the main figures from their legends only. The paper gives no P value for the SS comparison between layers or for SS size by shape.

## End of run

21 turns, 4 minutes, $1.63 at API prices, result: success.
