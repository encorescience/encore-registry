# cano-astorga-2023 · claims · run 52160588002

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt; cat tools/claims_check.py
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls claims | head -30; ls claims | wc -l; wc paper/*.txt; cat tools/claims_check.py; grep -n "^## \|^### " docs/protocol.md; grep -rl "cano-astorga\|B3V0" --include=* . 2>/dev/null | grep -v "^./.git/" | head; ls
```

**Agent calls Bash**

```bash
awk '/^## Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 40000 paper/*.txt | fold -s -w 4000 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29400 paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +58800 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A25 "B3V0-4D8" targets/ebrains_choices.yaml papers/keys.yaml | head -80; python3 -I - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def f(o):
    if isinstance(o,dict):
        if 'B3V0-4D8' in json.dumps(o):
            sub=[v for v in o.values() if isinstance(v,(dict,list)) and 'B3V0-4D8' in json.dumps(v)]
            if sub: [f(s) for s in sub]
            else: print(json.dumps(o,indent=1)[:5000])
    elif isinstance(o,list): [f(x) for x in o if 'B3V0-4D8' in json.dumps(x)]
f(d)
E
cat schemas/claims.schema.json; ls papers/datasets | grep cano; which pandoc pdftotext
```

```
Exit code 1
targets/ebrains_choices.yaml:69:  - doi: 10.25493/B3V0-4D8
targets/ebrains_choices.yaml-70-    papers:
targets/ebrains_choices.yaml-71-    - 10.1093/cercor/bhad232
targets/ebrains_choices.yaml-72-  - doi: 10.25493/6HRE-F2Y
targets/ebrains_choices.yaml-73-    papers:
targets/ebrains_choices.yaml-74-    - 10.7554/elife.57013
targets/ebrains_choices.yaml-75-  - doi: 10.25493/NRFB-7N5
targets/ebrains_choices.yaml-76-    papers:
targets/ebrains_choices.yaml-77-    - 10.7554/elife.57013
targets/ebrains_choices.yaml-78-  - doi: 10.25493/5F04-N97
targets/ebrains_choices.yaml-79-    papers:
targets/ebrains_choices.yaml-80-    - 10.1093/cercor/bhab120
targets/ebrains_choices.yaml-81-  - doi: 10.25493/QDQJ-V0Z
targets/ebrains_choices.yaml-82-    papers:
targets/ebrains_choices.yaml-83-    - 10.1523/eneuro.0140-19.2019
targets/ebrains_choices.yaml-84-  - doi: 10.25493/TT2Y-23N
targets/ebrains_choices.yaml-85-    papers:
targets/ebrains_choices.yaml-86-    - 10.1016/j.isci.2020.101906
targets/ebrains_choices.yaml-87-  - doi: 10.25493/BT8X-FN9
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/cano-astorga-2023.yaml; python3 -I - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'))
p=s['properties']['claims']['items']['properties']
print(json.dumps({k:p[k] for k in p if k not in('id','statement','source','kind','quote')},indent=0))
t=open('targets/ebrains.json').read(); 
import re
for m in re.finditer('B3V0-4D8',t): print(t[max(0,m.start()-800):m.start()+1500]); print('=====')
E
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/cercor/bhad232
title: 3D synaptic organization of layer III of the human anterior cingulate and temporopolar cortex
datasets:
- archive: ebrains
  id: b3v0-4d8
  relation: primary
{
"inferred": {
"description": "For a finding with no quote: why the statement is the author's reading and not a sentence of the paper, e.g. 'Numbers from Supplementary Table 1; no sentence states them.'",
"type": "string",
"minLength": 1
},
"expected": {
"description": "The reported numbers the claim rests on, each with a tolerance: one, or a list.",
"oneOf": [
{
"$ref": "#/$defs/expected"
},
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import zipfile,re,sys,glob
import xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def tx(e): return ''.join((t.text or '') if t.tag==W+'t' else ' ' for t in e.iter() if t.tag in(W+'t',W+'tab',W+'br'))
for f in sorted(glob.glob('paper/*.docx')):
    z=zipfile.ZipFile(f); print('#####',f); print([n for n in z.namelist() if 'media' in n or 'note' in n])
    b=E.fromstring(z.read('word/document.xml')).find(W+'body')
    for e in b:
        if e.tag==W+'p':
            s=tx(e)
            if s.strip(): print(s)
        elif e.tag==W+'tbl':
            for r in e.iter(W+'tr'):
                print(' | '.join(' / '.join(tx(p) for p in c.iter(W+'p')) for c in r.iter(W+'tc')))
E
python3 -I $TMPDIR/d.py > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; head -c 29000 $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/supp.txt | head -c 29000; for f in paper/*.pdf; do echo "## $f"; pdftotext -layout "$f" - 2>&1 | head -60; done; grep -rl "bhab120\|cano-astorga-2021" claims | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 215,375p docs/protocol.md; grep -n -i "partial" docs/protocol.md | head -40
```

```
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
[... 144 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.supp-supplementary_figure_2_bhad232.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,60p claims/$(grep -l "ebrains\|EBRAINS" claims/*.yaml | head -1 | xargs basename); grep -l "EspINA\|FIB/SEM" claims/*.yaml; cat papers/datasets/cano-astorga-2021.yaml; curl -sS -m 20 -o $TMPDIR/e.xml -w "%{http_code}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10472499/fullTextXML"; grep -o 'graphic[^>]*' $TMPDIR/e.xml | head -20
```

Result: the fetched text is not kept.

**Agent**

The text, Methods and supplement are all here. The per-region counts of Figures 8 and 9 exist only in the figure images, so I'm fetching those from the open-access copy.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs; cd $TMPDIR/figs; for n in 5 6 8 9; do (curl -sSL -m 25 -A "Mozilla/5.0" -o f$n.jpg -w "$n %{http_code} %{content_type}\n" "https://europepmc.org/articles/PMC10472499/bin/bhad232f$n.jpg") & done; (curl -sSL -m 50 -o all.zip -w "zip %{http_code} %{size_download}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10472499/supplementaryFiles?includeInlineImage=true") & wait; file *; unzip -l all.zip 2>/dev/null | head -40; echo $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.supp-supplementary_figure_5_bhad232.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhad232.supp-supplementary_figure_3_bhad232.pdf"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import math
try:
    from scipy import stats as S; import numpy as np
except ImportError: raise SystemExit("no scipy")
chi=lambda t:S.chi2_contingency(np.array(t),correction=False)
print('AS:SS',chi([[1335,95],[1544,85],[2279,145],[1129,83]])[:2])
print('shape',chi([[1083,252],[1269,274],[1917,360],[869,260]])[:2],[252/1335,274/1543,360/2277,260/1129])
T={'BA24':([534,330,12,167,136],[12,5,7,28,31]),'v':([592,563,9,167,161],[8,11,4,41,18]),'d':([809,866,18,279,237],[14,12,8,62,45]),'BA21':([586,207,13,135,124],[6,3,4,37,28])}
for k,(a,s) in T.items():
    n=sum(a)+sum(s); print(k,n,[round(100*x/n,2) for x in (sum(a[:2]),a[2],sum(a[3:]),sum(s[:2]),s[2],sum(s[3:]))],'AS spines %',100*sum(a[:3])/sum(a))
A=[v[0] for v in T.values()]
print('3cat',chi([[a[0]+a[1],a[2],a[3]+a[4]] for a in A])[:2]); print('2cat',chi([[sum(a[:3]),a[3]+a[4]] for a in A])[:2]); print('heads/shafts',chi([[sum(a[:2]),a[3]+a[4]] for a in A])[:2]); print('5cat',chi(A)[:2])
print('3 regions 3cat',chi([[a[0]+a[1],a[2],a[3]+a[4]] for a in A[:3]])[:2])
print('dens',S.f_oneway([.55,.43,.48],[.62,.48,.47],[.73,.65,.89],[.50,.44,.51]))
D=[[814,856,864],[789,834,842],[753,778,685],[760,857,839]]
print('KW',S.kruskal(*D),[ (np.mean(d),np.std(d,ddof=1)) for d in D])
print('Vv',chi([[1208,8584+408],[628,8241+321],[1010,11103+387],[778,7667+255]])[:2])
for k,a in dict(BA24=[(222,307),(296,392),(346,480)],BA21=[(239,336),(189,281),(365,448)]).items(): print(k,[100*x/y for x,y in a])
E
python3 -I $TMPDIR/c.py || (pip install -q --target $TMPDIR/py scipy numpy 2>&1 | tail -1; PYTHONPATH=$TMPDIR/py python3 $TMPDIR/c.py)
sed -n 515,530p docs/protocol.md
```

```
no scipy
AS:SS (np.float64(4.196782917468283), np.float64(0.24098417357920382))
shape (np.float64(26.98522001373015), np.float64(5.9295093768163185e-06)) [0.18876404494382024, 0.17757615035644847, 0.15810276679841898, 0.23029229406554472]
BA24 1262 [68.46, 0.95, 24.01, 1.35, 0.55, 4.68] AS spines % 74.30025445292621
v 1574 [73.38, 0.57, 20.84, 1.21, 0.25, 3.75] AS spines % 78.01608579088472
d 2350 [71.28, 0.77, 21.96, 1.11, 0.34, 4.55] AS spines % 76.64101403349932
BA21 1143 [69.38, 1.14, 22.66, 0.79, 0.35, 5.69] AS spines % 75.68075117370893
3cat (np.float64(8.882225020551887), np.float64(0.18031080008525213))
2cat (np.float64(5.4046877586919715), np.float64(0.1444517947808452))
heads/shafts (np.float64(5.772462219701148), np.float64(0.1232207337532602))
5cat (np.float64(174.9538405012439), np.float64(4.621598969388087e-31))
3 regions 3cat (np.float64(6.827077761288649), np.float64(0.1453134645115003))
dens F_onewayResult(statistic=np.float64(7.583641594739004), pvalue=np.float64(0.010027763786496046))
KW KruskalResult(statistic=np.float64(6.07692307692308), pvalue=np.float64(0.10792713984524682)) [(np.float64(844.6666666666666), np.float64(26.857649437978246)), (np.float64(821.6666666666666), np.float64(28.571547618799602)), (np.float64(738.6666666666666), np.float64(48.1283007526064)), (np.float64(818.6666666666666), np.float64(51.597803570823956))]
Vv (np.float64(167.24034600218639), np.float64(5.016546115207642e-36))
BA24 [72.31270358306189, 75.51020408163265, 72.08333333333333]
BA21 [71.13095238095238, 67.25978647686833, 81.47321428571429]
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/cano-astorga-2023.yaml <<'E'
# Claims for Cano-Astorga, Plaza-Alonso, DeFelipe & Alonso-Nanclares (2023), Cerebral Cortex,
# "3D synaptic organization of layer III of the human anterior cingulate and temporopolar
# cortex", doi:10.1093/cercor/bhad232, on EBRAINS dataset b3v0-4d8 (doi:10.25493/B3V0-4D8).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC10472499, open access JATS flattened
# to text), in paper/10.1093-cercor-bhad232.txt, with its Methods, Results and legends, and the
# supplement: Supplementary Tables 1 to 6 (docx) and the legends of Supplementary Figures 1 to 6,
# with the pages of Supplementary Figures 2, 3 and 5 read as images. The images of the main
# figures were not available, so the percentages and counts printed only inside Figure 9 (spines by
# number and type of synapses) were not read. The percentages of Figure 8 were recomputed from
# the counts of Supplementary Table 5 and agree with the ranges in the text. The paper links no
# analysis code. Software named: EspINA 2.9.12 (reconstruction, SAS, counting frame), GraphPad
# Prism 9.00, R with Spatstat, VassarStats (online).
#
# The dataset's archive title is "3D ultrastructural study of synapses using FIB/SEM in the Human
# Cortex (Brodmann's areas 24 and 38)"; its description speaks of 27 image stacks from 3
# autopsies. The Data Availability statement cites its DOI. Nothing else of the dataset was seen,
# apart from the first entries of its file list, met while looking up that description.
#
# Data the paper used, as it reports them. Three autopsies with no recorded neurological or
# psychiatric alterations, post-mortem delay under 4 h (two men, 53 and 66 years; one woman, 53),
# cases AB2, AB3 and AB7. Layer III neuropil of four regions: BA24 (field p24b), ventral BA38
# (vBA38, area TG), dorsal BA38 (dBA38, area TAr) and BA21. FIB/SEM stacks at 5 nm per pixel in
# xy, 20 nm sections, 2048 x 1536 pixels, 240 to 330 sections. Nine stacks in each of BA24, vBA38
# and dBA38 (three per case) and seven in BA21 (two each from AB2 and AB3, three from AB7).
# Measured per synapse: type (asymmetric, AS; symmetric, SS), centroid, area of the synaptic
# apposition surface (SAS), shape (macular, perforated, horseshoe-shaped, fragmented),
# postsynaptic target (complete spine head, incomplete spine head, spine neck, dendritic shaft
# with spines, dendritic shaft without spines), and single or multiple synapses on a spine.
# Measured per stack: counting frame (CF) volume and synaptic density. Measured on semithin
# sections (12 per case): the volume fraction of neuropil, cell bodies and blood vessels.
#
# BA21. The stacks of cases AB2 and AB3 were "taken from Cano-Astorga et al. (2021)"
# (doi:10.1093/cercor/bhab120), which the registry lists on EBRAINS 5f04-n97; this paper gives no
# archive for them, and says nothing specific on where the three AB7 stacks are deposited. Claims
# whose test compares regions including BA21 are therefore `with_inputs`. Claims tested inside
# each region are `dataset`, with BA21 judged where its recordings can be had. BA21 counts and
# per-case values are printed in Supplementary Tables 1, 2, 3 and 5.
#
# Shrinkage. The Methods give correction factors of 0.90 (volume), 0.93 (area) and 0.97 (linear);
# corrected value = uncorrected x factor for areas and densities, and frame volume = uncorrected
# / 0.90. Table 1 prints corrected values with the uncorrected ones in parentheses. `expected`
# holds the corrected values and the criteria give the uncorrected ones; like is compared with
# like, and either set decides. The volume of each stack was also corrected for fixation artifact
# (0.0 to 16.1% of the stack), whose value per stack is not printed.
#
# Places where the paper disagrees with itself, used in the criteria below:
# - Number of stacks. The Methods say 37 twice; the Results say 34, which is what the regions add
#   up to (9 + 9 + 9 + 7).
# - Density of dBA38. Table 1 has 0.76 per um3 and the Discussion 0.79 (which is the uncorrected
#   density of AS alone in Table 1).
# - Density of vBA38, case AB7. Supplementary Table 2 has 0.67 corrected and 0.52 uncorrected;
#   463 synapses in 987 um3 is 0.47, the low end of the range in the text.
# - Density of BA24, case AB2. The table has 0.55; 432 synapses in 955 um3 is 0.45.
# - SAS area of AS in vBA38, case AB7. 96,187 corrected and 102,094 uncorrected do not differ by
#   the area factor.
# - Intersynaptic distance. The printed pairs of BA24, vBA38 and dBA38 differ by a factor of 0.93
#   (the area factor), those of BA21 by 0.97 (the linear factor).
# - Complex-shaped AS in BA21. The text has 33.0%; Supplementary Table 3 gives 23.0% (260 of
#   1,129).
# - SAS by target. The main text gives KW P < 0.01 in all regions; the legend of Supplementary
#   Table 6 gives P < 0.05 for BA24 and names no significant pair for BA21.
# The Discussion also says that the SAS area of SS did not differ between regions, but the Results
# say the SS were too few for such a test and report none, so it is not made a claim.
schema_version: 2
paper: doi:10.1093/cercor/bhad232
claims:
- id: synapse-counts
  statement: Within the counting frames, 1,430 synapses were analysed in BA24, 1,629 in vBA38,
    2,424 in dBA38 and 1,212 in BA21, out of 2,052, 1,801, 3,230 and 1,676 reconstructed.
  source: Results, Synaptic density, paragraph 2; Table 1; Supplementary Table 2
  quote: Of these, 1,430 (BA24), 1,629 (BA38), 2,424 (dBA38), and 1,212 (BA21) synapses were
    analyzed after discarding incomplete synapses or those touching the exclusion edges of the
    counting frame
  expected:
  - quantity: BA24 synapses analysed (1,335 AS and 95 SS)
    value: 1430
    tolerance: 143
    unit: synapses
  - quantity: vBA38 synapses analysed (1,544 AS and 85 SS)
    value: 1629
    tolerance: 162.9
    unit: synapses
  - quantity: dBA38 synapses analysed (2,279 AS and 145 SS)
    value: 2424
    tolerance: 242.4
    unit: synapses
  - quantity: BA21 synapses analysed (1,129 AS and 83 SS)
    value: 1212
    tolerance: 121.2
    unit: synapses
  criterion: Synapses inside the unbiased counting frame are counted per region and per case, AS
    and SS apart (Methods, Quantification of the synaptic density). Reproduced when the total of
    every region tested is within tolerance; partially reproduced when that holds for some
    regions only. Exact agreement, the per-case counts of Supplementary Table 2 and the numbers
    before exclusion are reported beside it. BA21 is judged too when its recordings can be had;
    without them the outcome rests on the other three regions and the notes say so.
- id: fig2c-neuropil-main-component
  statement: Neuropil is the main component of layer III in all four regions, above 80% of the
    volume, followed by cell bodies (6.80 to 11.88%) and blood vessels (2.81 to 3.75%).
  source: Results, Volume fraction of cortical elements; Figure 2C; Supplementary Table 1
  quote: The neuropil constituted the main component in all regions (more than 80% ... followed by
    cell bodies (ranging from 6.80% in vBA38 to 11.88% in BA24) and blood vessels (ranging from
    2.81% in BA21 to 3.75% in BA24)
  expected:
  - quantity: neuropil volume fraction, BA24
    value: 84.37
    tolerance: 8.44
    unit: "%"
  - quantity: neuropil volume fraction, vBA38
    value: 89.71
    tolerance: 8.97
    unit: "%"
  - quantity: neuropil volume fraction, dBA38
    value: 88.9
    tolerance: 8.89
    unit: "%"
  - quantity: neuropil volume fraction, BA21
    value: 88.43
    tolerance: 8.84
    unit: "%"
  criterion: The volume fraction is the points hitting an element over all points counted, times
    100, by the Cavalieri point counting of the Methods (Volume fraction estimation of cortical
    elements), on 12 semithin sections per case. Reproduced when, in each region, neuropil is
    above 80% and within tolerance, and cell bodies exceed blood vessels. The paper does not say
    whether the regional value pools the points or averages the cases; both readings are run. It
    needs the point counts or the semithin sections, and is not tested on FIB/SEM stacks.
- id: fig2c-ba24-more-cell-bodies
  statement: Cell bodies occupy a larger volume fraction in BA24 (11.88%) than in vBA38 (6.80%),
    dBA38 (8.09%) and BA21 (8.76%).
  source: Results, Volume fraction of cortical elements; Figure 2C; Supplementary Table 1
  quote: The volume occupied by cell bodies was significantly higher in BA24 than in any other region
  statistics:
  - test: chi-square test
    p: 0.001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: cell body volume fraction, BA24
    value: 11.88
    tolerance: 1.19
    unit: "%"
  - quantity: cell body volume fraction, vBA38
    value: 6.8
    tolerance: 0.68
    unit: "%"
  - quantity: cell body volume fraction, dBA38
    value: 8.09
    tolerance: 0.81
    unit: "%"
  - quantity: cell body volume fraction, BA21
    value: 8.76
    tolerance: 0.88
    unit: "%"
  criterion: A chi-square test on a contingency table of point counts by region (Methods,
    Statistical analysis). The table is not described. The readings are (a) cell body points
    against all other points, over the four regions; (b) the same for BA24 against each other
    region in turn; (c) neuropil, cell bodies and blood vessels over the four regions.
    Reproduced when BA24 has the highest fraction, the values are within tolerance and the test
    has p < 0.001. It needs the point counts of the semithin sections. A test run only on the
    counts printed in Supplementary Table 1 checks the paper's arithmetic and does not count as
    a reproduction.
- id: table1-density-values
  statement: Mean synaptic density in layer III neuropil is 0.49 synapses per um3 in BA24, 0.52 in
    vBA38, 0.76 in dBA38 and 0.49 in BA21.
  source: Table 1, row "No. all synapses/um3"; Results, Synaptic density, paragraph 2; Figure 6
  inferred: The means are read from Table 1. The sentence of the Results gives the ranges over cases,
    and the Discussion repeats the means with 0.79 in place of 0.76 for dBA38.
  expected:
  - quantity: density of all synapses, BA24 (corrected for shrinkage)
    value: 0.49
    tolerance: 0.06
    unit: synapses/um3
  - quantity: density of all synapses, vBA38 (corrected for shrinkage)
    value: 0.52
    tolerance: 0.08
    unit: synapses/um3
  - quantity: density of all synapses, dBA38 (corrected for shrinkage)
    value: 0.76
    tolerance: 0.12
    unit: synapses/um3
  - quantity: density of all synapses, BA21 (corrected for shrinkage)
    value: 0.49
    tolerance: 0.06
    unit: synapses/um3
  criterion: Density is the number of synapses counted in the counting frame over the frame's
    volume (Methods, Quantification of the synaptic density). Tolerances are the SDs of Table 1.
    The uncorrected values are 0.54 (SD 0.06), 0.58 (0.09), 0.84 (0.13) and 0.54 (0.07). The
    paper does not say over what the mean and SD are taken. The readings are (a) over the three
    case means; (b) over the stacks of the region. Reproduced when, under one reading, every
    region tested is within tolerance, corrected against corrected or uncorrected against
    uncorrected. The frame volume was also corrected for fixation artifact by an amount per
    stack that is not printed; when it is not available the uncorrected frame is used and this
    is stated. BA21 is judged too when its recordings can be had; without them the outcome rests
    on the other three regions and the notes say so.
- id: fig6-dba38-highest-density
  statement: Synaptic density is significantly higher in dBA38 than in BA24, vBA38 and BA21.
  source: Results, Synaptic density, paragraph 2; Figure 6
  quote: The mean synaptic density values obtained in dBA38 were significantly higher (ANOVA; P <
    0.05) than those obtained in BA24, vBA38, and BA21
  statistics:
  - test: one-way ANOVA with Holm-Sidak post-hoc correction
    p: 0.05
    p_relation: "<"
    corrected: Holm-Sidak
  data: with_inputs
  depends_on:
  - table1-density-values
  criterion: A one-way ANOVA of density over the four regions with Holm-Sidak post-hoc comparisons
    (Methods, Statistical analysis). The unit is not stated. The readings are (a) one mean per
    case, three per region, as the dots of Figure 6 show; (b) one value per stack, nine per
    region and seven in BA21. The compared pairs are not listed either; all six pairs of regions
    are taken, with dBA38 against each other region (three pairs) shown as a variant. Reproduced
    when the ANOVA and the three comparisons of dBA38 have p < 0.05 with dBA38 higher; partially
    reproduced when dBA38 has the highest mean and one or two of the three are significant.
    When the BA21 recordings cannot be had, its per-case densities in Supplementary Table 2
    (0.50, 0.44 and 0.51 per um3) stand in for reading (a), and the notes say so.
- id: as-ss-proportion
  statement: The proportion of AS to SS is about 93 to 7 in BA24 and BA21, 95 to 5 in vBA38 and 94
    to 6 in dBA38, with no difference between regions.
  source: Results, Synaptic density, paragraph 3; Table 1
  quote: the proportion of AS:SS was 93:7 in BA24 and BA21, 95:5 in vBA38, and 94:6 in dBA38. No
    differences were observed in the AS:SS proportion between regions
  statistics:
  - test: chi-square test
    p: 0.05
    p_relation: ">"
    n: 6,695 synapses (1,430 BA24, 1,629 vBA38, 2,424 dBA38, 1,212 BA21)
  data: with_inputs
  expected:
  - quantity: SS as a share of synapses, BA24
    value: 6.79
    tolerance: 0.68
    unit: "%"
  - quantity: SS as a share of synapses, vBA38
    value: 5.35
    tolerance: 0.54
    unit: "%"
  - quantity: SS as a share of synapses, dBA38
    value: 6.05
    tolerance: 0.61
    unit: "%"
  - quantity: SS as a share of synapses, BA21
    value: 6.72
    tolerance: 0.67
    unit: "%"
  criterion: A claim of absence, judged on the paper's test, a chi-square test on the contingency
    table of AS and SS counts (synapses in the counting frame) by region (Methods, Statistical
    analysis). Reproduced when the test over the four regions has p > 0.05 and the shares are
    within tolerance; not reproduced when p < 0.05; partially reproduced when p > 0.05 but a
    share is outside tolerance. The shares are given either way. When the BA21 recordings cannot
    be had, its counts in Table 1 (1,129 AS and 83 SS) stand in, and the notes say so; the test
    over BA24, vBA38 and dBA38 alone is a variant.
- id: suppfig2-random-distribution
  statement: Synapses are distributed at random in the neuropil in 28 of the 34 stacks; the other
    six show a slight tendency to a regular pattern in at least one of the G, F and K functions.
  source: Results, Three-dimensional spatial synaptic distribution, paragraph 1; Supplementary
    Figure 2
  quote: six stacks of images did not fit into the CSR model, showing a slight tendency for a regular
    pattern in at least one of the functions ... In the remaining samples (i.e. 28 out of 34 stacks),
    the three spatial statistical functions resembled the theoretical curve
  expected:
  - quantity: stacks fitting complete spatial randomness, of the 27 in BA24, vBA38 and dBA38
    value: 21
    tolerance: 2.1
    unit: stacks
  - quantity: stacks fitting complete spatial randomness, of all 34
    value: 28
    tolerance: 2.8
    unit: stacks
  criterion: For each stack, the 3D G, F and K functions of the centroids of its synaptic junctions
    are estimated with the R package Spatstat and compared with a homogeneous Poisson process,
    with the envelope of 99 simulations (Methods, Spatial distribution analysis of synapses;
    Supplementary Figure 2). A stack departs from randomness when at least one function leaves
    its envelope on the side of a regular pattern. The first expected value comes from the legend
    of Supplementary Figure 2 (6 of 27 and 21 of 27); it decides when only these 27 stacks can be
    had. Left open by the paper, with the readings to run - which centroids enter, (a) those
    analysed inside the counting frame or (b) all reconstructed in the stack; and what counts as
    leaving the envelope, (c) at any distance or (d) over a sustained range that can be seen in
    the plot, as in the arrow of Supplementary Figure 2A. The edge correction, the distances
    tested and the spacing of the F grid are not given either; the package defaults are used and
    named, over 0 to 2000 nm as plotted. Reproduced when a reading gives a count within
    tolerance; partially reproduced when most stacks fit but no reading is within tolerance; not
    reproduced when half or fewer fit.
- id: table1-nearest-neighbour-distance
  statement: The mean distance from a synapse to its nearest neighbour is smaller in dBA38 (739 nm)
    than in the other regions, significantly so against BA24 (845 nm); the remaining regions do
    not differ.
  source: Results, Three-dimensional spatial synaptic distribution, paragraph 2; Table 1
  quote: the distance to the nearest neighboring synapse in dBA38 was smaller than in the other
    cortical areas ... compared with BA24 ( Table 1 ; Supplementary Table 2 ). No significant
    differences were found between the remaining cortical areas
  statistics:
  - about: dBA38 against BA24
    test: Kruskal-Wallis test
    p: 0.01
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: mean intersynaptic distance, BA24
    value: 845
    tolerance: 27
    unit: nm
  - quantity: mean intersynaptic distance, vBA38
    value: 821
    tolerance: 28
    unit: nm
  - quantity: mean intersynaptic distance, dBA38
    value: 739
    tolerance: 48
    unit: nm
  - quantity: mean intersynaptic distance, BA21
    value: 821
    tolerance: 52
    unit: nm
  criterion: For each synaptic junction, the distance from its centroid to the nearest other
    centroid in the stack; tolerances are the SDs of Table 1. The uncorrected values are 785 (SD
    25), 763 (26), 686 (44) and 797 (50) nm; compare uncorrected with uncorrected first, because
    the printed corrected values of BA24, vBA38 and dBA38 follow a factor of 0.93 and not the
    linear factor of 0.97 given in the Methods. Open in the paper, with the readings to run -
    whether distances run (a) from synapses in the counting frame to any reconstructed synapse or
    (b) among one set of centroids only; no edge correction is mentioned, so none is applied.
    The unit of the Kruskal-Wallis test is open too - (c) stack means; (d) all synapses pooled;
    (e) case means. The per-case means printed in Supplementary Table 2 give p of about 0.11
    under (e), so (e) is not what gave the paper's result and is shown for completeness. Dunn's
    comparisons over the six pairs of regions follow (Methods name Dunn's test for the SAS area
    only). Reproduced when dBA38 has the smallest mean, dBA38 against BA24 has p < 0.01 and the
    pairs among BA24, vBA38 and BA21 have p > 0.05, under (c) or (d); partially reproduced when
    dBA38 has the smallest mean but the pattern of significance differs. When the BA21
    recordings cannot be had, the test is run on three regions and the notes say so.
- id: suppfig3-as-larger-than-ss
  statement: AS are larger than SS in every region, by the area of the synaptic apposition surface,
    and larger junctions are more frequent among AS.
  source: Results, Synaptic size, paragraphs 1 and 2; Table 1; Supplementary Figure 3
  quote: AS were statistically larger than SS in all regions ... Comparison of the probability density
    functions between AS and SS showed that larger synaptic junctions were more frequent in AS than SS
    in all regions
  statistics:
  - about: SAS area distribution of AS against SS, in each region
    test: Kolmogorov-Smirnov test
    p: 0.001
    p_relation: "<"
    n: 1,335 AS and 95 SS (BA24), 1,544 and 85 (vBA38), 2,279 and 145 (dBA38), 1,129 and 83 (BA21)
  expected:
  - quantity: mean SAS area of AS, BA24
    value: 119498
    tolerance: 2425
    unit: nm2
  - quantity: mean SAS area of SS, BA24
    value: 67537
    tolerance: 5622
    unit: nm2
  - quantity: mean SAS area of AS, vBA38
    value: 111388
    tolerance: 2298
    unit: nm2
  - quantity: mean SAS area of SS, vBA38
    value: 55084
    tolerance: 3892
    unit: nm2
  - quantity: mean SAS area of AS, dBA38
    value: 77265
    tolerance: 1510
    unit: nm2
  - quantity: mean SAS area of SS, dBA38
    value: 52460
    tolerance: 2688
    unit: nm2
  - quantity: mean SAS area of AS, BA21
    value: 113178
    tolerance: 2626
    unit: nm2
  - quantity: mean SAS area of SS, BA21
    value: 62469
    tolerance: 5342
    unit: nm2
  criterion: In each region, over all synapses in the counting frame, the mean SAS area of AS and of
    SS and a two-sample Kolmogorov-Smirnov test of the two distributions (Methods, Statistical
    analysis; Supplementary Figure 3, whose legend gives P < 0.0001 for BA24, vBA38 and BA21 and P
    = 0.0003 for dBA38). Tolerances are the standard errors of Table 1. The uncorrected means are
    111,133 and 62,890 (BA24), 103,590 and 51,228 (vBA38), 71,856 and 48,788 (dBA38), 105,256 and
    58,096 (BA21), AS then SS; compare like with like. The test behind "statistically larger" is
    not named; a Mann-Whitney test, which the abbreviation list has but the Methods do not, is
    shown as a variant. Reproduced when, in every region tested, AS have the larger mean, the
    test has p < 0.001 and the means are within tolerance; partially reproduced when the
    direction and test hold but a mean is outside tolerance, or when they hold in some regions
    only. BA21 is judged too when its recordings can be had; without them the outcome rests on
    the other three regions and the notes say so.
- id: sas-lognormal
  statement: The SAS areas of both AS and SS are best fitted by log-normal distributions in all
    regions (mu 10.888 to 11.413 for AS and 10.673 to 10.820 for SS; sigma 0.7872 to 0.8690 for
    AS and 0.6499 to 0.8091 for SS), and the fit is better for AS than for SS.
  source: Results, Synaptic size, paragraph 1
  quote: the best fit corresponded to log-normal distributions, with some variations in the location
    (μ; range ... 10.888–11.413 in AS and 10.673–10.820 in SS) and scale (σ; range ... 0.7872–0.8690 in
    AS and 0.6499–0.8091 in SS) parameters. This was the case in all regions for both AS and SS,
    although the fit was better for AS than for SS
  expected:
  - quantity: mu of AS, midpoint of the reported range over regions (10.888 to 11.413)
    value: 11.1505
    tolerance: 0.3625
    unit: ln(nm2)
  - quantity: mu of SS, midpoint of the reported range over regions (10.673 to 10.820)
    value: 10.7465
    tolerance: 0.1735
    unit: ln(nm2)
  - quantity: sigma of AS, midpoint of the reported range over regions (0.7872 to 0.8690)
    value: 0.8281
    tolerance: 0.1242
  - quantity: sigma of SS, midpoint of the reported range over regions (0.6499 to 0.8091)
    value: 0.7295
    tolerance: 0.1533
  criterion: Per region and type, a log-normal is fitted to the SAS areas of the synapses in the
    counting frame. The ranges of mu are widened by 0.1 at each end, which is about 10% of the
    area itself, because 10% of a logarithm would be a factor of three in area; the ranges of
    sigma are widened by 10% of each bound. The paper does not name the fitting method, the other
    distributions tried or the measure of fit, and does not say whether the areas were corrected
    for shrinkage (which moves mu by 0.07). Maximum likelihood is used. The readings of "best
    fit" are the lowest (a) Kolmogorov-Smirnov distance and (b) Akaike criterion among the
    log-normal and common alternatives (normal, exponential, gamma, Weibull), a set the paper
    does not fix, so the outcome rests on an assumption. Reproduced when the parameters are in
    range in every region tested and the log-normal is best for AS and SS under (a) or (b);
    partially reproduced when only one of the two holds, or for AS only. The Kolmogorov-Smirnov
    distances of AS and SS are given for the last part of the statement. BA21 is judged too when
    its recordings can be had; without them the outcome rests on the other three regions.
- id: table1-dba38-smallest-as
  statement: AS are smaller in dBA38 (mean SAS area 77,265 nm2) than in vBA38, BA24 and BA21.
  source: Results, Synaptic size, paragraph 2; Table 1
  quote: significant differences (KW; P < 0.0001) were found between regions, indicating that AS were
    smaller in dBA38 than in vBA38, BA24, and BA21
  statistics:
  - test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.0001
    p_relation: "<"
    corrected: Dunn's multiple comparisons
    n: 1,335 BA24, 1,544 vBA38, 2,279 dBA38 and 1,129 BA21 AS
  data: with_inputs
  criterion: A Kruskal-Wallis test of the SAS area of AS over the four regions, then Dunn's multiple
    comparisons (Methods, Statistical analysis), with single synapses as the unit, as the
    standard errors of Table 1 imply. The pairs compared are not listed; all six are taken.
    Reproduced when dBA38 is lower than each of the three others with adjusted p < 0.0001;
    partially reproduced when it is lower than all with p < 0.05 for some. When the BA21
    recordings cannot be had, the test is run on three regions, the outcome is at most partially
    reproduced, and the printed BA21 mean (113,178 nm2) is shown beside it.
- id: table1-vba38-as-smaller-than-ba24
  statement: AS are smaller in vBA38 (mean SAS area 111,388 nm2) than in BA24 (119,498 nm2).
  source: Results, Synaptic size, paragraph 2; Table 1
  quote: significant differences (KW; P < 0.05) were found between the mean SAS area of AS in vBA38
    and BA24, indicating that AS in vBA38 were smaller than in BA24
  statistics:
  - about: vBA38 against BA24
    test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.05
    p_relation: "<"
    corrected: Dunn's multiple comparisons
    n: 1,544 vBA38 and 1,335 BA24 AS
  data: with_inputs
  criterion: The same test as table1-dba38-smallest-as, read for the pair vBA38 and BA24. Reproduced
    when the mean of vBA38 is lower and the adjusted p is below 0.05; not reproduced otherwise.
    When the BA21 recordings cannot be had, the test is run on three regions with the correction
    kept at six pairs, and with three pairs as a variant.
- id: ks-smaller-as-in-dba38
  statement: Small AS are more frequent in dBA38 than in vBA38, BA24 and BA21, by the distribution of
    SAS area.
  source: Results, Synaptic size, paragraph 2
  quote: smaller AS were more frequent in dBA38 than vBA38, BA24, and BA21 (KS, P < 0.0001)
  statistics:
  - about: dBA38 against each other region
    test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
  data: with_inputs
  criterion: Two-sample Kolmogorov-Smirnov tests of the SAS area of AS, dBA38 against each other
    region (Methods, Statistical analysis). No correction is mentioned, so none is applied.
    Reproduced when all three have p < 0.0001 with the cumulative distribution of dBA38 above the
    other at the largest difference; partially reproduced when that holds for one or two. When
    the BA21 recordings cannot be had, the outcome is at most partially reproduced.
- id: ks-smaller-as-in-vba38-than-ba24
  statement: Small AS are more frequent in vBA38 than in BA24, by the distribution of SAS area.
  source: Results, Synaptic size, paragraph 2
  quote: smaller AS were more frequent in vBA38 than BA24 (KS, P = 0.0004)
  statistics:
  - about: vBA38 against BA24
    test: Kolmogorov-Smirnov test
    p: 0.0004
    n: 1,544 vBA38 and 1,335 BA24 AS
  criterion: A two-sample Kolmogorov-Smirnov test of the SAS area of AS in vBA38 against BA24
    (Methods, Statistical analysis). Reproduced when p < 0.05 with the cumulative distribution of
    vBA38 above that of BA24 at the largest difference. The p-value is given beside the printed
    0.0004.
- id: supptable3-as-mostly-macular
  statement: Most AS are macular in all regions (77 to 84%), followed by perforated (10 to 17%),
    horseshoe-shaped (4 to 6%) and fragmented (1 to 2%).
  source: Results, Synaptic shape, paragraph 1; Supplementary Table 3; Figure 5D
  quote: "the vast majority of AS presented macular shape in all of the cortical regions analyzed
    (range: 77–84%), followed by perforated (range: 10–17%), horseshoe (range: 4–6%) and fragmented
    (range: 1–2%"
  expected:
  - quantity: macular share of AS, BA24
    value: 81.2
    tolerance: 8.12
    unit: "%"
  - quantity: macular share of AS, vBA38
    value: 82.2
    tolerance: 8.22
    unit: "%"
  - quantity: macular share of AS, dBA38
    value: 84.1
    tolerance: 8.41
    unit: "%"
  - quantity: macular share of AS, BA21
    value: 77.0
    tolerance: 7.7
    unit: "%"
  criterion: Shares of the four shapes among all AS in the counting frame, cases pooled, as in the
    "All" rows of Supplementary Table 3. Reproduced when, in every region tested, the macular
    share is within tolerance and the order is macular, perforated, horseshoe-shaped, fragmented;
    partially reproduced when macular is the majority everywhere but a value or the order fails.
    The shares of the other three shapes are given beside the paper's. BA21 is judged too when its
    recordings can be had; without them the outcome rests on the other three regions.
- id: supptable3-ss-mostly-macular
  statement: Most SS are macular in all regions (85 to 92%), with few perforated (2 to 8%) or
    horseshoe-shaped (2 to 6%), and fragmented SS are scarce (three in vBA38, one in dBA38, one in
    BA21).
  source: Results, Synaptic shape, paragraph 1; Supplementary Table 3
  quote: "the majority of SS presented a macular shape (range: 85–92% ... whereas the perforated
    (range: 2–8%) and horseshoe (range: 2–6%) shapes were less frequent. SS exhibiting a fragmented
    shape were scarce; indeed, this shape was only identified in three synapses in vBA38, 1 synapse
    in dBA38 and 1 synapse in BA21"
  expected:
  - quantity: macular share of SS, BA24
    value: 85.3
    tolerance: 8.53
    unit: "%"
  - quantity: macular share of SS, vBA38
    value: 90.6
    tolerance: 9.06
    unit: "%"
  - quantity: macular share of SS, dBA38
    value: 91.7
    tolerance: 9.17
    unit: "%"
  - quantity: macular share of SS, BA21
    value: 90.4
    tolerance: 9.04
    unit: "%"
  criterion: Shares of the four shapes among all SS in the counting frame, cases pooled, as in the
    "All" rows of Supplementary Table 3. Reproduced when, in every region tested, the macular
    share is within tolerance and fragmented SS are at most three; partially reproduced when
    macular is the majority everywhere but a value fails. BA21 is judged too when its recordings
    can be had; without them the outcome rests on the other three regions.
- id: fig5d-ba21-more-complex-shapes
  statement: Complex-shaped AS (perforated, horseshoe-shaped and fragmented together) are more
    frequent in BA21 than in vBA38 (17.8%), dBA38 (15.9%) and BA24 (18.8%).
  source: Results, Synaptic shape, paragraph 2; Figure 5D; Supplementary Table 3
  quote: complex-shaped AS were more frequent in BA21 (33.0%) than in vBA38 (17.8%), dBA38 (15.9%),
    and BA24 (18.8%)
  statistics:
  - test: chi-square test
    p: 0.0001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: complex-shaped share of AS, BA24
    value: 18.8
    tolerance: 1.88
    unit: "%"
  - quantity: complex-shaped share of AS, vBA38
    value: 17.8
    tolerance: 1.78
    unit: "%"
  - quantity: complex-shaped share of AS, dBA38
    value: 15.9
    tolerance: 1.59
    unit: "%"
  - quantity: complex-shaped share of AS, BA21 (reading a, Supplementary Table 3)
    value: 23.0
    tolerance: 2.3
    unit: "%"
  - quantity: complex-shaped share of AS, BA21 (reading b, as printed in the text)
    value: 33.0
    tolerance: 3.3
    unit: "%"
  criterion: A chi-square test on the table of macular against complex-shaped AS by region (Methods,
    Statistical analysis; Results, Synaptic shape, paragraph 2). The BA21 share has two readings,
    (a) 23.0% from the counts of Supplementary Table 3 (260 of 1,129) and (b) 33.0% as the text
    prints; a match with either is enough. The paper does not say whether the test is (c) one
    over the four regions or (d) BA21 against each other region; both are run. Reproduced when
    BA21 has the highest share, p < 0.0001 and the values are within tolerance; partially
    reproduced when BA21 is highest with p < 0.05. When the BA21 recordings cannot be had, its
    counts in Supplementary Table 3 (869 macular, 260 complex) stand in, and the notes say so.
- id: supptable4-macular-as-smaller
  statement: Macular AS have a smaller SAS area than perforated, horseshoe-shaped and fragmented AS in
    all regions.
  source: Results, Synaptic size and shape; Supplementary Table 4
  quote: the area of the macular AS was smaller (KW; P < 0.0001) than the area of the perforated,
    horseshoe, and fragmented AS in all regions
  statistics:
  - test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.0001
    p_relation: "<"
    corrected: Dunn's multiple comparisons
  expected:
  - quantity: mean SAS area of macular AS, BA24
    value: 92550
    tolerance: 1831
    unit: nm2
  - quantity: mean SAS area of macular AS, vBA38
    value: 81046
    tolerance: 1468
    unit: nm2
  - quantity: mean SAS area of macular AS, dBA38
    value: 56222
    tolerance: 977
    unit: nm2
  - quantity: mean SAS area of macular AS, BA21
    value: 79659
    tolerance: 1460
    unit: nm2
  criterion: In each region, a Kruskal-Wallis test of the SAS area of AS over the four shapes, then
    Dunn's multiple comparisons (Methods, Statistical analysis). Tolerances are the standard
    errors of Supplementary Table 4; the uncorrected means are 86,071 (BA24), 75,373 (vBA38),
    52,286 (dBA38) and 74,082 (BA21). Whether P < 0.0001 belongs to the overall test or to each
    pair is not said. The readings are (a) overall p < 0.0001 and each pair with macular at
    adjusted p < 0.05; (b) each pair at adjusted p < 0.0001. Reproduced when, in every region
    tested, (a) or (b) holds with macular the smallest and its mean is within tolerance;
    partially reproduced when the order holds but a pair (the fragmented are few) or a mean
    fails. BA21 is judged too when its recordings can be had; without them the outcome rests on
    the other three regions.
- id: suppfig4-small-as-more-often-macular
  statement: Small AS are more frequent among macular synapses than among the other shapes in all
    regions, by the distribution of SAS area.
  source: Results, Synaptic size and shape; Supplementary Figure 4
  quote: the smaller AS were more frequent in the macular-shaped synapses in all cortical regions (KS;
    P < 0.0001
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
  criterion: In each region, two-sample Kolmogorov-Smirnov tests of the SAS area of macular AS
    (Methods, Statistical analysis). What they are compared with is not said. The readings are
    (a) each other shape in turn, as Supplementary Figure 4 is described by shape; (b) the three
    complex shapes together, as the paper pools them in Results, Synaptic shape. Reproduced when
    p < 0.0001 with macular AS smaller in every region tested, under (a) or (b); partially
    reproduced when it holds in some regions only. BA21 is judged too when its recordings can be
    had; without them the outcome rests on the other three regions.
- id: fig8-target-distribution
  statement: Most synapses are AS on spine heads (68.5 to 73.4%), then AS on dendritic shafts (20.8 to
    24.0%), SS on shafts (3.7 to 5.7%) and AS on spine necks (0.6 to 1.1%), with SS on spine
    heads (0.8 to 1.3%) and necks (0.3 to 0.5%) the least frequent.
  source: Results, Study of the postsynaptic targets, paragraph 2; Figure 8; Supplementary Table 5
  quote: "most synapses were AS established on spine heads (range: 68.5–73.4%) followed by AS on
    dendritic shafts (range: 20.8–24.0%), SS on dendritic shafts (range: 3.7–5.7%) and AS on spine
    necks (range: 0.6–1.1%)"
  expected:
  - quantity: AS on spine heads, share of all synapses, BA24 (864 of 1,262)
    value: 68.5
    tolerance: 6.85
    unit: "%"
  - quantity: AS on spine heads, share of all synapses, vBA38 (1,155 of 1,574)
    value: 73.4
    tolerance: 7.34
    unit: "%"
  - quantity: AS on spine heads, share of all synapses, dBA38 (1,675 of 2,350)
    value: 71.3
    tolerance: 7.13
    unit: "%"
  - quantity: AS on spine heads, share of all synapses, BA21 (793 of 1,143)
    value: 69.4
    tolerance: 6.94
    unit: "%"
  - quantity: AS on dendritic shafts, share of all synapses, BA24 (303 of 1,262)
    value: 24.0
    tolerance: 2.4
    unit: "%"
  - quantity: AS on dendritic shafts, share of all synapses, vBA38 (328 of 1,574)
    value: 20.8
    tolerance: 2.08
    unit: "%"
  - quantity: AS on dendritic shafts, share of all synapses, dBA38 (516 of 2,350)
    value: 22.0
    tolerance: 2.2
    unit: "%"
  - quantity: AS on dendritic shafts, share of all synapses, BA21 (259 of 1,143)
    value: 22.7
    tolerance: 2.27
    unit: "%"
  criterion: Shares over all synapses, AS and SS, whose target was determined, cases pooled. Spine
    heads are complete and incomplete spines together, and shafts are those with and without
    spines together (legend of Figure 8). The value per region is worked out from the counts of
    Supplementary Table 5, and the extremes match the ranges of the text. Reproduced when, in
    every region tested, these values are within tolerance and AS on spine heads, AS on shafts and
    SS on shafts are the first, second and third most frequent; partially reproduced when the
    order holds but a value fails. The three rarest classes are given beside the paper's ranges.
    BA21 is judged too when its recordings can be had; without them the outcome rests on the
    other three regions.
- id: fig8-as-targets-similar
  statement: The postsynaptic targets of AS do not differ between regions.
  source: Results, Study of the postsynaptic targets, paragraph 3; Figure 8; Supplementary Table 5
  quote: Comparisons of the AS postsynaptic targets between cortical regions were analyzed and no
    differences were found
  statistics:
  - test: chi-square test
    p: 0.05
    p_relation: ">"
    n: AS with a determined target, 1,179 BA24, 1,492 vBA38, 2,209 dBA38 and 1,065 BA21
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test, a chi-square test on the contingency
    table of AS by target and region (Methods, Statistical analysis). The target classes are
    those of Figure 8, whose legend carries the test - spine head (complete and incomplete),
    spine neck and dendritic shaft (with and without spines). Reproduced when the test over the
    four regions has p > 0.05 and not reproduced when p < 0.05; the shares are given either way.
    Variants to show are spines against shafts, and the five classes of Supplementary Table 5,
    which split complete from incomplete spines; the paper's own counts give p > 0.05 for the
    first and p far below 0.05 for the second, so the five classes are not what the paper tested.
    When the BA21 recordings cannot be had, its counts in Supplementary Table 5 (793, 13 and 259)
    stand in, and the notes say so; the test over the other three regions alone is a variant.
- id: fig9-spines-single-as
  statement: The vast majority of spine heads receive a single AS (93 to 96%) in every region.
  source: Results, Study of the postsynaptic targets, paragraph 4; Figure 9
  quote: "The vast majority of spines had a single AS (range: 93–96%)"
  expected:
  - quantity: spine heads with a single AS and no other synapse, midpoint of the range over regions
      (93 to 96%)
    value: 94.5
    tolerance: 11.1
    unit: "%"
  criterion: Among spine heads that receive a synapse, complete and incomplete together (legend of
    Figure 9), the share with one AS and nothing else. The tolerance is the range widened by 10%
    of each bound (83.7 to 105.6%). The paper does not say whether the share is (a) of spines or
    (b) of synapses, as the legend speaks of "absolute numbers of synapses", nor whether a second
    synapse on the neck removes a spine from the class, though the text describes multiple
    innervation by "location (head or neck)"; it is taken to. Reproduced when every region tested
    is within the widened range under (a) or (b). The distance from 93 to 96% is reported, as the
    widened range is loose. BA21 is judged too when its recordings can be had; without them the
    outcome rests on the other three regions.
- id: fig9-ba24-more-multi-as-spines
  statement: Spines with more than one AS are more frequent in BA24 than in the other regions.
  source: Results, Study of the postsynaptic targets, paragraph 4; Figure 9
  quote: Spines with more than one AS ( Fig. 9 ) were significantly more frequent in BA24 than in the
    other regions
  statistics:
  - test: chi-square test
    p: 0.05
    p_relation: "<"
  data: with_inputs
  criterion: A chi-square test on the table of spine heads with more than one AS, all combinations
    included (legend of Figure 9), against all other spine heads that receive a synapse, by region
    (Methods, Statistical analysis). Complete and incomplete spines are together. The paper does
    not say whether the test is (a) one over the four regions; (b) BA24 against each other
    region; or (c) BA24 against the others pooled; all are run. Reproduced when BA24 has the
    highest share and p < 0.05 under a reading; partially reproduced when BA24 is highest without
    significance. The counts are printed only inside Figure 9, whose image this reader could not
    see, so no expected value is given. When the BA21 recordings cannot be had, the outcome rests
    on the comparisons with vBA38 and dBA38 and is at most partially reproduced.
- id: suppfig5-large-as-on-spines
  statement: Large AS are more frequent on spines than on dendritic shafts in all regions, by the
    distribution of SAS area.
  source: Results, Postsynaptic targets and synaptic size, paragraph 1; Supplementary Figure 5
  quote: Large AS were more frequently found on spines than on dendritic shafts (with and without
    spines) in all regions (KS; P < 0.01
  statistics:
  - test: Kolmogorov-Smirnov test
    p: 0.01
    p_relation: "<"
  criterion: In each region, two-sample Kolmogorov-Smirnov tests of the SAS area of AS on complete
    spine heads against AS on shafts, incomplete spines left out (Results, Postsynaptic targets
    and synaptic size, paragraph 1; Supplementary Figure 5). The readings are (a) against all
    shafts pooled, as the main text can be read; (b) against the pairs that the legend of
    Supplementary Figure 5 names, shafts without spines in BA24 (P < 0.01), vBA38 (P < 0.0001) and
    BA21 (P < 0.0001), and shafts with spines in dBA38 (P = 0.0002) and BA21 (P < 0.001).
    Reproduced when p < 0.01 with AS on spines larger in every region tested, under (a) or (b);
    partially reproduced when it holds in some regions only. Both shaft classes are shown for
    every region. BA21 is judged too when its recordings can be had; without them the outcome
    rests on the other three regions.
- id: supptable6-as-on-spines-larger
  statement: AS on spine heads have a larger SAS area than AS on other targets, the target that differs
    depending on the region.
  source: Results, Postsynaptic targets and synaptic size, paragraph 2; Supplementary Table 6
  quote: The area of the AS established on spines was significantly larger than the area of the AS
    established on different targets depending on the region
  statistics:
  - test: Kruskal-Wallis test
    p: 0.01
    p_relation: "<"
  expected:
  - quantity: mean SAS area of AS on complete spine heads, BA24
    value: 134358
    tolerance: 4109
    unit: nm2
  - quantity: mean SAS area of AS on complete spine heads, vBA38
    value: 131073
    tolerance: 4241
    unit: nm2
  - quantity: mean SAS area of AS on complete spine heads, dBA38
    value: 89839
    tolerance: 3000
    unit: nm2
  - quantity: mean SAS area of AS on complete spine heads, BA21
    value: 133931
    tolerance: 4024
    unit: nm2
  criterion: In each region, a Kruskal-Wallis test of the SAS area of AS over complete spine heads,
    spine necks, shafts with spines and shafts without spines, incomplete spines left out, then
    Dunn's multiple comparisons (Methods, Statistical analysis; Results, same section, paragraph
    1). Tolerances are the standard errors of Supplementary Table 6; the uncorrected means are
    126,632, 121,898, 83,551 and 124,556. The legend of that table names the pairs - complete
    spine heads larger than shafts without spines in BA24 (P < 0.05) and vBA38 (P < 0.001), and
    larger than shafts with spines in dBA38 (P < 0.01); it names none for BA21. Reproduced when
    the named pair has adjusted p < 0.05 with spine heads larger in BA24, vBA38 and dBA38 and the
    means are within tolerance; partially reproduced when that holds in some of them, or when a
    mean is outside tolerance. The bound of 0.05 is used because the main text (P < 0.01 for all)
    and the legend (P < 0.05 for BA24) disagree. BA21 is reported when its recordings can be had
    and does not decide.
- id: density-varies-most-in-dba38
  statement: Synaptic density varies more between the three cases in dBA38 (0.65 to 0.89 per um3) than
    in the other regions, and is most alike in BA21 (0.44 to 0.51 per um3).
  source: Results, Synaptic interindividual variability; Supplementary Table 2
  quote: the synaptic density found in the three cases in dBA38 was more variable (0.65–0.89
    synapses/μm 3 ) than in any other cortical region, especially when comparing to BA21
  data: with_inputs
  depends_on:
  - table1-density-values
  expected:
  - quantity: lowest case density in dBA38 (AB3)
    value: 0.65
    tolerance: 0.07
    unit: synapses/um3
  - quantity: highest case density in dBA38 (AB7)
    value: 0.89
    tolerance: 0.03
    unit: synapses/um3
  criterion: Mean density per case and region, corrected for shrinkage; the uncorrected extremes are
    0.72 (SD 0.08) and 0.98 (SD 0.03). Tolerances are the per-case SDs of Supplementary Table 2.
    The paper reports no test, and gives variability as the range over cases. Reproduced when the
    range (highest minus lowest case) is largest in dBA38 and the two values are within tolerance;
    partially reproduced when only the ordering holds. The case mean is (a) the mean of its
    stacks or (b) its synapses over its summed frame volume, which the table does not say. When
    the BA21 recordings cannot be had, its printed per-case values (0.50, 0.44 and 0.51) stand in.
- id: macular-share-by-case
  statement: The share of macular synapses per case is higher in dBA38 (83 to 94%) than in any other
    region, and very alike across cases in BA21 (75.9 to 77.6%).
  source: Results, Synaptic interindividual variability; Supplementary Table 3
  quote: In the case of dBA38, the percentage of macular synapses was between 83 and 94%, which is
    higher than any other cortical region and, again, notably higher than in BA21 where the macular
    synapse percentages were very similar (75.9–77.6%
  data: with_inputs
  expected:
  - quantity: lowest macular share by case in dBA38
    value: 83
    tolerance: 8.3
    unit: "%"
  - quantity: highest macular share by case in dBA38
    value: 94
    tolerance: 9.4
    unit: "%"
  criterion: Macular share per case and region. The synapses meant are not said. In Supplementary
    Table 3 the BA21 range (75.9 to 77.6%) is that of AS, while 83 to 94% in dBA38 spans AS (82.8
    to 86.8%) and SS (90.9 to 94.1%). The readings are (a) AS only; (b) AS and SS each per case,
    taking the extremes over both. "Higher than any other region" is read as the mean over
    cases, because the ranges of single cases overlap in the table. Reproduced when dBA38 has the
    highest mean share and its extremes are within tolerance under a reading; partially
    reproduced when only one of the two holds. No test is reported. When the BA21 recordings
    cannot be had, its printed per-case values stand in.
- id: spine-head-share-by-case
  statement: The share of AS on spine heads differs between cases in BA21 (67, 71 and 82% in AB3, AB2
    and AB7) but is very alike in BA24 (71 to 74%).
  source: Results, Synaptic interindividual variability; Supplementary Table 5
  quote: in BA21 the percentage of AS established on spine heads varied depending on the case ... 67,
    71, and 82% in cases AB3, AB2, and AB7, respectively. However, in BA24, the percentages for the
    three cases were very similar (71–74%
  data: with_inputs
  expected:
  - quantity: AS on spine heads, share of AS, BA21 case AB3
    value: 67
    tolerance: 6.7
    unit: "%"
  - quantity: AS on spine heads, share of AS, BA21 case AB2
    value: 71
    tolerance: 7.1
    unit: "%"
  - quantity: AS on spine heads, share of AS, BA21 case AB7
    value: 82
    tolerance: 8.2
    unit: "%"
  - quantity: AS on spine heads, share of AS, BA24, midpoint of the range over cases (71 to 74%)
    value: 72.5
    tolerance: 8.9
    unit: "%"
  criterion: Per case, AS on complete and incomplete spine heads over all AS with a determined
    target. This reading gives the printed BA21 values from the counts of Supplementary Table 5;
    for BA24 the same counts give 72.3, 75.5 and 72.1%, close to the 71 to 74% of the text. The
    BA24 tolerance is the range widened by 10% of each bound. Reproduced when the values are
    within tolerance and the range over cases is wider in BA21 than in BA24. No test is reported.
    When the BA21 recordings cannot be had, only the BA24 values can be tested, the BA21 values
    printed in the paper stand in for the comparison, and the outcome is at most partially
    reproduced.
E
python3 tools/claims_check.py claims/cano-astorga-2023.yaml paper/10.1093-cercor-bhad232.txt; grep -nwi "rather" claims/cano-astorga-2023.yaml; grep -n "—" claims/cano-astorga-2023.yaml; git status --short
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/cano-astorga-2023.yaml'))['claims']
ids={c['id'] for c in d}
print(len(d),*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')],[c['id'] for c in d if set(c.get('depends_on',[]))-ids],sum(c.get('data')=='with_inputs' for c in d))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/cano-astorga-2023.yaml` with 28 claims. The quote checker and schema check report 0 problems. Nothing was committed.

**Text read**
- I read the full text from PubMed Central (PMC10472499), including Methods and legends.
- I also read Supplementary Tables 1 to 6, all supplementary figure legends, and the pages of Supplementary Figures 2, 3 and 5.
- The paper links no analysis code.

**Counts**

| | Claims |
|---|---|
| Total | 28 |
| With a quote | 27 (one is `inferred`, from Table 1) |
| With statistics | 16 |
| With a criterion | 28 |
| With expected values | 19 |
| `with_inputs` | 13 |

The `with_inputs` claims need BA21. Its AB2 and AB3 stacks come from Cano-Astorga et al. (2021), and the archive title covers only areas 24 and 38. Each of these claims says what to do if the BA21 recordings are unavailable, except the cell-body volume claim. That claim needs point counts from the semithin sections.

**Details the paper leaves open, with the readings named**
- **Density and its ANOVA:** the unit is either case means or stacks.
- **Nearest-neighbour distance:**
  - The unit is stacks, pooled synapses or case means. The printed case means give p of about 0.11, so they are not what gave the reported P < 0.01.
  - Which centroids are compared is also open.
- **Spatial randomness:** the paper does not say which centroids enter, what counts as leaving the envelope, or which edge correction was used.
- **Log-normal fit:** the fitting method, rival distributions and measure of fit are not given, so the outcome will rest on an assumption.
- **Chi-square tests:** it is unclear whether some were run over all four regions or pair by pair. The table layout for volume fraction is also not described.
- **Shape and target tests:** the comparison groups are open, as is whether a P value belongs to the overall test or to each pair.
- **Spines and per-case shares:** the denominator for single-synapse spines is open, and so is which synapses the per-case macular shares cover.

**Where the paper disagrees with itself** (listed in the opening comment)
- Complex-shaped synapses in BA21 are 33.0% in the text but 23.0% from the table's counts. Both are kept as readings.
- It gives 37 stacks in the Methods and 34 in the Results.
- dBA38 density is 0.76 in Table 1 and 0.79 in the Discussion.
- Two per-case densities do not match their own counts.
- The shrinkage factor applied to distances is not the one stated in the Methods for three regions.
- The significance levels for synapse size by target differ between the text and the supplement.

**Missing**
- **Figure 9 counts:** they are printed only inside the main figure image, which was not supplied, and my downloads were refused or timed out. The claim that BA24 has more spines with several asymmetric synapses therefore has no expected value.
- **Fixation-artifact correction:** the value for each stack is not printed, which may affect the densities.

**Seen of the dataset:** besides its title and description, my lookup also printed the first entries of its file list. I opened no data, and the opening comment says this.

## End of run

20 turns, 6 minutes, $1.87 at API prices, result: success.
