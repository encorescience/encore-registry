# havton-2021 · claims · run 51971379980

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
ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims/havton*; grep -ln "SPARC\|sparc" claims/*.yaml | head; ls papers; cat papers/datasets/havton-2021.yaml; head -c 45000 paper/*.txt | cut -c1-6000 | head -c 28000
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
T=paper/10.1038-s41598-021-03248-1.txt; grep -n "Quantitative transmission electron" $T; sed -n '/^Quantitative transmission electron/,$p' $T | head -c 30000
```

**Agent calls Bash**

```bash
head -80 tools/claims_check.py; head -60 claims/pelot-2020.yaml; tail -30 claims/pelot-2020.yaml
```

Result: not kept, because it reads the paper's text.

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

[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
grep -niE "supplement|availab|sparc|github|pennsieve" paper/*.txt | cut -c1-300; ls papers/match | grep -i -E "225|havton"; grep -n -A12 "havton" papers/manifest.yaml papers/keys.yaml | head -60; cat papers/match/*225* | head -60; cat schemas/claims.schema.json | head -150; ls paper; head -30 docs/archives.md; grep -n -i sparc docs/archives.md | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s -m 30 "https://api.pennsieve.io/discover/datasets/225" | python3 -c "
import json,sys; d=json.load(sys.stdin)
for k in ('name','description','version','doi','tags','fileCount','size','externalPublications','createdAt','versionPublishedAt'): print(k,':',d.get(k))
print(d.get('readme'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import numpy as np
from math import sqrt
c=dict(tot=[42285,95386,173184,125726,52410,136533,158361],m=[13405,8850,20832,31320,16499,22172,25309],um=[28880,86536,152352,94406,35910,114361,133052],r=[2.2,9.8,7.3,3.0,2.2,5.2,5.3],s=[17.8,32.4,19.2,13.7,18.5,25.3,28.3],age=[47,49,47,50,49,49,45])
a=dict(tot=[45064,52554,81550,81324,153814],m=[1676,806,2739,2967,6813],um=[43388,51747,78811,78356,147001],r=[25.9,64.2,28.8,26.4,21.6],s=[17.7,19.4,21.3,26.4,18.3],age=[45,47,52,37,63])
for k in c:
  for n,x in(('c',c[k]),('a',a[k])):
    x=np.array(x);print(k,n,x.mean().round(2),(x.std(ddof=1)/sqrt(len(x))).round(2))
try:
  from scipy.stats import kruskal,mannwhitneyu
  for k in c: print(k,kruskal(c[k],a[k]).pvalue,mannwhitneyu(c[k],a[k],method='exact').pvalue)
except ImportError as e: print(e)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
from statistics import mean,stdev,median
from math import sqrt,erfc
from itertools import combinations
c=dict(tot=[42285,95386,173184,125726,52410,136533,158361],m=[13405,8850,20832,31320,16499,22172,25309],um=[28880,86536,152352,94406,35910,114361,133052],r=[2.2,9.8,7.3,3.0,2.2,5.2,5.3],s=[17.8,32.4,19.2,13.7,18.5,25.3,28.3],age=[47,49,47,50,49,49,45])
a=dict(tot=[45064,52554,81550,81324,153814],m=[1676,806,2739,2967,6813],um=[43388,51747,78811,78356,147001],r=[25.9,64.2,28.8,26.4,21.6],s=[17.7,19.4,21.3,26.4,18.3],age=[45,47,52,37,63])
for k in c:
  for n,x in(('c',c[k]),('a',a[k])): print(k,n,round(mean(x),2),round(stdev(x)/sqrt(len(x)),2),'range',min(x),max(x))
  allv=c[k]+a[k]; rk=[sum(w<v for w in allv)+(sum(w==v for w in allv)+1)/2 for v in allv]
  R=sum(rk[7:]); d=abs(R-32.5); al=[abs(sum(s)-32.5)>=d-1e-9 for s in combinations(rk,5)]
  H=12/(12*13)*(sum(rk[:7])**2/7+R**2/5)-39
  print('  exact p',round(sum(al)/len(al),4),'KW chi2 p',round(erfc(sqrt(H/2)),4))
print('pct M cerv mean of pct',mean([31.7,9.3,12,24.9,31.5,16.2,16]),'ratio of means',19770/111984, 'abd',mean([3.7,1.5,3.4,3.6,4.4]),3000/82861)
for m,u in((c['m'],c['um']),(a['m'],a['um'])): print([round(y/x,2) for x,y in zip(m,u)])
E
python3 -c "import yaml; print(1)"; ls claims | wc -l; grep -n "pilot-20" -r claims | head -2; sed -n 150,260p schemas/claims.schema.json
```

```
tot c 111983.57 19130.05 range 42285 173184
tot a 82861.2 19216.58 range 45064 153814
  exact p 0.4318 KW chi2 p 0.3718
m c 19769.57 2851.23 range 8850 31320
m a 3000.2 1028.95 range 806 6813
  exact p 0.0025 KW chi2 p 0.0045
um c 92213.86 17588.68 range 28880 152352
um a 79860.6 18209.65 range 43388 147001
  exact p 0.6389 KW chi2 p 0.5698
r c 5.0 1.07 range 2.2 9.8
r a 33.38 7.79 range 21.6 64.2
  exact p 0.0025 KW chi2 p 0.0045
s c 22.17 2.51 range 13.7 32.4
s a 20.62 1.57 range 17.7 26.4
  exact p 0.8763 KW chi2 p 0.8075
age c 48 0.65 range 45 50
age a 48.8 4.29 range 37 63
  exact p 0.9205 KW chi2 p 0.871
pct M cerv mean of pct 20.228571428571428 ratio of means 0.17654307758251178 abd 3.3200000000000003 0.036205211136722946
[2.15, 9.78, 7.31, 3.01, 2.18, 5.16, 5.26]
[... 116 more lines not kept]
```

**Agent**

The text has the full Methods and cites no supplement, code or data repository. Table 1 and the Results differ in a few printed numbers, so I'll record those in the file as I write it.

**Agent calls Bash**

```bash
sed -n 250,360p schemas/claims.schema.json; sed -n 80,170p tools/claims_check.py
```

```
},
  "$defs": {
    "expected": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "quantity",
        "value"
      ],
      "properties": {
        "quantity": {
          "type": "string"
        },
        "value": {
          "type": "number"
        },
        "tolerance": {
          "type": "number",
          "minimum": 0
        },
[... 117 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/havton-2021.yaml",
 "content": "# Claims for Havton, Biscola, Stern, Mihaylov, Kubal, Wo, Gupta, Baronowsky, Ward, Jaffey & Powley\n# (2021), \"Human organ donor-derived vagus nerve biopsies allow for well-preserved ultrastructure\n# and high-resolution mapping of myelinated and unmyelinated fibers\", Sci. Rep., on SPARC:225.\n#\n# Provenance: written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read: the open access full text from Europe PMC (PMC8668909, JATS XML flattened;\n# paper/10.1038-s41598-021-03248-1.txt), with the abstract, Introduction, Results, Table 1, figure\n# legends, Discussion and Methods. The text cites no supplement. No PDF was supplied, so no figure\n# was read; the histograms of Figures 1, 3 and 4 and the plots of Figure 5 are known only from\n# their legends and the Results. The reference list is empty in the text read.\n#\n# Code read: none. The paper links no code and has no data availability statement in the text\n# read. The Methods name the tools, Neurolucida 360 for segmentation and Prism 8 for statistics\n# and frequency distributions.\n#\n# The dataset, from its title and description on the archive only: \"Ultrastructural analysis of\n# human vagus nerve\", \"Ultrastructural studies of cervical and sub-diaphragmatic human vagus nerve\n# segments\" (doi:10.26275/rt8g-gu2v, version 1). It is meant to hold the electron microscopy (EM)\n# of the paper. The light microscopy (LM) claims (Figures 1 to 3) are included all the same.\n#\n# Data the paper used.\n# - Donors: 27 consecutive brain-dead organ donors, 14 male (44.3 +/- 3.7 years) and 13 female\n#   (48.2 +/- 3.1 years); cervical, anterior and posterior abdominal, and gastric vagus biopsies.\n#   LM of toluidine blue-stained 0.5 um sections in all 27; EM of 70 to 90 nm sections in 8.\n# - Figure 1, LM, one cervical fascicle (345 myelinated fibers) of a 49 year old female.\n# - Figure 2, LM and EM of the cervical nerve, 45 year old female (A to G), 49 year old male (H, I).\n# - Figure 3, LM, one abdominal fascicle (22 myelinated fibers) of a 49 year old female (A to J);\n#   EM of the abdominal nerve of a 52 year old male (K, L).\n# - Figure 4, EM, one area of the left cervical nerve of a 49 year old male (7 myelinated, 92\n#   unmyelinated) and one of the posterior abdominal branch of a 52 year old male (1 myelinated,\n#   170 unmyelinated). By sex, age and site these are cervical subject 2 and abdominal subject 3\n#   of Table 1. The areas are much smaller than the ROIs of Table 1 (the counts, mean diameters\n#   and percentages imply roughly 100 and 500 um2).\n# - Table 1 and Figure 5, EM, 7 cervical and 5 abdominal samples, one fascicle and one ROI each.\n#   ROI area 5435 +/- 234 um2 (cervical) and 4661 +/- 862 um2 (abdominal).\n#     cervical   1 M47 left, 2 M49 left, 3 F47 right, 4 F50 right, 5 F49 left, 6 F49 right,\n#                7 F45 right\n#     abdominal  1 M45 anterior, 2 M47 anterior, 3 M52 posterior, 4 F37 anterior, 5 F63 posterior\n#   Table 1 gives each sample's total, myelinated and unmyelinated counts and two ratios.\n# - Measured: cross-sectional area, perimeter and centroid of each contour (outer and inner myelin\n#   contours, unmyelinated axons), Schwann cell nuclei, inner and outer perineurium outlines.\n#\n# Methods shared by the criteria (Methods, paragraphs on data segmentation, on the estimate of\n# total fiber numbers, and on statistics).\n# - Diameter. The shape-adjusted ellipse (SAE) correction, \"using cross-sectional area and\n#   perimeter measurement data to calculate the minor diameter of an ellipse\". The formula is in\n#   the paper's reference 14 and is not printed. Open detail, with the readings the text allows:\n#   (S1) the minor diameter of the ellipse with the contour's area and perimeter, the perimeter\n#   computed exactly or by an accurate series; (S2) the same with the common approximation\n#   P = 2 pi sqrt((a^2 + b^2) / 2) for semi-axes a and b. A contour whose perimeter is below that\n#   of the circle of its area fits no ellipse, and takes that circle's diameter; this is a\n#   standard choice of this file. Diameters already deposited as SAE values may be used as they\n#   are, since they are the paper's measure.\n# - G-ratio is the SAE diameter of the axon over that of its myelinated fiber, the two contours\n#   paired by centroid. Myelin thickness is (fiber diameter - axon diameter) / 2.\n# - Total number of fibers of a type is the count in the ROI, times the total endoneurium area\n#   (inner perineurium outlines summed over all fascicles at the site), over the ROI area. The\n#   paper says \"an extrapolation based on the quantitative data provided by each ROI and cross\n#   sectional areas\"; this proportional scaling is the plain reading of it.\n# - Values are mean +/- standard error (SE).\n# - Statistics. \"The non-parametric ANOVA One-way testing followed by the Kruskal-Wallis test and\n#   Dunn's multiple comparison test\", significant at p < 0.05. The Results name no test per\n#   comparison. How p is computed is not said. The per-sample values of Table 1 give, for both\n#   comparisons printed as p = 0.0025, an exact (permutation) p of 0.0025 (2 of 792) and a\n#   chi-square Kruskal-Wallis p of 0.0045. The exact p is therefore the paper's, and the\n#   chi-square p is a variant. With two groups the exact Kruskal-Wallis and the exact two-sided\n#   Mann-Whitney tests are the same test and Dunn's test has one comparison.\n#\n# Tolerances. Where the paper gives an SE, the tolerance is that SE, the paper's own uncertainty;\n# elsewhere it is 10% of the value.\n#\n# Places where the paper disagrees with itself (rows are those of Table 1).\n# - Myelinated fibers, cervical: 19,990 in the Results, 19,770 in Table 1. The rows give 19,770.\n# - SE of the cervical total: 19,217 in the Results, 19,130 in Table 1. The rows give 19,130.\n# - SE of the abdominal myelinated count: 1209 in both. The rows give 1029.\n# - The Results call the cervical unmyelinated to myelinated ratio (5.0) \"significantly higher\"\n#   than the abdominal one (33.4). The numbers and the Figure 5D legend say the reverse.\n# - \"Extensive overlap\" of the sexes in myelinated counts: the rows show none (sexes-overlap).\n#\n# Not given a claim: comparisons with the literature (cat vagus nerve, autopsy studies) and the\n# Discussion's case for organ donors as a tissue source, which report no measurement of the paper.\nschema_version: 2\npaper: doi:10.1038/s41598-021-03248-1\nclaims:\n- id: donor-age-by-sex\n  statement: The 27 donors were 14 males aged 44.3 ± 3.7 years and 13 females aged 48.2 ± 3.1 years\n    (mean ± SE), with no statistical difference in age between the sexes.\n  source: Results, paragraph 1\n  quote: biopsies were obtained in male (n = 14) and female (n = 13) organ donors aged 44.3 ± 3.7 and\n    48.2 ± 3.1 years, respectively. There was no statistical difference in age between female and\n    male donors.\n  statistics:\n  - test: not named for this comparison; the Methods give the Kruskal-Wallis test with Dunn's\n      multiple comparison test for comparisons between groups\n    n: 14 male and 13 female donors\n  expected:\n  - quantity: mean age, male donors\n    value: 44.3\n    tolerance: 3.7\n    unit: years\n  - quantity: mean age, female donors\n    value: 48.2\n    tolerance: 3.1\n    unit: years\n  criterion: A claim of absence, judged on the test of the Methods (statistics paragraph), a\n    Kruskal-Wallis test of age between the sexes over all 27 donors, at p < 0.05. Reproduced when\n    p is 0.05 or more and both means are within tolerance; not reproduced when p is below 0.05.\n    It needs the ages of all 27 donors; the subset studied by EM does not test it.\n- id: fig1a-cervical-fascicles-vary\n  statement: The distal cervical vagus nerve typically has multiple fascicles that vary extensively\n    in size and are rounded, elongated or irregular in shape, each outlined by a perineurium and\n    holding numerous myelinated axons.\n  source: Results, paragraph 2; Figure 1A to 1C\n  quote: LM of toluidine blue-stained sections of the distal cervical vagus nerve typically showed\n    multiple fascicles, which varied extensively in size and included rounded, elongated, and\n    irregular shapes\n  criterion: The paper shows this with images and gives no measure. On whole cross sections of the\n    cervical nerve, count the fascicles, a fascicle being a profile enclosed by its own perineurium\n    (Results, paragraph 2), and give each one's area inside the inner perineurium (Methods, estimate\n    of total fiber numbers). \"Typically\" is read as more than half of the samples and \"extensively\"\n    as a largest fascicle at least twice the area of the smallest; both are readings of this file,\n    as the paper gives no numbers. Reproduced when more than half of the cervical samples have two\n    or more fascicles and, in more than half of those, the areas differ at least twofold. Partially\n    reproduced when only the first part holds. Shapes are described, not scored.\n- id: fig1e-cervical-myelinated-area\n  statement: In a representative cervical fascicle the 345 myelinated fibers occupy 35.0% of the\n    endoneurium in cross section.\n  source: Results, paragraph 2; Figure 1D and 1E\n  quote: The myelinated fibers (n = 345) occupied 35.0% of the endoneurium space in the transverse\n    sectional plane\n  expected:\n  - quantity: myelinated fibers in the fascicle\n    value: 345\n    tolerance: 34.5\n    unit: fibers\n  - quantity: endoneurium area occupied by myelinated fibers\n    value: 35.0\n    tolerance: 3.5\n    unit: percent\n  criterion: Tested on the fascicle of Figure 1D (LM, 49 year old female). The percentage is the\n    summed area of the myelinated fibers over the area inside the perineurium (Figure 1E legend,\n    \"percent of fascicle area inside of perineurium occupied by myelinated axons\"). The fiber area\n    can be read as (a) the area enclosed by the outer myelin contour, which the Results' \"myelinated\n    fibers\" supports, or (b) the area of the axon inside the inner contour, from the legend's\n    \"myelinated axons\". Reproduced when both values are within tolerance under a reading.\n- id: fig1fg-cervical-fiber-axon-diameter\n  statement: The myelinated fibers of that cervical fascicle have a mean fiber diameter of 3.43 ± 0.11\n    µm and a mean axon diameter of 1.46 ± 0.05 µm.\n  source: Results, paragraph 2; Figure 1F and 1G\n  quote: The myelinated fiber diameter and axon diameter were 3.43 ± 0.11 µm and 1.46 ± 0.05 µm,\n    respectively.\n  expected:\n  - quantity: mean myelinated fiber diameter\n    value: 3.43\n    tolerance: 0.11\n    unit: µm\n  - quantity: mean axon diameter of myelinated fibers\n    value: 1.46\n    tolerance: 0.05\n    unit: µm\n  criterion: The mean over the fibers of the Figure 1D fascicle (n = 345) of the SAE diameters of the\n    outer and inner myelin contours (Methods, data segmentation). The SAE formula is open, with\n    readings S1 and S2 in this file's opening comment. Reproduced when both means are within\n    tolerance under a reading.\n- id: fig1fg-cervical-two-size-peaks\n  statement: The size distribution of the cervical fascicle's myelinated fibers has two peaks, one at\n    fiber diameters of 0 to 4 µm and one above 4 and up to 9 µm, suggesting two fiber populations;\n    axon diameter also has two peaks.\n  source: Results, paragraph 2; Figure 1F and 1G and legend\n  quote: A size distribution display of the myelinated fiber and axon size showed two frequency peaks,\n    one within the 0–4 µm and one within the > 4–9 µm myelinated fiber diameter range\n  criterion: Frequency distributions of SAE fiber and axon diameters of the Figure 1D fascicle\n    (Methods, data segmentation and statistics). The paper judges the peaks by eye and the text\n    gives no bin width or test. The bin width is open; the readings are fiber diameter bins of (a) 1\n    µm and (b) 0.5 µm, both of which place edges at the paper's 0, 4 and 9 µm, with axon bins half as\n    wide. A peak is a bin, or run of equal bins, higher than the bins on both sides, the range beyond\n    the data counting as zero. Reproduced when the highest peak within 0 to 4 µm and the highest\n    within 4 to 9 µm of fiber diameter both exist and are separated by a lower bin, and axon diameter\n    has at least two peaks. Partially reproduced when only the fiber diameter part holds. The SAE\n    formula is open (S1, S2).\n- id: fig1h-cervical-myelin-thickness\n  statement: Myelin thickness in the cervical fascicle is 0.98 ± 0.03 µm on average, and its\n    distribution has two peaks.\n  source: Results, paragraph 2; Figure 1H\n  quote: The myelin thickness was 0.98 ± 0.03 µm with size distribution display demonstrating two peaks\n  expected:\n    quantity: mean myelin thickness\n    value: 0.98\n    tolerance: 0.03\n    unit: µm\n  criterion: Myelin thickness is (fiber diameter − axon diameter)/2 per fiber, from SAE diameters\n    (Methods, data segmentation), over the fibers of the Figure 1D fascicle. The SAE formula is open\n    (S1, S2). The bin width of the distribution is not in the text; the readings are (a) 0.25 µm and\n    (b) 0.5 µm, and a peak is defined as in fig1fg-cervical-two-size-peaks. Reproduced when the mean\n    is within tolerance and the distribution has at least two peaks. Partially reproduced when only\n    one of the two holds.\n- id: fig1i-cervical-g-ratio\n  statement: The G-ratio of the cervical fascicle's myelinated fibers is 0.44 ± 0.01.\n  source: Results, paragraph 2; Figure 1I\n  quote: and the G-ratio was 0.44 ± 0.01\n  expected:\n    quantity: mean G-ratio\n    value: 0.44\n    tolerance: 0.01\n  criterion: The mean over the fibers of the Figure 1D fascicle of the ratio of the SAE diameters of\n    axon and fiber, contours paired by centroid (Methods, data segmentation). The SAE formula is open\n    (S1, S2). Reproduced when the mean, rounded to two decimals as printed, is within tolerance under\n    a reading.\n- id: fig1j-cervical-perineurium-ratio\n  statement: The perineurium thickness ratio of the cervical fascicle is 0.90.\n  source: Results, paragraph 2; Figure 1J\n  quote: The perineurium thickness ratio, calculated as the endoneurium area divided by the area outlined\n    by the outer surface of the perineurium was 0.90\n  expected:\n    quantity: perineurium thickness ratio\n    value: 0.90\n    tolerance: 0.09\n  criterion: For the Figure 1D fascicle, the area inside the inner perineurium outline over the area\n    inside its outer outline (Results, paragraph 2; Methods, data segmentation). Reproduced when the\n    ratio is within tolerance. As the ratio cannot exceed 1, the tolerance is wide for this measure,\n    and the size of the difference is to be reported.\n- id: fig2abc-perineurium-lamellae\n  statement: In the cervical nerve, epithelioid perineurial cells form multiple concentric layers, and\n    myelinated axons lie along the inner surface of the perineurium.\n  source: Results, paragraph 3; Figure 2A to 2C\n  quote: Perineurial cells with epithelioid features formed multiple concentric layers with a lamellar\n    organization and myelinated axons were readily encountered along the inner surface of the\n    perineurium\n  criterion: The paper shows this in LM images of one 45 year old female and gives no measure. Judged\n    by eye on micrographs of the cervical perineurium. Reproduced when, in the donor of Figure 2A to\n    2C, at least two concentric perineurial layers are seen and myelinated axons lie next to the\n    innermost one. EM images of the same structures are shown as a variant if LM is not available.\n- id: fig2-cervical-em-preservation\n  statement: EM of the cervical vagus nerve shows well-preserved ultrastructure, with intact axonal\n    membranes, microtubules, neurofilaments and mitochondria, an intact lamellar myelin wall across\n    fiber sizes, and a basal lamina around all Schwann cell membranes.\n  source: Results, paragraph 3; Figure 2D to 2I\n  quote: The ultrastructure was well-preserved with demonstration of intact axonal membranes, cytoskeleton\n    and organelles, including microtubules, neurofilaments and mitochondria. The myelin sheaths\n    associated with myelinated fibers across a wide size range were also well preserved with an intact\n    lamellar wall structure (Fig. 2 H). All Schwann cell membranes were outlined by a basal lamina\n  criterion: The paper shows this in example micrographs and gives no score. Judged by eye on the\n    cervical EM images, at a magnification that resolves each structure (the Methods give 6500 to\n    42,000 times; Figure 2E to 2I have scale bars of 0.2 to 0.5 µm). For each cervical donor, record\n    whether these are seen, (1) continuous axonal membranes, (2) microtubules or neurofilaments, (3)\n    mitochondria, (4) compact lamellar myelin, (5) basal lamina around Schwann cells. Reproduced when\n    all five are seen in at least the two donors the figure shows (45 year old female, 49 year old\n    male). Partially reproduced when three or four are, or in one donor only. How many images or\n    donors were examined is not in the paper, so this rule is a reading of this file.\n- id: fig2d-cervical-unmyelinated-interspersed\n  statement: In the cervical vagus nerve a large population of unmyelinated axons and Remak bundles is\n    interspersed between the myelinated fibers.\n  source: Results, paragraph 3; Figure 2D to 2G\n  quote: EM studies of the cervical vagus nerve confirmed the presence of myelinated axons and demonstrated\n    an additional large population of unmyelinated axons and Remak bundles interspersed between the\n    myelinated fibers\n  criterion: Judged on the contoured ROIs of the cervical samples (Methods, estimate of total fiber\n    numbers; Table 1). \"Large\" is read as more unmyelinated than myelinated axons, a reading of this\n    file, and Table 1 shows it in all seven samples. Reproduced when unmyelinated axons outnumber\n    myelinated ones in the ROI of every cervical sample and the images or contours show unmyelinated\n    axons lying between myelinated fibers. Partially reproduced when this holds in more than half of\n    the samples.\n- id: fig3abc-abdominal-sparse-myelinated\n  statement: Fascicles of the anterior and posterior abdominal vagus nerve, each enclosed by a\n    perineurium, hold a modest number of myelinated axons, and most of the neuropil has none.\n  source: Results, paragraph 4; Figure 3A to 3C\n  quote: Within each fascicle, a modest number of myelinated axons of varied size and myelination was\n    present. Most of the neuropil was devoid of myelinated fibers but showed an intermittent\n    distribution of Schwann cell nuclei.\n  criterion: The paper gives no threshold for \"modest\". It is read here from the only area it reports\n    for LM, 5.8% of the abdominal fascicle (Results, paragraph 4), and from \"most\", as less than half\n    of the endoneurium. Reproduced when, in every abdominal fascicle contoured, myelinated fibers are\n    present and their summed outer-contour area is below half of the endoneurium or ROI area, and\n    their density (fibers per endoneurium area) is lower in the median abdominal sample than in the\n    median cervical one. Partially reproduced when only one of the two parts holds.\n- id: fig3e-abdominal-myelinated-area\n  statement: In a representative abdominal fascicle the 22 myelinated fibers occupy 5.8% of the\n    endoneurium in cross section.\n  source: Results, paragraph 4; Figure 3D and 3E\n  quote: The myelinated fibers (n = 22) occupied 5.8% of the endoneurium space in the transverse plane\n  expected:\n  - quantity: myelinated fibers in the fascicle\n    value: 22\n    tolerance: 2.2\n    unit: fibers\n  - quantity: endoneurium area occupied by myelinated fibers\n    value: 5.8\n    tolerance: 0.58\n    unit: percent\n  criterion: As fig1e-cervical-myelinated-area, on the fascicle of Figure 3D (LM, 49 year old female),\n    with the same two readings of the fiber area, (a) outer myelin contours and (b) axons inside the\n    inner contours (Figure 3E legend). Reproduced when both values are within tolerance under a\n    reading.\n- id: fig3fg-abdominal-diameters\n  statement: The abdominal fascicle's myelinated fibers have a mean fiber diameter of 1.75 ± 0.08 µm and\n    a mean axon diameter of 0.74 ± 0.05 µm, and all are within 0 to 4 µm in fiber diameter.\n  source: Results, paragraph 4; Figure 3F and 3G\n  quote: The myelinated fiber diameter and axon diameter were 1.75 ± 0.08 µm and 0.74 ± 0.05 µm,\n    respectively, and a size distribution display showed all fibers within the 0–4 µm myelinated fiber\n    diameter range\n  expected:\n  - quantity: mean myelinated fiber diameter\n    value: 1.75\n    tolerance: 0.08\n    unit: µm\n  - quantity: mean axon diameter of myelinated fibers\n    value: 0.74\n    tolerance: 0.05\n    unit: µm\n  criterion: SAE diameters over the 22 fibers of the Figure 3D fascicle (Methods, data segmentation),\n    the SAE formula being open (S1, S2). Reproduced when both means are within tolerance and no fiber\n    diameter exceeds 4 µm under a reading. Partially reproduced when only one of the two parts holds.\n- id: fig3hi-abdominal-myelin-g-ratio\n  statement: The abdominal fascicle's myelinated fibers have a myelin thickness of 0.50 ± 0.03 µm and a\n    G-ratio of 0.35 ± 0.04.\n  source: Results, paragraph 4; Figure 3H and 3I\n  quote: The myelin thickness was 0.50 ± 0.03 µm (Fig. 3 H), and the G-ratio was 0.35 ± 0.04\n  expected:\n  - quantity: mean myelin thickness\n    value: 0.50\n    tolerance: 0.03\n    unit: µm\n  - quantity: mean G-ratio\n    value: 0.35\n    tolerance: 0.04\n  criterion: Per fiber, thickness is (fiber diameter − axon diameter)/2 and the G-ratio is the axon over\n    the fiber SAE diameter, paired by centroid (Methods, data segmentation), averaged over the 22\n    fibers of the Figure 3D fascicle. The SAE formula is open (S1, S2). Reproduced when both means are\n    within tolerance under a reading.\n- id: fig3j-abdominal-perineurium-ratio\n  statement: The perineurium thickness ratio of the abdominal fascicle is 0.80.\n  source: Results, paragraph 4; Figure 3J\n  quote: The perineurium thickness ratio was 0.80\n  expected:\n    quantity: perineurium thickness ratio\n    value: 0.80\n    tolerance: 0.08\n  criterion: For the Figure 3D fascicle, the area inside the inner perineurium outline over the area\n    inside its outer outline (Methods, data segmentation). Reproduced when the ratio is within\n    tolerance.\n- id: fig3kl-abdominal-em-unmyelinated-dominate\n  statement: EM of the abdominal and gastric vagus nerve shows a sparse population of well-preserved\n    myelinated axons, while a large number of unmyelinated fibers dominates the endoneurium and forms\n    Remak bundles with Schwann cells, with abundant collagen between them.\n  source: Results, paragraph 4; Figure 3K and 3L\n  quote: Ultrastructural studies of the abdominal and gastric vagus nerve segments confirmed the presence\n    of a relatively sparse population of myelinated axons with excellent myelin sheath preservation and\n    well-preserved axonal cytoskeleton, including neurofilaments and microtubules. A large number of\n    unmyelinated fibers dominated the endoneurium space and, together with Schwann cells, formed Remak\n    bundles\n  criterion: Two parts. (1) Dominance is read as number, since the percentages the paper gives for the\n    abdominal nerve (21.8% of the area for unmyelinated axons, Results, paragraph 5) are below half;\n    unmyelinated axons outnumber myelinated ones in the ROI of every abdominal sample (Table 1) and\n    occupy more of its area. (2) By eye on the abdominal EM images, Remak bundles, collagen fibers,\n    compact myelin, and neurofilaments or microtubules are each seen. Reproduced when both parts hold,\n    partially reproduced when one does. The gastric branch is reported apart when EM of it is present;\n    the paper gives no counts for it.\n- id: fig4c-cervical-em-area\n  statement: In a representative EM area of the left cervical vagus nerve, 7 myelinated fibers occupy\n    15.2% and 92 unmyelinated axons 18.5% of the region.\n  source: Results, paragraph 5; Figure 4A to 4C\n  quote: For the cervical vagus nerve sample, the region of interest occupied by myelinated fibers (n = 7)\n    and unmyelinated axons (n = 92) was 15.2% and 18.5%, respectively\n  expected:\n  - quantity: myelinated fibers in the region\n    value: 7\n    tolerance: 0.7\n    unit: fibers\n  - quantity: unmyelinated axons in the region\n    value: 92\n    tolerance: 9.2\n    unit: axons\n  - quantity: area occupied by myelinated fibers\n    value: 15.2\n    tolerance: 1.52\n    unit: percent\n  - quantity: area occupied by unmyelinated axons\n    value: 18.5\n    tolerance: 1.85\n    unit: percent\n  criterion: Tested on the area of Figure 4A (left cervical, 49 year old male), which is far smaller than\n    that sample's ROI in Table 1. The percentage is the summed contour area over the area of the region,\n    outer myelin contours for myelinated fibers and axon outlines for unmyelinated ones (Figure 4B\n    legend; Methods, data segmentation). How the region is bounded, and how fibers cut by its edge are\n    treated, is open. The readings of the region are (a) the outlined region of interest, where one is\n    given, and (b) the whole tiled image; the readings for cut fibers are (i) the part inside the region\n    and (ii) the whole contour. Reproduced when all four values are within tolerance under one\n    combination, partially reproduced when the counts are and the percentages are not. If the area\n    cannot be located within a larger image, the claim is not tested on another area.\n- id: fig4c-cervical-em-sizes\n  statement: In that cervical EM area the mean myelinated fiber and axon diameters are 1.43 ± 0.08 and\n    0.50 ± 0.06 µm, myelin thickness 0.47 ± 0.04 µm, G-ratio 0.35 ± 0.04, and unmyelinated fiber\n    diameter 0.52 ± 0.02 µm.\n  source: Results, paragraph 5; Figure 4C\n  quote: For the cervical vagus nerve, the myelinated fiber and axon diameters were 1.43 ± 0.08 µm and 0.50\n    ± 0.06 µm, respectively (Fig. 4 C). The myelin thickness and G-ratio were 0.47 ± 0.04 µm and 0.35 ±\n    0.04, respectively. The unmyelinated fiber diameter was 0.52 ± 0.02\n  expected:\n  - quantity: mean myelinated fiber diameter\n    value: 1.43\n    tolerance: 0.08\n    unit: µm\n  - quantity: mean axon diameter of myelinated fibers\n    value: 0.50\n    tolerance: 0.06\n    unit: µm\n  - quantity: mean myelin thickness\n    value: 0.47\n    tolerance: 0.04\n    unit: µm\n  - quantity: mean G-ratio\n    value: 0.35\n    tolerance: 0.04\n  - quantity: mean unmyelinated fiber diameter\n    value: 0.52\n    tolerance: 0.02\n    unit: µm\n  criterion: SAE diameters, thickness and G-ratio as in the Methods (data segmentation), averaged over the\n    7 myelinated and 92 unmyelinated fibers of the Figure 4A area. The SAE formula is open (S1, S2). The\n    unit of the unmyelinated diameter is not printed here and is taken as µm, as for the abdominal\n    sample. Reproduced when all five means are within tolerance under a reading, partially reproduced\n    when three or four are.\n- id: fig4f-abdominal-em-area\n  statement: In a representative EM area of the posterior abdominal vagus nerve, 1 myelinated fiber\n    occupies 1.1% and 170 unmyelinated axons 21.8% of the region.\n  source: Results, paragraph 5; Figure 4D to 4F\n  quote: In contrast, the region of interest for the abdominal vagus nerve occupied by myelinated fibers (n\n    = 1) and unmyelinated axons (n = 170) was 1.1% and 21.8%, respectively\n  expected:\n  - quantity: myelinated fibers in the region\n    value: 1\n    tolerance: 0.1\n    unit: fibers\n  - quantity: unmyelinated axons in the region\n    value: 170\n    tolerance: 17\n    unit: axons\n  - quantity: area occupied by myelinated fibers\n    value: 1.1\n    tolerance: 0.11\n    unit: percent\n  - quantity: area occupied by unmyelinated axons\n    value: 21.8\n    tolerance: 2.18\n    unit: percent\n  criterion: As fig4c-cervical-em-area, with the same open details and readings, on the area of Figure 4D\n    (posterior abdominal branch, 52 year old male). Reproduced when all four values are within tolerance\n    under one combination, partially reproduced when the counts are and the percentages are not.\n- id: fig4f-abdominal-em-sizes\n  statement: In that abdominal EM area the single myelinated fiber has a fiber diameter of 3.20 µm, an\n    axon diameter of 1.96 µm, a myelin thickness of 0.62 µm and a G-ratio of 0.61, and the unmyelinated\n    fibers have a mean diameter of 0.89 ± 0.03 µm.\n  source: Results, paragraph 5; Figure 4F\n  quote: For the abdominal vagus nerve, the single myelinated fiber and axon diameters were 3.20 µm and 1.96\n    µm, respectively Fig. 4 F). The myelin thickness was 0.62 µm and the G-ratio was 0.61 (Fig. 4 F). The\n    unmyelinated fiber diameter was 0.89 ± 0.03 µm\n  expected:\n  - quantity: myelinated fiber diameter\n    value: 3.20\n    tolerance: 0.32\n    unit: µm\n  - quantity: axon diameter of the myelinated fiber\n    value: 1.96\n    tolerance: 0.196\n    unit: µm\n  - quantity: myelin thickness\n    value: 0.62\n    tolerance: 0.062\n    unit: µm\n  - quantity: G-ratio\n    value: 0.61\n    tolerance: 0.061\n  - quantity: mean unmyelinated fiber diameter\n    value: 0.89\n    tolerance: 0.03\n    unit: µm\n  criterion: SAE diameters, thickness and G-ratio as in the Methods (data segmentation), for the one\n    myelinated and 170 unmyelinated fibers of the Figure 4D area. The SAE formula is open (S1, S2).\n    Reproduced when all five values are within tolerance under a reading, partially reproduced when\n    three or four are.\n- id: table1-intersubject-variability\n  statement: The number of nerve fibers varies widely between subjects at both the cervical and the\n    abdominal site.\n  source: Results, paragraph 6; Table 1; Discussion, paragraphs 6 and 7\n  quote: There was extensive variability in the number of fibers at both the cervical and abdominal sites\n  criterion: The paper gives no measure or threshold. The estimated number of fibers per sample\n    (Methods, estimate of total fiber numbers) is compared as the ratio of the largest to the smallest\n    sample, for the total, myelinated and unmyelinated counts at each site. In Table 1 these ratios are\n    4.1, 3.5 and 5.3 (cervical, n = 7) and 3.4, 8.5 and 3.4 (abdominal, n = 5). \"Extensive\" is read as at\n    least twofold, a reading of this file. Reproduced when all six ratios are 2 or more, partially\n    reproduced when those of one site or of some counts are. The counts by side (left, right) and by\n    branch (anterior, posterior) are reported, as the Discussion says they vary too.\n- id: sexes-overlap\n  statement: The numbers of myelinated and unmyelinated fibers overlap extensively between males and\n    females at both the cervical and the abdominal site, so the sexes were pooled.\n  source: Discussion, paragraph 6; Table 1\n  quote: Both the cervical and abdominal human vagus nerve samples showed marked inter-subject variability as\n    well as extensive overlap between males and females with regards to the number of myelinated and\n    unmyelinated fibers.\n  criterion: The paper reports no test and says the study was not powered for sex differences. Overlap is\n    read as the range of the male samples intersecting the range of the female samples, a reading of this\n    file, for the estimated myelinated and unmyelinated counts at each site (2 male and 5 female cervical,\n    3 male and 2 female abdominal samples). Reproduced when the ranges intersect in all four\n    comparisons, partially reproduced when in some, not reproduced when in none. By the paper's own Table\n    1 the ranges intersect for unmyelinated fibers at both sites and not for myelinated fibers at either\n    (cervical, males up to 13,405 and females from 16,499; abdominal, males up to 2739 and females from\n    2967), so the notes say whether the data agree with the sentence or with the table.\n- id: fig5a-total-fibers-no-difference\n  statement: The estimated total number of nerve fibers does not differ significantly between the cervical\n    (111,984, n = 7) and the abdominal vagus nerve (82,861, n = 5).\n  source: Results, paragraph 6; Figure 5A; Table 1\n  quote: The total number of nerve fibers in the cervical vagus was 111,984 ± 19,217 (n = 7) and not\n    significantly different from the corresponding total number nerve fibers of 82,861 ± 19,217 in the\n    abdominal vagus (n = 5\n  statistics:\n  - test: Kruskal-Wallis test with Dunn's multiple comparison test (Methods; not named in the Results)\n    n: 7 cervical and 5 abdominal samples\n  expected:\n  - quantity: mean total number of fibers, cervical\n    value: 111984\n    tolerance: 19130\n    unit: fibers\n  - quantity: mean total number of fibers, abdominal\n    value: 82861\n    tolerance: 19217\n    unit: fibers\n  criterion: Per sample, the ROI counts scaled by total endoneurium area over ROI area (Methods, estimate\n    of total fiber numbers). A claim of absence, judged on the paper's test, the Kruskal-Wallis test of\n    the 7 cervical against the 5 abdominal samples at p < 0.05, with the exact p (opening comment).\n    Reproduced when p is 0.05 or more and both means are within tolerance; partially reproduced when p is\n    0.05 or more and a mean is not; not reproduced when p is below 0.05. The cervical tolerance is the SE\n    of Table 1, which its rows give, and not the 19,217 of the Results.\n- id: fig5b-more-myelinated-cervical\n  statement: The cervical vagus nerve has significantly more myelinated fibers than the abdominal vagus nerve\n    (19,770 against 3000).\n  source: Results, paragraph 6; Figure 5B; Table 1\n  quote: The number of myelinated fibers in the cervical vagus nerve was 19,990 ± 2851 (n = 7) and\n    significantly higher than the number of myelinated fibers of 3000 ± 1209 in the abdominal vagus nerve (n\n    = 5; p = 0.0025\n  statistics:\n  - test: Kruskal-Wallis test with Dunn's multiple comparison test (Methods; not named in the Results)\n    p: 0.0025\n    n: 7 cervical and 5 abdominal samples\n  expected:\n  - quantity: mean number of myelinated fibers, cervical\n    value: 19770\n    tolerance: 2851\n    unit: fibers\n  - quantity: mean number of myelinated fibers, abdominal\n    value: 3000\n    tolerance: 1209\n    unit: fibers\n  criterion: Counts estimated as in fig5a-total-fibers-no-difference, for myelinated fibers. The expected\n    cervical mean is that of Table 1 (19,770), which its rows give; the Results print 19,990, also within\n    the tolerance. Reproduced when the Kruskal-Wallis test (exact p, opening comment) gives p < 0.05 with\n    the cervical counts higher and both means are within tolerance. Partially reproduced when the test\n    holds and a mean is outside tolerance.\n- id: fig5c-unmyelinated-no-difference\n  statement: The estimated number of unmyelinated fibers does not differ between the cervical (92,214) and\n    the abdominal vagus nerve (79,861).\n  source: Results, paragraph 6; Figure 5C; Table 1\n  quote: The number of unmyelinated fibers was 92,214 ± 17,589 for the cervical vagus nerve (n = 7) and was\n    not different from the number of unmyelinated fibers of 79,861 ± 18,210 for the abdominal vagus nerve (n\n    = 5\n  statistics:\n  - test: Kruskal-Wallis test with Dunn's multiple comparison test (Methods; not named in the Results)\n    n: 7 cervical and 5 abdominal samples\n  expected:\n  - quantity: mean number of unmyelinated fibers, cervical\n    value: 92214\n    tolerance: 17589\n    unit: fibers\n  - quantity: mean number of unmyelinated fibers, abdominal\n    value: 79861\n    tolerance: 18210\n    unit: fibers\n  criterion: Counts estimated as in fig5a-total-fibers-no-difference, for unmyelinated fibers. A claim of\n    absence, judged on the Kruskal-Wallis test (exact p, opening comment) at p < 0.05. Reproduced when p is\n    0.05 or more and both means are within tolerance; partially reproduced when p is 0.05 or more and a\n    mean is not; not reproduced when p is below 0.05.\n- id: fig5d-ratio-higher-abdominal\n  statement: The ratio of unmyelinated to myelinated fibers is significantly higher in the abdominal (33.4)\n    than in the cervical vagus nerve (5.0).\n  source: Figure 5D legend; Results, paragraph 6; Table 1\n  quote: Please note a significantly higher number of UM to M fibers in the abdominal compared to cervical\n    vagus nerve ( p = 0.0025)\n  statistics:\n  - test: Kruskal-Wallis test with Dunn's multiple comparison test (Methods; not named in the legend)\n    p: 0.0025\n    n: 7 cervical and 5 abdominal samples\n  expected:\n  - quantity: mean ratio of unmyelinated to myelinated fibers, cervical\n    value: 5.0\n    tolerance: 1.1\n  - quantity: mean ratio of unmyelinated to myelinated fibers, abdominal\n    value: 33.4\n    tolerance: 7.8\n  criterion: Per sample, the number of unmyelinated over the number of myelinated fibers, then the mean over\n    samples, as the rows of Table 1 show. The direction is that of the legend and the numbers; the Results\n    sentence calls the cervical ratio \"significantly higher\", which its own values contradict. Reproduced\n    when the Kruskal-Wallis test (exact p, opening comment) gives p < 0.05 with the abdominal ratios higher\n    and both means are within tolerance. Partially reproduced when the test holds and a mean is outside\n    tolerance.\n- id: fig5e-g-ratio-no-difference\n  statement: The G-ratio of myelinated fibers does not differ between the cervical (0.41) and the abdominal\n    vagus nerve (0.42).\n  source: Results, paragraph 6; Figure 5E\n  quote: The G-ratio for myelinated fibers was 0.41 ± 0.08 for the cervical vagus nerve and not different from\n    the corresponding G-ratio of 0.42 ± 0.06 for the abdominal vagus nerve (n = 5\n  statistics:\n  - test: Kruskal-Wallis test with Dunn's multiple comparison test (Methods; not named in the Results)\n    n: 5 abdominal samples; the cervical n is not printed for this comparison\n  expected:\n  - quantity: mean G-ratio, cervical\n    value: 0.41\n    tolerance: 0.08\n  - quantity: mean G-ratio, abdominal\n    value: 0.42\n    tolerance: 0.06\n  criterion: G-ratios per fiber as in the Methods (data segmentation), for the myelinated fibers of the ROIs\n    of Table 1. How fibers are combined is not said. The printed n of 5 abdominal samples supports one mean\n    G-ratio per sample, then the mean over samples and the test between samples; this is the reading the\n    outcome uses, and a test over pooled fibers is shown as a variant. The SAE formula is open (S1, S2). A\n    claim of absence, judged on the Kruskal-Wallis test (exact p, opening comment) at p < 0.05. Reproduced\n    when p is 0.05 or more and both means are within tolerance; partially reproduced when p is 0.05 or more\n    and a mean is not; not reproduced when p is below 0.05.\n- id: fig5f-remak-ratio-no-difference\n  statement: The number of unmyelinated axons per Schwann cell nucleus not associated with a myelinated axon,\n    an estimate of Remak bundle size, does not differ between the cervical (22.2) and the abdominal vagus\n    nerve (20.6).\n  source: Results, paragraph 6; Figure 5F; Table 1\n  quote: In an assessment of Remak bundle size, the ratio of unmyelinated axons to Schwann cell nuclei without\n    an association with a myelinated axon was 22.2 ± 2.5 for the cervical vagus nerve (n = 7) and not\n    significantly different from the corresponding ratio of 20.6 ± 1.6 for the abdominal nerve (n = 5\n  statistics:\n  - test: Kruskal-Wallis test with Dunn's multiple comparison test (Methods; not named in the Results)\n    n: 7 cervical and 5 abdominal samples\n  expected:\n  - quantity: mean unmyelinated axons per Schwann cell nucleus, cervical\n    value: 22.2\n    tolerance: 2.5\n  - quantity: mean unmyelinated axons per Schwann cell nucleus, abdominal\n    value: 20.6\n    tolerance: 1.6\n  criterion: Per ROI, the number of unmyelinated axons over the number of Schwann cell nuclei not associated\n    with a myelinated axon (Methods, estimate of total fiber numbers), then the mean over samples. The\n    paper does not say how a nucleus is judged to be associated; labels in the data are followed where they\n    exist, and otherwise a nucleus whose cell forms a myelin sheath is left out, judged on the image. A\n    claim of absence, judged on the Kruskal-Wallis test (exact p, opening comment) at p < 0.05. Reproduced\n    when p is 0.05 or more and both means are within tolerance; partially reproduced when p is 0.05 or more\n    and a mean is not; not reproduced when p is below 0.05.\n- id: majority-unmyelinated\n  statement: Most axons of the human vagus nerve are unmyelinated at both sites, about 80% in the cervical\n    nerve and 96.7% in the abdominal nerve.\n  source: Discussion, paragraph 5; Table 1\n  quote: for both the cervical and abdominal branches of the human vagus nerve, the vast majority of axons are\n    unmyelinated. ... we calculated that about 80% of the over 110,000 axons in the human cervical vagus\n    nerve are unmyelinated\n  expected:\n  - quantity: unmyelinated share of fibers, cervical\n    value: 79.8\n    tolerance: 7.98\n    unit: percent\n  - quantity: unmyelinated share of fibers, abdominal\n    value: 96.7\n    tolerance: 9.67\n    unit: percent\n  criterion: The share of unmyelinated among all fibers, from Table 1. The readings are (a) the mean over\n    samples of each sample's percentage, which reproduces the printed 79.8 and 96.7 from the rows, and (b)\n    the mean unmyelinated count over the mean total, which gives 82.3 and 96.4. Reproduced when both shares\n    are within tolerance under a reading and unmyelinated fibers are more than half in every sample.\n    Partially reproduced when only one of these holds.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/havton-2021.yaml paper/10.1038-s41598-021-03248-1.txt; echo "exit $?"
python3 -c "
import yaml;d=yaml.safe_load(open('claims/havton-2021.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')],len({c['id'] for c in d}))"
grep -niE "—|\brather\b" claims/havton-2021.yaml
awk '/^## Discussion/{f=1;next}/^## Methods/{f=0} f&&NF{n++;print n": "substr($0,1,90)}' paper/*.txt
python3 -c "print(92214/111984, 79861/82861, 152352/28880, 158361/42285,173184/42285,31320/8850,153814/45064,6813/806,147001/43388)"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re
p='claims/havton-2021.yaml'; s=open(p).read()
s,n=re.subn(r"  statistics:\n  - test: (?:(?!  expected:|    p: ).*\n)+?(?=  expected:)","",s); print('stats dropped',n)
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("""# Claims for Havton, Biscola, Stern, Mihaylov, Kubal, Wo, Gupta, Baronowsky, Ward, Jaffey & Powley
# (2021), "Human""","""# Claims for Havton et al. (2021), "Human""")
r("Discussion, paragraphs 6 and 7","Discussion, paragraphs 7 and 8")
r("source: Discussion, paragraph 6; Table 1","source: Discussion, paragraph 7; Table 1")
r("source: Discussion, paragraph 5; Table 1","source: Discussion, paragraph 6; Table 1")
r("""#   Mann-Whitney tests are the same test and Dunn's test has one comparison.
""","""#   Mann-Whitney tests are the same test and Dunn's test has one comparison. For the findings of
#   no difference (donor age, Figure 5A, 5C, 5E and 5F) the paper prints no p, so those claims have
#   no `statistics` entry; their criteria name the test and threshold.
""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/havton-2021.yaml paper/10.1038-s41598-021-03248-1.txt; echo "exit $?"
python3 -c "
import yaml;d=yaml.safe_load(open('claims/havton-2021.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')],[c['id'] for c in d if 'statistics' in c])"
head -12 claims/havton-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/havton-2021.yaml` with 30 claims. The quote checker passes with 0 problems, and nothing is committed.

**Text read**
- I read the Europe PMC open access full text (PMC8668909), including the Methods, legends and Table 1. The paper cites no supplement and links no code.
- There was no PDF, so I saw no figures.
- From the archive I used only the dataset's title and description. The API reply also showed its file count and total size, and I opened no files.

**Counts**

| | Claims |
|---|---|
| Total | 30 |
| With quotes | 30 |
| With criteria | 30 |
| With expected values | 21 |
| With statistics | 2 (Figure 5B and 5D, both p = 0.0025) |

The paper prints no p-value for its five "no difference" findings. Those claims have no statistics entry, and their criteria name the test and threshold.

**Details the paper leaves open, with the readings named**
- **Diameter formula:** the shape-adjusted ellipse formula is only cited. The readings are an exact ellipse perimeter or the common approximation.
- **How p is computed:** Table 1's rows give 0.0025 with an exact test and 0.0045 with chi-square. The criteria use the exact test and show chi-square as a variant.
- **Area occupied by myelinated fibers (Figures 1E, 3E):** outer myelin contours, or axons only.
- **Figure 4 regions:** the outlined region or the whole image, with fibers cut at the edge clipped or counted whole.
- **Histogram bins:** 1 or 0.5 µm for fiber diameter, and 0.25 or 0.5 µm for myelin thickness.
- **G-ratio by site:** one mean per sample, with pooled fibers as a variant.
- **Unmyelinated share:** the mean of sample percentages, or the ratio of mean counts.
- **Schwann cell nuclei:** the paper gives no rule for when a nucleus is associated with a myelinated axon. The criterion follows labels in the data, or else the image.
- **Unquantified wording:** for "extensive", "typically", "modest", "overlap" and the image-quality claims, I set the decision rules, and each is marked as such.

**Where the paper disagrees with itself**
- The cervical myelinated count is 19,990 in the text and 19,770 in Table 1.
- The standard error of the cervical total is 19,217 in the text and 19,130 in Table 1.
- The standard error of the abdominal myelinated count is printed as 1209, but the table's rows give 1029.
- The Results call the cervical unmyelinated-to-myelinated ratio (5.0) higher than the abdominal one (33.4). The claim follows the Figure 5D legend and the numbers.
- The Discussion reports extensive overlap between the sexes, but Table 1 shows none for myelinated fibers at either site.

**Missing from the paper**
- The diameter formula, histogram bin widths and the way p is computed.
- Individual ages for all 27 donors, and per-sample G-ratios, region areas and endoneurium areas.

The dataset is described as ultrastructural, so the light microscopy claims (Figures 1 and 3A to 3J, and Figure 2A to 2C) may not be testable on it. That is for the author to establish.

## End of run

16 turns, 3 minutes, $1.38 at API prices, result: success.
