# elfers-2023 · claims · run 52001364047

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -40; wc paper/*.txt; cat claims/fouke-2025.yaml
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; ls claims | wc -l; wc paper/*.txt claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f8dbda08-145a-42cb-87ff-cc8c1ca5e531/tool-results/b7rj9gosk.txt"
}
```

```
1	DOI: 10.1371/journal.pone.0282732
2	Version: as served by europe_pmc
3	Source: europe_pmc (PMC10101454, open access JATS)
4	Stored: 2026-12-08
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Distension evoked mucosal secretion in human and porcine colon in vitro
8	
9	It was suggested that intestinal mucosal secretion is enhanced during muscle relaxation and contraction. Mechanisms of mechanically induced secretion have been studied in rodent species. We used voltage clamp Ussing technique to investigate, in human and porcine colonic tissue, secretion evoked by serosal (P ser ) or mucosal (P muc ) pressure application (2–60 mmHg) to induce distension into the mucosal or serosal compartment, respectively. In both species, P ser or P muc caused secretion due to Cl - and, in human colon, also HCO 3 - fluxes. In the human colon, responses were larger in proximal than distal regions. In porcine colon, P muc evoked larger responses than P ser whereas the opposite was the case in human colon. In both species, piroxicam revealed a strong prostaglandin (PG) dependent component. P ser and P muc induced secretion was tetrodotoxin (TTX) sensitive in porcine colon. In human colon, a TTX sensitive component was only revealed after piroxicam. However, synaptic blockade by ω-conotoxin GVIA reduced the response to mechanical stimuli. Secretion was induced by tensile rather than compressive forces as preventing distension by a filter inhibited the secretion. In conclusion, in both species, distension induced secretion was predominantly mediated by PGs and a rather small nerve dependent response involving mechanosensitive somata and synapses.
10	
11	## Introduction
12	
13	The enteric nervous system (ENS), with its myenteric plexus (MP), located between the two muscle layers and its submucosal plexus (SMP), located beneath the mucosa, is capable of generating local reflex circuits regulating gastrointestinal motor and secret
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 43,198p docs/protocol.md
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
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -c 16000; grep -rln "sparc\|SPARC" claims docs entries 2>/dev/null | head; grep -n -i sparc docs/archives.md | head -30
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

[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 40 "https://api.pennsieve.io/discover/datasets/330" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('name','description','version','tags','doi','modelCount','externalPublications'): print(k,':',d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -60 claims/payne-2023.yaml; cat schemas/claims.schema.json; ls papers papers/datasets | head; cat papers/datasets/elfers-2023.yaml; grep -rn -A12 "elfers" papers/*.yaml targets* 2>/dev/null | head -40
```

```
# Claims for Payne, Osborne, Thompson, Eiber, Keast & Fallon (2023), "Selective recording of
# physiologically evoked neural activity in a mixed autonomic nerve using a minimally invasive
# array", doi:10.1063/5.0164951, on SPARC:391.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: paper/10.1063-5.0164951.txt, the article as served by Europe PMC (PMC10625482, JATS XML
# flattened), with the main text, Methods, Tables I to III and figure legends. No PDF was supplied, so
# no figure was seen; the figures are known only from their legends and the Results.
# NOT READ: the supplementary material (supplementary Table 1), which is cited but not supplied. By the
# paper's description it holds only the urodynamic parameters (IVI, TP, OP, CP, BP) before and after
# each intervention and their RM one-way ANOVAs. No neural result rests on it. The paper's urodynamic
# outcomes are stated nowhere else, so they have no claim here.
#
# Code read: none. The paper links none. The analysis was done in "customized IGOR Pro 9 software" and
# GraphPad Prism 4 (Methods), and the Data Availability statement offers data on request only. No detail
# below is settled by code.
# Dataset: only the title and the one-sentence description on the archive were read (recording and
# analysis of extracted signals from the pelvic nerve during cystometry in anesthetized rats).
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sSL -m 40 -o /dev/null -w '%{url_effective} %{http_code}\n' https://doi.org/10.26275/4qvr-kwzq; for i in "search/datasets?query=Ussing%20Chamber%20Pressure%20Pump&limit=5"; do curl -sS -m 40 "https://api.pennsieve.io/discover/$i" | python3 -I -c "
import json,sys
for d in json.load(sys.stdin)['datasets']: print(d['id'],d['version'],d['name'],'|',d['description'],d['doi'],d['size'],d['fileCount'])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS -m 40 "https://api.pennsieve.io/discover/datasets/68/versions/1/files/browse?limit=100" | head -c 1500; echo; for p in files files/code files/docs files/primary files/protocol files/derivative files/source; do echo "== $p"; curl -sS -m 40 -G "https://api.pennsieve.io/discover/datasets/68/versions/1/files/browse" --data-urlencode "path=$p" -d limit=100 | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for f in d.get('files',[]): print(f.get('type'),f['path'],f.get('size'))"; done
```

Result: the fetched text is not kept.

**Agent**

The paper's full text is complete enough to proceed. I'm now reading the pump firmware the Methods link to, to see if it settles any protocol detail.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pump; cd $TMPDIR/pump; for p in files/docs/pressure11.txt readme.md; do curl -sS -m 40 -G "https://api.pennsieve.io/discover/datasets/68/versions/1/files" --data-urlencode "path=$p" | head -c 300; echo; curl -sS -m 40 "https://api.pennsieve.io/zipit/discover" -H 'content-type: application/json' -d "{\"data\":{\"paths\":[\"$p\"],\"datasetId\":68,\"version\":1}}" -o "$(basename $p)"; file "$(basename $p)"; done; cat pressure11.txt readme.md | head -c 14000
```

Result: the fetched text is not kept.

**Agent**

The pump firmware only sets the target pressure, repeats, wait time and motor speed. It has no analysis code, so the Methods and legends have to carry the criteria. Writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/elfers-2023.yaml <<'EOF'
# Claims for Elfers, Schemann, Michel and colleagues (2023), "Distension evoked mucosal secretion in
# human and porcine colon in vitro", PLoS ONE, doi:10.1371/journal.pone.0282732, on SPARC:330.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: paper/10.1371-journal.pone.0282732.txt, the article as served by Europe PMC (PMC10101454,
# open access JATS, flattened), with the main text, Methods, Table 1 and figure legends. No PDF was
# supplied, so no figure was seen. The p-values and n that the paper prints only inside Figures 2 to 8
# are therefore not recorded here.
# Supplement: S1 Fig (photograph of a porcine intestine) and S1 and S2 Videos (distension with and
# without the filter), known from their legends only. No reported number rests on them. The text read
# has no data availability statement.
#
# Code read: the one item the paper links, doi:10.26275/4QVR-KWZQ (SPARC:68, version 1), file
# files/docs/pressure11.txt, the Arduino program of the syringe pump. It has no commit; it is pinned by
# the dataset version. It drives the pump to a set pressure, holds for a wait time typed in by the user,
# and returns. It holds no analysis and none of the experiments' settings, so it settles no detail below.
# Analysis was done in GraphPad Prism 9.0.0 (Methods, Statistical analysis); no analysis code is linked.
#
# Dataset: only the title and description on the archive were read ("Ussing chamber experiments for
# distension evoked secretion in human colon"). They name human tissue only. The porcine claims are kept
# because they are main findings; the paper names no archive for the porcine data. Whether any are in
# the dataset is for the author to find.
#
# Data the paper used (Methods; Table 1; Results).
# - Human: 540 samples of large intestine from 108 patients (60 male, 48 female), from macroscopically
#   unaffected areas. Regions: ascending, transverse, descending colon and sigma/rectum. Diagnoses:
#   colon cancer, diverticulitis, polyps, Morbus Crohn, unspecified.
# - Porcine: transverse colon (n = 80) of hybrid pigs of both sexes, 24 weeks old, from a slaughterhouse.
# - Preparation: mucosa/submucosa in Ussing chambers, area 1.08 cm2, voltage clamp at 0 mV, 45 to 60 min
#   equilibration, then 10 uM amiloride on the mucosal side.
# - Measured: short circuit current (Isc), tissue conductance, and injected volume.
# - Viability: electrical field stimulation (EFS), 10 s train, 1 ms pulses, 20 V (human) or 30 V (pig).
# - Stimulus: pressure held for 60 s from the serosal (Pser) or mucosal (Pmuc) side. Human 10, 20 and 60
#   mmHg, and a finer series from 2 mmHg; 20 mmHg is the standard. Porcine 20 and 60 mmHg; 60 mmHg is
#   the standard. Repeated distensions are 30 min apart.
# - Conditions: Cl-free buffer; Cl- and HCO3-free buffer; TTX 1 uM; piroxicam 10 uM, alone and with TTX;
#   PGE2 1 uM with and without TTX; omega-conotoxin GVIA 500 nM (human); neostigmine 1 uM, alone and
#   with TTX (human); a filter on the mucosal side.
#
# Method shared by the claims (Methods, Ussing chamber experiments and Statistical analysis).
# - Response: delta Isc, in uA per cm2, the difference of Isc before and after the pressure application.
# - Selection: only tissues with an EFS-induced increase in Isc.
# - n is the number of tissue preparations. Data are given as median [Q25/Q75].
# - Tests: Shapiro-Wilk decides between parametric and non-parametric. Paired: paired t test or RM one-way
#   ANOVA with Holm-Sidak; else Wilcoxon signed rank or Friedman with Dunn. Unpaired: t test or one-way
#   ANOVA; else Mann-Whitney or Kruskal-Wallis with Dunn. Significant at P < 0.05. Where a legend or the
#   text names the test, that test is used.
#
# Details the paper leaves open, with the readings its text allows. Criteria refer to them by letter.
# - Open A, the "after" value of delta Isc. (A1) the peak of Isc after pressure onset, as "peak response"
#   (Results, paragraph 1) and Isc still rising after release suggest; best supported. (A2) Isc at the
#   end of the 60 s application, a literal "before and after ... pressure application". The "before"
#   value is Isc just before onset; its averaging window is not given, so a standard choice is made (the
#   mean of the last 10 s) and recorded as a deviation.
# - Open B, which distension stands for a tissue distended more than once. (B1) its first drug-free one at
#   that pressure and side; (B2) the mean of its drug-free ones; (B3) every distension counted, though
#   the paper says n counts preparations. For drug tests the control is the distension before the drug.
# - Open C, how a drug and its control are paired. The Methods allow both "in the same tissue" and
#   "tissues from the same animal tested in different chambers", without saying which experiment used
#   which. (C1) same tissue where a control distension exists; (C2) same patient or animal, across
#   chambers.
# - Open D, what the Shapiro-Wilk test is run on for paired data. (D1) the paired differences; (D2) each
#   condition's values. It matters only where the paper does not name one test.
# - Open E, how a per cent reduction is computed. (E1) from the two group medians, consistent with
#   the conotoxin result (15.3 to 13.1 is 14%, reported as 15%); (E2) the median of each pair's
#   reduction; (E3) from the two group means; (E4) the mean of each pair's reduction.
# - Open F, regions pooled. The Methods pool regions "for some of the statistical analysis (as indicated
#   in the results section)". Where neither text nor legend gives regions, all are pooled.
#
# Tolerances: half the interquartile range where the paper prints a median [Q25/Q75]; otherwise 10% of the
# value. Statistics: where the text calls a result significant (or not) and prints no p, it is recorded
# as p < 0.05 (or > 0.05), the paper's stated threshold.
# "Within tolerance" below means under at least one combination of the readings named in that claim.
#
# Inconsistencies in the paper. The abstract says human TTX sensitivity appeared only after piroxicam;
# the Results report it in ascending colon without piroxicam. The abstract says human responses were larger in
# proximal than distal regions; the Figure 2 legend says transverse colon exceeded all others. The
# Results say Isc kept rising after release, but the porcine peak (48 s) falls before it. The porcine
# piroxicam effect is given as 52% and as 49.4%. The Discussion says the piroxicam effect was still
# significant after TTX; no such comparison is in the Results, so it has no claim.
schema_version: 2
paper: doi:10.1371/journal.pone.0282732
claims:
- id: human-response-outlasts-pressure
  statement: In human colon, serosal and mucosal pressure evoke a gradual increase in short circuit
    current that continues after the pressure is released.
  source: Results, Secretory response to P ser and P muc, paragraph 1; Figure 1a
  quote: Pressure application in the serosal or mucosal bath (P ser or P muc , respectively) evoked a
    gradual increase in I SC during pressure application and kept increasing even after pressure has
    been released
  criterion: The paper gives no test. For each tissue at 20 mmHg, delta Isc by reading A1 and the time
    of the peak from pressure onset (Results, paragraph 1). Pressure lasts 60 s (Methods). Reproduced
    when, for Pser and for Pmuc, regions pooled, the median delta Isc is above zero and the median peak
    time is later than 60 s; partially reproduced when that holds for one side only. Open B applies.
- id: human-pser-peak-time
  statement: In human colon the response to 20 mmHg serosal pressure peaks at a median of 105, 110, 102
    and 108 s after pressure onset in ascending, transverse, descending and sigmoid colon.
  source: Results, Secretory response to P ser and P muc, paragraph 1
  quote: The peak response occurred 105 [97/120] sec (n = 29), 110 [98/139] sec (n = 41), 102 [94/115]
    sec (n = 30) and 108 [97/126] sec (n = 93) after onset of P ser (20 mmHg) in human ascending,
    transverse, descending and sigmoid colon, respectively
  expected:
  - {quantity: "median peak time, Pser, ascending colon", value: 105, tolerance: 11.5, unit: s}
  - {quantity: "median peak time, Pser, transverse colon", value: 110, tolerance: 20.5, unit: s}
  - {quantity: "median peak time, Pser, descending colon", value: 102, tolerance: 10.5, unit: s}
  - {quantity: "median peak time, Pser, sigmoid colon", value: 108, tolerance: 14.5, unit: s}
  criterion: Time from pressure onset to the maximum of Isc, median over tissues per region (Results,
    paragraph 1). Reproduced when all four medians are within tolerance, partially reproduced when two
    or three are. Open B applies. The paper does not say whether "sigmoid" here includes the rectum;
    the readings are sigma alone and the pooled sigma/rectum group of Table 1.
- id: human-pmuc-peak-time
  statement: In human colon the response to mucosal pressure peaks at a median of 143.5, 147, 139 and
    150 s after pressure onset in ascending, transverse, descending and sigmoid colon.
  source: Results, Secretory response to P ser and P muc, paragraph 1
  quote: the corresponding values for P muc were 143.5 [127/204] sec (n = 18), 147 [129/195] sec (n = 8),
    139 [90/218] sec (n = 27) and 150 [74/185] sec (n = 27)
  expected:
  - {quantity: "median peak time, Pmuc, ascending colon", value: 143.5, tolerance: 38.5, unit: s}
  - {quantity: "median peak time, Pmuc, transverse colon", value: 147, tolerance: 33, unit: s}
  - {quantity: "median peak time, Pmuc, descending colon", value: 139, tolerance: 64, unit: s}
  - {quantity: "median peak time, Pmuc, sigmoid colon", value: 150, tolerance: 55.5, unit: s}
  criterion: As human-pser-peak-time, for mucosal pressure at 20 mmHg, the pressure the Methods and the
    Figure 2 legend give for human tissue. Reproduced when all four medians are within tolerance,
    partially reproduced when two or three are.
- id: human-pser-duration
  statement: In human colon the response to serosal pressure is monophasic and lasts a median of 769,
    973, 585 and 680 s in ascending, transverse, descending and sigmoid colon.
  source: Results, Secretory response to P ser and P muc, paragraph 1
  quote: The response was always monophasic and lasted 769 [654/899] sec (n = 40), 973 [750/1105] sec (n
    = 44), 585 [485/785] sec (n = 33) and 680 [513/884] sec (n = 99) in the human ascending, transverse,
    descending and sigmoid colon
  expected:
  - {quantity: "median response duration, Pser, ascending colon", value: 769, tolerance: 122.5, unit: s}
  - {quantity: "median response duration, Pser, transverse colon", value: 973, tolerance: 177.5, unit: s}
  - {quantity: "median response duration, Pser, descending colon", value: 585, tolerance: 150, unit: s}
  - {quantity: "median response duration, Pser, sigmoid colon", value: 680, tolerance: 185.5, unit: s}
  criterion: The paper defines neither the start nor the end of the response. The start can be read as
    (a) pressure onset, from which the same paragraph times the peak, or (b) the first rise of Isc. The
    end is the return to basal Isc (Methods, "to reach basal I sc values again"); the paper gives no
    threshold for that return, so the outcome rests on an assumption. Reproduced when all four medians
    are within tolerance under (a) or (b), partially reproduced when two or three are. "Monophasic" has
    no measure in the paper; it is shown with traces and does not decide the outcome. Open B and the
    readings of "sigmoid" in human-pser-peak-time apply.
- id: human-pmuc-duration
  statement: In human colon the response to mucosal pressure lasts a median of 789, 707, 538 and 624 s
    in ascending, transverse, descending and sigmoid colon.
  source: Results, Secretory response to P ser and P muc, paragraph 1
  quote: The corresponding data for P muc were 789 [633/1083] sec (n = 18), 707 [488/988] sec (n = 6), 538
    [277/781] sec (n = 9), 624 [331/794] sec (n = 29) in the different human colonic segments
  expected:
  - {quantity: "median response duration, Pmuc, ascending colon", value: 789, tolerance: 225, unit: s}
  - {quantity: "median response duration, Pmuc, transverse colon", value: 707, tolerance: 250, unit: s}
  - {quantity: "median response duration, Pmuc, descending colon", value: 538, tolerance: 252, unit: s}
  - {quantity: "median response duration, Pmuc, sigmoid colon", value: 624, tolerance: 231.5, unit: s}
  criterion: As human-pser-duration, for mucosal pressure. The segments are taken in the order the
    preceding sentence gives.
- id: fig2a-pser-larger-than-pmuc
  statement: In human ascending, transverse and sigma/rectum colon, serosal pressure of 20 mmHg evokes a
    larger secretory response than mucosal pressure.
  source: Figure 2A and its legend; Results, Secretory response to P ser and P muc, paragraph 2
  quote: Responses to P ser 20 mmHg were significantly greater than those P muc application in all colonic
    regions investigated despite of the descending colon
  statistics:
  - about: Pser against Pmuc within ascending, transverse and sigma/rectum
    test: Mann-Whitney test
    p: 0.05
    p_relation: "<"
    n: ascending 51, transverse 45, sigma/rectum 109 (the legend does not say whether per side or in all)
  criterion: Per region, a two-sided Mann-Whitney test of delta Isc, Pser 20 mmHg against Pmuc (Figure 2
    legend). Reproduced when p < 0.05 with the Pser median larger in all three regions, partially
    reproduced when that holds in one or two. Open A and B apply. The Pmuc pressure is read as 20 mmHg,
    as the legend's comparison and the Methods imply.
- id: fig2a-descending-no-difference
  statement: In human descending colon, the responses to serosal and mucosal pressure do not differ.
  source: Figure 2A and its legend; Results, Secretory response to P ser and P muc, paragraph 2
  quote: In human tissues, P ser evoked in all regions, except from the descending colon, a larger response
    than P muc
  statistics:
  - test: Mann-Whitney test
    p: 0.05
    p_relation: ">"
    n: descending colon 37
  criterion: A claim of absence, judged on the paper's test, a two-sided Mann-Whitney test of delta Isc,
    Pser 20 mmHg against Pmuc, in descending colon (Figure 2 legend). Reproduced when p is 0.05 or more,
    not reproduced when p < 0.05. Judged on readings A1 and B1, with the others shown; the medians of
    both sides are reported.
- id: fig2a-transverse-largest
  statement: In human tissue the distension-induced response is larger in the transverse colon than in
    the ascending, descending and sigma/rectum regions.
  source: Figure 2A legend
  quote: In the transverse colon the distension-induced secretory response was significantly greater than
    in all other regions (top brackets, Kruskal-Wallis (p < 0.001) test with Dunn’s multiple comparison
    test and p values above brackets)
  statistics:
  - about: the four regions
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: ascending 51, transverse 45, descending 37, sigma/rectum 109
  - about: transverse against each other region
    test: Dunn's multiple comparison test
    p: 0.05
    p_relation: "<"
    corrected: Dunn
  criterion: Kruskal-Wallis test of delta Isc over the four regions, then Dunn's test (Figure 2 legend).
    The legend does not say which side the test is on; the readings are (a) Pser 20 mmHg responses,
    the paper's standard human stimulus, and (b) Pser and Pmuc pooled. The Dunn family is not given;
    the readings are all six pairs and the three pairs with transverse colon. Reproduced when the
    Kruskal-Wallis p < 0.05 and transverse has the larger median with adjusted p < 0.05 against all
    three regions; partially reproduced when that holds against one or two. Open A and B apply. The
    abstract's wording (proximal larger than distal) is reported from the same medians.
- id: fig3a-pressure-dependence
  statement: In human colon the response to serosal pressure grows with pressure, with medians of 4.9,
    18.8 and 69.9 uA per cm2 at 10, 20 and 60 mmHg; the responses at 20 and 60 mmHg are each larger
    than at 10 mmHg.
  source: Results, Secretory response to P ser and P muc, paragraph 3; Figure 3A
  quote: P ser in human colon at pressures of 10 mmHg, 20 mmHg and 60 mmHg evoked increasing secretory
    responses of 4.9 [2.6/8.8] μA cm -2 , 18.8 [10.0/25.5] μA cm -2 and 69.9 [29.1/119.2] μA cm -2 ,
    respectively. Both, secretory responses to the 20 and the 60 mmHg stimulus, were significantly
    greater than the response to the 10 mmHg stimulus
  statistics:
  - about: the three pressures
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  - about: 20 against 10 mmHg, and 60 against 10 mmHg
    test: Dunn's multiple comparison test
    p: 0.05
    p_relation: "<"
    corrected: Dunn
  expected:
  - {quantity: "median delta Isc, Pser 10 mmHg", value: 4.9, tolerance: 3.1, unit: uA/cm2}
  - {quantity: "median delta Isc, Pser 20 mmHg", value: 18.8, tolerance: 7.75, unit: uA/cm2}
  - {quantity: "median delta Isc, Pser 60 mmHg", value: 69.9, tolerance: 45.05, unit: uA/cm2}
  criterion: Regions pooled, Kruskal-Wallis test over 10, 20 and 60 mmHg with Dunn's test over the three
    pairs (Figure 3 legend). The tissues are read as (a) those of the pressure series, "a first set of
    experiments" (Methods), or (b) all tissues tested at each pressure. Reproduced when the Kruskal-Wallis
    p < 0.05, both comparisons with 10 mmHg have adjusted p < 0.05 with larger medians, and the three
    medians are within tolerance; partially reproduced when the tests hold and a median does not. The 60
    against 20 mmHg comparison is reported. Open A and B apply.
- id: human-pressure-correlation
  statement: In human colon the secretory response correlates with serosal pressure (Pearson r = 0.99),
    with responses at pressures as low as 2 mmHg.
  source: Results, Secretory response to P ser and P muc, paragraph 4
  quote: We found responses at pressures as low as 2 mmHg which gradually increased with larger pressure
    values. There was a highly significant correlation between pressure and secretory response (p <
    0.001, Pearson r = 0.99)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.99
    p: 0.001
    p_relation: "<"
  expected: {quantity: Pearson r of pressure and response, value: 0.99, tolerance: 0.099}
  criterion: Pearson correlation of pressure with delta Isc over the serosal pressure series from 2 mmHg up
    to 60 mmHg (the abstract's range). The paper does not list the levels or say what a point is. The
    readings are (a) one point per pressure level, the median over tissues; (b) one point per level,
    the mean; (c) one point per tissue and pressure. Reproduced when r is within tolerance and p < 0.05
    under one reading; partially reproduced when p < 0.05 with positive r only. Open A applies.
- id: human-volume-correlation
  statement: In human colon the secretory response at various serosal pressures correlates with the
    resulting distension volume (Pearson r = 0.99).
  source: Results, Secretory response to P ser and P muc, paragraph 4
  quote: there was a strong association between secretory responses at various pressures and the resulting
    distension volumes (p < 0.001, Pearson r = 0.99)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.99
    p: 0.001
    p_relation: "<"
  expected: {quantity: Pearson r of distension volume and response, value: 0.99, tolerance: 0.099}
  criterion: As human-pressure-correlation, with the injected volume at each pressure in place of the
    pressure, and the same three readings of what a point is.
- id: human-volume-at-20-mmhg
  statement: In human colon, 20 mmHg of serosal pressure takes a median distension volume of 290.0 ul and
    evokes a median response of 18.7 uA per cm2.
  source: Results, Secretory response to P ser and P muc, paragraph 5
  quote: "P ser evoked secretion in human colon at 20 mmHg: the secretory response was 18.7 [10.6/25.5] μA
    cm -2 at a volume distension of 290.0 [266.7/327.5] μl"
  expected:
  - {quantity: "median distension volume, Pser 20 mmHg", value: 290.0, tolerance: 30.4, unit: ul}
  - {quantity: "median delta Isc, Pser 20 mmHg", value: 18.7, tolerance: 7.45, unit: uA/cm2}
  criterion: Medians over the human tissues with a recorded volume at 20 mmHg, regions pooled (open F).
    Reproduced when both are within tolerance, partially reproduced when one is. Open A and B apply.
- id: fig4a-human-reproducible
  statement: In human colon, three consecutive serosal distensions at 20 mmHg, 30 min apart, evoke
    responses that do not differ, in all regions.
  source: Figure 4A and its legend; Results, Mechanically induced secretion was reproducible
  quote: responses to three times repeated P ser 20 mmHg (human) and 60 mmHg (porcine) were not
    significantly different from each other (human ... Repeated measures ANOVA ... n.s. with Holm-Sidak’s
    comparison test ... n.s.
  statistics:
  - about: first, second and third distension, per region (printed as "n.s.")
    test: repeated measures ANOVA with Holm-Sidak's comparison test
    p: 0.05
    p_relation: ">"
    corrected: Holm-Sidak
  criterion: A claim of absence, judged on the paper's test. Per region (ascending, transverse, descending,
    sigma/rectum), a repeated measures one-way ANOVA of delta Isc over the three drug-free 20 mmHg serosal
    distensions of the same tissue, with Holm-Sidak comparisons (Figure 4 legend). Reproduced when no
    ANOVA and no adjusted comparison has p < 0.05 in any region, not reproduced when any does. Judged on
    reading A1; the sphericity correction is not given, so none is applied and the Geisser-Greenhouse
    result is shown. The size of the change from first to third is reported.
- id: fig5a-human-cl-free
  statement: In human colon, Cl-free buffer reduces the response to 20 mmHg serosal pressure by 71%.
  source: Results, Distension evoked secretion depended on Cl - and HCO 3 - fluxes; Figure 5A
  quote: in Cl - free buffer solution, the secretory response to P ser at 20 mmHg was reduced by 71% in
    the human colon
  statistics:
  - about: Cl-free buffer against control
    test: Wilcoxon test
    p: 0.05
    p_relation: "<"
  expected: {quantity: "reduction by Cl-free buffer, human", value: 71, tolerance: 7.1, unit: "%"}
  criterion: Two-sided Wilcoxon signed rank test of delta Isc in Cl-free buffer against its paired control
    (Figure 5 legend), regions pooled (open F). Reproduced when p < 0.05 with a lower median in Cl-free
    buffer and the reduction is within tolerance; partially reproduced when only the test holds. Open A,
    C and E apply; the text's "on average" favours neither mean nor median on its own.
- id: fig5a-human-cl-hco3-free
  statement: In human colon, buffer free of both Cl and HCO3 also reduces the distension response, and by
    more than Cl-free buffer does.
  source: Results, Distension evoked secretion depended on Cl - and HCO 3 - fluxes; Figure 5A
  quote: Cl - and HCO 3 - depleted buffer solution caused a more pronounced reduction in the distension
    induced secretion in human colon
  statistics:
  - about: Cl- and HCO3-free buffer against control
    test: Wilcoxon test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig5a-human-cl-free
  criterion: Two-sided Wilcoxon signed rank test of delta Isc in Cl- and HCO3-free buffer against its paired
    control (Figure 5 legend), and the per cent reduction compared with that in Cl-free buffer. The paper
    names no test between the two buffers. Reproduced when p < 0.05 with a lower median and the reduction
    is larger than in Cl-free buffer under the same reading of open E; partially reproduced when only
    the test holds. Open A, C and F apply.
- id: fig6a-ttx-ascending
  statement: In human ascending colon, TTX reduces the response to serosal pressure by about 27%.
  source: Results, TTX sensitivity of distension evoked secretion, paragraph 1; Figure 6A
  quote: We found only in ascending colon a significant TTX sensitive component of about 27%
  statistics:
  - test: paired t test or Wilcoxon test (the legend names both without saying which)
    p: 0.05
    p_relation: "<"
  expected: {quantity: "reduction by TTX, ascending colon", value: 27, tolerance: 2.7, unit: "%"}
  criterion: Paired two-sided test of delta Isc to Pser 20 mmHg before and after TTX in ascending colon, a
    paired t test when Shapiro-Wilk does not reject normality and a Wilcoxon signed rank test otherwise
    (Methods; Figure 6 legend). Reproduced when p < 0.05 with a lower median after TTX and the reduction
    is within tolerance; partially reproduced when only the test holds. Open A, C, D and E apply.
- id: fig6a-ttx-other-regions
  statement: In human transverse, descending and sigmoid colon, TTX does not significantly reduce the
    response to serosal pressure (reductions of 1.7%, 17.1% and 6.7%).
  source: Results, TTX sensitivity of distension evoked secretion, paragraph 1; Figure 6A
  quote: In human transverse, descending and sigmoid colon TTX insignificantly reduced P ser evoked
    secretion by 1.7%, 17.1% and 6.7%, respectively
  statistics:
  - about: control against TTX in each of the three regions
    test: paired t test or Wilcoxon test (the legend names both without saying which)
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test, the paired test of fig6a-ttx-ascending in each
    of the three regions. Reproduced when p is 0.05 or more in all three, not reproduced when p < 0.05 in
    any. Judged on readings A1, C1 and D1, with the others shown. The per cent reductions are reported
    beside the paper's under each reading of open E and do not decide the outcome.
- id: human-pmuc-ttx-insensitive
  statement: In human colon, the response to mucosal pressure is not changed by TTX (median 11.8 uA per cm2
    before TTX).
  source: Results, TTX sensitivity of distension evoked secretion, paragraph 1
  quote: Secretion evoked by P muc was TTX insensitive in all colonic regions (11.8 [5.3/17.3] μA cm -2 vs.
    [9.9/16.9] μA cm -2 , p = 0.74, Wilcoxon test, pooled data)
  statistics:
  - test: Wilcoxon test
    p: 0.74
  criterion: A claim of absence, judged on the paper's test, a two-sided Wilcoxon signed rank test of delta
    Isc to Pmuc before and after TTX, regions pooled. Reproduced when p is 0.05 or more, not reproduced
    when p < 0.05. Judged on readings A1 and C1, with the others shown. The paper prints only the
    quartiles [9.9/16.9] for TTX, with the median missing, so no value is expected; the medians and
    quartiles are reported beside the paper's. A per-region result is shown as well, as the sentence
    says "all colonic regions".
- id: fig7a-piroxicam-human
  statement: In human colon, blocking prostaglandin synthesis with piroxicam reduces the response to serosal
    pressure by 42%.
  source: Results, Prostaglandins were involved in the distension induced secretion, paragraph 1; Figure 7A
  quote: addition of piroxicam significantly reduced P ser evoked secretion in both, human and porcine
    colon ( Fig 7 ). The PG mediated response amounted to 42% and 52% in human and porcine colon,
    respectively
  statistics:
  - about: control against piroxicam
    test: Friedman test with Dunn's multiple comparison test
    p: 0.05
    p_relation: "<"
    corrected: Dunn
  expected: {quantity: "reduction by piroxicam, human", value: 42, tolerance: 4.2, unit: "%"}
  criterion: Friedman test of delta Isc over control, piroxicam, and piroxicam with TTX in matched tissues,
    then Dunn's test (Figure 7 legend), regions pooled (open F). Reproduced when the adjusted p for
    control against piroxicam is < 0.05 with a lower median and the reduction is within tolerance;
    partially reproduced when only the test holds. The Dunn family is read as all three pairs or as
    consecutive pairs. Open A, C and E apply.
- id: fig7a-piroxicam-ttx-human
  statement: In human colon treated with piroxicam, TTX further reduces the response to serosal pressure, by
    18.6%.
  source: Results, Prostaglandins were involved in the distension induced secretion, paragraph 2; Figure 7A
  quote: In human colon, piroxicam unmasked a small but significant TTX sensitive response ( Fig 7A ) with a
    reduction by 18.6%
  statistics:
  - about: piroxicam against piroxicam with TTX
    test: Friedman test with Dunn's multiple comparison test
    p: 0.05
    p_relation: "<"
    corrected: Dunn
  expected: {quantity: "further reduction by TTX after piroxicam, human", value: 18.6, tolerance: 1.86, unit: "%"}
  depends_on:
  - fig7a-piroxicam-human
  criterion: The Friedman and Dunn tests of fig7a-piroxicam-human, for piroxicam against piroxicam with TTX.
    The paper does not give the base of the 18.6%; the readings are (a) relative to the response in
    piroxicam, and (b) the extra reduction in percentage points of the control response. Reproduced when
    the adjusted p < 0.05 with a lower median and the reduction is within tolerance; partially
    reproduced when only the test holds. Open A, C and E apply.
- id: human-pge2-ttx
  statement: In human colon, TTX has no effect on the secretion induced by PGE2 (medians 85.5 against 87.6 uA
    per cm2).
  source: Results, Prostaglandins were involved in the distension induced secretion, paragraph 2
  quote: "TTX had no effect on PGE 2 induced secretion (human: 85.5 [64.4/121.7] μA cm -2 vs. 87.6
    [47.1/107.6] μA cm -2 , n = 14, Wilcoxon test, p = 0.86"
  statistics:
  - test: Wilcoxon test
    p: 0.86
    n: 14 tissue preparations
  expected:
  - {quantity: "median delta Isc to PGE2, human, without TTX", value: 85.5, tolerance: 28.65, unit: uA/cm2}
  - {quantity: "median delta Isc to PGE2, human, with TTX", value: 87.6, tolerance: 30.25, unit: uA/cm2}
  criterion: A claim of absence, judged on the paper's test, a two-sided Wilcoxon signed rank test of the
    PGE2-induced delta Isc without and with TTX. Reproduced when p is 0.05 or more, not reproduced when p <
    0.05. The medians are compared with the expected values and reported; they do not decide the outcome.
    The order of the two values (without, then with TTX) is read from the sentence. The response is the
    peak of Isc after PGE2 minus Isc before it, a reading of the Methods' delta Isc, which is defined for
    pressure only. Judged on reading C1, with C2 shown; tissue pairs may come only from C2, as PGE2 is
    applied "with and without prior incubation with TTX" (Methods), and then C2 is judged.
- id: human-conotoxin
  statement: In human colon, omega-conotoxin GVIA, a blocker of synaptic transmission, reduces the response to
    serosal pressure by 15% (medians 15.3 to 13.1 uA per cm2).
  source: Results, Distension evoked secretion involved mechanosensitive synapses in human colon, paragraph 1
  quote: P ser induced secretion in human colonic tissue was significantly smaller (15% reduction) in the
    presence of ω-conotoxin GVIA (15.3 [24.6/11.4] μA cm -2 vs. 13.1 [7.7/15.5] μA cm -2 ; n = 12, paired
    t-test, p = 0.02)
  statistics:
  - test: paired t-test
    p: 0.02
    n: 12 tissue preparations
  expected:
  - {quantity: "median delta Isc, control", value: 15.3, tolerance: 6.6, unit: uA/cm2}
  - {quantity: "median delta Isc, omega-conotoxin GVIA", value: 13.1, tolerance: 3.9, unit: uA/cm2}
  - {quantity: "reduction by omega-conotoxin GVIA", value: 15, tolerance: 1.5, unit: "%"}
  criterion: Two-sided paired t test of delta Isc to Pser 20 mmHg without and with omega-conotoxin GVIA,
    regions pooled (open F). Reproduced when p < 0.05 with a smaller response in the toxin and the three
    values are within tolerance; partially reproduced when the test holds and a value does not. Open A, C
    and E apply. The control quartiles are printed in reverse order and are read as [11.4/24.6].
- id: human-neostigmine
  statement: In human colon, the cholinesterase inhibitor neostigmine enhances the response to serosal
    pressure (medians 15.4 to 21.9 uA per cm2).
  source: Results, Distension evoked secretion involved mechanosensitive synapses in human colon, paragraph 2
  quote: serosal application of the cholinesterase inhibitor neostigmine (1 μM) enhanced the P ser induced
    secretion (15.4 [5.2/40.2] μA cm -2 vs. 21.9 [8.4/40.3] μA cm -2 (n = 19, Friedman test followed by
    Dunn’s multiple comparison test, p = 0.04)
  statistics:
  - about: control against neostigmine
    test: Friedman test followed by Dunn's multiple comparison test
    p: 0.04
    corrected: Dunn
    n: 19 tissue preparations
  expected:
  - {quantity: "median delta Isc, control", value: 15.4, tolerance: 17.5, unit: uA/cm2}
  - {quantity: "median delta Isc, neostigmine", value: 21.9, tolerance: 15.95, unit: uA/cm2}
  criterion: Friedman test of delta Isc to Pser 20 mmHg over control, neostigmine, and neostigmine with TTX,
    then Dunn's test, regions pooled (open F). Reproduced when the adjusted p for control against
    neostigmine is < 0.05 with a larger median in neostigmine and both medians are within tolerance;
    partially reproduced when the test holds and a median does not. The Dunn family is read as all three
    pairs or as consecutive pairs. Open A and C apply.
- id: human-neostigmine-ttx
  statement: In human colon, TTX does not affect the neostigmine-enhanced response to serosal pressure (median
    23.4 uA per cm2 with TTX).
  source: Results, Distension evoked secretion involved mechanosensitive synapses in human colon, paragraph 2
  quote: which was not affected by addition of TTX (23.4 [7.3/26.0] μA cm -2 )
  expected: {quantity: "median delta Isc, neostigmine with TTX", value: 23.4, tolerance: 9.35, unit: uA/cm2}
  depends_on:
  - human-neostigmine
  criterion: A claim of absence, judged on the paper's test, the Friedman and Dunn tests of human-neostigmine,
    for neostigmine against neostigmine with TTX; the paper prints no p for this pair. Reproduced when the
    adjusted p is 0.05 or more, not reproduced when it is < 0.05. Judged on readings A1 and C1 and on
    all three pairs as the Dunn family, with the others shown. The median is compared with the expected
    value and reported; it does not decide the outcome.
- id: fig8a-filter-human
  statement: In human colon, a filter on the mucosal side that prevents distension reduces the response to
    serosal pressure by 89%, so tension and not compression evokes the secretion.
  source: Results, Tension forces are the appropriate stimulus to induce secretion; Figure 8A
  quote: The restriction of tissue distension reduced the secretory response by 89% in human and 100% in
    porcine tissue, respectively, and hence was significantly lower compared to values recorded in control
    tissues
  statistics:
  - about: filter against control, human
    test: Wilcoxon test
    p: 0.05
    p_relation: "<"
  expected: {quantity: "reduction by the filter, human", value: 89, tolerance: 8.9, unit: "%"}
  criterion: Two-sided Wilcoxon signed rank test of delta Isc to Pser 20 mmHg, filter against control, paired
    by individual across distinct chambers (Methods; Figure 8 legend), regions pooled (open F).
    Reproduced when p < 0.05 with a lower median with the filter and the reduction is within tolerance;
    partially reproduced when only the test holds. How several chambers of one individual are combined is
    not given; the readings are their mean, or pairing them in order. Open A and E apply. Tension
    against compression is the paper's interpretation and is not tested apart from the filter.
- id: porcine-response-time
  statement: In porcine colon the response peaks at a median of 48 s for both serosal and mucosal pressure, and
    lasts 423 s and 360 s.
  source: Results, Secretory response to P ser and P muc, paragraph 1
  quote: In the porcine colon, the secretory response peaked after 48 [42/54] sec for P ser and after 48
    [44/60] sec for P muc , respectively (n = 68, each) ... 423 [363/500] sec in the porcine colon (n =
    68), respectively, for P ser ... 360 [311/411] sec in the porcine colon (n = 68)
  expected:
  - {quantity: "median peak time, Pser, porcine", value: 48, tolerance: 6, unit: s}
  - {quantity: "median peak time, Pmuc, porcine", value: 48, tolerance: 8, unit: s}
  - {quantity: "median response duration, Pser, porcine", value: 423, tolerance: 68.5, unit: s}
  - {quantity: "median response duration, Pmuc, porcine", value: 360, tolerance: 50, unit: s}
  criterion: Peak time as in human-pser-peak-time and duration as in human-pser-duration, with the readings
    named there, at 60 mmHg, the porcine standard (Results, paragraph 5). Reproduced when all four medians
    are within tolerance, partially reproduced when two or three are.
- id: fig2b-porcine-pmuc-larger
  statement: In porcine transverse colon, mucosal pressure evokes a larger response than serosal pressure of 60
    mmHg, the opposite of human colon.
  source: Figure 2B and its legend; Results, Secretory response to P ser and P muc, paragraph 2
  quote: Responses to P ser 60 mmHg were significantly smaller than those to P muc in the transverse colon (n
    = 80)
  statistics:
  - test: Wilcoxon signed rank test
    p: 0.05
    p_relation: "<"
    n: 80 tissue preparations
  criterion: Two-sided Wilcoxon signed rank test of delta Isc, Pser 60 mmHg against Pmuc, paired (Figure 2
    legend). Reproduced when p < 0.05 with the Pmuc median larger. Open A, B and C apply. The contrast
    with human colon is fig2a-pser-larger-than-pmuc.
- id: fig3b-porcine-pressure-dependence
  statement: In porcine colon, serosal pressure of 60 mmHg evokes a larger response than 20 mmHg (median 23.3 uA
    per cm2 at 60 mmHg).
  source: Results, Secretory response to P ser and P muc, paragraph 3; Figure 3B
  quote: 23.3 [9.8/41.6] μA cm -2 ... Secretory responses in porcine colon evoked by P ser at 60 mmHg were
    significantly greater than those evoked by P ser at 20 mmHg
  statistics:
  - about: 60 against 20 mmHg
    test: paired t test
    p: 0.05
    p_relation: "<"
  expected: {quantity: "median delta Isc, Pser 60 mmHg, porcine", value: 23.3, tolerance: 15.9, unit: uA/cm2}
  criterion: Two-sided paired t test of delta Isc at 60 against 20 mmHg (Figure 3 legend). Reproduced when p <
    0.05 with the larger response at 60 mmHg and the median is within tolerance; partially reproduced when
    only the test holds. Open A and C apply.
- id: species-same-pressure
  statement: At the same serosal pressure, porcine colon responds less than human colon, both at 20 mmHg and at
    60 mmHg (medians 23.3 against 69.9 uA per cm2 at 60 mmHg).
  source: Results, Secretory response to P ser and P muc, paragraph 3
  quote: P ser at 20 mmHg evoked a significantly smaller response in porcine colon compared to human colon
    (unpaired t test, p = 0.03). However, in porcine colon, the increase in I sc induced by P ser at 60
    mmHg was significantly smaller than the secretory response evoked by the 60 mmHg in the human colon
    (23.3 [9.8/41.6] μA cm -2 vs. 69.9 [29.1/119.2] μA cm -2 , unpaired t test, p = 0.008)
  statistics:
  - about: porcine against human, 20 mmHg
    test: unpaired t test
    p: 0.03
  - about: porcine against human, 60 mmHg
    test: unpaired t test
    p: 0.008
  expected:
  - {quantity: "median delta Isc, Pser 60 mmHg, porcine", value: 23.3, tolerance: 15.9, unit: uA/cm2}
  - {quantity: "median delta Isc, Pser 60 mmHg, human", value: 69.9, tolerance: 45.05, unit: uA/cm2}
  depends_on:
  - fig3a-pressure-dependence
  - fig3b-porcine-pressure-dependence
  criterion: Two-sided unpaired t test of delta Isc, porcine against human, at each pressure, on the tissues of
    Figure 3 (Results, paragraph 3). Reproduced when p < 0.05 with the porcine response smaller at both
    pressures and the medians at 60 mmHg are within tolerance; partially reproduced when the test holds at
    one pressure, or at both with a median outside tolerance. Open A and B apply.
- id: species-comparable-60-and-20
  statement: Porcine colon at 60 mmHg and human colon at 20 mmHg of serosal pressure give comparable responses.
  source: Results, Secretory response to P ser and P muc, paragraph 3
  quote: Secretory responses in porcine colon evoked by P ser at 60 mmHg were ... comparable to those evoked by
    20 mmHg in human colon (p = 0.25)
  statistics:
  - about: porcine at 60 mmHg against human at 20 mmHg (test not named beside the value)
    p: 0.25
  depends_on:
  - fig3a-pressure-dependence
  - fig3b-porcine-pressure-dependence
  criterion: A claim of absence. The sentence names no test; the two comparisons before it use an unpaired t
    test, so that test decides, two-sided. Reproduced when p is 0.05 or more, not reproduced when p < 0.05.
    The Mann-Whitney test, which the Methods prescribe for data that are not normal, is shown as a
    variant. Judged on readings A1 and B1, with the others shown.
- id: porcine-volume-at-60-mmhg
  statement: In porcine colon, 60 mmHg of serosal pressure takes a median volume of 194.5 ul and evokes a median
    response of 20.4 uA per cm2.
  source: Results, Secretory response to P ser and P muc, paragraph 5
  quote: in porcine tissues, a median of 194.5 [160.5/412.5] μl was necessary to induce P ser at 60 mmHg evoking
    a secretory response of 20.4 [9.9/34.5] μA cm -2
  expected:
  - {quantity: "median distension volume, Pser 60 mmHg, porcine", value: 194.5, tolerance: 126, unit: ul}
  - {quantity: "median delta Isc, Pser 60 mmHg, porcine", value: 20.4, tolerance: 12.3, unit: uA/cm2}
  criterion: Medians over the porcine tissues with a recorded volume at 60 mmHg. Reproduced when both are within
    tolerance, partially reproduced when one is. Open A and B apply.
- id: porcine-volume-correlation
  statement: In porcine colon, the volume applied to reach 20 and 60 mmHg correlates with the degree of secretion
    (Spearman r = 0.80).
  source: Results, Secretory response to P ser and P muc, paragraph 4
  quote: we found a strong correlation between applied volumes to induce a 20 mmHg and a 60 mmHg pressure,
    respectively, and the degree of secretion in the porcine colon (p < 0.001, Spearman r = 0.80)
  statistics:
  - test: Spearman correlation
    statistic: r = 0.80
    p: 0.001
    p_relation: "<"
  expected: {quantity: Spearman r of volume and response, value: 0.8, tolerance: 0.08}
  criterion: Spearman correlation of injected volume with delta Isc, one point per tissue and pressure, 20 and 60
    mmHg together, as two pressures alone cannot give this correlation from group values. Reproduced when r
    is within tolerance and p < 0.05; partially reproduced when p < 0.05 with positive r only. Open A
    applies.
- id: fig4b-porcine-reproducible
  statement: In porcine colon, three consecutive serosal distensions at 60 mmHg, 30 min apart, evoke responses
    that do not differ.
  source: Figure 4B and its legend; Results, Mechanically induced secretion was reproducible
  quote: responses to three times repeated P ser 20 mmHg (human) and 60 mmHg (porcine) were not significantly
    different from each other ... Friedman test ... n.s. with Dunn‘s multiple comparison test ... n.s.
  statistics:
  - about: first, second and third distension (printed as "n.s.")
    test: Friedman test with Dunn's multiple comparison test
    p: 0.05
    p_relation: ">"
    corrected: Dunn
  criterion: A claim of absence, judged on the paper's test, a Friedman test of delta Isc over the three
    distensions of the same tissue with Dunn's comparisons (Figure 4 legend). Reproduced when neither the
    Friedman test nor any adjusted comparison has p < 0.05, not reproduced when one does. Judged on
    reading A1.
- id: fig5b-porcine-cl
  statement: In porcine colon, Cl-free buffer reduces the response to 60 mmHg serosal pressure by 98%, and removing
    HCO3 as well does not reduce it further.
  source: Results, Distension evoked secretion depended on Cl - and HCO 3 - fluxes; Figure 5B
  quote: in Cl - free buffer solution, the secretory response to P ser at 20 mmHg was reduced by 71% in the human
    colon and 98% in porcine colon at 60 mmHg ... while the response was not further reduced in porcine colon
  statistics:
  - about: Cl-free buffer, and Cl- and HCO3-free buffer, each against control
    test: paired t test
    p: 0.05
    p_relation: "<"
  expected: {quantity: "reduction by Cl-free buffer, porcine", value: 98, tolerance: 9.8, unit: "%"}
  criterion: Two-sided paired t test of delta Isc in each buffer against its control (Figure 5 legend). The paper
    names no test between the two buffers, so "not further reduced" is read from the per cent reductions,
    as no larger in Cl- and HCO3-free buffer than in Cl-free buffer by more than the 9.8 point tolerance.
    Reproduced when both tests give p < 0.05 with a lower response, the Cl-free reduction is within
    tolerance and no further reduction is seen; partially reproduced when only the tests hold. Open A, C
    and E apply.
- id: fig6b-porcine-ttx
  statement: In porcine colon, TTX reduces the response to serosal pressure by about 26% and to mucosal pressure by
    about 27%.
  source: Results, TTX sensitivity of distension evoked secretion, paragraph 2; Figure 6B
  quote: In porcine colon, however, we did observe a significant reduction in distension evoked secretion by TTX of
    about 26% for P ser and 27% for P muc
  statistics:
  - about: control against TTX, for Pser and for Pmuc
    test: paired t test or Wilcoxon test (the legend names both without saying which)
    p: 0.05
    p_relation: "<"
  expected:
  - {quantity: "reduction by TTX, Pser, porcine", value: 26, tolerance: 2.6, unit: "%"}
  - {quantity: "reduction by TTX, Pmuc, porcine", value: 27, tolerance: 2.7, unit: "%"}
  criterion: The paired test of fig6a-ttx-ascending, chosen by Shapiro-Wilk, at 60 mmHg for each side. Reproduced
    when p < 0.05 with a lower median after TTX and the reduction is within tolerance for both sides;
    partially reproduced when the test holds for at least one side. Open A, C, D and E apply.
- id: fig7b-piroxicam-porcine
  statement: In porcine colon, piroxicam reduces the response to serosal pressure by 52% (49.4% in the following
    paragraph).
  source: Results, Prostaglandins were involved in the distension induced secretion, paragraphs 1 and 2; Figure 7B
  quote: addition of piroxicam significantly reduced P ser evoked secretion in both, human and porcine colon ( Fig 7
    ). The PG mediated response amounted to 42% and 52% in human and porcine colon, respectively ... the
    reduction was 49.4% in piroxicam treated tissues
  statistics:
  - about: control against piroxicam
    test: Kruskal-Wallis test with Dunn's multiple comparison test
    p: 0.05
    p_relation: "<"
    corrected: Dunn
  expected: {quantity: "reduction by piroxicam, porcine", value: 52, tolerance: 5.2, unit: "%"}
  criterion: Kruskal-Wallis test of delta Isc over control, piroxicam, and piroxicam with TTX, then Dunn's test,
    with control values pooled from two sets of experiments (Figure 7 legend; Methods). Reproduced when the
    adjusted p for control against piroxicam is < 0.05 with a lower median and the reduction is within
    tolerance of 52%, a range that includes the paper's 49.4%; partially reproduced when only the test
    holds. The Dunn family is read as all three pairs or as the two against control. Open A applies, and
    open E for group medians and group means, as the data are unpaired.
- id: fig7b-piroxicam-ttx-porcine
  statement: In porcine colon, the reduction of the response is 49.4% with piroxicam and rises to 66.4% when TTX is
    added.
  source: Results, Prostaglandins were involved in the distension induced secretion, paragraph 2; Figure 7B
  quote: In porcine colon, the TTX sensitive component remained as the reduction was 49.4% in piroxicam treated
    tissues but further increased to 66.4% after additional incubation with TTX
  expected:
  - {quantity: "reduction by piroxicam, porcine", value: 49.4, tolerance: 4.94, unit: "%"}
  - {quantity: "reduction by piroxicam with TTX, porcine", value: 66.4, tolerance: 6.64, unit: "%"}
  depends_on:
  - fig7b-piroxicam-porcine
  criterion: Per cent reductions relative to the control response, from the groups of fig7b-piroxicam-porcine.
    Reproduced when both are within tolerance and the reduction with TTX is the larger; partially reproduced
    when it is larger and one value is outside tolerance. The text does not call the step from piroxicam to
    piroxicam with TTX significant, and the Figure 7 legend mentions a further reduction in human tissue
    only, so Dunn's result for that pair is reported and does not decide the outcome. Open A applies, and
    open E for group medians and group means.
- id: porcine-pge2-ttx
  statement: In porcine colon, TTX has no significant effect on the secretion induced by PGE2 (medians 22.3 against
    29.0 uA per cm2).
  source: Results, Prostaglandins were involved in the distension induced secretion, paragraph 2
  quote: "TTX had no effect on PGE 2 induced secretion ... porcine: 22.3 [15.6/29.6] μA cm -2 vs. 29.0 [22.2/34.9]
    μA cm -2 , n = 11, unpaired t test, p = 0.22)"
  statistics:
  - test: unpaired t test
    p: 0.22
    n: 11 tissue preparations
  expected:
  - {quantity: "median delta Isc to PGE2, porcine, without TTX", value: 22.3, tolerance: 7, unit: uA/cm2}
  - {quantity: "median delta Isc to PGE2, porcine, with TTX", value: 29.0, tolerance: 6.35, unit: uA/cm2}
  criterion: A claim of absence, judged on the paper's test, a two-sided unpaired t test of the PGE2-induced delta
    Isc without and with TTX, measured as in human-pge2-ttx. Reproduced when p is 0.05 or more, not
    reproduced when p < 0.05. The medians are compared with the expected values and reported; they do not
    decide the outcome.
- id: fig8b-filter-porcine
  statement: In porcine colon, a filter on the mucosal side that prevents distension abolishes the response to serosal
    pressure (100% reduction).
  source: Results, Tension forces are the appropriate stimulus to induce secretion; Figure 8B
  quote: The restriction of tissue distension reduced the secretory response by 89% in human and 100% in porcine
    tissue, respectively, and hence was significantly lower compared to values recorded in control tissues
  statistics:
  - about: filter against control, porcine
    test: unpaired t test
    p: 0.05
    p_relation: "<"
  expected: {quantity: "reduction by the filter, porcine", value: 100, tolerance: 10, unit: "%"}
  criterion: Two-sided unpaired t test of delta Isc to Pser 60 mmHg, filter against control (Methods; Figure 8
    legend). Reproduced when p < 0.05 with a lower response with the filter and the reduction is within
    tolerance; partially reproduced when only the test holds. Open A applies, and open E for group medians
    and group means.
EOF
python tools/claims_check.py claims/elfers-2023.yaml paper/10.1371-journal.pone.0282732.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/elfers-2023.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids], sum('porcine' in x['id'] or 'species' in x['id'] for x in c))
E
grep -niE "—|\brather\b" claims/elfers-2023.yaml; git status --short; grep -n "Elfers\|Schemann" -r papers/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/elfers-2023.yaml'
s=open(p).read()
a='''# Claims for Elfers, Schemann, Michel and colleagues (2023), "Distension evoked mucosal secretion in
# human and porcine colon in vitro", PLoS ONE, doi:10.1371/journal.pone.0282732, on SPARC:330.
'''
assert a in s
s=s.replace(a,'''# Claims for Elfers et al. (2023), "Distension evoked mucosal secretion in human and porcine colon in
# vitro", doi:10.1371/journal.pone.0282732, on SPARC:330.
''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/elfers-2023.yaml paper/10.1371-journal.pone.0282732.txt; head -8 claims/elfers-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/elfers-2023.yaml` with 39 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the Europe PMC open-access full text (PMC10101454): main text, Methods, Table 1 and figure legends.
- No PDF was supplied, so I saw no figures.
- The supplement is one photograph and two videos, known only from their legends. No reported number rests on it.
- The only code the paper links is the syringe pump program (SPARC:68 v1, `pressure11.txt`). It has no analysis code or experiment settings, so it settles no method detail.
- For the dataset, I looked only at its archive record (title, description and other summary fields).

**Claims**

| | Count |
|---|---|
| Claims | 39 (25 human, 12 porcine, 2 comparing species) |
| With a quote | 39 |
| With statistics | 29 |
| With expected values | 28 |
| With a criterion | 39 |

The dataset's title names human tissue only, and the paper names no archive for the porcine data. The 14 porcine and species claims may therefore not be testable on SPARC:330.

**Details the paper leaves open, with the readings named**
- **Response amplitude:** the peak after pressure onset, or the current at the end of the 60 s. The baseline window is not given, so I set a standard 10 s.
- **Repeated distensions of one tissue:** the first, the mean, or every one counted.
- **Pairing for drug tests:** the same tissue, or the same patient or animal across chambers.
- **Shapiro-Wilk test:** run on the paired differences, or on each condition.
- **Per cent reduction:** from group medians, group means, the median of pairs, or the mean of pairs.
- **Response duration:** starts at pressure onset or at the first rise. No threshold is given for the return to baseline, so this rests on an assumption.
- **Correlations in human tissue:** one point per pressure level (median or mean), or one per tissue and pressure. The pressure levels are not listed.
- **Regions:** all pooled where the paper does not say. "Sigmoid" is read with or without the rectum.
- **Fig 2A regional test:** serosal responses only, or both sides pooled.
- **Dunn's test:** which set of pairs is corrected for.
- **18.6% TTX effect after piroxicam:** relative to the piroxicam response, or in points of the control response.
- **Filter experiments in human tissue:** how several chambers from one person are combined.

**Missing from the paper text**
- **Exact p-values and many n:** these are printed only inside Figures 2 to 8. Where the text says only "significant", "n.s." or similar, I recorded the paper's threshold (p < 0.05 or > 0.05).
- **TTX median for mucosal pressure in human colon:** only the quartiles are printed, so that claim has no expected value.

**Inconsistencies in the paper, noted in the file**
- The abstract and Results disagree on TTX sensitivity in human tissue.
- The abstract says proximal responses were larger than distal, while the Figure 2 legend singles out the transverse colon.
- The porcine piroxicam effect is given as both 52% and 49.4%.
- The porcine response peaks at 48 s, before the pressure is released, although the text says the current kept rising after release.
- The Discussion cites a piroxicam effect after TTX that the Results never report, so I wrote no claim for it.

## End of run

15 turns, 4 minutes, $1.33 at API prices, result: success.
