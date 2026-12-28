# laquitaine-2024-optimal · claims · run 51915515219

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml tools/claims_check.py; grep -rl 26363740 --include=* . --exclude-dir=.git | head
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; wc claims/fouke-2025.yaml; grep -rl 26363740 . --exclude-dir=.git | head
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

[... 110 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 260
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
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; ls -la paper; cat papers/match/figshare-26363740.yaml papers/datasets/laquitaine-2024-optimal.yaml; grep -n -B3 -A25 26363740 targets/figshare.json; grep -n -B5 -A20 26363740 papers/manifest.yaml; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-52290-w.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i 'supplement' docs/*.md | grep -v '^docs/protocol.md' | cut -c1-600 | head -60
```

```
docs/pilot-notes.md:262:author's reading, such as numbers that appear only in a supplementary
docs/pilot-notes.md:271:PDFs (the six abstract-only papers with their supplements where they have
docs/pilot-notes.md:295:the units the attempt used, as its supplement shows.
docs/pilot-notes.md:305:any supplement the results rest on. An author who cannot read it stops
docs/pilot-notes.md:314:Methods, legends, supplement or the paper's code, and the criterion says
docs/pilot-notes.md:346:with supplements where the results rest on them. Which papers it holds, and which are missing, is in
docs/pipeline.md:100:publication's text and supplement. An attempt whose claims were read from the
docs/pipeline.md:146:What a paper's attempt used that is not a dataset of the paper (code, supplementary files, another group's data,
docs/pipeline.md:155:  <doi as a file name>.txt      the full text: main text, Methods, supplement; cleaned
docs/pipeline.md:157:  <doi as a file name>.supp.pdf a supplement PDF, in Git LFS
docs/pipeline.md:169:missing (the paper, a supplement), without any of the text. The dashboard reads
```

**Agent calls Bash**

```bash
grep -il 'supplement[a-z ]*\(was\|is\|were\|are\) not\|without the supplement\|supplement[^.]*not \(available\|stored\|read\|supplied\)' claims/*.yaml | wc -l; grep -i -h -A2 'supplement[^.]*\bnot\b' claims/*.yaml | grep '^#' | cut -c1-300 | head -60; grep -n -i supplement .github/workflows/papers.yml tools/paper*.py | cut -c1-300 | head -50
```

```
77
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# (paper/10.1371-journal.pbio.2006732.supp-pbio.2006732.s037.xlsx, the numbers behind S2, S7, S8,
# S14B and S14C, S22 and S23 Figs, per fly) was supplied and read at the check. No PDF was
# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
# paper/ beyond their titles, so their legends and panels were not read. The claims that rest
# on them use the sentences of the main text that describe them. The PDF could not be rendered
# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
# used. The flattened text drops the equations and the Data Availability statement, so both were read
# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
# name have no claim.
#
# printed in the text or a legend. The online supplement (Supplemental Figures S1 to S10) was not
# supplied and was not read. The main findings rest on the main-text Figures 2 to 9 and their
# legends; the supplement holds example traces (S2 to S10) and the "silence probe" analysis (S1),
# only supplementary file is the transparent reporting form, which was not read. The paper links no
# analysis code ("custom-written scripts in MATLAB"), so no code was read.
#
# of the Supplemental Methods) and a PDF manual that could not be read here (no PDF renderer).
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o -n -E '.{160}(Fig\. S ?[0-9]+|Table S ?[0-9]+|Fig\. S [0-9]+[A-F–]*).{120}' paper/*.txt | cut -c1-420 | sort -u | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && for u in "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-52290-w/MediaObjects/41467_2024_52290_MOESM1_ESM.pdf" ; do curl -sSL -m 120 -o s1.pdf -w '%{http_code} %{size_download} %{content_type}\n' "$u"; done; curl -sSL -m 180 -o pmc.zip -w '%{http_code} %{size_download} %{content_type}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11380695/supplementaryFiles"; ls -la; which pdftotext pdftoppm; python -c "import fitz" ; python -c "import pypdf"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/supp && unzip -l pmc.zip; mkdir -p x && unzip -oq pmc.zip -d x; which mutool gs qpdf pdftotext; ls ~/.local/bin 2>/dev/null; python -c "import sys;print(sys.version)"; pip --version
```

```
Archive:  pmc.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    93938  2026-12-26 07:38   41467_2024_52290_Fig1_HTML.jpg
     5630  2026-12-26 07:38   41467_2024_52290_Fig3_HTML.gif
     4007  2026-12-26 07:38   41467_2024_52290_Fig4_HTML.gif
  1896650  2026-12-26 07:40   41467_2024_52290_MOESM1_ESM.pdf
     5224  2026-12-26 07:40   41467_2024_52290_Fig2_HTML.gif
   196869  2026-12-26 07:40   41467_2024_52290_Fig3_HTML.jpg
   145846  2026-12-26 07:40   41467_2024_52290_Fig4_HTML.jpg
     6802  2026-12-26 07:40   41467_2024_52290_Fig1_HTML.gif
  2305582  2026-12-26 07:40   41467_2024_52290_MOESM2_ESM.pdf
  5703676  2026-12-26 07:40   41467_2024_52290_MOESM3_ESM.pdf
      797  2026-12-26 07:40   41467_2024_52290_Article_Equ1.gif
   224023  2026-12-26 07:40   41467_2024_52290_Fig2_HTML.jpg
      836  2026-12-26 07:40   41467_2024_52290_Article_Equ2.gif
---------                     -------
 10589880                     13 files
3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0]
pip 26.3.1 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
[... 1 more lines not kept]
```

**Agent**

Got the supplement from Europe PMC. I need a PDF reader to use it.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 50 pip install -q --target $TMPDIR/pylib pymupdf 2>&1 | tail -3; cat > $TMPDIR/ext.py <<'E'
import sys; sys.path.insert(0, sys.argv[1])
import fitz
for f in sys.argv[2:]:
    d=fitz.open(f); print(f,len(d))
    open(f+'.txt','w').write("\n".join(f"[[p{i+1}]]\n"+p.get_text() for i,p in enumerate(d)))
E
python -I ext.py $TMPDIR/pylib supp/x/*MOESM*.pdf; wc supp/x/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "docs/pipeline.md",
 "offset": 90,
 "limit": 90
}
```

```
/tmp/claude-1001/pylib/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
supp/x/41467_2024_52290_MOESM1_ESM.pdf 16
supp/x/41467_2024_52290_MOESM2_ESM.pdf 52
supp/x/41467_2024_52290_MOESM3_ESM.pdf 8
   498   2587  17966 supp/x/41467_2024_52290_MOESM1_ESM.pdf.txt
  1758  22862 151333 supp/x/41467_2024_52290_MOESM2_ESM.pdf.txt
    15      8     63 supp/x/41467_2024_52290_MOESM3_ESM.pdf.txt
  2271  25457 169362 total
Shell cwd was reset to
```

```
90	schema (`tools/runner/merge_claims.sh`), ahead of the
91	attempt: a checkpoint that fixes the claims, and their methods, in the record
92	before any analysis of the data is merged. The Pipeline page shows them as
93	done from then on. The attempt goes on in its branch; when it is merged, git
94	drops the claims change `main` already has. A deprecated attempt is not held
95	to the claims file that replaces its own.
96	
97	When a dataset's paper is a preprint that has since been published in a journal,
98	the publication replaces it: `papers/triage.yaml` lists the preprint under
99	`not_papers` and the publication under `papers`, and the paper store holds the
100	publication's text and supplement. An attempt whose claims were read from the
101	preprint is deprecated, and its claims file is removed. The runner takes a
102	dataset whose latest attempt is deprecated as it takes one with no attempt, and
103	reads its claims again before the new attempt.
104	
105	## Access
106	
107	The papers are kept in a private repository, `encorescience/registry-papers`.
108	Only jobs that declare the GitHub environment `papers` can read it: the
109	environment holds a read-only deploy key for it and may be used only by
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp/x; cat *MOESM1*.txt; cd - >/dev/null
```

```
[[p1]]
1 
Supplementary Information 
 
 
 
 
Optimal level of human intracranial theta activity for behavioral switching in the subthalamo-
medio-prefrontal circuit 
 
 
 
Maëva Laquitaine1, Mircea Polosan2, Philippe Kahane2, Stephan Chabardes2, Jérôme Yelnik3, Sara Fernandez-Vidal3, 
Philippe Domenech*,3-5, Julien Bastin*1,5 
 
 
 
 
 
 
[... 478 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp/x; grep -n -i -E 'permutation|onset latenc|half|time window|window|DIC|burst|zscor|z-scor|outlier|github|code|simulat|exclu|baseline|mixed|bins|decile|peak' *MOESM2*.txt | cut -c1-330 | head -150; cd - >/dev/null
```

```
5:the original author(s) and the source, provide a link to the Creative Commons license, and indicate if 
9:article’s Creative Commons license, unless indicated otherwise in a credit line to the material. If material is 
45:6) Considering recent trends in such research, it is highly recommended that the data and code 
94:detailed on p.4 (line 115): “To encourage speeded decisions, the response time window was 
105:can only surmise: Was the increased theta activation indicative of the brain's engagement with 
129:important to perform some form of model validation - e.g., posterior predictive checks to 
170:deep brain stimulation, and medication in parkinsonism. science, 318(5854), 1309-1312.
184:though not mutually exclusive, concepts. Brain and cognition, 46(1-2), 153-157.
251:Color Code: Black: reviewers’ comments; Blue: authors’ responses; Green: new sections/updates in the 
273:For example, DBS (Medtronic) and S-EEG (Dixi Medical) electrodes are both platinum/iridium macroelectrodes, 
275:same type of amplification system and filters. It is also noteworthy that this comment is self-contradictory, as it is 
286:separately; these key results being confirmed by linear-mixed effect models).  
335:0.419±0.03s; STN: -0.234±0.08s; t(20)= -2.57, p=0.018, see Fig. S6). Moreover, the theta increase peaked 
336:significantly later in the STN than in the dmPFC (peak latencies in dmPFC: +0.199±0.074s vs. +0.575±0.052s in 
348:comparison we report pertains to the latencies of theta activity, with earlier onset/peak observed in the dmPFC 
378:response, thus lying out of our temporal window of interest (in this study, we focused on the exploration of the 
394:neural activity time locked on rule (left panels) or on response (right panels). Warm (cold) colors indicate 
399:pairs). Bold traces indicate average activity and shaded areas correspond to SEM across contacts. The black 
400:horizontal bar at the bottom indicates time points for which the statistical contrast between inco
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/img.py <<'E'
import sys; sys.path.insert(0, sys.argv[1])
import pymupdf
d=pymupdf.open(sys.argv[2])
for i in range(1,16): d[i].get_pixmap(dpi=80).save(f"{sys.argv[3]}/p{i+1}.png")
E
mkdir -p $TMPDIR/img; python -I $TMPDIR/ext.py x 2>/dev/null; python -I $TMPDIR/img.py $TMPDIR/pylib $TMPDIR/supp/x/41467_2024_52290_MOESM1_ESM.pdf $TMPDIR/img; echo $TMPDIR; ls $TMPDIR/img
```

```
/tmp/claude-1001
p10.png
p11.png
p12.png
p13.png
p14.png
p15.png
p16.png
p2.png
p3.png
p4.png
p5.png
p6.png
p7.png
p8.png
p9.png
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp/x; f=41467_2024_52290_MOESM2_ESM.pdf.txt; for r in 484,492 795,812 990,1000 1048,1066 1284,1303 1500,1512 1520,1530 1568,1612 1655,1690; do echo "== $r"; sed -n ${r}p $f; done; cd - >/dev/null
```

```
== 484,492
local field potential studies. 
6)
Considering recent trends in such research, it is highly recommended that the data and code be 
made available publicly after publication of results. 
Of course. This is also in line with the journal’s policy: data and codes will be available on github and 
openneuro.org, respectively. 

[[p16]]
9 
== 795,812
patients and a third group of four rare OCD patients since for all three groups we report (1) an increased RT for 
correct switch trials, (2) an increased error rate during behavioral switches and (3) a decrease of error RT during 
switch trials compared to correct non switch trials. We also show that these results could even be seen within each 
individual participant across trials. Such a high reproducibility of behavioral results within the subjects is 
above the standard of the literature. Furthermore, the RT differences between epileptic and OCD subjects were 
somehow controlled by (i) using latencies relative to the motor response (to partly control RT differences between 
cohorts) and it is also important to note that theta peak latency at which it maximally dissociated correct switch 
and non-switch trials is actually principally related to the switch cost RT (which were highly similar across 
cohorts). Another reassuring point was to observe that the neural HDDM analyses which uses as input theta 
[... 171 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/41467_2024_52290_Fig1_HTML.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/41467_2024_52290_Fig2_HTML.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/41467_2024_52290_Fig3_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/x/41467_2024_52290_Fig4_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p13.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
grep -rn 'claims_check' .github tools --include=*.yml --include=*.sh --include=*.py | cut -c1-250; python - <<'E'
try:
    from scipy.stats import t
    for a,d in [(8.09,6),(9.14,6),(-3.07,6),(-4.6,13),(-5.23,8),(-2.5,21),(4.96,13),(2.16,13),(2.27,26),(-5.37,7),(2.15,7),(-2.57,20),(-3.54,20),(-5.67,13),(-4.24,7),(-6.19,13),(3.32,7),(-5.66,7),(-5.66,8),(-5.23,7)]: print(a,d,2*t.sf(abs(a),d))
except ImportError as e: print(e)
E
```

```
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
tools/entry.py:260:        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
tools/entry.py:322:        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
tools/claims_check.py:3:    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
No module named 'scipy'
```

**Agent calls Bash**

```bash
ls claims/*.yaml | wc -l; head -60 claims/alasfour-2024.yaml; grep -n -A12 'supplement' .github/workflows/papers.yml | head -40; git log --oneline | head -3; git status --short | head
```

```
576
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
# on dandiset 000055 (AJILE12).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11169785), in
# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
# could not be read; every claim rests on the text and the legends. Values shown only in the
# figures (per-feature accuracies, confidence intervals, the finite chance level, the
# per-participant matrices and curves) are not known here.
#
# Code read. None. The paper links no analysis code and names no software or toolbox.
#
# Data the paper used. Five of the twelve AJILE12 participants (Peterson et al., 2022), 2 male
# and 3 female, numbered 1, 2, 4, 5 and 8 in Table 1, chosen as those with at least 1 h of the
# behaviours of interest, in epilepsy monitoring with ECoG placed for clinical needs.
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
from math import gamma,sqrt,pi
def p(t,d):
    c=gamma((d+1)/2)/(sqrt(d*pi)*gamma(d/2)); n=200000; t=abs(t); h=t/n
    f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    return 1-2*h*(sum(f(i*h) for i in range(1,n))+(f(0)+f(t))/2)
for a,d in [(8.09,6),(9.14,6),(-3.07,6),(-4.6,13),(-5.23,8),(-2.5,21),(4.96,13),(2.16,13),(2.27,26),(-5.37,7),(2.15,7),(-2.57,20),(-3.54,20),(-5.67,13),(-4.24,7),(-6.19,13),(3.32,7),(-5.66,7),(-5.66,8),(3.32,8)]: print(a,d,'%.3g'%p(a,d))
E
cat > claims/laquitaine-2024-optimal.yaml <<'E'
# Claims for Laquitaine et al. (2024), Nat Commun, "Optimal level of human intracranial theta
# activity for behavioral switching in the subthalamo-medio-prefrontal circuit", whose data are
# in figshare 26363740.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11380695), in
# paper/10.1038-s41467-024-52290-w.txt, with its Methods and figure legends. That file has no
# supplement. The Supplementary Information (MOESM1, Figs. S1 to S17 and Tables S1 to S3), the
# Peer Review File (MOESM2) and the images of Figures 1 to 4 were fetched during this run from
# Europe PMC (PMC11380695, supplementaryFiles) and read; they are not under paper/. Every quote
# is from the main text. Where a claim or a method uses the supplement or the review file, it
# says so. Values "read by eye" come from the figure images. The Reporting Summary (MOESM3) gave
# no extractable text and was not read.
#
# Code read. None. "The custom codes used to generate the figures and statistics are available
# from the lead contact (JB) upon request" (Code availability).
#
# Dataset. Its title and archive entry only. The names of the first three files, two time-
# frequency tables for the STN and one for the dmPFC, were seen by accident in
# targets/figshare.json; no criterion uses them.
#
# Data the paper used.
# - OCD group, n = 4 (ocd-1 to ocd-4), DBS electrodes in both STN, 3 bipolar contact-pairs per
#   hemisphere, 24 STN contact-pairs in all, sampled at 2048 Hz.
# - Epileptic group, n = 3 (epi-1 to epi-3), sEEG, with 11, 9 and 13 dmPFC contact-pairs, 33 in
#   all, sampled at 512 Hz, nearest-neighbour bipolar montage. The same patients have 20 anterior
#   insula contact-pairs (Fig. S17).
# - Healthy controls (HC), n = 10, behavior only.
# - Task. Two colored squares (STIM), then after 500 ms the central square takes the color of the
#   rule (RULE), then a left or right button press (RESP), then feedback. The rule changes every 2
#   to 6 trials; a switch trial (sw) is the first with the new rule, all others are non-switch
#   (nsw). Measured per trial: patient, trial type, accuracy, RT from rule onset, response side,
#   number of preceding non-switch trials, and LFP power by contact, time and frequency, locked to
#   rule or to response.
# - Trials per patient (Table S3; switch hit, switch error, non-switch hit, non-switch error):
#   ocd-1 127, 65, 715, 67; ocd-2 96, 31, 567, 15; ocd-3 154, 33, 748, 22; ocd-4 121, 66, 719, 59;
#   epi-1 51, 47, 361, 35; epi-2 54, 41, 350, 31; epi-3 59, 23, 294, 27.
# - Task-responsive contact-pairs: 14 theta, 8 high-gamma and 13 beta in the dmPFC; 8 in the STN.
#   The degrees of freedom of the dmPFC mixed models (5455 and 1284) equal those of 7, 2 and 5
#   theta contact-pairs in epi-1, epi-2 and epi-3 with the Table S3 trials (this reader's
#   arithmetic, not stated by the paper).
#
# Methods shared by the criteria, which cite them as M1 to M7.
# M1 Trials. Trials with a response before rule onset, after more than 1 s, or with no response
#    are excluded (Methods, Behavioral analyses). All other non-switch trials count as nsw,
#    whatever their position, as the counts of Table S3 show.
# M2 Power. Epochs of -3000 to 3000 ms around rule onset. Multitaper power, 4-32 Hz with 6 cycles
#    and 3 tapers, 32-200 Hz with a 187.5 ms window and 4 to 31 tapers, in 20 ms steps, then
#    log-transformed. Theta is 5-10 Hz and high-gamma 60-200 Hz, averaged in dB and z-scored on
#    -1500 to -500 ms before rule onset (Methods, Intracranial EEG analyses); beta is 15-30 Hz
#    (Results; Fig. S3). OPEN: how the baseline mean and SD are formed. Readings: (a) from each
#    trial's own baseline; (b) from the baseline samples of all trials of the contact-pair pooled.
#    Power deposited already normalized is used as deposited.
# M3 Contact-pair T maps and cluster test. For each contact-pair, an unpaired t at each time (and
#    frequency) between the two trial types, then a test across contact-pairs, corrected at the
#    cluster level with 150 permutations within and 50000 between contact-pairs (Methods). The
#    review file (response to reviewer 3) adds that labels are shuffled across trials 150 times
#    per site, that points pass at 0.05, that the cluster statistic is the maximal sum of t over
#    contiguous points, and that the p-value is the proportion of null clusters above it. OPEN:
#    the group statistic. Readings: (a) a one-sample t-test across contact-pairs on their T-values,
#    as the printed sum(t(32)) and sum(t(23)) imply and as Fig. S17 states for the insula; (b) the
#    mean of the T-values, as the Methods say. OPEN: the domain of a band's cluster. Readings:
#    (i) the time-frequency map, 4-200 Hz, taking the part of a cluster inside the band; (ii) the
#    band-averaged time course. Permutation seeds cannot matter; any is a standard choice.
#    The printed windows and sums of t are compared and reported. They do not decide a claim,
#    since both depend on the open choices, unless the criterion says so.
# M4 Task-responsive contact-pairs. For each band, single-trial power averaged over the group
#    cluster of correct switch against correct non-switch, rule-locked (theta, dmPFC -150 to 560
#    ms, STN 0 to 1100 ms), then an unpaired t-test of switch against non-switch trials at
#    p < 0.05. All such pairs are kept in the dmPFC; in the STN the pair with the highest T of the
#    three in each hemisphere (Methods, Selection of task-responsive contact-pairs). OPEN: the
#    trials. Readings: (a) all switch and all non-switch trials ("independently from accuracy",
#    Results); (b) correct trials only, as in the cluster. OPEN: the high-gamma window, not
#    printed there. Readings: (a) the high-gamma cluster of the Results (dmPFC 98 to 625 ms; STN
#    -523 to 189 ms); (b) the same window as theta. A selection given in the dataset comes first.
# M5 Peak latency. Time of the maximum of a contact-pair's mean time course for a trial type,
#    response-locked, compared across contact-pairs (Results; Fig. 2c, 2e and 3c legends). OPEN:
#    the search interval. Readings: (a) the response-locked range the figures show, -1.5 to 1 s;
#    (b) the 95% interval of rule onset up to the end of the significant error-against-hit cluster
#    (dmPFC theta 522 ms, dmPFC high-gamma 366 ms, STN theta 390 ms after the response).
# M6 Neuro-psychometric regression. Per contact-pair, power is sorted into 10 bins, accuracy is
#    computed per bin for each trial type, accuracy is regressed on power in percentiles, and the
#    slopes are tested against zero by a two-tailed one-sample t-test across contact-pairs
#    (Methods). Power is averaged in the group-level significant cluster before the response
#    (Fig. S12 legend). OPEN: the bins. Readings: (a) deciles formed within each trial type
#    ("binned into deciles separately during switch and non-switch trials", Fig. 2d legend);
#    (b) deciles of all trials together, with accuracy then taken per trial type (Methods). OPEN:
#    the window. Readings: (a) the rule-locked windows of M4; (b) the part before the response of
#    the response-locked correct switch against correct non-switch cluster of that band. The
#    slopes are in arbitrary units (Fig. S12) and their scale is not given, so the printed slopes
#    are compared but do not decide.
# M7 HDDM. Hierarchical drift diffusion with the HDDM module, the upper boundary for hits and the
#    lower for errors, 150000 samples with the first 100000 discarded, models compared by DIC, and
#    conditions compared by the proportion of posterior samples on one side (Methods). Priors and
#    outlier handling are not stated; the module's defaults are a standard choice. In neural
#    models z ~ 1 + theta:C(condition), group-level posteriors only, with single-trial power
#    normalized per subject and per trial type. OPEN: the power window, "the significant increase
#    time window (Figs. 2c and 4c)", though Fig. 4c shows no time course. Readings: (a) the
#    rule-locked windows of M4; (b) the error-against-hit clusters of Fig. 2c and 3c. OPEN: how
#    several contact-pairs of a patient enter. Readings: (a) averaged per patient and trial;
#    (b) one copy of the trials per contact-pair.
#
# Oddities of the paper, kept as printed.
# - t(6) = 8.09 gives p = 1.9e-4 two-tailed, not 1.09e-4.
# - STN theta laterality, t(7) = 2.15, gives p = 0.069 two-tailed; the printed 0.03 is one-tailed.
# - The coupling comparison is called paired but has 26 degrees of freedom, as an unpaired test
#   of 14 against 14 has.
# - The dmPFC high-gamma peak test has t(8), so 9 contact-pairs, where the legend has 8.
# - The dmPFC beta cluster is given with t(23), where 33 contact-pairs give t(32).
# - STN theta peaks of -76 and +172 ms differ by 248 ms, but -219 ms is printed.
# - Sessions number "two to four" in the Results and "four to five" in the Methods.
schema_version: 2
paper: doi:10.1038/s41467-024-52290-w
claims:
- id: fig1b-interaction-rt
  statement: Across the 7 patients, mean reaction times show an interaction between trial type
    (switch, non-switch) and accuracy (hit, error).
  source: Results, Behavioral performance, paragraph 1; Figure 1b, right panels
  quote: we performed an analysis of variance (ANOVA) on mean reaction times (RTs), which
    demonstrated a significant interaction between trial type (switch vs. non-switch) and accuracy
    (hit vs. error)
  statistics:
  - test: repeated measures ANOVA, trial type by accuracy interaction
    statistic: F(1,24) = 15.12
    p: 6.98e-4
    n: 7 patients (4 OCD, 3 epileptic)
  criterion: >-
    Trials as M1. Mean RT per patient in the four cells. The paper names a repeated measures ANOVA
    but prints 24 error degrees of freedom, which a two-way ANOVA on the 28 cell means has and a
    repeated measures one (error df 6) has not. Readings: (a) two-way ANOVA with interaction on the
    28 means; (b) repeated measures ANOVA with patient as the repeated unit. Reproduced when the
    interaction has p < 0.05. F is compared with 15.12 under (a).
- id: fig1b-switch-cost-rt
  statement: Patients respond later on correct switch trials than on correct non-switch trials, by
    99 ms on average.
  source: Results, Behavioral performance, paragraph 1; Figure 1b, central and right panels
  quote: Post-hoc comparisons confirmed that RTs on correct trials were significantly longer on
    switch trials in comparison to non-switch trials (99 ± 11 ms
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(6) = 9.14
    p: 9.66e-5
    n: 7 patients
  expected:
    quantity: mean over patients of switch hit minus non-switch hit mean RT
    value: 99
    tolerance: 11
    unit: ms
  criterion: >-
    Trials as M1, mean RT per patient. Reproduced when the mean difference is within the paper's SEM
    of 99 ms and the paired two-tailed t-test across the 7 patients has p < 0.05 (Results).
- id: fig1b-error-rt
  statement: Patients respond faster on incorrect switch trials than on incorrect non-switch
    trials, by 86 ms on average.
  source: Results, Behavioral performance, paragraph 1; Figure 1b, right panels
  quote: RTs were also significantly faster during incorrect switch trials relative to incorrect
    non-switch trials
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(6) = -3.07
    p: 2.02e-2
    n: 7 patients
  expected:
    quantity: mean over patients of switch error minus non-switch error mean RT
    value: -86
    tolerance: 28
    unit: ms
  criterion: >-
    Trials as M1, mean RT per patient. Reproduced when the mean difference is within the paper's SEM
    of -86 ms and the paired two-tailed t-test across the 7 patients has p < 0.05 (Results).
- id: fig1b-switch-cost-errors
  statement: Patients make more errors on switch than on non-switch trials, by 26 percentage points
    on average.
  source: Results, Behavioral performance, paragraph 1; Figure 1b, left panels
  quote: patients also made significantly more errors on switch trials in comparison to non-switch
    trials (switch cost (error) = 26 ± 3%
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(6) = 8.09
    p: 1.09e-4
    n: 7 patients
  expected:
    quantity: mean over patients of switch minus non-switch error rate
    value: 26
    tolerance: 3
    unit: percentage points
  criterion: >-
    Trials as M1, error rate per patient. Reproduced when the mean difference is within the paper's
    SEM of 26 and the paired two-tailed t-test across the 7 patients has p < 0.05 (Results).
- id: fig1b-healthy-controls
  statement: Healthy controls show the same pattern as patients, with more errors on switch trials,
    slower correct switches and faster incorrect switches than on the matching non-switch trials.
  source: Figure 1b, bottom row and legend; Table S3, last row
  quote: patients (OCD and EPI; n = 7) and healthy controls made more errors on switch trials
  statistics:
  - about: error rate, switch against non-switch
    test: two-tailed paired t-test
    p: 5.73e-5
    n: 10 healthy controls
  - about: RT, switch hit against non-switch hit
    test: two-tailed paired t-test
    p: 7.61e-5
    n: 10 healthy controls
  - about: RT, switch error against non-switch error
    test: two-tailed paired t-test
    p: 2.29e-2
    n: 10 healthy controls
  expected:
  - quantity: HC mean RT, switch hit minus non-switch hit
    value: 84
    tolerance: 12
    unit: ms
  - quantity: HC mean hit rate, switch minus non-switch
    value: -26
    tolerance: 4
    unit: percentage points
  - quantity: HC mean RT, switch error minus non-switch error
    value: -60
    tolerance: 22
    unit: ms
  criterion: >-
    Trials as M1, one mean per control. The expected values and their SEM, used as tolerance, are
    from Table S3. Reproduced when the three differences are within tolerance and the three paired
    two-tailed t-tests across the 10 controls have p < 0.05; partially reproduced when one or two
    of the three do both.
- id: tables3-each-patient
  statement: The switch costs on RT and on hit rate, and the interaction of trial type and accuracy
    on RT, are present in each of the 7 patients taken alone.
  source: Results, Behavioral performance, paragraph 1; Table S3; Figures S1 and S2
  quote: we also found consistent findings from ANOVAs followed by post-hoc tests performed
    separately for each group and even for each patient within the group
  expected:
  - {quantity: ocd-1 RT switch cost on hits, value: 86, tolerance: 8.6, unit: ms}
  - {quantity: ocd-2 RT switch cost on hits, value: 131, tolerance: 13.1, unit: ms}
  - {quantity: ocd-3 RT switch cost on hits, value: 72, tolerance: 7.2, unit: ms}
  - {quantity: ocd-4 RT switch cost on hits, value: 143, tolerance: 14.3, unit: ms}
  - {quantity: epi-1 RT switch cost on hits, value: 70, tolerance: 7, unit: ms}
  - {quantity: epi-2 RT switch cost on hits, value: 84, tolerance: 8.4, unit: ms}
  - {quantity: epi-3 RT switch cost on hits, value: 106, tolerance: 10.6, unit: ms}
  - {quantity: ocd-1 hit rate switch cost, value: -25, tolerance: 2.5, unit: percentage points}
  - {quantity: ocd-2 hit rate switch cost, value: -22, tolerance: 2.2, unit: percentage points}
  - {quantity: ocd-3 hit rate switch cost, value: -15, tolerance: 1.5, unit: percentage points}
  - {quantity: ocd-4 hit rate switch cost, value: -28, tolerance: 2.8, unit: percentage points}
  - {quantity: epi-1 hit rate switch cost, value: -39, tolerance: 3.9, unit: percentage points}
  - {quantity: epi-2 hit rate switch cost, value: -35, tolerance: 3.5, unit: percentage points}
  - {quantity: epi-3 hit rate switch cost, value: -20, tolerance: 2, unit: percentage points}
  criterion: >-
    Values and tests from Table S3, across the trials of each patient (M1): the interaction in a
    two-way ANOVA of RT on trial type and accuracy (F from 6.5 to 68.2, p from 1.1E-02 to 4.9E-16),
    an unpaired two-tailed t-test of RT between switch and non-switch hits (T from 4.6 to 10.8, all
    p < 1E-05) and a chi-square test of hit rate between switch and non-switch trials (from 23 to
    103, all p < 1E-05). Reproduced when all three tests have p < 0.05 in all 7 patients and the
    costs are within tolerance; partially reproduced when the tests hold in all 7 but some costs are
    outside. The error RT difference (switch error minus non-switch error, -59, -204, -118, -86,
    2.48, -1.78 and -133 ms, significant in all but epi-1 and epi-2) is reported beside it. These
    p-values are in the supplement only, so they are given here and not under statistics.
- id: fig2a-dmpfc-theta-rule
  statement: In the dmPFC, theta power around rule onset is higher on correct switch than on correct
    non-switch trials (cluster from -156 to +664 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 1; Figure 2a, left
  quote: There was a significant increase in theta activity at rule onset when switching, both in the
    dmPFC (Sw/Hit vs NoSw/Hit, [-156 ms; +664 ms]
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(32)) = 232.7
    p: 1.33e-4
    corrected: family-wise error at the cluster level
    n: 33 dmPFC contact-pairs from 3 patients
  criterion: >-
    All 33 dmPFC contact-pairs, M1 to M3, rule-locked, correct switch against correct non-switch.
    Reproduced when a positive cluster in 5-10 Hz with corrected p < 0.05 overlaps the printed
    window -156 to 664 ms.
- id: fig3a-stn-theta-rule
  statement: In the STN, theta power after rule onset is higher on correct switch than on correct
    non-switch trials (cluster from 4 to 1088 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 1; Figure 3a, left
  quote: There was a significant increase in theta activity at rule onset when switching ... and in
    the STN ([4 ms; +1088 ms]
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(23)) = 653.5
    p: 1.0e-4
    corrected: family-wise error at the cluster level
    n: 24 STN contact-pairs from 4 patients
  criterion: >-
    All 24 STN contact-pairs, M1 to M3, rule-locked, correct switch against correct non-switch.
    Reproduced when a positive cluster in 5-10 Hz with corrected p < 0.05 overlaps the printed
    window 4 to 1088 ms.
- id: fig2a-dmpfc-highgamma-rule
  statement: In the dmPFC, high-gamma power after rule onset is higher on correct switch than on
    correct non-switch trials (cluster from 98 to 625 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 1; Figure 2a, left
  quote: "as well as an increase in high-gamma activity (dmPFC: [+98 ms; +625 ms]"
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(32)) = 488.4
    p: 1.67e-5
    corrected: family-wise error at the cluster level
    n: 33 dmPFC contact-pairs from 3 patients
  criterion: >-
    As fig2a-dmpfc-theta-rule, in 60-200 Hz. Reproduced when a positive cluster with corrected
    p < 0.05 overlaps the printed window 98 to 625 ms.
- id: fig3a-stn-highgamma-rule
  statement: In the STN, high-gamma power is higher on correct switch than on correct non-switch
    trials in a cluster from 523 ms before to 189 ms after rule onset.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 1; Figure 3a, left
  quote: "as well as an increase in high-gamma activity ... STN: [-523 ms; +189 ms]"
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(23)) = 327.8
    p: 5.58e-4
    corrected: family-wise error at the cluster level
    n: 24 STN contact-pairs from 4 patients
  criterion: >-
    As fig3a-stn-theta-rule, in 60-200 Hz. Reproduced when a positive cluster with corrected
    p < 0.05 overlaps the printed window -523 to 189 ms. Figure 3a also shows later positive
    clusters, after about 400 ms, which the text does not describe; they are reported, and do not
    count.
- id: fig2a-3a-response-locked
  statement: The theta and high-gamma increases on correct switch trials are also found when power is
    locked to the response, in both the dmPFC and the STN.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 1; Figures 2a and 3a, right
  quote: These switch-related changes in theta and high-gamma activity replicated when time-locking
    iEEG activity at response
  criterion: >-
    M1 to M3 on response-locked power, all contact-pairs of each region, threshold corrected
    p < 0.05 (Figures 2a and 3a legends). The text prints no window. Reproduced when each of the
    four region and band pairs has a significant positive cluster that lies at least partly between
    the 95% interval of rule onset and 0.5 s after the response, where both figures show them (read
    by eye); partially reproduced when two or three do.
- id: fig2a-dmpfc-beta-response
  statement: Locked to the response, dmPFC beta power (15-30 Hz) is higher on correct switch than on
    correct non-switch trials (window printed as -631 to 229 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 1; Figure 2a, right; Figure S3
  quote: which further revealed an increase in dmPFC's beta (15-30 Hz) activity (Sw/Hit vs NoSw/Hit;
    [-631 ms; 229 ms]
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(23)) = 743.6
    p: 1.67e-5
    corrected: family-wise error at the cluster level
    n: dmPFC contact-pairs; 33 by the Figure 2a legend, 24 by the printed degrees of freedom
  criterion: >-
    All 33 dmPFC contact-pairs, M1 to M3, response-locked, 15-30 Hz. Reproduced when a positive
    cluster with corrected p < 0.05 overlaps the printed window. Figure 2a, right, also shows a
    negative beta cluster before the response inside that window (read by eye), and the positive one
    around the response; any negative cluster is reported.
- id: fig2b-dmpfc-responsive-counts
  statement: Of the 33 dmPFC contact-pairs, 14 are switch-responsive in theta and 8 in high-gamma.
  source: Figure 2b, and Figure 2c and 2e legends; Methods, Selection of task-responsive contact-pairs
  quote: Each colored dot represents a contact-pair displaying a significant modulation in the theta
    (green) and/or high-gamma (red) during task-switching ... n = 14 dmPFC contact-pairs ... n = 8
    dmPFC contact-pairs
  expected:
  - quantity: dmPFC contact-pairs responsive in theta
    value: 14
    tolerance: 1.4
    unit: contact-pairs
  - quantity: dmPFC contact-pairs responsive in high-gamma
    value: 8
    tolerance: 0.8
    unit: contact-pairs
  criterion: >-
    M4 on the 33 dmPFC contact-pairs. Reproduced when both counts are within tolerance under one
    combination of the readings of M4. A significant effect is counted for switch above non-switch;
    pairs significant the other way are reported. A list of selected pairs in the dataset does not
    test this claim by itself, since it is the paper's own selection.
- id: fig2c-dmpfc-theta-peak-timing
  statement: Relative to the response, dmPFC theta peaks at the response on failed switches and about
    279 ms earlier on successful ones.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure 2c, right
  quote: Theta activity peaked at response when patients failed to switch (0 ± 0.32 ms), but peaked
    significantly earlier when the switch was successful (Sw/Hit vs. Sw/Err, -279 ± 60 ms
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(13) = -4.6
    p: 4.54e-4
    n: 14 dmPFC contact-pairs
  expected:
    quantity: mean peak latency, switch hit minus switch error, dmPFC theta
    value: -279
    tolerance: 60
    unit: ms
  criterion: >-
    The 14 theta-responsive dmPFC contact-pairs (M4), peak latencies as M5. Reproduced when the mean
    difference is within the paper's SEM of -279 ms and the paired two-tailed t-test has p < 0.05.
    The peak on failed switches is printed as 0 with an SEM of 0.32 ms, below the 20 ms time step
    and likely a unit slip, so it is reported and does not decide.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: fig2e-dmpfc-highgamma-peak-timing
  statement: dmPFC high-gamma peaks before the response on correct switches (-129 ms) and after it on
    failed switches (+90 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure 2e, right
  quote: activity peaked before the response for correct switches (-129 ± 26 ms) and after the response
    when it was missed (+90 ± 40 ms; Sw/Hit vs. Sw/Err, -219 ± 42 ms
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(8) = -5.23
    p: 7.93e-4
    n: 9 contact-pairs by the degrees of freedom, 8 by the Figure 2e legend
  expected:
  - {quantity: mean high-gamma peak latency on switch hits, value: -129, tolerance: 26, unit: ms}
  - {quantity: mean high-gamma peak latency on switch errors, value: 90, tolerance: 40, unit: ms}
  - {quantity: mean peak latency switch hit minus switch error, value: -219, tolerance: 42, unit: ms}
  criterion: >-
    The high-gamma-responsive dmPFC contact-pairs (M4), peak latencies as M5, tolerances the paper's
    SEM. Reproduced when the three values are within tolerance and the paired two-tailed t-test has
    p < 0.05; partially reproduced when the test holds with the hit peak before and the error peak
    after the response, but a value is outside.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: fig2ce-gamma-follows-theta
  statement: On correct switches the dmPFC high-gamma peak follows the theta peak by about 149 ms.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure 2c and 2e, right
  quote: This high-gamma activity peak in the dmPFC reliably followed the peak of theta activity
  statistics:
  - test: unpaired two-tailed Student's t-test
    statistic: t(21) = -2.5
    p: 2.02e-2
    n: 14 theta and 9 high-gamma contact-pairs by the degrees of freedom
  expected:
    quantity: mean peak latency on switch hits, theta minus high-gamma
    value: -149
    tolerance: 44
    unit: ms
  criterion: >-
    Switch hit peak latencies (M5) of the theta-responsive against the high-gamma-responsive dmPFC
    contact-pairs. Reproduced when the difference is within the paper's SEM of -149 ms and the
    unpaired two-tailed t-test has p < 0.05.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: fig2c-dmpfc-theta-error-higher
  statement: dmPFC theta power is higher on incorrect than on correct switch trials around the response
    (-299 to +522 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure 2c, right
  quote: "both theta and gamma activities were also significantly higher for incorrect than for correct
    switch trials (Theta band: Fig. 2c : Sw/Hit vs. Sw/Err, [-299 ms, +522 ms] relative to response"
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(13)) = 85.1
    p: 1.67e-5
    corrected: family-wise error at the cluster level
    n: 14 dmPFC contact-pairs
  criterion: >-
    The 14 theta-responsive dmPFC contact-pairs (M4), band-averaged theta locked to the response,
    incorrect against correct switch trials, cluster test in time as M3. Reproduced when a cluster
    with incorrect above correct and corrected p < 0.05 overlaps the printed window.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: fig2e-dmpfc-highgamma-error-higher
  statement: dmPFC high-gamma power is higher on incorrect than on correct switch trials from the
    response on (-6 to +366 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure 2e, right
  quote: "both theta and gamma activities were also significantly higher for incorrect than for correct
    switch trials ... Gamma band: Fig. 2E , Sw/Hit vs. Sw/Err, [-6 ms, +366 ms] relative to response"
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(8)) = 57.7
    p: 1.67e-5
    corrected: family-wise error at the cluster level
    n: 9 contact-pairs by the degrees of freedom, 8 by the Figure 2e legend
  criterion: >-
    As fig2c-dmpfc-theta-error-higher, for the high-gamma-responsive contact-pairs and high-gamma
    power. Reproduced when a cluster with incorrect above correct and corrected p < 0.05 overlaps
    the printed window.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: figs4a-coupling-hit
  statement: On correct switch trials, theta and high-gamma amplitudes in the dmPFC are positively
    coupled across trials.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure S4a
  quote: we found a significant amplitude-amplitude coupling between high gamma and theta activities in
    the dmPFC during correct switch trial
  statistics:
  - test: one sample two-tailed Student's t-test
    statistic: t(13) = 4.96
    p: 2.61e-4
    n: 14 dmPFC contact-pairs
  criterion: >-
    Per contact-pair, theta and high-gamma power averaged over 0 to 500 ms after rule onset in each
    switch hit trial, one regressed on the other across trials (Fig. S4 legend), and the estimates
    tested against zero with a one-sample two-tailed t-test over the 14 theta-responsive pairs.
    OPEN: which band is the predictor, and scaling. Readings: (a) gamma on theta; (b) theta on
    gamma; (c) both z-scored across trials, which makes the slope the correlation. Reproduced when
    the mean estimate is positive with p < 0.05.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: figs4a-coupling-error-absent
  statement: On failed switch trials the dmPFC theta to high-gamma coupling is not significant.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure S4a
  quote: This coupling was no longer significant during switch error trials
  statistics:
  - test: one sample two-tailed Student's t-test
    statistic: t(13) = 2.16
    p: 5.04e-2
    n: 14 dmPFC contact-pairs
  criterion: >-
    A claim of absence, judged on the paper's test, that of figs4a-coupling-hit on switch error
    trials. Reproduced when p is 0.05 or more, not reproduced when it is below. The paper's own p is
    0.0504, so the size of the estimate is given either way. The regression variants of
    figs4a-coupling-hit are shown; gamma on theta is taken as the main one, a choice the paper does
    not settle.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: figs4a-coupling-hit-above-error
  statement: The dmPFC theta to high-gamma coupling is stronger on correct than on failed switches.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 2; Figure S4a
  quote: Comparing directly the coupling strength for switch hit vs. switch error confirmed a higher
    theta-gamma coupling for correct switches
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(26) = 2.27
    p: 3.14e-2
    n: 14 dmPFC contact-pairs
  criterion: >-
    The estimates of figs4a-coupling-hit for hits against errors. The test is named paired but its
    26 degrees of freedom are those of an unpaired one. Readings: (a) paired t-test, df 13; (b)
    unpaired t-test, df 26. Reproduced when hits exceed errors with two-tailed p < 0.05.
  depends_on: [figs4a-coupling-hit]
- id: figs4b-stn-coupling-absent
  statement: There is no significant theta to high-gamma amplitude coupling in the STN.
  source: Figure S4b and legend
  inferred: Stated only in the legend of Supplementary Figure S4 ("There was no significant coupling in
    the STN"), which is not in the stored main text.
  criterion: >-
    A claim of absence, judged on the test of figs4a-coupling-hit applied to the 8 STN
    contact-pairs. Reproduced when neither switch hits nor switch errors give p < 0.05, not
    reproduced when either does. Gamma on theta is the main regression, the others are variants.
- id: fig3c-stn-theta-error-higher
  statement: STN theta power is higher on incorrect than on correct switch trials around and after the
    response (-0.04 to 0.39 s).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 3; Figure 3c, right
  quote: theta activity was significantly higher for incorrect than for correct switch trials (Sw/Hit vs.
    Sw/Err, see Fig. 3c , [-0.04 s, 0.39 s] relative to response
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs
    statistic: sum(t(7)) = 24.1
    p: 1.91e-3
    corrected: family-wise error at the cluster level
    n: 8 STN contact-pairs
  criterion: >-
    The 8 STN contact-pairs chosen one per hemisphere for theta (M4), band-averaged theta locked to
    the response, incorrect against correct switch trials, cluster test in time as M3. Reproduced
    when a cluster with incorrect above correct and corrected p < 0.05 overlaps the printed window.
- id: fig3c-stn-theta-peak-timing
  statement: STN theta peaks close to the response on successful switches (-76 ms) and later, after the
    response, on failed ones (+172 ms).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 3; Figure 3c, right
  quote: "theta activity in the STN peaked at response ( Sw/Hit : -0.076 ± 0.042 s) when OCD patients
    successfully switched, but peaked after the response when they failed ( Sw/Err : +0.172 ± 0.051 ms"
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(7) = -5.37
    p: 1.0e-3
    n: 8 STN contact-pairs
  expected:
  - {quantity: mean STN theta peak latency on switch hits, value: -76, tolerance: 42, unit: ms}
  - {quantity: mean STN theta peak latency on switch errors, value: 172, tolerance: 51, unit: ms}
  criterion: >-
    The 8 STN contact-pairs of M4, peak latencies as M5, tolerances the paper's SEM (0.172 is printed
    in ms and read as s, as Figure 3c shows). Reproduced when both values are within tolerance and
    the paired two-tailed t-test has p < 0.05 with hits earlier; partially reproduced when the test
    holds but a value is outside. The difference is printed as -219 ms, though the two means give
    -248 ms; the measured one is compared with both and does not decide.
- id: fig3e-stn-highgamma-no-accuracy-effect
  statement: Up to the response, STN high-gamma power does not differ between correct and incorrect
    switches.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 3; Figure 3e, right
  quote: there was no difference in STN high gamma activity prior to/at the response between correct and
    incorrect switches
  criterion: >-
    A claim of absence, judged on the test the Methods give for Figure 3e, the cluster test of
    incorrect against correct switch trials (M3) on response-locked high-gamma of the 8 STN
    contact-pairs. Reproduced when no cluster with corrected p < 0.05 includes time points up to and
    including the response, not reproduced when one does. Figure 3e draws a significance bar from
    about -0.1 to 0.35 s (read by eye) that its legend does not explain, and that would contradict
    the sentence at the response if it is this contrast. The result for times strictly before -0.1 s
    is shown as a variant.
- id: figs5b-stn-highgamma-laterality
  statement: STN high-gamma around the response reflects the side of the motor response, differing
    between ipsilateral and contralateral responses.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 3; Figure S5b
  quote: which reflected instead the upcoming motor response (Ipsilateral vs. Contralateral, Fig. S 5 )
  statistics:
  - test: cluster-corrected test, ipsilateral minus contralateral response (Figures 2, 3 and S5 legends)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error at the cluster level
    n: 24 STN contact-pairs
  criterion: >-
    All 24 STN contact-pairs, response-locked, trials with the response hand ipsilateral against
    contralateral to the recorded STN, M1 to M3 with this contrast (Fig. S5 legend). OPEN: the
    trials. Readings: (a) all trials; (b) correct trials. Reproduced when a high-gamma cluster with
    corrected p < 0.05 includes the response. Figure S5b shows it as ipsilateral above contralateral
    (read by eye from the color scale); an effect of the other sign counts as partially reproduced.
- id: figs6-stn-theta-ipsilateral
  statement: On successful switches the theta increase is larger in the STN ipsilateral to the newly
    selected response than in the contralateral STN, which is not the case on failed switches.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 3; Figure S6
  quote: theta increase for successful behavioral switches was larger in the STN ipsilateral to the newly
    selected response than in the contralateral STN, but not for unsuccessful switches
  statistics:
  - test: paired two-tailed Student's t-test
    statistic: t(7) = 2.15
    p: 0.03
    n: 8 STN contact-pairs
  criterion: >-
    Per STN contact-pair (8, M4), mean theta on trials with an ipsilateral minus a contralateral
    response. OPEN: the contrast tested. Readings: (a) this difference on switch hits against zero;
    (b) this difference on switch hits against that on non-switch hits, which the bracket of Figure
    S6 marks. OPEN: the window. Readings: (a) 0 to 1100 ms after rule onset (M4); (b) 0 to 500 ms,
    as in Fig. S10. The paper prints p = 0.03 as two-tailed, but t(7) = 2.15 gives 0.069 two-tailed
    and about 0.03 one-tailed. The test named, two-tailed at 0.05, decides, and the one-tailed
    result is shown as a variant. Reproduced when switch hits show a positive effect with p < 0.05
    and switch errors do not; partially reproduced when switch hits show it only one-tailed, or
    errors show it too.
- id: figs7-theta-onset-dmpfc-before-stn
  statement: The switch-related theta increase starts earlier in the dmPFC (-0.419 s from rule onset) than
    in the STN (-0.234 s).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 3; Figure S7
  quote: Our analysis revealed a consistent temporal lag in rule-switch-related theta increase in the STN
    compared to the dmPFC
  statistics:
  - test: unpaired two-sided Student's t-test
    statistic: t(20) = -2.57
    p: 1.81e-2
    n: 14 dmPFC and 8 STN contact-pairs
  expected:
  - {quantity: mean dmPFC theta onset latency, value: -0.419, tolerance: 0.0419, unit: s}
  - {quantity: mean STN theta onset latency, value: -0.234, tolerance: 0.08, unit: s}
  criterion: >-
    From the Fig. S7 legend. Per contact-pair, mean theta on switch hits minus non-switch hits,
    rule-locked, z-scored on -1.5 to -0.5 s; latency at which it reaches each proportion, 0 to 1 in
    steps of 0.1, of the pair's maximum. The printed onsets match the proportion 0 in Figure S7 (read
    by eye). OPEN: how the time at proportion 0 is found. Readings: (a) the last crossing of zero
    before the peak; (b) the first time after the baseline from which the trace stays above zero up
    to the peak, searched from -0.5 s. The STN tolerance is the paper's SEM; the dmPFC one is 10%,
    as its SEM of 0.03 is smaller. Reproduced when both onsets are within tolerance and the unpaired
    two-sided t-test has p < 0.05 with the dmPFC earlier; partially reproduced when only the test
    holds. The other thresholds, each reported as p < 0.05, are shown.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: figs7-theta-peak-dmpfc-before-stn
  statement: The switch-related theta increase peaks earlier in the dmPFC (+0.199 s from rule onset) than
    in the STN (+0.575 s).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 3; Figure S7
  quote: the theta increase peaked significantly later in the STN than in the dmPFC
  statistics:
  - test: unpaired two-sided Student's t-test
    statistic: t(20) = -3.54
    p: 2.08e-3
    n: 14 dmPFC and 8 STN contact-pairs
  expected:
  - {quantity: mean dmPFC theta peak latency, value: 0.199, tolerance: 0.074, unit: s}
  - {quantity: mean STN theta peak latency, value: 0.575, tolerance: 0.0575, unit: s}
  criterion: >-
    The traces of figs7-theta-onset-dmpfc-before-stn, latency at proportion 1, the peak. OPEN: the
    interval searched. Readings: (a) -0.5 to 1.5 s, the rest of the range Figure S7 shows after the
    baseline; (b) the rule-locked windows of M4. The dmPFC tolerance is the paper's SEM and the STN
    one 10%. Reproduced when both peaks are within tolerance and the unpaired two-sided t-test has
    p < 0.05 with the dmPFC earlier; partially reproduced when only the test holds.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: figs8a-dmpfc-beta-anticipation
  statement: Before the rule cue, around stimulus onset, dmPFC beta power increases with the number of
    preceding non-switch trials, and so with the probability of a switch.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 4; Figure S8a
  quote: dmPFC's beta activity at stimuli onset increased in proportion with the probability of rule
    changes
  statistics:
  - test: cluster-corrected permutation test on t across contact-pairs, general linear model on the
      number of preceding non-switch trials
    statistic: sum(t(32)) = 59.99
    p: 9.33e-4
    corrected: family-wise error at the cluster level
    n: 33 dmPFC contact-pairs
  criterion: >-
    All 33 dmPFC contact-pairs, response-locked (Fig. S8a), a linear regression of power on the number
    of non-switch trials preceding the switch (2 to 6) at each time and frequency, and the cluster
    test of M3 on the regression t. OPEN: the trials. Readings: (a) switch trials, whose preceding
    count is the regressor the legend names; (b) all trials, with the running count of consecutive
    non-switch trials. Reproduced when a positive cluster in 15-30 Hz with corrected p < 0.05
    overlaps the printed window, -846 to -534 ms, read as relative to the response as in Figure S8a.
- id: figs8bc-switch-cost-anticipation
  statement: In the epileptic patients the switch cost on hit rate is large after 2 or 3 non-switch
    trials (-43% and -37%) and disappears after 5 or 6 (-17% and 3.4%).
  source: Results, Neural activity in the dmPFC-STN network, paragraph 4; Figure S8b and S8c
  quote: Patients implicitly used this information to anticipate switches so that switch costs were large
    if a switch occurred after 2-3 non-switch trials ... This effect disappeared if a switch occurred
    after 5-6 non-switch trials
  expected:
  - {quantity: hit rate switch cost after 2 non-switch trials, value: -43, tolerance: 13, unit: percentage points}
  - {quantity: hit rate switch cost after 3 non-switch trials, value: -37, tolerance: 7, unit: percentage points}
  - {quantity: hit rate switch cost after 5 non-switch trials, value: -17, tolerance: 14, unit: percentage points}
  - {quantity: hit rate switch cost after 6 non-switch trials, value: 3.4, tolerance: 13, unit: percentage points}
  criterion: >-
    The 3 epileptic patients (Figure S8, "N=3 epi"), switch minus non-switch hit rate by the number of
    consecutive non-switch trials before the trial, tolerances the paper's SEM. OPEN: the non-switch
    trials compared. Readings: (a) non-switch trials that follow the same number of consecutive
    non-switch trials; (b) the non-switch trials of the run that ends in that switch. Reproduced when
    the four costs are within tolerance; partially reproduced when they are not but the mean cost
    after 2 and 3 is larger in size than after 5 and 6. The paired two-sided t-tests at each count,
    significant at 2 and 3 only in Figure S8b and S8c, and the RT costs are reported.
- id: figs9-s10-lme-switch
  statement: In mixed-effects models on single trials, theta after rule onset is higher on correct switch
    than on correct non-switch trials, in the dmPFC and in the STN.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 5; Figures S9 and S10, top
  quote: our main results were statistically robust and reproduced when using mixed-effect analyses to
    assess differences in theta activity between correct switch and non-switch trials
  statistics:
  - about: dmPFC, switch hit against non-switch hit
    test: linear mixed model
    statistic: t(5455) = 4.72
    p: 2.4e-6
    n: 14 contact-pairs from 3 patients
  - about: STN, switch hit against non-switch hit
    test: linear mixed model
    statistic: t(6244) = 3.69
    p: 0.00023
    n: 8 contact-pairs from 4 patients
  criterion: >-
    From the Figs. S9 and S10 legends. Theta averaged over 0 to 500 ms after rule onset per trial and
    task-responsive contact-pair (M2, M4), model TBA ~ 1 + Condition + (1 + Condition | PATIENTS) +
    (1 + Condition | ELECTRODES:PATIENTS), residual degrees of freedom as printed. Reproduced when
    the Condition effect is positive with p < 0.05 in both regions; partially reproduced in one.
- id: figs9-s10-lme-error
  statement: In mixed-effects models on single switch trials, theta after rule onset is higher on errors
    than on hits, in the dmPFC and in the STN.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 5; Figures S9 and S10, top
  quote: "reproduced when using mixed-effect analyses ... as well as between hit and error switch trials
    (dmPFC: t (1284) = 4.26"
  statistics:
  - about: dmPFC, switch error against switch hit
    test: linear mixed model
    statistic: t(1284) = 4.26
    p: 2.2e-5
    n: 14 contact-pairs from 3 patients
  - about: STN, switch error against switch hit
    test: linear mixed model
    statistic: t(1332) = 2.33
    p: 0.019
    n: 8 contact-pairs from 4 patients
  criterion: >-
    As figs9-s10-lme-switch, on switch trials, with the model TBA ~ 1 + Accuracy + (1 + Accuracy |
    PATIENTS) + (1 + Accuracy | ELECTRODES:PATIENTS) (Figs. S9 and S10 legends). Reproduced when
    errors are higher with p < 0.05 in both regions; partially reproduced in one.
- id: figs11-baseline-no-effect
  statement: The level of theta just before rule onset does not change the amplitude of the later theta
    peak, in any trial type, in the dmPFC or the STN.
  source: Results, Neural activity in the dmPFC-STN network, paragraph 5; Figure S11
  quote: neither dmPFC (Fig. S 11A-C ) nor STN (Fig. S 11D-F ) baseline theta power significantly
    modulated the post-rule theta peak amplitude across conditions
  criterion: >-
    A claim of absence. Trials of each type (switch hit, switch error, non-switch hit) are split at
    the median of theta in -250 to 0 ms, and the time courses of high and low baseline trials are
    compared with the cluster test in time at corrected p < 0.05 (Fig. S11 legend; M3) over the
    task-responsive contact-pairs. Reproduced when, in all six region and trial type cases, no
    significant cluster includes the time of the post-rule peak of that case's mean trace; not
    reproduced when one does. The peak is the maximum of the mean over both halves between 0 and 1 s
    after rule onset, a standard choice, as the paper does not say how it is found. Clusters
    elsewhere, such as those of Figure S11d after the rule, are reported.
- id: fig2d-dmpfc-theta-hit-switch
  statement: On switch trials, hit rate falls as dmPFC theta power rises.
  source: Results, Trial-by-trial fluctuations, paragraph 2; Figure 2d
  quote: During switch trials, there was a negative correlation between theta activity trial-by-trial
    fluctuations and performances, both in the dmPFC and the STN
  statistics:
  - test: two-tailed one-sample t-test on regression slopes
    statistic: t(13) = -5.67; slope -0.33 ± 0.06
    p: 7.65e-5
    n: 14 dmPFC contact-pairs
  criterion: >-
    M6 on the 14 theta-responsive dmPFC contact-pairs, switch trials. Reproduced when the mean slope is
    negative with p < 0.05. The slope is compared with -0.33.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: fig3d-stn-theta-hit-switch
  statement: On switch trials, hit rate falls as STN theta power rises.
  source: Results, Trial-by-trial fluctuations, paragraph 2; Figure 3d
  quote: "During switch trials, there was a negative correlation between theta activity trial-by-trial
    fluctuations and performances, both in the dmPFC and the STN ... STN: Fig. 3d"
  statistics:
  - test: two-tailed one-sample t-test on regression slopes
    statistic: t(7) = -4.24; slope -0.13 ± 0.03
    p: 3.82e-3
    n: 8 STN contact-pairs
  criterion: >-
    M6 on the 8 STN contact-pairs of M4, switch trials. Reproduced when the mean slope is negative with
    p < 0.05. The slope is compared with -0.13.
- id: fig2d-dmpfc-theta-hit-nonswitch
  statement: On non-switch trials, hit rate also falls as dmPFC theta power rises.
  source: Results, Trial-by-trial fluctuations, paragraph 2; Figure 2d
  quote: a negative correlation between theta activity and performances was still found in the dmPFC
  statistics:
  - test: two-tailed one-sample t-test on regression slopes
    statistic: t(13) = -6.19; slope -0.14 ± 0.02
    p: 3.29e-5
    n: 14 dmPFC contact-pairs
  criterion: >-
    M6 on the 14 theta-responsive dmPFC contact-pairs, non-switch trials. Reproduced when the mean slope
    is negative with p < 0.05. The slope is compared with -0.14.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: fig3d-stn-theta-hit-nonswitch-absent
  statement: On non-switch trials, STN theta power is not related to hit rate.
  source: Results, Trial-by-trial fluctuations, paragraph 2; Figure 3d; Figure S12b
  quote: during non-switch trials, there was no influence of STN theta activity trial-by-trial
    fluctuations on performances
  criterion: >-
    A claim of absence, judged on the paper's test, M6 on the 8 STN contact-pairs, non-switch trials,
    with the deciles formed within trial type (reading a) and the 0 to 1100 ms window as the main
    result and the other readings as variants. Reproduced when the two-tailed one-sample t-test on
    the slopes has p of 0.05 or more, not reproduced when it is below. The slope is given either way;
    no p-value is printed.
- id: fig2f-dmpfc-highgamma-hit-switch
  statement: On switch trials, hit rate rises with dmPFC high-gamma power before the response.
  source: Results, Trial-by-trial fluctuations, paragraph 2; Figure 2f
  quote: we also found significant positive correlations between performances and pre-response high-gamma
    activity in the dmPFC during switch trials
  statistics:
  - test: two-tailed one-sample t-test on regression slopes
    statistic: t(7) = 3.32; slope 0.18 ± 0.05
    p: 1.06e-2
    n: 8 dmPFC contact-pairs
  criterion: >-
    M6 with high-gamma power on the 8 high-gamma-responsive dmPFC contact-pairs, switch trials. The
    window is before the response ("pre-response", Results). Readings: (a) the response-locked
    high-gamma cluster of correct switch against correct non-switch, cut at the response; (b) 98 ms
    after rule onset to the response of each trial, from the rule-locked cluster. Reproduced when
    the mean slope is positive with p < 0.05. The slope is compared with 0.18.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: fig2f-dmpfc-highgamma-hit-nonswitch
  statement: On non-switch trials, hit rate falls as dmPFC high-gamma power before the response rises.
  source: Results, Trial-by-trial fluctuations, paragraph 2; Figure 2f
  quote: whereas this correlation was negative during non-switch trials
  statistics:
  - test: two-tailed one-sample t-test on regression slopes
    statistic: t(7) = -5.66; slope -0.09 ± 0.01
    p: 4.75e-4
    n: 8 dmPFC contact-pairs
  criterion: >-
    As fig2f-dmpfc-highgamma-hit-switch, non-switch trials. Reproduced when the mean slope is negative
    with p < 0.05. The slope is compared with -0.09.
  depends_on: [fig2b-dmpfc-responsive-counts]
- id: figs12a-dmpfc-beta-hit
  statement: In the dmPFC, beta power before the response is negatively related to hit rate, on switch and on
    non-switch trials.
  source: Results, Trial-by-trial fluctuations, paragraph 2; Figure S12a
  quote: there was a negative correlation (i.e., like what was observed in its theta band and in
    pre-response beta, see Fig. S 12 )
  criterion: >-
    M6 with 15-30 Hz power averaged in the group-level significant cluster before the response (Fig. S12
    legend), dmPFC. OPEN: the contact-pairs. Readings: (a) the 14 pairs of the Fig. S12 legend, taken
    as the theta-responsive ones; (b) the 13 beta-responsive pairs of Fig. S3. Reproduced when the
    mean slope is negative with two-sided p < 0.05 (Fig. S12) for both trial types; partially
    reproduced for one.
- id: fig4b-starting-point-best
  statement: Among behavioral drift diffusion models in which one parameter differs between switch and
    non-switch trials, the one with a shift of the starting point z explains the patients' behavior
    best.
  source: Results, Theta activity and the starting point, paragraph 2; Figure 4b
  quote: We found that switch costs were best captured by a shift of the starting point ( z parameter)
    toward the lower (erroneous) model boundary
  criterion: >-
    M7 on the RTs and accuracy of the 7 patients together (M1). Models in which a, t, v or z alone
    depends on trial type, z ~ 1 + C(condition) for z and the same form for the others. Reproduced
    when the z model has the lowest DIC of the four and z is lower on switch trials. Figure 4b shows
    DIC relative to the a model of about -420 for t, -660 for v and -770 for z (read by eye); these
    are compared and do not decide. The model space also held all parameter pairs, whose results the
    paper does not show; the review file says they did not outperform z. They are a variant.
- id: fig4c-starting-point-lower
  statement: The starting point of evidence accumulation is lower on switch (0.23) than on non-switch trials
    (0.44).
  source: Results, Theta activity and the starting point, paragraph 2; Figure 4c
  quote: HDDM starting point was significantly lower during switch trials ( z sw = 0.23 ± 0.06) compared to
    non-switch trials ( z nsw = 0.44 ± 0.06; p < 0.001
  statistics:
  - test: posterior probability, switch against non-switch starting point
    p: 0.001
    p_relation: "<"
    n: 7 patients
  expected:
  - {quantity: group starting point z on switch trials, value: 0.23, tolerance: 0.06}
  - {quantity: group starting point z on non-switch trials, value: 0.44, tolerance: 0.06}
  criterion: >-
    The z model of fig4b-starting-point-best. Readings of the printed values: (a) the group posterior
    mean; (b) the mean over patients of their posterior means, which the plus or minus 0.06, wider than
    the curves of Figure 4c, may be the SEM of. Reproduced when, under one reading, both values are
    within tolerance and fewer than 0.1% of posterior samples have switch z at or above non-switch z.
  depends_on: [fig4b-starting-point-best]
- id: figs13-healthy-starting-point
  statement: In healthy controls too, a shift of the starting point explains switch costs best, with a lower
    starting point on switch trials.
  source: Results, Theta activity and the starting point, paragraph 2; Figure S13
  quote: We found identical results when testing which model best accounted for healthy subjects' behavior
  criterion: >-
    The analyses of fig4b-starting-point-best and fig4c-starting-point-lower on the 10 controls.
    Reproduced when the z model has the lowest DIC of the four and at least 99% of posterior samples
    have z lower on switch than on non-switch trials (Fig. S13 legend, p < 0.01); partially
    reproduced when one of the two holds.
- id: figs14-s15-posterior-predictive
  statement: Data simulated from the starting point model show the behavioral effects of switching in each of
    the 7 patients.
  source: Results, Theta activity and the starting point, paragraph 2; Figures S14 and S15
  quote: Posterior predictive checks confirmed that this HDDM model reproduced all key behavioral patterns
    observed after stimulus-response mapping changes
  criterion: >-
    Data simulated from the posterior of the z model (M7) for each patient. The patterns are those the
    Figs. S14 and S15 legends name: slower switch hits than non-switch hits, a lower hit rate on switch
    trials, and faster switch errors than non-switch errors. The number of simulated data sets is not
    stated; 500 is a standard choice. Reproduced when the mean simulated values show all three in all 7
    patients; partially reproduced when they do in at least 4.
  depends_on: [fig4b-starting-point-best]
- id: fig4e-dmpfc-theta-model
  statement: In the dmPFC, modulation of the starting point by single-trial theta improves the model more than
    high-gamma does, and models with both bands are not significantly better than theta alone.
  source: Results, Theta activity and the starting point, paragraph 4; Figure 4e
  quote: the neural HDDM including theta fluctuations as a modulator of the starting point outperformed other
    single-band models and was not significantly outperformed by more complex neural HDDMs
  criterion: >-
    M7 on the epileptic patients. Models with z modulated by normally distributed noise (the
    reference), high-gamma, theta, theta plus high-gamma, and theta times high-gamma (Figure 4d and
    4e). Contact-pairs are the responsive ones of each band. The paper does not say what DIC
    difference is significant. Figure 4e shows about -23 for high-gamma, -73 for theta, -84 for the
    sum and -88 for the product (read by eye), so a gain of about 15 over theta is not significant by
    the paper's own account. Reproduced when theta has a lower DIC than the noise and high-gamma
    models and neither combined model is lower than theta by more than 16.5 (15 plus 10%); partially
    reproduced when only the first part holds.
- id: fig4g-stn-theta-model
  statement: In the STN, the model with theta modulating the starting point outperforms all other neural
    models.
  source: Results, Theta activity and the starting point, paragraph 4; Figure 4g (the text cites 4f)
  quote: the neural HDDM model including theta fluctuations as a modulator of the starting point
    significantly outperformed all the other neural HDDM tested
  criterion: >-
    The five models of fig4e-dmpfc-theta-model on the OCD patients and the STN contact-pairs of M4.
    Reproduced when theta has the lowest DIC of the five; partially reproduced when it is lower than
    noise and high-gamma but a combined model is lower still. Figure 4g shows about -2 for high-gamma,
    -57 for theta, -53 for the sum and -55 for the product (read by eye), and the paper does not define
    a significant difference, so the DIC differences are reported.
- id: fig4f-dmpfc-theta-z-negative
  statement: On switch trials, higher single-trial dmPFC theta goes with a lower starting point, and more
    strongly than on non-switch trials.
  source: Results, Theta activity and the starting point, paragraph 4; Figure 4f and legend
  quote: "The significant shift of the posterior distribution toward negative correlation coefficients
    between the starting point and theta power residuals (dmPFC: Fig. 4f ; STN: Fig. 4h , both p < 0.01)"
  statistics:
  - about: theta coefficient against zero
    test: posterior probability
    p: 0.01
    p_relation: "<"
  - about: theta coefficient, switch against non-switch
    test: posterior probability
    p: 0.001
    p_relation: "<"
  criterion: >-
    The theta model of fig4e-dmpfc-theta-model. Reproduced when at least 99% of posterior samples of the
    switch coefficient are below zero and at least 99.9% are below the non-switch coefficient (Figure 4
    legend); partially reproduced when only one holds. Figure 4f shows modes of about -0.5 for switch
    and -0.06 for non-switch (read by eye), which are compared and do not decide.
  depends_on: [fig4e-dmpfc-theta-model]
- id: fig4h-stn-theta-z-negative
  statement: On switch trials, higher single-trial STN theta goes with a lower starting point, and more
    strongly than on non-switch trials.
  source: Results, Theta activity and the starting point, paragraph 4; Figure 4h and legend
  quote: "The significant shift of the posterior distribution toward negative correlation coefficients
    between the starting point and theta power residuals (dmPFC: Fig. 4f ; STN: Fig. 4h , both p < 0.01)"
  statistics:
  - about: theta coefficient against zero
    test: posterior probability
    p: 0.01
    p_relation: "<"
  - about: theta coefficient, switch against non-switch
    test: posterior probability
    p: 0.001
    p_relation: "<"
  criterion: >-
    As fig4f-dmpfc-theta-z-negative, on the theta model of fig4g-stn-theta-model. Figure 4h shows modes of
    about -0.38 for switch and -0.05 for non-switch (read by eye), compared only.
  depends_on: [fig4g-stn-theta-model]
- id: figs16-pre-rule-theta
  statement: Theta in the 250 ms before rule onset already lowers the starting point on switch trials, in the
    dmPFC and in the STN.
  source: Results, Theta activity and the starting point, paragraph 4; Figure S16a and S16d
  quote: this negative correlation between the starting point and residual trial-by-trial theta power
    fluctuations during switch trials was also observed as early as 250 ms before rule onset in both the
    dMPFC and in the STN
  criterion: >-
    The theta model of M7 with theta averaged over -250 to 0 ms from rule onset, normalized per subject
    and trial type, per region (Fig. S16; the windows are given in the figure and in the review file).
    Reproduced when, in both regions, at least 95% of posterior samples of the switch coefficient are
    below zero (Methods, HDDM with behavioral data) and at least 99.9% are below the non-switch
    coefficient (Fig. S16 legend); partially reproduced in one region. The windows 0 to 250 and 250 to
    500 ms, reported alike, are shown.
- id: figs17-insula-gamma-beta
  statement: In the anterior insula, gamma (60-200 Hz) and beta power are higher on correct switch than on
    non-switch trials.
  source: Results, Theta activity and the starting point, paragraph 5; Figure S17
  quote: we found that broadband gamma (60-200 Hz) and beta (15-35 Hz) power in the anterior insular cortex
    was higher during correct switch trials than during non-switch trials
  statistics:
  - test: two-sided one-sample Student's t-tests against zero across sites, cluster-corrected (Figure S17
      legend)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error at the cluster level
    n: 20 anterior insula sites
  criterion: >-
    The 20 anterior insula contact-pairs of the epileptic patients, M1 to M3, correct switch against
    correct non-switch, rule-locked and response-locked. Beta is 15-35 Hz in the text and 15-30 Hz in
    the Fig. S17 legend, two readings. Reproduced when gamma and beta each have a positive cluster with
    corrected p < 0.05 after rule onset; partially reproduced for one.
- id: figs17-insula-no-theta
  statement: Theta power in the anterior insula is not modulated by switching.
  source: Results, Theta activity and the starting point, paragraph 5; Figure S17
  quote: there was no modulation of theta band activity in aIns
  criterion: >-
    A claim of absence, judged on the test of figs17-insula-gamma-beta in 5-10 Hz. Reproduced when no
    cluster of either sign with corrected p < 0.05 includes 5-10 Hz between rule onset and response,
    not reproduced when one does. Clusters after the response are reported.
- id: figs17-insula-error-after-response
  statement: In the anterior insula, the beta and gamma increases on incorrect switches occur only after the
    response.
  source: Results, Theta activity and the starting point, paragraph 5; Figure S17
  quote: the increase in both beta and broadband gamma amplitude during incorrect behavioral switches was only
    observed after the response
  criterion: >-
    The task-responsive insula contact-pairs (9 beta, 10 gamma, Fig. S17 legend; chosen as in M4 with the
    insula's own clusters), response-locked, incorrect against correct switch trials, cluster test in
    time as M3. Reproduced when beta and gamma each have a cluster with incorrect above correct and
    corrected p < 0.05 after the response and none before it; partially reproduced for one band.
E
python tools/claims_check.py claims/laquitaine-2024-optimal.yaml paper/10.1038-s41467-024-52290-w.txt; grep -n -i 'rather\|—' claims/laquitaine-2024-optimal.yaml; awk 'length>112' claims/laquitaine-2024-optimal.yaml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p14.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
from pathlib import Path
p=Path("claims/laquitaine-2024-optimal.yaml"); s=p.read_text()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""switch hit trial, one regressed on the other across trials (Fig. S4 legend), and the estimates
    tested against zero with a one-sample two-tailed t-test over the 14 theta-responsive pairs.
    OPEN: which band is the predictor, and scaling. Readings: (a) gamma on theta; (b) theta on
    gamma; (c) both z-scored across trials, which makes the slope the correlation. Reproduced when
    the mean estimate is positive with p < 0.05.""",
"""switch hit trial, gamma regressed on theta across trials (Fig. S4 legend, and the axes of Fig.
    S4c), and the estimates tested against zero with a one-sample two-tailed t-test over the 14
    theta-responsive pairs. OPEN: the scaling. Readings: (a) baseline-normalized power as in M2; (b)
    both bands also z-scored across trials, which makes the slope the correlation. Reproduced when
    the mean estimate is positive with p < 0.05. Figure S4a shows about 0.2 (read by eye), compared
    only.""")
r("""0.0504, so the size of the estimate is given either way. The regression variants of
    figs4a-coupling-hit are shown; gamma on theta is taken as the main one, a choice the paper does
    not settle.""",
"""0.0504, so the size of the estimate is given either way. Reading (a) of the scaling in
    figs4a-coupling-hit is the main result, as the power the paper describes, and reading (b) a
    variant.""")
r("""not
    reproduced when either does. Gamma on theta is the main regression, the others are variants.""",
"""not
    reproduced when either does. Reading (a) of the scaling there is the main result, (b) a variant.""")
r("""# - The dmPFC beta cluster is given""","""# - The dmPFC high-gamma regressions are printed with t(7), but their p-values are those of 8
#   degrees of freedom, so again 9 contact-pairs.
# - The dmPFC beta cluster is given""")
s=s.replace("    n: 8 dmPFC contact-pairs\n","    n: 8 dmPFC contact-pairs by the degrees of freedom and the legend, 9 by the p-value\n")
r("""M6 with high-gamma power on the 8 high-gamma-responsive""","M6 with high-gamma power on the high-gamma-responsive")
r("""A claim of absence, judged on the test of figs17-insula-gamma-beta in 5-10 Hz. Reproduced when no
    cluster of either sign with corrected p < 0.05 includes 5-10 Hz between rule onset and response,
    not reproduced when one does. Clusters after the response are reported.""",
"""A claim of absence, judged on the test of figs17-insula-gamma-beta in 5-10 Hz, on rule-locked
    power. Reproduced when no cluster of either sign with corrected p < 0.05 has a part in 5-10 Hz
    between rule onset and 1 s after it, the longest response time kept (M1), not reproduced when one
    does. Figure S17, right, shows a low-frequency positive cluster in response-locked power before
    the response (read by eye), which the text does not mention, so the response-locked result is
    shown as a variant.""")
r("""corrected p < 0.05 after the response and none before it; partially reproduced for one band.""",
"""corrected p < 0.05 after the response and none before it; partially reproduced for one band.
    Figure S17 draws a significance bar for gamma only (read by eye), so the beta part may rest on
    the curves alone.""")
s=s.replace("unit: percentage points}\n  - {quantity: hit rate switch cost after","unit: '%'}\n  - {quantity: hit rate switch cost after").replace("value: 3.4, tolerance: 13, unit: percentage points}","value: 3.4, tolerance: 13, unit: '%'}")
p.write_text(s)
E
python $TMPDIR/fix.py
python tools/claims_check.py claims/laquitaine-2024-optimal.yaml paper/10.1038-s41467-024-52290-w.txt
python tools/claims_check.py claims/laquitaine-2024-optimal.yaml paper/10.1038-s41467-024-52290-w.txt $TMPDIR/supp/x/41467_2024_52290_MOESM1_ESM.pdf.txt
grep -n -i 'rather\|—' claims/laquitaine-2024-optimal.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/laquitaine-2024-optimal.yaml'))['claims']; ids={x['id'] for x in c}
print(len(c),len(ids),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')},[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/laquitaine-2024-optimal.yaml` with 53 claims. The checker finds 0 problems against the stored text. Nothing was committed.

**Text read**
- I read the version of record (PMC11380695): main text, Methods and legends.
- **The stored text has no supplement.** The main results and Methods are in the main text, but several claims and method details rest on Figs. S1 to S17 and Tables S1 to S3.
- I fetched the supplement, the peer review file and the Figure 1 to 4 images from Europe PMC and read them (the review file by search and selected passages). They are not under `paper/`, so please add the supplement to the paper store for the second reader.
- The Reporting Summary gave no extractable text and was not read.
- No code was read, because the paper offers it only on request.
- I saw the names of three dataset files by accident in `targets/figshare.json`. No criterion uses them, and the file header says so.

**Counts**

| Item | Claims |
|---|---|
| Quote | 52 |
| `inferred` note instead (no STN coupling, stated only in the Fig. S4 legend) | 1 |
| Statistics | 36 |
| Expected values | 14 |
| Criterion | 53 |

The per-patient p-values of Table S3 are summarised in that claim's criterion, not under `statistics`, because they appear only in the supplement.

**Details the paper leaves open, with the readings named**
- **Baseline z-score:** each trial's own baseline, or pooled over trials.
- **Cluster test:** a one-sample t across contacts, or the mean T; on the time-frequency map, or on the band average.
- **Contact selection:** all trials, or correct trials only; two possible high-gamma windows.
- **Peak latency and theta onset:** two search intervals for peaks, two definitions of onset.
- **Hit-rate regressions:** deciles within each trial type, or over all trials; two power windows. The slopes are in arbitrary units, so their size does not decide a claim.
- **Drift-diffusion models:** two power windows, and contacts averaged or entered separately. The paper never says what DIC difference is significant.
- **Single claims:** the ANOVA type, the coupling scale and pairing, the STN laterality contrast and window, the trials used for beta anticipation, and the insula beta band.

**Missing or inconsistent in the paper**
- No window is printed for the response-locked theta and high-gamma clusters.
- No statistics are printed for two absence claims: STN high-gamma by accuracy, and STN theta on non-switch trials.
- STN laterality is printed as p = 0.03 two-tailed, but t(7) = 2.15 gives 0.069.
- Fig. 3e shows an unexplained significance bar that may contradict the text.
- Fig. S17 shows low-frequency insula activity that the text does not mention.
- Several degrees of freedom do not match the stated contact counts, and one STN latency difference does not match its means. These are listed in the file header.

## End of run

36 turns, 9 minutes, $2.13 at API prices, result: success.
