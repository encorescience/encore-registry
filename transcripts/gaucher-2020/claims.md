# gaucher-2020 · claims · run 51874152509

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 24,
 "limit": 176
}
```

```
24	the paper before anyone analyses the data, and every method the analysis uses
25	comes from the paper. Where the paper leaves a method open, the choice made is
26	stated as an assumption, and the outcome is marked as resting on it.
27	
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
[... 156 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53462.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "schemas/claims.schema.json"
}
```

```
1	{
2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
3	  "title": "Claims proposed for one target (a dataset and one of its papers)",
4	  "description": "Draft. To be revised after the pilot.",
5	  "type": "object",
6	  "additionalProperties": false,
7	  "required": [
8	    "schema_version",
9	    "paper",
10	    "claims"
11	  ],
12	  "properties": {
13	    "schema_version": {
14	      "const": 2
15	    },
16	    "dataset": {
17	      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
18	      "type": "object",
19	      "additionalProperties": false,
20	      "required": [
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; grep -rln "9ghx3ffd9" --include=* . 2>/dev/null | head; ls -t claims | head -5; grep -l DRYAD -r claims | head -5; grep -l "archive: dryad" claims/* | head -4
```

```
total 136
drwxr-xr-x  2 runner runner   4096 Dec 26 01:04 .
drwxr-xr-x 20 runner runner   4096 Dec 26 01:04 ..
-rw-r--r--  1 runner runner 129852 Dec 26 01:04 10.7554-elife.53462.txt
./paper/10.7554-elife.53462.txt
./.git/index
./targets/dryad.json
./papers/manifest.yaml
./papers/match/dryad-9ghx3ffd9.yaml
./papers/datasets/gaucher-2020.yaml
zynudheen-2026.yaml
zhuang-2025.yaml
zhu-2026.yaml
zhao-2024.yaml
zheng-2022.yaml
claims/schwab-2020.yaml
claims/jepma-2016.yaml
claims/valerio-2024.yaml
claims/chin-2025.yaml
claims/fischer-2020.yaml
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/gaucher-2020.yaml papers/match/dryad-9ghx3ffd9.yaml; grep -n -B3 -A25 "53462" papers/manifest.yaml | head -60; python3 - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def f(x):
    if isinstance(x,dict):
        if '9ghx3ffd9' in json.dumps({k:v for k,v in x.items() if isinstance(v,str)}): print(json.dumps(x)[:3000])
        else: [f(v) for v in x.values()]
    elif isinstance(x,list): [f(v) for v in x]
f(d)
E
head -40 claims/solyga-2021.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.53462
title: Complexity of frequency receptive fields predicts tonotopic variability across species
datasets:
- archive: dryad
  id: 9ghx3ffd9
  relation: primary
# Whether each paper Dryad:9ghx3ffd9 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: 9ghx3ffd9
date: '2026-12-26'
papers:
- doi: 10.7554/elife.53462
  relation: primary_article
  checks:
    text: true
    title_in_text: true
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp; curl -sSL -m 60 -o $TMPDIR/supp/s1.docx -w '%{http_code} %{content_type} %{size_download}\n' https://cdn.elifesciences.org/articles/53462/elife-53462-supp1-v2.docx; curl -sSL -m 60 -o $TMPDIR/supp/page.html -w '%{http_code} %{size_download}\n' https://elifesciences.org/articles/53462; grep -o 'https://[^"]*supp[^"]*' $TMPDIR/supp/page.html | sort -u | head
```

Result: the fetched text is not kept.

**Agent**

eLife serves the supplementary statistics file, and it belongs to the paper, not the dataset. I'll read it.

**Agent calls Bash**

```bash
cat > $TMPDIR/rd.py <<'E'
import sys,zipfile,re
import xml.etree.ElementTree as ET
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
r=ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('word/document.xml'))
t=lambda e:''.join(x.text or '' for x in e.iter(W+'t'))
for b in r.find(W+'body'):
    if b.tag==W+'p': print(t(b))
    elif b.tag==W+'tbl':
        for row in b.iter(W+'tr'): print(' | '.join(t(c) for c in row.iter(W+'tc')))
        print('--')
E
python3 -I $TMPDIR/rd.py $TMPDIR/supp/s1.docx; sha256sum $TMPDIR/supp/s1.docx
```

```
eLife 08-11-2019-RA-eLife-53462 
"Complexity of frequency receptive fields predicts tonotopic variability across species" 
Gaucher, Panniello et al.

Supplementary statistics for ANOVAs and t-tests presented in the manuscript

1. Figure 2C
Unpaired t-test comparing the local BF variation in single-peaked neurons and in double-peaked neurons in ferrets.
Group | Mean | Standard deviation | N (FRA) | t value | p value | Effect size(Cohen’s d)
Single-peaked | 1.344 | 1.650 | 245 | 4.148 | 4.09x10-5 | -0.419
Double-peaked | 2.166 | 2.356 | 163 |  |  | 
--

Unpaired t-test comparing the local BF variation in single-peaked neurons and in complex neurons in ferrets.
Group | Mean | Standard deviation | N (FRA) | t value | p value | Effect size(Cohen’s d)
Single-peaked | 1.344 | 1.650 | 245 | 7.547 | 3.39x10-13 | -0.813
Complex | 3.052 | 2.748 | 133 |  |  | 
--

Paired t-test comparing the local BF variation in double-peaked neurons and in the second peak of double-peaked neurons in ferrets.
[... 133 more lines not kept]
```

**Agent**

The supplement gives group SDs and ns, which can settle which form of each test was used. I'll check that arithmetically, along with the paper's own counts.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from math import *
try:
    from scipy import stats as S
except Exception as e: print(e); S=None
def T(n,m1,s1,n1,m2,s2,n2):
    p=sqrt(((n1-1)*s1**2+(n2-1)*s2**2)/(n1+n2-2)); d=m1-m2
    ts=d/(p*sqrt(1/n1+1/n2)); w=d/sqrt(s1**2/n1+s2**2/n2)
    print(n,'student %.3f welch %.3f d %.3f'%(ts,w,d/p), 'sem %.3f %.3f'%(s1/sqrt(n1),s2/sqrt(n2)), 2*S.t.sf(abs(ts),n1+n2-2) if S else '')
T('2C s-d',1.344,1.650,245,2.166,2.356,163)
T('2C s-c',1.344,1.650,245,3.052,2.748,133)
T('2D s-d',.905,.809,296,.738,.896,220)
T('2D s-c',.905,.809,296,.604,.753,177)
T('2D d-c',.738,.896,220,.604,.753,177)
T('2E s-d',1.547,1.957,296,1.668,2.608,217)
T('2E s-c',1.547,1.957,296,1.423,2.185,175)
T('4C s-d',.755,.746,296,.914,.725,220)
T('4C s-c',.755,.746,296,1.3,.966,173)
T('4C d-c',.914,.725,220,1.3,.966,173)
T('5D s-d',2.579,2.414,202,2.737,3.148,87)
T('5D s-c',2.579,2.414,202,4.148,3.313,76)
T('5D d-c',2.737,3.148,87,4.148,3.313,76)
T('5E',1.326,1.632,272,2.176,2.279,709)
def G(a,n,b,m):
    o=[a,n-a,b,m-b];N=n+m;e=[n*(a+b)/N,n*(N-a-b)/N,m*(a+b)/N,m*(N-a-b)/N]
    return 2*sum(x*log(x/y) for x,y in zip(o,e))
print('G',G(296,693,517,854),G(220,693,224,854),G(173,693,113,854),G(177,693,113,854))
for f,m in((296,517),(220,224),(173,113),(177,113)): print(f/693*100,m/854*100)
print(854/1964,854/1962,693/3604)
if S:
    for r,n in((.40,296),(.46,220),(.096,220),(.32,177),(.32,173),(.13,220),(.02,296),(.11,517),(.2,517)):
        t=r*sqrt((n-2)/(1-r*r)); print('r',r,n,2*S.t.sf(t,n-2))
    for r,p in((.21,5.3e-29),(.17,1.5e-9),(.06,.12),(.02,.73),(.11,.03)):
        for n in range(10,12000,5):
            if 2*S.t.sf(r*sqrt((n-2)/(1-r*r)),n-2)<=p: print('n for r',r,n);break
for F,e in((389.7,.074),(109.5,.022)): print('dfe',2*F*(1/e-1))
print(log2(44000/36)/3.5,log2(60000/2)/1,log2(44000/300)/3.5)
E
python3 -I $TMPDIR/c.py
```

```
No module named 'scipy'
2C s-d student -4.144 welch -3.868 d -0.419 sem 0.105 0.185 
2C s-c student -7.545 welch -6.555 d -0.813 sem 0.105 0.238 
2D s-d student 2.215 welch 2.182 d 0.197 sem 0.047 0.060 
2D s-c student 4.017 welch 4.091 d 0.382 sem 0.047 0.057 
2D d-c student 1.589 welch 1.619 d 0.160 sem 0.060 0.057 
2E s-d student -0.600 welch -0.575 d -0.054 sem 0.114 0.177 
2E s-c student 0.636 welch 0.618 d 0.061 sem 0.114 0.165 
4C s-d student -2.423 welch -2.433 d -0.216 sem 0.043 0.049 
4C s-c student -6.830 welch -6.390 d -0.654 sem 0.043 0.073 
4C d-c student -4.524 welch -4.375 d -0.460 sem 0.049 0.073 
5D s-d student -0.464 welch -0.418 d -0.060 sem 0.170 0.338 
5D s-c student -4.337 welch -3.769 d -0.584 sem 0.170 0.380 
5D d-c student -2.786 welch -2.776 d -0.437 sem 0.338 0.380 
5E student -5.622 welch -6.497 d -0.401 sem 0.099 0.086 
G 48.961734798815186 5.673315457235617 34.82808816501368 37.94738110629787
42.712842712842715 60.53864168618267
31.746031746031743 26.229508196721312
24.963924963924963 13.23185011709602
25.541125541125542 13.23185011709602
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
from math import *
def p2(t,df):
    # two-sided t tail by Simpson in theta
    a=atan(t/sqrt(df)); N=20000; h=(pi/2-a)/N
    f=lambda x: exp((df-1)*log(max(cos(x),1e-300)))
    s=f(a)+f(pi/2)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,N))
    return 2*s*h/3*exp(lgamma((df+1)/2)-lgamma(df/2))/sqrt(pi)
pr=lambda r,n:p2(r*sqrt((n-2)/(1-r*r)),n-2)
for r,n in((.40,296),(.46,220),(.096,220),(.32,177),(.32,173),(.13,220),(.02,296),(.11,517),(.11,400)): print(r,n,'%.2g'%pr(r,n))
for r,lo,hi,p in((.21,.205,.215,5.3e-29),(.17,.165,.175,1.5e-9),(.06,.055,.065,.12)):
    out=[]
    for q in(hi,r,lo):
        a,b=5,20000
        while b-a>1:
            m=(a+b)//2
            if pr(q,m)<=p:b=m
            else:a=m
        out.append(b)
    print('n implied',r,out)
print('paired p',p2(1.914,162),p2(1.149,86), 'unpaired',p2(1.914,324))
E
python3 -I $TMPDIR/r.py
sed -n 40,110p claims/solyga-2021.yaml
```

```
0.4 296 8.5e-13
0.46 220 6.4e-13
0.096 220 0.16
0.32 177 1.4e-05
0.32 173 1.8e-05
0.13 220 0.054
0.02 296 0.73
0.11 517 0.012
0.11 400 0.028
n implied 0.21 [2642, 2773, 2913]
n implied 0.17 [1178, 1249, 1327]
n implied 0.06 [574, 673, 801]
paired p 0.057383200111977936 0.25374160480735375 unpaired 0.05650092777337835
#
# Points shared by several criteria.
# - Offset cells. Figures 6 to 8 use onset-offset cells, "clustering based on Figure 4". The paper's
#   counts do not agree: 33.0% of 779 MGB units is 257 and 83.2% of 346 AAF units is 288, but Figures
#   6 and 7 use 307 and 285, and Figure 8 uses 275 and 284. The paper does not explain this. The code
#   takes, for each figure, the units whose cluster index is in that data set's own list of offset
#   clusters (clusters.offset); that selection is followed.
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
echo with $(grep -l "^dataset:" claims/*.yaml | wc -l) of $(ls claims/*.yaml | wc -l); for f in $(grep -L "^dataset:" claims/*.yaml | head -5); do echo $f; grep -m3 -n -A3 "schema_version" $f; done; grep -rn "dataset:" docs/paper-first.md | head -5
```

```
with 228 of 554
claims/adams-2017.yaml
95:schema_version: 2
96-paper: doi:10.1371/journal.pone.0188226
97-claims:
98-- id: table3-all-participants
claims/aimon-2019.yaml
56:schema_version: 2
57-paper: doi:10.1371/journal.pbio.2006732
58-claims:
59-- id: s2-psf-resolution
claims/aksenov-2026.yaml
106:schema_version: 2
107-paper: doi:10.1016/j.neuroimage.2025.121676
108-claims:
109-- id: su-neuron-count
claims/alasfour-2024.yaml
139:schema_version: 2
140-paper: doi:10.3389/fnhum.2024.1388267
141-claims:
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/gaucher-2020.yaml <<'E'
# Claims for Gaucher, Panniello, Ivanov, Dahmen, King & Walker (2020), "Complexity of frequency
# receptive fields predicts tonotopic variability across species", eLife, doi:10.7554/elife.53462,
# whose data are in DRYAD:9ghx3ffd9.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md, Reader steps 1 to 4.
#
# Text read: paper/10.7554-elife.53462.txt, the version of record, flattened from the PubMed Central
# JATS XML (PMC7269667): main text, Methods, Table 1 and the legends of all figure supplements. No
# PDF was stored and no figure was seen; values printed only inside a figure are not recorded.
# Supplement read: "Supplementary statistics for t-tests and ANOVAs described in the main figures",
# called "the supplement" below. It was not under paper/; it was fetched from eLife
# (https://cdn.elifesciences.org/articles/53462/elife-53462-supp1-v2.docx, sha256
# 6c96c03bd53746e26e3eb0d504a31a3d9a5450008e659c19025f2c0a022e7520). It gives means, SDs, ns and
# effect sizes for Figures 2C to 2E, 3A, 3B, 4C and 5D to 5F. Every quote is from the main text.
#
# Code: not read. The paper says its Matlab scripts are on Dryad, inside the dataset itself, and the
# reader may not open the dataset's files. No other repository is named for the analysis. Details
# listed as open below may be settled by those scripts; where they are, the author follows them
# where the Methods are silent, and says so.
# What the reader saw of the dataset: its title, and part of the registry's own listing of its file
# names and sizes (targets/dryad.json), printed by a metadata search. No file was opened.
#
# The data the paper used.
# - Ferret two-photon imaging: 8 female ferrets, right A1, GCaMP6m or GCaMP6f (4 ferrets each), 32
#   imaging fields of 200 x 200 to 300 x 300 um, 3604 neurons, layers 2/3 (176 +- 26.83 um deep),
#   ketamine and medetomidine anesthesia, about 30 frames per s. Pure tones at 0.25 octave spacing,
#   30, 50, 70 and 90 dB SPL, 10 to 20 repetitions. Table 1 gives, per ferret, the duration (100 ms
#   for ferrets 1, 3 and 4, else 500 ms), the repetitions, the interval and the frequency range.
# - Mouse two-photon imaging: 11 female C57BL/6J mice, GCaMP6m, 42 fields, 1962 neurons (Methods) or
#   1964 (Results), 216 +- 34.21 um deep; 18 frequencies (1.9 to 50 kHz), 40, 60, 80 and 100 dB SPL,
#   100 ms tones, 10 repetitions. First reported in Panniello et al., 2018.
# - Ferret electrophysiology: 6 ferrets (two male), Neuropixels Phase 3a, left auditory cortex, single
#   units from the layer 1 to 2 border down to 400 um below it; tones of 0.5 to 40 kHz, 0.45 octave
#   spacing, 110 ms, 40 to 80 dB SPL in five levels, 20 repetitions.
# - Variables: neuropil-corrected deconvolved traces (the main analyses), non-deconvolved dF/F0
#   traces, traces without neuropil correction, neuron positions in the field, and ferret neuron
#   positions on a common template of A1.
#
# Points shared by several criteria.
# P1. Evoked activity is the mean inferred spike probability from stimulus onset for twice the
#   stimulus duration (Methods, Identifying frequency sensitive neurons). A neuron is frequency
#   sensitive when a two-way ANOVA (frequency, level) on evoked activity has a main effect of
#   frequency or a frequency by level interaction at p < 0.05 (same section). Unless a claim says
#   otherwise only these neurons are used. The FRA is the trial-averaged evoked activity per
#   frequency and level, unsmoothed (smoothing was for visualization); the frequency-response
#   profile is its mean over levels; BF is the profile's peak (Methods, Calculating best frequency).
# P2. FRA class is from the number of separate regions of the profile above 75% of its maximum: one is
#   single-peaked, two double-peaked, more than two complex; BFd is the BF of a double-peaked neuron
#   and peak 2 the best frequency of its other region. For the 17% of neurons where the automatic
#   and the visual classification differed, the visual one was final (Methods). The final class is
#   therefore the paper's own label. If it is not available, the automatic rule alone is a
#   substitute that agrees on 83% of neurons, and an outcome using it rests on an assumption.
# P3. Local BF variance is, per neuron, the absolute difference in octaves between its BF and the
#   central BF of a reference group in the same field, in fields with at least three neurons of each
#   class (Methods, Quantification of local BF variability). The paper describes it in several ways.
#   Reference group: neurons of the same class (Figure 2C legend; Methods, "performed independently
#   on neurons from each of the three FRA classes") or all frequency-sensitive neurons of the field
#   (Results; Figure 5D legend). The neuron itself: left out (Results, Methods) or kept (legends).
#   Center: median (Results, legends) or average (Methods, "the average BF of every other neuron").
#   Unit: octaves (Figure 2C text and legend, Methods) or octaves per mm (Results definition, Figures
#   5D and 5E). How a value is expressed per mm is not stated; the readings are division by the
#   field's side length or by its diagonal (the Results speak of "the diameter of the imaging
#   field"). For ferrets the same 1.34 is printed as octaves in Figure 2C and 1.33 as octaves per mm
#   in Figure 5E, so the unit of Figure 2C is itself open. "The P3 readings" are the combinations of
#   these. One combination must serve all classes of a claim.
# P4. The t-tests are unpaired Student's t-tests with pooled variance over neurons, except BFd against
#   peak 2, which is paired (the supplement names them unpaired and paired; its means, SDs and ns
#   give the printed t values with pooled variance and not with Welch's correction). Two-sided, as
#   the printed p-values imply. Threshold p < 0.05 (figure legends).
# P5. The Likelihood Ratio Test compares, per class, the 2 x 2 table of neurons in and out of the class
#   by group, 1 degree of freedom, without continuity correction. The paper does not say this; it is
#   the form that gives the printed values of Figure 5C from the paper's counts.
# P6. Class counts. Of 693 ferret neurons, 296 are single-peaked and 220 double-peaked (supplement);
#   complex neurons number 177 in Figure 2D and 173 in Figure 4C, and 173 is the count behind the
#   printed 24.96% (177 would be 25.54%). Four complex neurons are not explained. In mice the
#   percentages give 517, 224 and 113 of 854.
# P7. Global gradient. The neuron's position is along the tonotopic axis of the common A1 template
#   (Methods, Identifying the location of GCaMP6 injection sites; Figure 4C). The test is Pearson's
#   correlation of BF with position. Whether BF enters in octaves (log2) or in Hz is not stated; both
#   are readings. The printed r is negative for single-peaked neurons and positive for double-peaked
#   and complex ones, although the text describes one gradient, high frequencies dorsal, for all. The
#   direction of the position axis is not stated. So |r| is compared with the printed size, and the
#   direction is judged by whether BF rises toward the dorsal tip; the signed r is reported.
#   The fitted gradient is the best single-term exponential fit of BF against position (Figure 4C
#   legend), and a neuron's deviation is its distance from that fit in octaves (Figure 4 figure
#   supplement 3E legend). The fit's loss is open; readings are least squares on BF in Hz (the
#   exponential itself) or on log BF (a straight line).
# P8. Signal and noise correlations, for pairs of frequency-sensitive neurons imaged simultaneously:
#   noise correlation is the correlation, over trials, of single-trial evoked responses after
#   subtracting each neuron's mean response to that frequency and level; signal correlation is the
#   correlation of the trial-averaged responses minus the pair's noise correlation (Methods). The
#   coefficient is not named there; Pearson's is a standard choice. Two details are open. Fields: all
#   fields, or those with at least three neurons of each class (Results, Frequency response
#   organization at the local scale, paragraph 3, "the following analyses were restricted"). Pairs:
#   counted once, or in both orders; the supplement's F and eta squared imply about 9750
#   observations in the ANOVAs, and the r and p of Figure 3E to 3G about 4700 pairs in all.
# P9. The neuropil is subtracted for all main analyses. The weight of the subtraction is not stated;
#   the tool is Suite2p (Methods), so its default weight is the only choice the paper points to.
#   This matters only if traces have to be corrected again.
#
# Values of the paper that do not agree with each other, kept as printed: 854 of 1964 is 43.48%, not
# 43.75%; the mouse tone set of 18 frequencies from 1.9 to 50 kHz has steps near 0.28 octave, not
# 0.6; Figure 5E rests on 709 mouse "single-peaked" neurons (supplement), more than the 517 there are;
# the Tukey mean differences of the supplement for signal correlations (0.022, 0.210, 0.189) are not
# the differences of the printed means (0.014, 0.159, 0.145); Methods give GCaMP6m to ferrets 1 to 4
# and GCaMP6f to ferrets 5 to 8, the Figure 1 figure supplement 1 legend the reverse for ferrets 3
# and 7.
#
# Tolerances: the paper's SEM where it prints one, otherwise 10% of the value. Means taken from the
# supplement, which prints an SD over neurons and no SEM, have 10%.
schema_version: 2
paper: doi:10.7554/elife.53462
claims:
- id: ferret-frequency-sensitive-fraction
  statement: >-
    In ferret A1, 693 of 3604 imaged neurons (19.23%) are frequency sensitive.
  source: Results, Frequency response organization at the local scale, paragraph 1
  quote: >-
    Across all fields imaged in ferret A1, 693 of 3604 (19.23%) neurons were frequency-sensitive
    (two-way ANOVA; p<0.05)
  expected:
  - quantity: frequency-sensitive ferret neurons
    value: 19.23
    tolerance: 1.923
    unit: '%'
  criterion: >-
    Frequency sensitivity as in P1 (Methods, Identifying frequency sensitive neurons), over all
    neurons of the 32 fields. Reproduced when the percentage is within tolerance. The count on the
    main effect of frequency alone is shown as a variant.
- id: mouse-frequency-sensitive-fraction
  statement: >-
    In mouse primary auditory cortex, 854 of 1964 imaged neurons (43.75% as printed) are frequency
    sensitive, a larger share than in ferrets by the same criterion.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 2
  quote: >-
    Across all imaging fields, 854 of 1964 (43.75%) neurons were frequency-sensitive in mice (two-way
    ANOVA; p<0.05), while only 693 of 3604 (19.23%) neurons were frequency-sensitive using the same
    statistical criterion in ferrets
  depends_on:
  - ferret-frequency-sensitive-fraction
  expected:
  - quantity: frequency-sensitive mouse neurons
    value: 43.75
    tolerance: 4.375
    unit: '%'
  criterion: >-
    Frequency sensitivity as in P1, over all mouse neurons. Reproduced when the percentage is within
    tolerance and above the ferret percentage. 854 of 1964 is 43.48%; the tolerance covers both. The
    paper gives no test of the difference.
- id: gcamp6m-more-sensitive-neurons
  statement: >-
    A higher percentage of ferret neurons is frequency sensitive with GCaMP6m (32.29%) than with
    GCaMP6f (10.81%).
  source: Results, Frequency response organization at the local scale, paragraph 6
  quote: >-
    we found a higher percentage of frequency-sensitive neurons in the GCaMP6m (32.29%), compared to
    the GCaMP6f dataset (10.81%)
  depends_on:
  - ferret-frequency-sensitive-fraction
  expected:
  - quantity: frequency-sensitive neurons, GCaMP6m ferrets
    value: 32.29
    tolerance: 3.229
    unit: '%'
  - quantity: frequency-sensitive neurons, GCaMP6f ferrets
    value: 10.81
    tolerance: 1.081
    unit: '%'
  criterion: >-
    Frequency sensitivity as in P1, neurons pooled over the ferrets of each indicator. Which ferrets
    had which indicator is stated in two ways. The readings are (a) Methods, Viral vector
    injections, GCaMP6m in ferrets 1 to 4 and GCaMP6f in 5 to 8; (b) the Figure 1 figure supplement
    1 legend, which gives GCaMP6f to ferret 3 and GCaMP6m to ferret 7, so an assignment of four
    ferrets each that respects both. A label for the indicator in the dataset itself settles it.
    The printed percentages fit 456 of 1412 GCaMP6m and 237 of 2192 GCaMP6f neurons, which helps to
    identify the groups. Reproduced when both percentages are within tolerance under a reading.
- id: fig1cd-example-field
  statement: >-
    In the example ferret field, 26.5% of neurons are sensitive to frequency or frequency and level
    combinations; their mean BF is 14.7 kHz, BFs range from 2.2 to 19.9 kHz, and 9% lie more than
    one octave from the mean.
  source: Results, Frequency response organization at the local scale, paragraph 1; Figure 1C and 1D
  quote: >-
    26.5% of neurons were significantly sensitive to tone frequency or frequency/level combinations,
    and the average BF across all frequency-sensitive neurons ( Figure 1C ) was 14.7 kHz (±0.75 kHz;
    mean ± SEM) ... The BF of individual neurons in this field ranged from 2.2 kHz to 19.9 kHz, with
    9% of BFs being more than one octave away from the mean
  expected:
  - quantity: frequency-sensitive neurons in the field
    value: 26.5
    tolerance: 2.65
    unit: '%'
  - quantity: mean BF
    value: 14.7
    tolerance: 0.75
    unit: kHz
  - quantity: lowest BF
    value: 2.2
    tolerance: 0.22
    unit: kHz
  - quantity: highest BF
    value: 19.9
    tolerance: 1.99
    unit: kHz
  - quantity: BFs more than one octave from the mean
    value: 9
    tolerance: 0.9
    unit: '%'
  criterion: >-
    The field is the 300 x 300 um field of ferret 1 imaged 120 um below the surface (Figure 1A
    legend). Sensitivity and BF as in P1. The mean BF is the arithmetic mean in kHz, as its SEM in
    kHz implies. Reproduced when all five values are within tolerance; partially reproduced when the
    percentage of sensitive neurons and the mean BF are but one of the others is not. If the field
    cannot be identified by ferret and depth, it is not to be chosen by its fit to these numbers.
- id: fig2c-local-variance-by-class
  statement: >-
    In ferret A1, BFs vary less within a field among single-peaked neurons (1.34 octaves) than among
    double-peaked (2.16) and complex neurons (3.05).
  source: Results, Frequency response organization at the local scale, paragraph 5; Figure 2C
  quote: >-
    Best frequencies varied less within an imaging field among single-peaked neurons (1.34 ± 0.10
    octaves; mean ± SEM) than among double-peaked neurons (2.16 ± 0.18 octaves; t-test: t = −4.15,
    p=4.1×10 −5 ) and complex neurons (3.05 ± 0.24 octaves; t = 7.55, p=3.4×10 −13 )
  statistics:
  - about: single-peaked against double-peaked neurons
    test: t-test (unpaired, supplement)
    statistic: t = -4.15
    p: 4.1e-5
    n: 245 single-peaked and 163 double-peaked neurons (supplement)
  - about: single-peaked against complex neurons
    test: t-test (unpaired, supplement)
    statistic: t = 7.55
    p: 3.4e-13
    n: 245 single-peaked and 133 complex neurons (supplement)
  expected:
  - quantity: mean local BF variance, single-peaked
    value: 1.34
    tolerance: 0.10
    unit: octaves (or octaves per mm, P3)
  - quantity: mean local BF variance, double-peaked
    value: 2.16
    tolerance: 0.18
    unit: octaves (or octaves per mm, P3)
  - quantity: mean local BF variance, complex
    value: 3.05
    tolerance: 0.24
    unit: octaves (or octaves per mm, P3)
  criterion: >-
    Local BF variance per neuron as in P3, over ferret fields with at least three neurons of each
    class (Methods, Quantification of local BF variability), classes as in P2, tests as in P4.
    Reproduced when, under one of the P3 readings, all three means are within tolerance and both
    tests give p < 0.05 with single-peaked neurons lower. Partially reproduced when both tests hold
    under every P3 reading but no reading puts all three means within tolerance.
- id: fig2c-peak2-variance-comparable
  statement: >-
    In ferret double-peaked neurons, the local variability of the second peak is comparable to that
    of BFd.
  source: Results, Frequency response organization at the local scale, paragraph 5; Figure 2C
  quote: >-
    Within double-peaked neurons, the frequency variability of the second peak (peak 2) and BF d were
    comparable (t = 1.91, p=0.057)
  statistics:
  - test: t-test (paired, supplement)
    statistic: t = 1.91
    p: 0.057
    n: 163 double-peaked neurons (supplement)
  depends_on:
  - fig2c-local-variance-by-class
  criterion: >-
    A claim of absence, judged on the paper's test, a paired t-test over double-peaked neurons
    (supplement) of the local variance of BFd and of peak 2, in the fields and under the P3 reading
    adopted for fig2c-local-variance-by-class. Reproduced when p >= 0.05, not reproduced when p <
    0.05. The paper does not say what peak 2 is compared with; the center of the peak 2 values of
    the field's double-peaked neurons follows the Figure 2C legend, which lists peak 2 as a
    distribution of its own, and the center of the BFs of the P3 reference group is the variant. The
    supplement's means, 2.166 for BFd and 2.695 for peak 2, are compared with those found.
- id: fig2d-single-peaked-stronger
  statement: >-
    In ferrets, the deconvolved calcium response at the best frequency and level is stronger in
    single-peaked neurons than in double-peaked or complex neurons.
  source: Results, Frequency response organization at the local scale, paragraph 6; Figure 2D
  quote: >-
    the average deconvolved calcium response at the best frequency and level combination was stronger
    in single-peaked neurons compared to either double-peaked neurons (t-test: t = 2.22, p=0.027) or
    neurons with complex FRAs (t = 4.02, p=6.9×10 −5 )
  statistics:
  - about: single-peaked against double-peaked neurons
    test: t-test (unpaired, supplement)
    statistic: t = 2.22
    p: 0.027
    n: 296 single-peaked and 220 double-peaked neurons (supplement)
  - about: single-peaked against complex neurons
    test: t-test (unpaired, supplement)
    statistic: t = 4.02
    p: 6.9e-5
    n: 296 single-peaked and 177 complex neurons (supplement)
  expected:
  - quantity: mean response, single-peaked (supplement)
    value: 0.905
    tolerance: 0.0905
    unit: deconvolved response, as the paper scales it
  - quantity: mean response, double-peaked (supplement)
    value: 0.738
    tolerance: 0.0738
    unit: deconvolved response, as the paper scales it
  - quantity: mean response, complex (supplement)
    value: 0.604
    tolerance: 0.0604
    unit: deconvolved response, as the paper scales it
  criterion: >-
    Trial-averaged evoked activity (P1) of all frequency-sensitive ferret neurons, by class (P2),
    tests as in P4. The response is described in two ways, which are the readings: (a) at the best
    frequency and level combination (Results), the value of the FRA at BF and the level that evokes
    most there; (b) at BF (Figure 2D legend), the level-averaged profile at BF. Reproduced when,
    under one reading, both tests give p < 0.05 with single-peaked neurons stronger and the means
    are within tolerance; when the dataset's scale differs from the supplement's, the ratios of the
    double-peaked and complex means to the single-peaked mean (0.815 and 0.667) are compared in
    their place, each within 10%. Partially reproduced when the tests hold but the values do not.
- id: fig2d-double-complex-equal
  statement: >-
    Response strength does not differ significantly between ferret neurons with double-peaked and
    complex FRAs.
  source: Results, Frequency response organization at the local scale, paragraph 6; Figure 2D
  quote: >-
    There was no significant difference in response strength between neurons with double-peaked and
    complex FRAs (t = 1.58, p=0.11)
  statistics:
  - test: t-test (unpaired, supplement)
    statistic: t = 1.58
    p: 0.11
    n: 220 double-peaked and 177 complex neurons (supplement)
  depends_on:
  - fig2d-single-peaked-stronger
  criterion: >-
    A claim of absence, judged on the paper's test, an unpaired t-test (P4) on the response of
    fig2d-single-peaked-stronger at the best frequency and level combination, the measure the
    paragraph names. Reproduced when p >= 0.05, not reproduced when p < 0.05. The response at BF
    averaged over levels is shown as a variant.
- id: fig2e-fano-factor-equal
  statement: >-
    In ferrets, the Fano Factor at the best frequency and level does not differ between single-peaked
    neurons and double-peaked or complex neurons.
  source: Results, Frequency response organization at the local scale, paragraph 6; Figure 2E
  quote: >-
    The Fano Factor calculated at the best frequency and level did not significantly differ between
    neurons in the three FRA classes (single- and double-peaked: t = 0.60, p=0.55; single-peaked and
    complex: t = 0.638, p=0.52)
  statistics:
  - about: single-peaked against double-peaked neurons
    test: t-test (unpaired, supplement)
    statistic: t = 0.60
    p: 0.55
    n: 296 single-peaked and 217 double-peaked neurons (supplement)
  - about: single-peaked against complex neurons
    test: t-test (unpaired, supplement)
    statistic: t = 0.638
    p: 0.52
    n: 296 single-peaked and 175 complex neurons (supplement)
  criterion: >-
    A claim of absence. The Fano Factor is the variance of the evoked response across trials divided
    by its mean (Methods, Trial-to-trial reliability), at the best frequency and level combination
    (Results). Tests as in P4, the two the paper reports. Reproduced when both give p >= 0.05, not
    reproduced when either gives p < 0.05. The Methods say only "the evoked response to the BF
    across trials"; the Fano Factor over all levels at BF is shown as a variant. The supplement's
    means are 1.547, 1.668 and 1.423. It leaves out three double-peaked and two complex neurons
    without giving a reason; neurons whose mean response is zero have no Fano Factor.
- id: fig2s2-both-indicators
  statement: >-
    The effects of FRA class on local BF variance, response strength and response reliability are
    similar in the GCaMP6m and the GCaMP6f ferrets.
  source: Results, Frequency response organization at the local scale, paragraph 6; Figure 2 figure supplement 2
  quote: >-
    Importantly, both indicators showed similar effects of FRA class on local BF variance, response
    strength and response reliability
  depends_on:
  - gcamp6m-more-sensitive-neurons
  - fig2c-local-variance-by-class
  - fig2d-single-peaked-stronger
  - fig2e-fano-factor-equal
  criterion: >-
    The analyses of Figures 2C, 2D and 2E repeated within the ferrets of each indicator ("same
    analyses", figure supplement legend), with the readings adopted for those claims and the
    indicator groups of gcamp6m-more-sensitive-neurons. The text prints no numbers and the
    stars are only in the figure. "Similar effects" is judged by the pooled pattern. Reproduced
    when, for each indicator, mean local BF variance is lower in single-peaked than in double-peaked
    and complex neurons, mean response is higher in single-peaked than in double-peaked and complex
    neurons, and neither Fano Factor t-test gives p < 0.05. Partially reproduced when this holds for
    one indicator, or for both on two of the three measures. All t-tests (P4) are reported.
- id: fig2f-microelectrodes-oversample-single
  statement: >-
    Microelectrode recordings in layers 2/3 of ferret A1 yield a higher proportion of single-peaked
    neurons, and lower proportions of double-peaked and complex neurons, than two-photon imaging.
  source: Results, Frequency response organization at the local scale, paragraph 7; Figure 2F
  quote: >-
    the microelectrode recordings yielded a higher proportion of neurons with single-peaked FRAs
    (Likelihood Ratio Test: χ 2 = 68.45, p=1.1×10 −16 ) than the imaging experiments, and fewer with
    double-peaked (χ 2 = 22.16, p=2.5×10 −6 ) and complex (χ 2 = 30.06, p=4.2×10 −8 ) FRAs
  statistics:
  - about: single-peaked proportion, microelectrodes against imaging
    test: Likelihood Ratio Test
    statistic: chi2 = 68.45
    p: 1.1e-16
  - about: double-peaked proportion, microelectrodes against imaging
    test: Likelihood Ratio Test
    statistic: chi2 = 22.16
    p: 2.5e-6
  - about: complex proportion, microelectrodes against imaging
    test: Likelihood Ratio Test
    statistic: chi2 = 30.06
    p: 4.2e-8
  criterion: >-
    Single units from the layer 1 to 2 border down to 400 um below it, evoked rate as the spikes
    from tone onset to offset on each trial, frequency sensitivity and class as for imaging (Methods,
    Calculating the best frequency of single units). Class proportions against those of the ferret
    imaging neurons by the test of P5. Reproduced when all three tests give p < 0.05 in the stated
    directions and more than 80% of the sensitive single units are single-peaked (Discussion,
    Comparison to previous electrophysiological studies, paragraph 1). Partially reproduced when the
    single-peaked result holds and one of the others does not. The number of units is printed only
    in Figure 2 figure supplement 4.
- id: fig2s4-spike-rates-equal
  statement: >-
    In the microelectrode recordings, spike rates do not differ between single-peaked neurons and
    double-peaked or complex neurons.
  source: Results, Frequency response organization at the local scale, paragraph 8; Figure 2 figure supplement 4
  quote: >-
    we did not find a significant difference between the spike rates of neurons with single- and
    double-peaked FRAs (t-test: t = 1.29, p=0.20) or between those with single-peaked and complex
    FRAs (t = 0.05, p=0.96) in our microelectrode recordings
  statistics:
  - about: single-peaked against double-peaked units
    test: t-test
    statistic: t = 1.29
    p: 0.20
  - about: single-peaked against complex units
    test: t-test
    statistic: t = 0.05
    p: 0.96
  depends_on:
  - fig2f-microelectrodes-oversample-single
  criterion: >-
    A claim of absence. The trial-averaged evoked response at the best frequency and level
    combination, from spike rates (Figure 2 figure supplement 4 legend), of the units of
    fig2f-microelectrodes-oversample-single; unpaired t-tests as in P4 (the supplement does not
    cover this figure, so pooled variance is carried over from the others). Reproduced when both
    give p >= 0.05, not reproduced when either gives p < 0.05.
- id: fig3a-signal-correlations-by-class
  statement: >-
    Pairwise signal correlations differ across FRA classes. They are lowest among complex neurons
    (0.048), and higher among single-peaked (0.207) than double-peaked neurons (0.193).
  source: Results, Frequency response organization at the local scale, paragraph 9; Figure 3A
  quote: >-
    Signal correlations were found to differ across the three classes (one-way ANOVA: F = 389.70,
    p=1.6×10 −163 ). In post hoc pairwise tests (Tukey’s HSD), signal correlations within complex
    neurons (0.048 ± 0.003; mean ± SEM) were significantly lower than those for single-peaked (0.207
    ± 0.002; p=9.6×10 −10 ) and double-peaked neurons (0.193 ± 0.002; p=9.6×10 −10 ). Similarly,
    signal correlations were significantly higher within single-peaked neurons than double-peaked
    neurons (p=4.4×10 −5 )
  statistics:
  - about: effect of FRA class
    test: one-way ANOVA
    statistic: F = 389.70
    p: 1.6e-163
  - about: complex against single-peaked pairs
    test: Tukey's HSD
    p: 9.6e-10
    corrected: Tukey's HSD
  - about: complex against double-peaked pairs
    test: Tukey's HSD
    p: 9.6e-10
    corrected: Tukey's HSD
  - about: single-peaked against double-peaked pairs
    test: Tukey's HSD
    p: 4.4e-5
    corrected: Tukey's HSD
  expected:
  - quantity: mean signal correlation, single-peaked pairs
    value: 0.207
    tolerance: 0.002
  - quantity: mean signal correlation, double-peaked pairs
    value: 0.193
    tolerance: 0.002
  - quantity: mean signal correlation, complex pairs
    value: 0.048
    tolerance: 0.003
  criterion: >-
    Signal correlations as in P8 (Methods, Signal and noise correlations), for pairs within a class
    and field. One-way ANOVA over pairs with class as predictor, then Tukey's HSD (supplement).
    Reproduced when, under one combination of the P8 readings (fields, pairs), the ANOVA and the
    three comparisons give p < 0.05 in the stated directions and the three means are within
    tolerance. Partially reproduced when the tests hold but the means do not match, or when the
    ANOVA and both comparisons with complex pairs hold and single against double does not. Counting
    pairs in both orders doubles the sample without new data; an outcome that needs it is said to.
- id: fig3ef-signal-correlation-distance
  statement: >-
    Signal correlations decrease with the distance between neurons for single-peaked (r = 0.21) and
    double-peaked neurons (r = 0.17).
  source: Results, Frequency response organization at the local scale, paragraph 9; Figure 3E and 3F
  quote: >-
    signal correlations decreased with cortical distance between neurons for single-peaked (Pearson’s
    correlation: r = 0.21, p=5.3×10 −29 ; Figure 3E ) and double-peaked cells (r = 0.17, p=1.5×10 −9 ;
    Figure 3F )
  statistics:
  - about: single-peaked pairs
    test: Pearson's correlation
    statistic: r = 0.21
    p: 5.3e-29
  - about: double-peaked pairs
    test: Pearson's correlation
    statistic: r = 0.17
    p: 1.5e-9
  depends_on:
  - fig3a-signal-correlations-by-class
  expected:
  - quantity: size of r, single-peaked pairs
    value: 0.21
    tolerance: 0.021
  - quantity: size of r, double-peaked pairs
    value: 0.17
    tolerance: 0.017
  criterion: >-
    Pearson's correlation of pairwise signal correlation (P8) with the distance between the two
    neurons. The paper prints r without a sign and says the correlations decreased, so r must be
    negative and its size is compared. The distance is (a) along the tonotopic axis (Figure 3E
    legend) or (b) the cortical distance between the neurons (Results). Reproduced when, under one
    distance reading and one combination of the P8 readings, both r are negative with p < 0.05 and
    within tolerance in size; partially reproduced when both are negative with p < 0.05 but outside
    tolerance.
- id: fig3g-complex-no-distance-effect
  statement: >-
    Signal correlations do not decrease with distance for complex neurons.
  source: Results, Frequency response organization at the local scale, paragraph 9; Figure 3G
  quote: >-
    but not for complex neurons (r = 0.06; p=0.12; Figure 3G )
  statistics:
  - test: Pearson's correlation
    statistic: r = 0.06
    p: 0.12
  depends_on:
  - fig3ef-signal-correlation-distance
  criterion: >-
    A claim of absence, judged on the paper's test, Pearson's correlation of signal correlation with
    distance along the tonotopic axis (Figure 3E and 3G legends), over pairs of complex neurons, each
    pair once (P8, the count the printed r and p imply), in the fields adopted for
    fig3ef-signal-correlation-distance. Reproduced when p >= 0.05, not reproduced when p < 0.05 with
    a negative r. The cortical distance of the Results is shown as a variant.
- id: fig3b-noise-correlations-complex-lower
  statement: >-
    Noise correlations differ across FRA classes and are higher for single-peaked (0.138) and
    double-peaked (0.136) neurons than for complex neurons (0.059).
  source: Results, Frequency response organization at the local scale, paragraph 10; Figure 3B
  quote: >-
    the strength of noise correlations differed across the three FRA classes (one-way ANOVA: F =
    109.50, p=9.4×10 −48 ). Noise correlations were significantly higher for single-peaked (0.138 ±
    0.016; mean ± SEM) and double-peaked (0.136 ± 0.004) neurons than those with complex FRAs (0.059 ±
    0.004) (Tukey’s HSD tests; single vs complex: p=9.6×10 −10 ; double vs complex: p=9.6×10 −10 )
  statistics:
  - about: effect of FRA class
    test: one-way ANOVA
    statistic: F = 109.50
    p: 9.4e-48
  - about: single-peaked against complex pairs
    test: Tukey's HSD
    p: 9.6e-10
    corrected: Tukey's HSD
  - about: double-peaked against complex pairs
    test: Tukey's HSD
    p: 9.6e-10
    corrected: Tukey's HSD
  expected:
  - quantity: mean noise correlation, single-peaked pairs
    value: 0.138
    tolerance: 0.016
  - quantity: mean noise correlation, double-peaked pairs
    value: 0.136
    tolerance: 0.004
  - quantity: mean noise correlation, complex pairs
    value: 0.059
    tolerance: 0.004
  criterion: >-
    Noise correlations as in P8, pairs within a class and field, one-way ANOVA then Tukey's HSD.
    Reproduced when, under one combination of the P8 readings, the ANOVA and both comparisons with
    complex pairs give p < 0.05 with complex lower, and the three means are within tolerance.
    Partially reproduced when the tests hold and the means do not match.
- id: fig3b-noise-single-double-equal
  statement: >-
    Noise correlations do not differ between single-peaked and double-peaked neurons.
  source: Results, Frequency response organization at the local scale, paragraph 10; Figure 3B
  quote: >-
    Noise correlations did not differ between single-peaked and double-peaked neurons (p=0.86)
  statistics:
  - test: Tukey's HSD
    p: 0.86
    corrected: Tukey's HSD
  depends_on:
  - fig3b-noise-correlations-complex-lower
  criterion: >-
    A claim of absence, judged on the Tukey's HSD comparison of fig3b-noise-correlations-complex-lower
    under the P8 readings adopted there. Reproduced when p >= 0.05, not reproduced when p < 0.05.
    The difference of means and its interval are given.
- id: fig3s1-noise-correlation-distance
  statement: >-
    Noise correlations decrease with the distance between neurons for all three FRA classes.
  source: Results, Frequency response organization at the local scale, paragraph 10; Figure 3 figure supplement 1
  quote: >-
    For all FRA types, noise correlations significantly decreased for pairs of neurons that were
    located further apart within the imaging field
  depends_on:
  - fig3b-noise-correlations-complex-lower
  criterion: >-
    Pearson's correlation of noise correlation (P8) with the distance between the two neurons along
    the tonotopic axis (figure supplement legend), per class. Its r and p are printed only in the
    figure. Reproduced when r is negative with p < 0.05 in all three classes, partially reproduced
    when in two. The distance within the imaging field (Results) is the other reading.
- id: fig3cd-cross-class-correlations
  statement: >-
    Single-peaked and double-peaked neurons have higher signal and noise correlations with one
    another than with complex neurons.
  source: Results, Frequency response organization at the local scale, paragraph 11; Figure 3C and 3D
  quote: >-
    we found that single- and double-peaked neurons had higher signal and noise correlations with one
    another than with complex neurons
  depends_on:
  - fig3a-signal-correlations-by-class
  - fig3b-noise-correlations-complex-lower
  criterion: >-
    Mean signal and mean noise correlation (P8) of simultaneously imaged pairs for each combination
    of classes (Figure 3C and 3D legend), fields and pairs as adopted for the claims depended on. The
    paper reports no test. Reproduced when, for both measures, the mean of single with double pairs
    exceeds the means of single with complex and of double with complex pairs; partially reproduced
    when this holds for one measure.
- id: fig4c1-global-gradient-single
  statement: >-
    BFs of single-peaked neurons follow the global tonotopic gradient of ferret A1, high frequencies
    dorsal and low ventral (r = -0.40).
  source: Results, Frequency response organization at the global scale, paragraph 2; Figure 4A1, 4B1 and 4C1
  quote: >-
    The large-scale spatial organization of frequency preferences along the tonotopic gradient was
    quantified as a correlation between BF s and the neuron’s position along the tonotopic axis
    (Pearson’s correlation: r = −0.40, p=1.1×10 −12 ; Figure 4C1 )
  statistics:
  - test: Pearson's correlation
    statistic: r = -0.40
    p: 1.1e-12
  expected:
  - quantity: size of r, BF of single-peaked neurons against position
    value: 0.40
    tolerance: 0.04
  criterion: >-
    Pearson's correlation over single-peaked frequency-sensitive neurons of all eight ferrets as in
    P7. Reproduced when, with BF in octaves or in Hz, |r| is within tolerance, p < 0.05, and BF rises
    toward the dorsal tip. Partially reproduced when the direction and p < 0.05 hold and |r| does not
    match.
- id: fig4c2-global-gradient-double
  statement: >-
    BFs of double-peaked neurons (BFd) follow the global tonotopic gradient (r = 0.46).
  source: Results, Frequency response organization at the global scale, paragraph 3; Figure 4A2, 4B2 and 4C2
  quote: >-
    When examining only neurons with double-peaked FRAs (BF d ), global tonotopy was clearly visible
    ( Figure 4A2, B2 ), and this tonotopic gradient was again statistically significant (r = 0.46,
    p=5.7×10 −13 ; Figure 4C2 )
  statistics:
  - test: Pearson's correlation
    statistic: r = 0.46
    p: 5.7e-13
  expected:
  - quantity: size of r, BFd against position
    value: 0.46
    tolerance: 0.046
  criterion: >-
    As fig4c1-global-gradient-single, over double-peaked neurons and BFd, with the same reading of BF
    (P7). Reproduced when |r| is within tolerance, p < 0.05, and BFd rises toward the dorsal tip, as
    for single-peaked neurons. Partially reproduced when the direction and p < 0.05 hold and |r| does
    not match.
- id: fig4c4-global-gradient-complex
  statement: >-
    BFs of complex neurons also follow the global tonotopic gradient (r = 0.32).
  source: Results, Frequency response organization at the global scale, paragraph 4; Figure 4A4, 4B4 and 4C4
  quote: >-
    The BFs of neurons with complex FRAs were also organized tonotopically on the global A1 template
    (r = 0.32, p=1.8×10 −5 ; Figure 4A4, B4 )
  statistics:
  - test: Pearson's correlation
    statistic: r = 0.32
    p: 1.8e-5
  expected:
  - quantity: size of r, BF of complex neurons against position
    value: 0.32
    tolerance: 0.032
  criterion: >-
    As fig4c1-global-gradient-single, over complex neurons, with the same reading of BF (P7).
    Reproduced when |r| is within tolerance, p < 0.05, and BF rises toward the dorsal tip. Partially
    reproduced when the direction and p < 0.05 hold and |r| does not match.
- id: fig4c-double-more-variable-than-single
  statement: >-
    BFs of double-peaked neurons vary more around their fitted tonotopic gradient than those of
    single-peaked neurons.
  source: Results, Frequency response organization at the global scale, paragraph 3; Figure 4C1 and 4C2
  quote: >-
    the BFs of double-peaked neurons varied more around their fitted tonotopic gradient (red line,
    Figure 4C2 ) than those of single-peaked neurons (t-test: t = 2.43, p=0.02)
  statistics:
  - test: t-test (unpaired, supplement)
    statistic: t = 2.43
    p: 0.02
    n: 296 single-peaked and 220 double-peaked neurons (supplement)
  depends_on:
  - fig4c1-global-gradient-single
  - fig4c2-global-gradient-double
  expected:
  - quantity: mean distance from the fit, single-peaked (supplement)
    value: 0.755
    tolerance: 0.0755
    unit: octaves
  - quantity: mean distance from the fit, double-peaked (supplement)
    value: 0.914
    tolerance: 0.0914
    unit: octaves
  criterion: >-
    Each neuron's absolute distance in octaves from its class's own single-term exponential fit, as in
    P7, compared by the t-test of P4. Reproduced when, under one fit reading of P7, p < 0.05 with
    double-peaked neurons farther and both means are within tolerance. Partially reproduced when the
    test holds and the means do not match.
- id: fig4c-complex-most-variable
  statement: >-
    BFs of complex neurons vary more around the tonotopic gradient than those of single-peaked or
    double-peaked neurons.
  source: Results, Frequency response organization at the global scale, paragraph 4; Figure 4C4
  quote: >-
    but were more variable around the tonotopic gradient ( Figure 4C4 ) than the BFs of either
    single-peaked (t = 6.83, p=2.7×10 −11 ) or double-peaked (t = 4.52, p=8.2×10 −6 ) neurons
  statistics:
  - about: complex against single-peaked neurons
    test: t-test (unpaired, supplement)
    statistic: t = 6.83
    p: 2.7e-11
    n: 173 complex and 296 single-peaked neurons (supplement)
  - about: complex against double-peaked neurons
    test: t-test (unpaired, supplement)
    statistic: t = 4.52
    p: 8.2e-6
    n: 173 complex and 220 double-peaked neurons (supplement)
  depends_on:
  - fig4c-double-more-variable-than-single
  - fig4c4-global-gradient-complex
  expected:
  - quantity: mean distance from the fit, complex (supplement)
    value: 1.300
    tolerance: 0.13
    unit: octaves
  criterion: >-
    As fig4c-double-more-variable-than-single, with the same fit reading, for complex neurons and
    their own fit. Reproduced when both t-tests give p < 0.05 with complex neurons farther and the
    mean is within tolerance. Partially reproduced when the tests hold and the mean does not match,
    or when one test holds.
- id: fig4c3-peak2-not-ordered
  statement: >-
    The second peak of double-peaked neurons does not change systematically along the tonotopic axis.
  source: Results, Frequency response organization at the global scale, paragraph 5; Figure 4A3, 4B3 and 4C3
  quote: >-
    The frequency of the second-strongest peak of double-peaked FRAs (peak 2) did not change
    systematically along this axis (r = −0.096, p=0.15; Figure 4A3, B3, C3 )
  statistics:
  - test: Pearson's correlation
    statistic: r = -0.096
    p: 0.15
  depends_on:
  - fig4c2-global-gradient-double
  criterion: >-
    A claim of absence, judged on the paper's test, Pearson's correlation of peak 2 with position over
    double-peaked neurons, with the reading of BF adopted for fig4c2-global-gradient-double (P7).
    Reproduced when p >= 0.05, not reproduced when p < 0.05. r is given either way.
- id: fig4s2-peak-difference-not-ordered
  statement: >-
    The octave difference between the two peaks of double-peaked neurons is not systematically
    ordered along the tonotopic axis, in the paper's reading of a weak correlation (r = 0.13, p =
    0.046).
  source: Results, Frequency response organization at the global scale, paragraph 5; Figure 4 figure supplement 2A to 2C
  quote: >-
    other aspects of the neurons’ frequency responses were not found to be systematically ordered along
    the tonotopic gradient ... nor did the differences between the two peaks of double-peaked neurons
    (r = 0.13, p=0.046; Figure 4—figure supplement 2A–C )
  statistics:
  - test: Pearson's correlation
    statistic: r = 0.13
    p: 0.046
  expected:
  - quantity: size of r, octave difference between BFd and peak 2 against position
    value: 0.13
    tolerance: 0.013
  criterion: >-
    Pearson's correlation over double-peaked neurons of the octave difference between BFd and peak 2
    with position (figure supplement legend). The paper calls this unordered although its p is below
    its own 0.05, so the test cannot decide absence as the paper uses it, and the claim is judged on
    the size of r. The difference is (a) signed or (b) absolute; the legend says "the difference, in
    octaves", and its panel D separates neurons by which peak is higher. Reproduced when |r| is
    within tolerance under one reading, or p >= 0.05 under both. Whether p falls below 0.05 is
    reported, with a note that the paper's wording and test disagree.
- id: fig4s2d-peak-distance
  statement: >-
    The two peaks of double-peaked neurons are on average 1.74 octaves apart, and the distance does
    not depend on whether BFd is the lower or the higher peak.
  source: Figure 4 figure supplement 2D legend
  quote: >-
    BF d and peak two were on average 1.74 ± 0.07 (mean ± SEM) octaves apart, and their octave
    distances did not differ when BF d was lower or higher than peak 2 (t-test: t = −0.17, p=0.87)
  statistics:
  - about: distance when BFd is lower against higher than peak 2
    test: t-test
    statistic: t = -0.17
    p: 0.87
  expected:
  - quantity: mean distance between BFd and peak 2
    value: 1.74
    tolerance: 0.07
    unit: octaves
  criterion: >-
    Absolute octave difference between BFd and peak 2 (P2) over all double-peaked ferret neurons, and
    an unpaired t-test between neurons with BFd below and above peak 2 (P4). Reproduced when the mean
    is within tolerance and p >= 0.05. Partially reproduced when p >= 0.05 but the mean does not
    match. Not reproduced when p < 0.05.
- id: fig4s3a-non-deconvolved-local-variance
  statement: >-
    Local BF variability is similar when computed from non-deconvolved fluorescence traces and from
    deconvolved traces.
  source: Results, Frequency response organization at the global scale, paragraph 6; Figure 4 figure supplement 3A
  quote: >-
    The local BF variability was similar when computed from non-deconvolved ( Figure 4—figure
    supplement 3A ) and deconvolved traces ( Figure 2C )
  depends_on:
  - fig2c-local-variance-by-class
  criterion: >-
    The analysis of fig2c-local-variance-by-class on non-deconvolved dF/F0 traces, with the P3 reading
    adopted there. The paper gives no test and no number. "Similar" is judged by the finding of
    Figure 2C it is compared with. Reproduced when both t-tests of Figure 2C, single-peaked against
    double-peaked and against complex, give p < 0.05 with single-peaked neurons lower. Partially
    reproduced when one does. The class means of the two trace types are listed side by side.
    Whether neurons were selected and classified again on the non-deconvolved traces is open; the
    readings are (a) again on those traces ("we repeated our analyses"), (b) kept from the deconvolved
    traces.
- id: fig4s3b-non-deconvolved-response-strength
  statement: >-
    In non-deconvolved traces too, the calcium transient at BF is larger in single-peaked neurons than
    in double-peaked and complex neurons.
  source: Results, Frequency response organization at the global scale, paragraph 6; Figure 4 figure supplement 3B
  quote: >-
    the average amplitude of the calcium transient at BF was significantly higher in single-peaked
    neurons compared to double-peaked (t-test: t = 3.59, p=3.5×10 −4 ) and complex neurons (t = 5.10,
    p=5.0×10 −7 )
  statistics:
  - about: single-peaked against double-peaked neurons
    test: t-test
    statistic: t = 3.59
    p: 3.5e-4
  - about: single-peaked against complex neurons
    test: t-test
    statistic: t = 5.10
    p: 5.0e-7
  criterion: >-
    Trial-averaged response at BF from non-deconvolved traces (figure supplement legend), t-tests as
    in P4. Reproduced when both give p < 0.05 with single-peaked neurons higher; partially reproduced
    when one does. Open details and their readings: the amplitude is the mean of the trace over the
    response window of P1 or its peak in that window; it is taken at BF averaged over levels or at the
    best frequency and level combination (as Figure 2D); neurons are selected and classified on the
    non-deconvolved or on the deconvolved traces. The outcome is the one all readings give.
- id: fig4s3c-non-deconvolved-fano
  statement: >-
    In non-deconvolved traces, the Fano Factor at BF does not differ between single-peaked neurons and
    double-peaked or complex neurons.
  source: Results, Frequency response organization at the global scale, paragraph 6; Figure 4 figure supplement 3C
  quote: >-
    the Fano Factor calculated at BF from the non-deconvolved traces did not significantly differ
    between the three FRA classes (single- and double-peaked: t = 0.25, p=0.80; single-peaked and
    complex: t = 1.030, p=0.30
  statistics:
  - about: single-peaked against double-peaked neurons
    test: t-test
    statistic: t = 0.25
    p: 0.80
  - about: single-peaked against complex neurons
    test: t-test
    statistic: t = 1.030
    p: 0.30
  depends_on:
  - fig4s3b-non-deconvolved-response-strength
  criterion: >-
    A claim of absence. Fano Factor as in fig2e-fano-factor-equal, on non-deconvolved traces, t-tests
    as in P4, with the neurons and amplitude adopted for fig4s3b-non-deconvolved-response-strength.
    Reproduced when both give p >= 0.05, not reproduced when either gives p < 0.05.
- id: fig4s3de-non-deconvolved-global
  statement: >-
    Global tonotopy is evident in non-deconvolved traces, and BF variability along the tonotopic axis
    is similar in the deconvolved and non-deconvolved data.
  source: Results, Frequency response organization at the global scale, paragraph 6; Figure 4 figure supplement 3D and 3E
  quote: >-
    At the global scale, the tonotopic organization was evident when BF was calculated from
    non-deconvolved traces ... and BF variability along the tonotopic axis was similar in the
    deconvolved and non-deconvolved datasets (two-way ANOVA: F = 1.24, p=0.27
  statistics:
  - about: deconvolved against non-deconvolved data
    test: two-way ANOVA
    statistic: F = 1.24
    p: 0.27
  depends_on:
  - fig4c-complex-most-variable
  criterion: >-
    Distance of each BF from its fit in octaves (P7), computed from both trace types. The factors of
    the two-way ANOVA are not named; trace type and FRA type, the two that Figure 4 figure supplement
    3E shows, are taken, and the effect read is that of trace type. A claim of absence, judged on that
    test. Reproduced when its effect of trace type has p >= 0.05 and the BFs of single-peaked neurons
    from non-deconvolved traces correlate with position (P7) at p < 0.05, high frequencies dorsal. Not
    reproduced when the trace effect has p < 0.05. The t-tests per FRA type that the legend reports
    as not significant are shown too. Whether peak 2 is a fourth FRA type, as in panel D, is open;
    both are run.
- id: fig4s4a-neuropil-shifts-bf
  statement: >-
    Leaving the neuropil signal in changes the BF of single-peaked neurons (0.48 octaves) less than
    BFd (0.76), peak 2 (1.42) or the BF of complex neurons (1.08).
  source: Methods, Analysing the effects of neuropil contamination, paragraph 2; Figure 4 figure supplement 4A
  quote: >-
    Adding the neuropil signal caused a smaller change in the BF of single-peaked neurons (BF s ; 0.48
    ± 0.05 octaves; mean ± SEM) than the BF of double-peaked neurons (BF d ; 0.76 ± 0.07 octaves;
    t-test: t = 3.36, p = 8.4×10 −4 ), peak 2 of double-peaked neurons (1.42 ± 0.09 octaves; t = 9.97,
    p = 2.3×10 −21 ), or the BF of complex neurons (BF c ; 1.08 ± 0.11 octaves; t = 5.94, p = 6.2×10
    −9 )
  statistics:
  - about: BFs against BFd
    test: t-test
    statistic: t = 3.36
    p: 8.4e-4
  - about: BFs against peak 2
    test: t-test
    statistic: t = 9.97
    p: 2.3e-21
  - about: BFs against BFc
    test: t-test
    statistic: t = 5.94
    p: 6.2e-9
  expected:
  - quantity: mean change of BF, single-peaked
    value: 0.48
    tolerance: 0.05
    unit: octaves
  - quantity: mean change of BFd, double-peaked
    value: 0.76
    tolerance: 0.07
    unit: octaves
  - quantity: mean change of peak 2
    value: 1.42
    tolerance: 0.09
    unit: octaves
  - quantity: mean change of BF, complex
    value: 1.08
    tolerance: 0.11
    unit: octaves
  criterion: >-
    Per neuron, the absolute octave difference between its BF with and without neuropil subtraction,
    for neurons frequency sensitive both ways (Methods, same paragraph); t-tests as in P4. The class
    of a neuron is that of the corrected data or of the uncorrected data; the paper does not say
    which, and both are run (for peak 2, the neuron must be double-peaked both ways to have the
    value). Reproduced when, under one reading, the three tests give p < 0.05 with single-peaked
    neurons lowest and the four means are within tolerance; partially reproduced when the tests hold
    and the means do not match. See P9 for the subtraction weight.
- id: fig4s4b-neuropil-local-variance-trend
  statement: >-
    Subtracting the neuropil tends to raise the local BF variance of double-peaked and complex
    neurons, but the difference is not significant.
  source: Methods, Analysing the effects of neuropil contamination, paragraph 2; Figure 4 figure supplement 4B
  quote: >-
    There was a trend for the local variance in BF within an imaging field to be higher for
    double-peaked and complex neurons when the neuropil was subtracted, but these trends were not
    statistically significant
  depends_on:
  - fig4s4a-neuropil-shifts-bf
  criterion: >-
    A claim of absence, judged on the paper's test, a t-test between the local BF variances with and
    without neuropil correction (figure supplement legend), separately for BFd and the BF of complex
    neurons. The reference is the median BF of all frequency-sensitive neurons in the field (same
    legend). Reproduced when both tests give p >= 0.05; not reproduced when either gives p < 0.05.
    Whether the mean is higher with correction, the trend, is reported and does not decide. The
    legend does not say paired or unpaired; it speaks of a test between two distributions, so
    unpaired (P4) is used and the paired test shown as a variant.
- id: fig4s4d-neuropil-orders-peak2
  statement: >-
    Without neuropil correction, the second peak of double-peaked neurons appears tonotopically
    organized, unlike in the corrected data.
  source: Results, Frequency response organization at the global scale, paragraph 7; Figure 4 figure supplement 4D3
  quote: >-
    we found that neuropil signal introduced the appearance of a tonotopic order to an otherwise
    spatially disorganized signal – namely, the second peaks of double-peaked neurons
  depends_on:
  - fig4c3-peak2-not-ordered
  - fig4s4a-neuropil-shifts-bf
  criterion: >-
    Pearson's correlation of peak 2 with position (P7) in data without neuropil correction, for the
    neurons of fig4s4a-neuropil-shifts-bf. Its r and p are printed only in the figure. Reproduced
    when p < 0.05 with peak 2 rising toward the dorsal tip and the corrected data show p >= 0.05
    (fig4c3-peak2-not-ordered). Partially reproduced when p < 0.05 in both.
- id: fig4s4cd-neuropil-global-tonotopy
  statement: >-
    Without neuropil correction, single-peaked, double-peaked and complex neurons are still
    tonotopically organized at the global scale.
  source: Methods, Analysing the effects of neuropil contamination, paragraph 2; Figure 4 figure supplement 4C and 4D
  quote: >-
    When the BFs of ‘neuropil contaminated’ neurons were mapped onto the common template of A1,
    tonotopic organization was observed for single-peaked, double-peaked and complex cells
  depends_on:
  - fig4s4a-neuropil-shifts-bf
  criterion: >-
    Pearson's correlation of BF with position (P7) per class in uncorrected data. Reproduced when all
    three give p < 0.05 with BF rising toward the dorsal tip; partially reproduced when two do.
- id: fig5c-class-proportions
  statement: >-
    Among frequency-sensitive neurons, mice have more single-peaked neurons than ferrets (60.54%
    against 42.71%), and fewer double-peaked (26.23% against 31.75%) and complex neurons (13.23%
    against 24.96%).
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 3; Figure 5C
  quote: >-
    a higher percentage of frequency-sensitive neurons in the mouse (60.54%) showed ‘simpler’ frequency
    receptive fields with a single peak at BF than in the ferret (42.71%; Likelihood Ratio Test: χ 2 =
    48.96, p=2.6×10 −12 ). Conversely, ferrets had more double-peaked (31.75% vs 26.23%; χ 2 = 5.67,
    p=0.017) and complex FRAs (24.96% vs. 13.23%; χ 2 = 34.83, p=3.6×10 −9 ) than mice
  statistics:
  - about: single-peaked proportion, mouse against ferret
    test: Likelihood Ratio Test
    statistic: chi2 = 48.96
    p: 2.6e-12
  - about: double-peaked proportion, mouse against ferret
    test: Likelihood Ratio Test
    statistic: chi2 = 5.67
    p: 0.017
  - about: complex proportion, mouse against ferret
    test: Likelihood Ratio Test
    statistic: chi2 = 34.83
    p: 3.6e-9
  depends_on:
  - ferret-frequency-sensitive-fraction
  - mouse-frequency-sensitive-fraction
  expected:
  - quantity: single-peaked, mouse
    value: 60.54
    tolerance: 6.054
    unit: '%'
  - quantity: single-peaked, ferret
    value: 42.71
    tolerance: 4.271
    unit: '%'
  - quantity: double-peaked, mouse
    value: 26.23
    tolerance: 2.623
    unit: '%'
  - quantity: double-peaked, ferret
    value: 31.75
    tolerance: 3.175
    unit: '%'
  - quantity: complex, mouse
    value: 13.23
    tolerance: 1.323
    unit: '%'
  - quantity: complex, ferret
    value: 24.96
    tolerance: 2.496
    unit: '%'
  criterion: >-
    Class (P2) of all frequency-sensitive neurons per species, percentages of all sensitive neurons,
    tests as in P5. Reproduced when the six percentages are within tolerance and the three tests give
    p < 0.05 in the stated directions. Partially reproduced when the single-peaked and complex
    results hold but a percentage or the double-peaked test does not. P6 gives the counts.
- id: fig5s1c-mouse-complex-weaker
  statement: >-
    In mice, single-peaked and double-peaked neurons respond more strongly at BF than complex neurons,
    and do not differ from each other.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 3; Figure 5 figure supplement 1C
  quote: >-
    Single-peaked and double-peaked neurons in mice responded more strongly at BF than complex neurons
    (single- and double-peaked: t = −0.73, p=0.46; single-peaked and complex: t = 3.20, p=0.0010;
    double-peaked and complex: t = 3.43, p=1.9×10 −4
  statistics:
  - about: single-peaked against double-peaked neurons
    test: t-test
    statistic: t = -0.73
    p: 0.46
  - about: single-peaked against complex neurons
    test: t-test
    statistic: t = 3.20
    p: 0.0010
  - about: double-peaked against complex neurons
    test: t-test
    statistic: t = 3.43
    p: 1.9e-4
  criterion: >-
    Trial-averaged response at BF and best level from deconvolved traces (figure supplement legend),
    all frequency-sensitive mouse neurons, t-tests as in P4. Reproduced when both comparisons with
    complex neurons give p < 0.05 with complex weaker and single against double gives p >= 0.05.
    Partially reproduced when one comparison with complex neurons holds, or both hold and single
    against double gives p < 0.05. The response averaged over levels at BF (Figure 2D legend) is
    shown as a variant.
- id: fig5s1d-mouse-complex-more-reliable
  statement: >-
    In mice, complex neurons respond more reliably from trial to trial than single-peaked neurons;
    single-peaked and double-peaked neurons do not differ.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 3; Figure 5 figure supplement 1D
  quote: >-
    trial-to-trial reliability in complex neurons was better than that of single-peaked neurons
    (single- and double-peaked: t = −0.99, p=0.32; single-peaked and complex: t = 2.37, p=0.018
  statistics:
  - about: single-peaked against double-peaked neurons
    test: t-test
    statistic: t = -0.99
    p: 0.32
  - about: single-peaked against complex neurons
    test: t-test
    statistic: t = 2.37
    p: 0.018
  criterion: >-
    Fano Factor (variance over mean across trials, Methods) at the best frequency and level
    combination (figure supplement legend), mouse neurons, t-tests as in P4. Better reliability is a
    lower Fano Factor. Reproduced when complex neurons are lower than single-peaked at p < 0.05 and
    single against double gives p >= 0.05; partially reproduced when only the first holds.
- id: fig5s2a-single-bandwidth-broader-in-mice
  statement: >-
    Single-peaked neurons are more broadly tuned in mice (0.91 octaves) than in ferrets (0.74 octaves).
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 4; Figure 5 figure supplement 2A
  quote: >-
    Neurons with single-peaked FRAs showed broader frequency tuning in mice (0.91 ± 0.03 octaves)
    compared to ferrets (0.74 ± 0.03 octaves; t-test: t = 3.66, p=2.7×10 −4 )
  statistics:
  - test: t-test
    statistic: t = 3.66
    p: 2.7e-4
  expected:
  - quantity: mean bandwidth of single-peaked neurons, mouse
    value: 0.91
    tolerance: 0.03
    unit: octaves
  - quantity: mean bandwidth of single-peaked neurons, ferret
    value: 0.74
    tolerance: 0.03
    unit: octaves
  criterion: >-
    Bandwidth is the continuous range of frequencies around BF with a response above 50% of the BF
    response in the frequency-response profile, in octaves (Methods, Calculating best frequency). How
    a range is measured on discrete tones is not stated. The readings are (a) the octaves between the
    lowest and highest tone above half maximum, zero when only BF is; (b) the number of such tones
    times the tone spacing; (c) the interpolated half-maximum crossings. The spacing is that of the
    tones presented, 0.25 octave in ferrets and near 0.28 in mice (the printed 0.6 octave does not fit
    18 tones from 1.9 to 50 kHz). t-test as in P4. Reproduced when, under one reading, p < 0.05 with
    mice broader and both means are within tolerance; partially reproduced when the test holds under
    every reading and the means do not match.
- id: fig5s2a-multipeaked-bandwidth-equal
  statement: >-
    Tuning bandwidth does not differ between mice and ferrets for double-peaked or complex neurons.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 4; Figure 5 figure supplement 2A
  quote: >-
    there were no significant species differences in tuning bandwidth for double-peaked (t = 0.76,
    p=0.44) or complex neurons (t = 0.72, p=0.47
  statistics:
  - about: double-peaked neurons, mouse against ferret
    test: t-test
    statistic: t = 0.76
    p: 0.44
  - about: complex neurons, mouse against ferret
    test: t-test
    statistic: t = 0.72
    p: 0.47
  depends_on:
  - fig5s2a-single-bandwidth-broader-in-mice
  criterion: >-
    A claim of absence, judged on the paper's t-tests (P4), with the bandwidth reading adopted for
    fig5s2a-single-bandwidth-broader-in-mice. Reproduced when both give p >= 0.05, not reproduced when
    either gives p < 0.05. The other bandwidth readings are shown.
- id: fig5s2bc-bandwidth-not-predictive
  statement: >-
    Broader tuning does not go with larger local BF deviations. In single-peaked neurons the two are
    uncorrelated in ferrets (r = 0.020) and weakly negatively correlated in mice (r = -0.11), and they
    are uncorrelated in double-peaked and complex neurons of both species.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 4; Figure 5 figure supplement 2B and 2C
  quote: >-
    larger bandwidths of single-peaked neurons were not associated with larger deviations in local BF in
    ferrets (Pearson’s correlation: r = 0.020, p=0.73; Figure 5—figure supplement 2B ), and were weakly
    correlated with smaller BF deviations in mice (r = −0.11, p=0.030; Figure 5—figure supplement 2C ).
    In both species, bandwidth and BF variability were not significantly correlated in either
    double-peaked or complex neurons (p>0.05)
  statistics:
  - about: single-peaked neurons, ferret
    test: Pearson's correlation
    statistic: r = 0.020
    p: 0.73
  - about: single-peaked neurons, mouse
    test: Pearson's correlation
    statistic: r = -0.11
    p: 0.030
  - about: double-peaked and complex neurons, each species
    test: Pearson's correlation
    p: 0.05
    p_relation: ">"
  depends_on:
  - fig5s2a-single-bandwidth-broader-in-mice
  criterion: >-
    Mainly a claim of absence. Pearson's correlation over neurons of bandwidth (reading adopted for
    fig5s2a-single-bandwidth-broader-in-mice) with the distance of BF from the median BF of the field
    (figure supplement legend; P3 for the reference group), per class and species. Reproduced when
    ferret single-peaked neurons and the four double-peaked and complex groups give p >= 0.05 and
    mouse single-peaked neurons give a negative r with p < 0.05. Partially reproduced when no group
    has a positive r with p < 0.05 but one of the listed outcomes fails. Not reproduced when
    single-peaked neurons of either species have a positive r with p < 0.05. The neurons used are
    not stated; the readings are all neurons of the class (n = 296 fits the ferret r and p) or those
    of the fields with three neurons of each class (P3).
- id: fig5d-mouse-complex-most-variable
  statement: >-
    In mice, BFs of complex neurons (4.14 oct/mm) vary more within a field than those of single-peaked
    (2.57) and double-peaked neurons (2.73).
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 5; Figure 5D
  quote: >-
    the BFs of neurons with complex FRAs (4.14 ± 0.38 oct/mm) were more variable than those of
    single-peaked (t = 4.33, p=2.0×10 −5 ) and double-peaked (t = 2.78, p=0.0060) neurons
  statistics:
  - about: complex against single-peaked neurons
    test: t-test (unpaired, supplement)
    statistic: t = 4.33
    p: 2.0e-5
    n: 76 complex and 202 single-peaked neurons (supplement)
  - about: complex against double-peaked neurons
    test: t-test
    statistic: t = 2.78
    p: 0.0060
    n: 76 complex and 87 double-peaked neurons (supplement)
  expected:
  - quantity: mean local BF variance, complex, mouse
    value: 4.14
    tolerance: 0.38
    unit: octaves per mm
  - quantity: mean local BF variance, single-peaked, mouse
    value: 2.57
    tolerance: 0.16
    unit: octaves per mm
  - quantity: mean local BF variance, double-peaked, mouse
    value: 2.73
    tolerance: 0.33
    unit: octaves per mm
  criterion: >-
    Local BF variance as in P3 over mouse fields with at least three neurons of each class (Results,
    same paragraph), tests as in P4, with the reading adopted for fig2c-local-variance-by-class where
    that one matched, otherwise each P3 reading. Reproduced when, under one reading, both tests give
    p < 0.05 with complex neurons higher and the three means are within tolerance. Partially
    reproduced when the tests hold and the means do not match, or only the test against single-peaked
    neurons holds.
- id: fig5d-mouse-single-double-equal
  statement: >-
    In mice, unlike ferrets, the local BF variability of double-peaked neurons is not significantly
    higher than that of single-peaked neurons.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 5; Figure 5D
  quote: >-
    Unlike in ferrets, the BF variability of double-peaked neurons (2.73 ± 0.33 oct/mm; mean ± SEM) was
    not significantly higher than that of single-peaked neurons (2.57 ± 0.16 oct/mm; t-test: t = 0.46,
    p=0.64) in mice
  statistics:
  - test: t-test (unpaired, supplement)
    statistic: t = 0.46
    p: 0.64
    n: 202 single-peaked and 87 double-peaked neurons (supplement)
  depends_on:
  - fig5d-mouse-complex-most-variable
  criterion: >-
    A claim of absence, judged on the paper's t-test (P4) under the P3 reading adopted for
    fig5d-mouse-complex-most-variable. Reproduced when p >= 0.05, not reproduced when p < 0.05 with
    double-peaked neurons higher.
- id: fig5d-mouse-peak2-variance-equal
  statement: >-
    In mice, the local BF variability of the two peaks of double-peaked neurons does not differ.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 5; Figure 5D
  quote: >-
    the BF variability of the two peaks of double-peaked neurons did not differ significantly (t = 1.15,
    p=0.25)
  statistics:
  - test: t-test (paired, supplement)
    statistic: t = 1.15
    p: 0.25
    n: 87 double-peaked neurons (supplement)
  depends_on:
  - fig5d-mouse-complex-most-variable
  criterion: >-
    A claim of absence, judged on the paper's paired t-test (supplement), as for
    fig2c-peak2-variance-comparable, on mouse neurons and with the same reference for peak 2.
    Reproduced when p >= 0.05, not reproduced when p < 0.05. The supplement's means are 2.737 for BFd
    and 3.194 for peak 2.
- id: fig5s3ad-variance-independent-of-count
  statement: >-
    The local BF variance of single-peaked neurons does not depend on how many of them a field holds,
    in ferrets and in mice.
  source: Figure 5 figure supplement 3A and 3D legend
  quote: >-
    The BF variance within an imaging field does not depend on the number of neurons in the field. ( A
    ) BF variance for single-peaked neurons in ferrets is plotted as a function of the number of these
    neurons within an imaging field, for all imaging fields containing at least three single-peaked,
    three double-peaked, and three complex neurons
  depends_on:
  - fig2c-local-variance-by-class
  - fig5d-mouse-complex-most-variable
  criterion: >-
    A claim of absence, judged on the paper's test, Pearson's correlation over fields between the
    number of single-peaked neurons and their BF variance (legend), in fields with at least three
    neurons of each class. Its r and p are printed only in the figure. A field's BF variance is the
    mean over its single-peaked neurons of the measure of P3, with the reading adopted for the claims
    depended on. Reproduced when p >= 0.05 in both species, partially reproduced when in one.
- id: fig5s3-equal-count-controls
  statement: >-
    The patterns of local BF variance across FRA classes in both species remain when every field
    contributes the same number of neurons per class and when results are bootstrapped over subgroups.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 5; Figure 5 figure supplement 3B, 3C, 3E and 3F
  quote: >-
    we repeated this analysis using the same number of neurons in each imaging field. Furthermore, we
    bootstrapped our results across different subgroups of neurons in each field. The same patterns of
    BF variance were found across single-peaked, double-peaked and complex cells in these control
    analyses
  depends_on:
  - fig2c-local-variance-by-class
  - fig5d-mouse-complex-most-variable
  - fig5d-mouse-single-double-equal
  criterion: >-
    For each eligible field and class, the BF variance (P3, reading adopted for the claims depended on)
    from only three neurons, for every possible combination of three (figure supplement legend), then
    averaged. Compared by t-tests (legend). What counts as one observation in the t-test is not
    stated; the readings are one per combination, or one per field after averaging its combinations.
    The pairs starred are only in the figure. "The same patterns" are those of Figures 2C and 5D. The
    direction decides, as one observation per combination makes any difference significant.
    Reproduced when, in ferrets, the mean is lower for single-peaked than for double-peaked and
    complex neurons and, in mice, highest for complex neurons, with p < 0.05 for complex against
    single-peaked neurons in both species under at least one reading of the t-test. Partially
    reproduced when this holds in one species. All pairs are reported under both readings.
- id: fig5s4a-all-neurons-class-proportions
  statement: >-
    When all imaged neurons are included, not only frequency-sensitive ones, complex FRAs are more
    common overall and mice still have more single-peaked neurons than ferrets.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 6; Figure 5 figure supplement 4A
  quote: >-
    The inclusion of more noisy neurons in this analysis predictably resulted in a larger proportion of
    complex FRAs overall. Importantly, mice again showed substantially more single-peaked neurons than
    ferrets
  statistics:
  - test: Likelihood Ratio Test
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig5c-class-proportions
  criterion: >-
    Classes (P2) of all imaged neurons per species, tests as in P5. Reproduced when the proportion of
    complex neurons is higher than among frequency-sensitive neurons in both species and the
    single-peaked proportion is higher in mice with p < 0.05. Partially reproduced when only the
    species difference holds. Whether neurons that are not frequency sensitive were also inspected by
    eye is not stated; if the dataset holds no final class for them, the automatic rule is used and
    the outcome rests on that.
- id: fig5s4bc-all-neurons-local
  statement: >-
    With all imaged neurons included, local BF scatter still increases with FRA complexity in ferrets
    and mice.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 6; Figure 5 figure supplement 4B and 4C
  quote: >-
    more scatter in the spatial distribution of BF was observed with increased FRA complexity at both
    local ( Figure 5—figure supplement 4B and C ) and global ( Figure 5—figure supplement 4D–G ) levels
    of tonotopic organization, as we found for frequency-sensitive neurons
  depends_on:
  - fig5s4a-all-neurons-class-proportions
  criterion: >-
    Local BF variance (P3, reading adopted for the claims of Figures 2C and 5D) over all imaged
    neurons, per class and species. The paper gives no number or test. Reproduced when the mean rises
    from single-peaked to double-peaked to complex neurons in both species; partially reproduced when
    complex neurons exceed single-peaked neurons in both but the order is not complete. The t-tests of
    Figures 2C and 5D (P4) are reported.
- id: fig5s4dg-all-neurons-global
  statement: >-
    With all imaged ferret neurons included, BF scatter around the global tonotopic gradient still
    increases with FRA complexity.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 6; Figure 5 figure supplement 4D to 4G
  quote: >-
    more scatter in the spatial distribution of BF was observed with increased FRA complexity at both
    local ( Figure 5—figure supplement 4B and C ) and global ( Figure 5—figure supplement 4D–G ) levels
    of tonotopic organization, as we found for frequency-sensitive neurons
  depends_on:
  - fig5s4a-all-neurons-class-proportions
  criterion: >-
    Mean distance in octaves of each BF from its class's fit (P7, fit reading adopted for
    fig4c-double-more-variable-than-single) over all imaged ferret neurons. The text prints no number.
    Reproduced when the mean rises from single-peaked to double-peaked to complex neurons; partially
    reproduced when complex neurons exceed single-peaked neurons but the order is not complete.
    Pearson's correlations of BF with position are reported per class.
- id: fig5e-mouse-single-more-variable-per-mm
  statement: >-
    Expressed in octaves per mm, BFs of single-peaked neurons are more locally variable in mice (2.18)
    than in ferrets (1.33).
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 7; Figure 5E
  quote: >-
    The BFs of single-peaked neurons were more variable within a millimetre of A1 in mice (2.18 ± 0.08
    octave/mm) than in ferrets (1.33 ± 0.09; t-test: t = 5.62, p=2.5×10 −8 )
  statistics:
  - test: t-test (unpaired, supplement)
    statistic: t = 5.62
    p: 2.5e-8
    n: 272 ferret and 709 mouse neurons (supplement)
  expected:
  - quantity: mean local BF variance, single-peaked, mouse
    value: 2.18
    tolerance: 0.08
    unit: octaves per mm
  - quantity: mean local BF variance, single-peaked, ferret
    value: 1.33
    tolerance: 0.09
    unit: octaves per mm
  criterion: >-
    Distance of each single-peaked neuron's BF from the median BF of the single-peaked neurons of its
    field (Figure 5E legend, which fixes the reference group and the center), in octaves per mm; the
    division by field side or diagonal, and whether the neuron itself is in the median, are open as in
    P3. The fields differ from those of Figures 2C and 5D, as the ns do (272 against 245 ferret
    neurons). The readings are fields with at least three neurons of each class (Methods), fields
    with at least three single-peaked neurons, or all fields. t-test as in P4. Reproduced when, under
    one combination, p < 0.05 with mice higher and both means are within tolerance; partially
    reproduced when the test holds and the means do not match. The printed n of 709 mouse neurons
    exceeds the 517 single-peaked neurons of the paper's own percentages, so other mouse neurons may
    have entered; the text gives no reading for that, and any sample that gives 709 is shown only as a
    variant.
- id: fig5f-class-effect-on-expected-range
  statement: >-
    The percentage of neurons with a BF in the range expected from the field's size and the species'
    tonotopic slope differs across FRA classes.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 8; Figure 5F
  quote: >-
    The resulting values varied across the three different FRA classes (two-way ANOVA: F = 8.41, p=4.3×10
    −4 )
  statistics:
  - test: two-way ANOVA, main effect of FRA class
    statistic: F = 8.41
    p: 4.3e-4
  criterion: >-
    Per field and class, the percentage of neurons whose BF lies in the expected range. The range is
    centered on the field's average BF and set by the tonotopic slope, 4.91 oct/mm in mice and 2.93
    oct/mm in ferrets, times the field's diameter (Results; Methods, Quantification of local BF
    variability). Fields have at least three neurons of each class (Methods). The test is a two-way
    ANOVA over fields with FRA class (three levels), species and their interaction (supplement).
    Reproduced when the class effect has p < 0.05. Open details and their readings ("the 5F
    readings"), all to be run: the center is the median BF of all sensitive neurons in the field
    (Results) or the average BF of the class (Methods); the range is slope times size wide in all, or
    slope times size to each side; the diameter is the field's side or its diagonal; with unequal
    numbers of fields, the ANOVA's sums of squares are type II or type III. The outcome is the one the
    readings give together; when they differ, protocol step 3 applies.
- id: fig5f-no-species-effect
  statement: >-
    Accounting for hearing range and A1 length, mice and ferrets have equivalent local heterogeneity.
    The percentage of neurons in the expected BF range shows no species effect and no interaction of
    class and species, and no species difference within any class.
  source: Results, Comparison of tonotopic organization in ferrets and mice, paragraph 8; Figure 5F
  quote: >-
    but not between species (F = 3.72, p=0.057), and there was no significant interaction between FRA
    class and species (F = 1.66, p=0.19). Furthermore, post hoc pairwise Tukey’s HSD tests found no
    significant differences between BF variability in mice and ferrets for single-peaked (p=0.97),
    double-peaked (p=0.12), or complex neurons (p=1.0)
  statistics:
  - about: main effect of species
    test: two-way ANOVA
    statistic: F = 3.72
    p: 0.057
  - about: interaction of FRA class and species
    test: two-way ANOVA
    statistic: F = 1.66
    p: 0.19
  - about: mice against ferrets, single-peaked
    test: Tukey's HSD
    p: 0.97
    corrected: Tukey's HSD
  - about: mice against ferrets, double-peaked
    test: Tukey's HSD
    p: 0.12
    corrected: Tukey's HSD
  - about: mice against ferrets, complex
    test: Tukey's HSD
    p: 1.0
    corrected: Tukey's HSD
  depends_on:
  - fig5f-class-effect-on-expected-range
  criterion: >-
    A claim of absence, judged on the two-way ANOVA of fig5f-class-effect-on-expected-range and Tukey's
    HSD over its six class by species groups, under the 5F reading adopted there. Reproduced when the
    species effect, the interaction and the three comparisons of the species within a class all give p
    >= 0.05; not reproduced when the species effect or any within-class comparison gives p < 0.05;
    partially reproduced when only the interaction does. The printed p of the species effect, 0.057, is
    close to the threshold, so the result under every 5F reading is shown, with the mean percentages
    per class and species.
- id: discussion-expected-range-percentages
  statement: >-
    In both species almost 90% of single-peaked neurons in a field, about 60% of double-peaked and only
    30% of complex neurons have a BF within the expected range.
  source: Discussion, Tonotopy is well preserved locally for neurons with simple, but not complex, frequency receptive fields, paragraph 1; Figure 5F
  quote: >-
    In both ferrets and mice, neurons with single-peaked FRAs were organized homogeneously, with almost
    90% of them in a given imaging field presenting BFs within the expected frequency range ...
    Double-peaked neurons were less ordered, with ~ 60% of their BFs within the expected range ... only
    30% of complex neurons in a given imaging field were within the expected BF range
  depends_on:
  - fig5f-class-effect-on-expected-range
  expected:
  - quantity: single-peaked neurons within the expected range
    value: 90
    tolerance: 9
    unit: '%'
  - quantity: double-peaked neurons within the expected range
    value: 60
    tolerance: 6
    unit: '%'
  - quantity: complex neurons within the expected range
    value: 30
    tolerance: 3
    unit: '%'
  criterion: >-
    The percentages of fig5f-class-effect-on-expected-range summarized over fields, by the median (the
    center line of the Figure 5F box plots) or the mean; the text names neither. The single-peaked value
    is stated for ferrets and mice; the text does not split the other two by species, so they are read
    over the fields of both species or in each. Reproduced when, under one 5F reading and one
    summary, the single-peaked value is within tolerance in each species and the other two are within
    tolerance over both species or in each. Partially reproduced when the values fall from
    single-peaked to double-peaked to complex but do not all match.
E
python3 tools/claims_check.py claims/gaucher-2020.yaml paper/10.7554-elife.53462.txt
grep -n "—\|–\|[Rr]ather" claims/gaucher-2020.yaml
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/gaucher-2020.yaml'));C=d['claims'];ids=[c['id'] for c in C]
print(len(C),len(set(ids)),*(sum(k in c for c in C) for k in('quote','statistics','expected','criterion')))
print([x for c in C for x in c.get('depends_on',[]) if x not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/gaucher-2020.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("1 legend, which gives GCaMP6f to ferret 3 and GCaMP6m to ferret 7, so an assignment of four\n    ferrets each that respects both.","1 legend, which gives GCaMP6f to ferret 3 and GCaMP6m to ferret 7, against the Methods, so the\n    reverse assignment, GCaMP6f in ferrets 1 to 4 and GCaMP6m in 5 to 8.")
r("an outcome that needs it is said to.","an outcome that needs it says so.")
r("# and 7.\n#\n# Tol","# and 7; in mice, t = 3.43 for double-peaked against complex neurons does not give the printed\n# p = 1.9e-4 (two-sided it is near 7e-4 with 224 and 113 neurons).\n#\n# Tol")
open(p,'w').write(s)
E
python3 tools/claims_check.py claims/gaucher-2020.yaml paper/10.7554-elife.53462.txt; grep -n "5.0×10 −7\|2.0×10 −5" paper/*.txt | cut -c1-40; grep -o "p=5.0×10 −7\|p=2.0×10 −5" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gaucher-2020.yaml` with 53 claims. All 53 have a verified quote and a criterion, 37 have statistics and 22 have expected values.

The file fits the schema. The checker still exits with 2 "value not found" flags. Both are false alarms I confirmed by reading: the paper prints `5.0×10 −7` and `2.0×10 −5`, and the checker does not match the trailing zero.

**Text read**
- **Main text:** the version of record (PMC7269667), with Methods, Table 1 and all figure supplement legends. There was no PDF, so I saw no figures.
- **Supplement:** the paper's supplementary statistics file was not under `paper/`. I fetched it from eLife; its URL and sha256 are in the opening comment. It supplied the ns, showed which t-tests are paired, and gave means for Figures 2D and 4C.
- **Code:** not read. The Matlab scripts are only inside the Dryad deposit, whose files I was told not to open. They may settle several of the open points below.
- **Dataset exposure:** a metadata search printed some of the deposit's file names and sizes from `targets/dryad.json`. I opened no data file.

**Details left open, with the readings named in the file**
- **Local BF (best frequency) variance:**
  - reference group: same class or all sensitive neurons
  - the neuron itself: included or left out
  - center: median or mean
  - unit: octaves or octaves per mm, divided by field side or diagonal
- **Expected BF range (Figure 5F):**
  - center: field median or class average
  - width: total or to each side
  - field size: side or diagonal
  - ANOVA: type II or III sums of squares (the species effect is p = 0.057, so this could matter)
- **Signal and noise correlations:** which fields, pairs counted once or twice, and which distance.
- **Global gradient:** BF in Hz or octaves, the loss used for the fit, and the axis direction (the printed signs of r conflict).
- **Response strength:** at the best frequency and level, or averaged over levels.
- **Bandwidth:** three ways to measure it on discrete tones.
- **Figure 5E:** which fields enter.
- **Smaller points:** the GCaMP6m/6f ferret assignment, the reference for peak 2, neuron selection on non-deconvolved traces, class labels in the neuropil comparison, the unit of observation in the equal-count control, and the neuropil weight.

**Inconsistencies in the paper, recorded as printed**
- 854 of 1964 is 43.48%, not 43.75%.
- The supplement uses 709 single-peaked mouse neurons in Figure 5E, but the paper's own percentages give only 517.
- Complex ferret neurons number 177 in one place and 173 in another.
- The printed mouse tone spacing (0.6 octave) does not fit 18 tones from 1.9 to 50 kHz.
- The supplement's Tukey differences for signal correlations do not match the printed means.
- The peak-difference correlation is called unordered at p = 0.046, so that claim is judged on the size of r.

**Missing from the paper's text**
- The number of microelectrode units and their class percentages (Figure 2F, Figure 2 supplement 4).
- The r and p values shown only in figures: Figure 3 supplement 1, Figure 4 supplement 4, and Figure 5 supplements 3 and 4.

The claims that needed these are judged on direction and significance.

## End of run

19 turns, 7 minutes, $2.27 at API prices, result: success.
