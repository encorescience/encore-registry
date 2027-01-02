# aubonnet-2026 · claims · run 53110867860

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*; cat docs/protocol.md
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

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150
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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat schemas/claims.schema.json; grep -l "^  datasets\|  datasets:" claims/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^##+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10548-026-01249-9.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/aubonnet-2026.yaml; mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && unzip -o -q "$OLDPWD"/paper/*.docx && ls -la word/media; (command -v pandoc && pandoc "$OLDPWD"/paper/*.docx -t plain --wrap=none | head -400) || python3 -I -c "
import re,sys
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'</w:p>','\n',x);x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'<a:blip[^>]*r:embed=\"([^\"]+)\"[^>]*>',r'[IMG \1]',x)
print(re.sub(r'<[^>]+>','',x))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24237503-ddd9-4cc0-8f0f-e59dbf5918ab/tool-results/bsq14ek9d.txt"
}
```

```
1	# The datasets this paper is tested on (docs/paper-first.md).
2	schema_version: 1
3	paper: doi:10.1007/s10548-026-01249-9
4	title: 'What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis'
5	datasets:
6	- archive: openneuro
7	  id: ds003947
8	  relation: primary
9	- archive: openneuro
10	  id: ds003944
11	  relation: primary
12	total 11948
13	drwxr-xr-x 2 runner runner    4096 Jan  1 08:32 .
14	drwxr-xr-x 6 runner runner    4096 Jan  1 08:32 ..
15	-rw-r--r-- 1 runner runner  565126 Jan  1  1980 image1.png
16	-rw-r--r-- 1 runner runner  516707 Jan  1  1980 image10.png
17	-rw-r--r-- 1 runner runner  246503 Jan  1  1980 image11.png
18	-rw-r--r-- 1 runner runner 7798724 Jan  1  1980 image12.emf
19	-rw-r--r-- 1 runner runner   50738 Jan  1  1980 image2.png
20	-rw-r--r-- 1 runner runner  343476 Jan  1  1980 image3.png
[... 758 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp; python3 -I -c "
import re
print(re.findall(r'Id=\"(rId\d+)\"[^>]*media[^\"]*',open('word/_rels/document.xml.rels').read()));print(re.findall(r'Id=\"(rId\d+)\"[^>]*Target=\"(media[^\"]*)',open('word/_rels/document.xml.rels').read()))"; pwd; file word/media/*; which libreoffice inkscape convert; head -60 ~/work/encore-registry/encore-registry/claims/du-2026.yaml
```

```
['rId13', 'rId18', 'rId21', 'rId12', 'rId17', 'rId16', 'rId20', 'rId11', 'rId15', 'rId10', 'rId19', 'rId14']
[('rId13', 'media/image4.png'), ('rId18', 'media/image9.png'), ('rId21', 'media/image12.emf'), ('rId12', 'media/image3.png'), ('rId17', 'media/image8.png'), ('rId16', 'media/image7.png'), ('rId20', 'media/image11.png'), ('rId11', 'media/image2.png'), ('rId15', 'media/image6.png'), ('rId10', 'media/image1.png'), ('rId19', 'media/image10.png'), ('rId14', 'media/image5.png')]
/tmp/claude-1001/supp
word/media/image1.png:  PNG image data, 1419 x 872, 8-bit/color RGBA, non-interlaced
word/media/image10.png: PNG image data, 1470 x 1041, 8-bit/color RGBA, non-interlaced
word/media/image11.png: PNG image data, 1066 x 1247, 8-bit/color RGBA, non-interlaced
word/media/image12.emf: Windows Enhanced Metafile (EMF) image data version 0x10000
word/media/image2.png:  PNG image data, 772 x 339, 8-bit/color RGBA, non-interlaced
word/media/image3.png:  PNG image data, 1256 x 874, 8-bit/color RGBA, non-interlaced
word/media/image4.png:  PNG image data, 1246 x 648, 8-bit/color RGBA, non-interlaced
word/media/image5.png:  PNG image data, 1296 x 526, 8-bit/color RGBA, non-interlaced
word/media/image6.png:  PNG image data, 1469 x 608, 8-bit/color RGBA, non-interlaced
word/media/image7.png:  PNG image data, 1469 x 754, 8-bit/color RGBA, non-interlaced
word/media/image8.png:  PNG image data, 2812 x 1374, 8-bit/color RGBA, non-interlaced
word/media/image9.png:  PNG image data, 2618 x 1434, 8-bit/color RGBA, non-interlaced
# Claims for Du, Lai, Hu & Ye (2026), "A Context-Conditional Audit of Trial-Pairing-Dependent
# Neural Gain in Motor-Cortex Decoding", bioRxiv doi:10.64898/2026.08.04.742876, tested on
# DANDI:001201 (LINK) and DANDI:000129 (MC_RTT).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-21,
# protocol as stated in docs/protocol.md (version pilot-18, Reader).
[... 56 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image8.png"
}
```

Result: no output.

## Prompt

[Image: original 2812x1374, displayed at 2000x977. Multiply coordinates by 1.41 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image9.png"
}
```

Result: no output.

**Message**

[Image: original 2618x1434, displayed at 2000x1095. Multiply coordinates by 1.31 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image11.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/supp; python3 -I - <<'E'
import struct,re
d=open('word/media/image12.emf','rb').read()
# EMR_EXTTEXTOUTW=84, scan records
i=0;out=[];types={}
while i<len(d):
    t,s=struct.unpack_from('<II',d,i)
    types[t]=types.get(t,0)+1
    if t==84:
        n,off=struct.unpack_from('<II',d,i+44)
        out.append(d[i+off:i+off+2*n].decode('utf-16le','replace'))
    if s==0:break
    i+=s
print(types);print('|'.join(out)[:6000])
E
which soffice; python3 -c "import PIL;print(PIL.__version__)"; curl -sIL -m 20 https://pmc.ncbi.nlm.nih.gov/articles/PMC13569610/ | head -5; curl -sI -m 20 https://link.springer.com/content/pdf/10.1007/s10548-026-01249-9.pdf | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pmc && cd $TMPDIR/pmc && curl -sL -m 60 -A "Mozilla/5.0" https://pmc.ncbi.nlm.nih.gov/articles/PMC13569610/ -o a.html; ls -la; grep -oE 'https://cdn[^" ]+\.(jpg|png|gif)' a.html | sort -u; grep -oE '<title>[^<]*' a.html; python3 -c "import matplotlib, numpy; print(matplotlib.__version__)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/supp; python3 -I - <<'E'
import struct
d=open('word/media/image12.emf','rb').read()
print(struct.unpack_from('<IIiiiiiiii',d,0))
i=0;k=0
while i<len(d) and k<70:
    t,s=struct.unpack_from('<II',d,i)
    print(t,s,struct.unpack_from('<%di'%min(8,(s-8)//4),d,i+8)); i+=s;k+=1
i=0
while i<len(d):
    t,s=struct.unpack_from('<II',d,i)
    if t in(81,): print('DIB',s,struct.unpack_from('<18i',d,i+8))
    i+=s
E
```

```
(1, 108, 0, 0, 1333, 750, 0, 0, 33828, 19022)
1 108 (0, 0, 1333, 750, 0, 0, 33828, 19022)
70 335252 (335238, 1128875079, 1073741828, 0, 0, 1333, 750, 1)
17 12 (8,)
10 16 (0, 0)
9 16 (12795, 7199)
12 16 (0, 0)
11 16 (1333, 750)
22 12 (24,)
18 12 (1,)
21 12 (4,)
13 16 (0, 0)
75 16 (0, 5)
59 8 ()
27 16 (0, 0)
89 44 (0, 0, -1, -1, 4, 0, 472317952, 472330755)
60 8 ()
67 12 (5,)
59 8 ()
27 16 (0, 0)
[... 53 more lines not kept]
```

**Agent**

PMC returned a reCAPTCHA page. I won't try to get past it, so the main figure images stay unread and the report will say so. The Figure S12 metafile may contain an embedded PDF, so I'm checking that.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/supp; python3 -I - <<'E'
import struct,zlib,re
d=open('word/media/image12.emf','rb').read()
j=d.find(b'%PDF'); e=d.rfind(b'%%EOF'); print(j,e)
if j>0: open('s12.pdf','wb').write(d[j:e+6])
# big DIB -> png
i=0
while i<len(d):
    t,s=struct.unpack_from('<II',d,i)
    if t==81:
        ob,cb,obits,cbits=struct.unpack_from('<4I',d,i+48)
        h=struct.unpack_from('<IiiHHI',d,i+ob);print(h)
        w,hh,bpp=h[1],h[2],h[4];st=((w*bpp+31)//32)*4;b=d[i+obits:i+obits+cbits]
        n=bpp//8;rows=[]
        for y in range(abs(hh)):
            r=b[(abs(hh)-1-y if hh>0 else y)*st:][:w*n]
            o=bytearray(w*3);o[0::3]=r[2::n];o[1::3]=r[1::n];o[2::3]=r[0::n];rows.append(b'\0'+bytes(o))
        c=lambda a,x:struct.pack('>I',len(x))+a+x+struct.pack('>I',zlib.crc32(a+x))
        open('s12.png','wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,abs(hh),8,2,0,0,0))+c(b'IDAT',zlib.compress(b''.join(rows)))+c(b'IEND',b''))
    i+=s
E
ls -la s12*; which pdftotext && pdftotext -layout s12.pdf -
```

```
Exit code 1
164 335352
(40, 1954, 1172, 1, 24, 0)
-rw-r--r-- 1 runner runner  335194 Jan  1 08:32 s12.pdf
-rw-r--r-- 1 runner runner 1070746 Jan  1 08:32 s12.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/s12.pdf"
}
```

```
PDF file read: /tmp/claude-1001/supp/s12.pdf (327.3KB)
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/s12.png"
}
```

Result: no output.

**Agent**

I recovered the ROI to network table from Figure S12. I now have everything the supplement offers, so I'm writing the claims file.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/hdr.txt <<'E'
# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
# value printed inside those figures was not. Claims resting on them record the paper's stated
# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
#
# Code. None is linked ("Analysis scripts are available from the corresponding author upon
# reasonable request"), so none was read. No data file of either dataset was looked at.
#
# Data the paper used, as it reports them. 138 people from the two OpenNeuro datasets (versions
# 1.0.1 of each), retrieved November 29, 2023: 78 with first-episode psychosis (FEP; 23 female) and
# 60 controls (CTR; 26 female). FEP is split into medicated (51) and unmedicated (27, being 14
# drug-free and 13 drug-naive, Table S1). One 5 min resting EEG with eyes open per person, 60-channel
# cap, 1000 Hz, in two channel arrays (listed in the supplement). Scores: MCCB (seven domains and
# overall), WASI (IQ, vocabulary, matrix reasoning), and for FEP SAPS (HALL, DELU, BIZB, PFTD), SANS
# (AFB, ALO, AVA, ANA, ATT) and GAS; age; chlorpromazine equivalents. Every analysis pools both
# datasets, so every claim rests on both.
#
# SHARED METHOD, referred to in the criteria as "the shared pipeline".
# P1 Preprocessing (Methods, Preprocessing): EEGLAB with default settings; 1 Hz high-pass; flat
#    channels removed (5 s); line noise criterion 5; channels correlating below 0.6 with their
#    neighbours removed; ASR; PICARD ICA, ICLabel, non-brain components rejected; removed channels
#    interpolated (spherical); average reference; a second ICA, ICLabel and rejection.
# P2 Sources (Methods, Source Estimation): three-shell OpenMEEG head model on a standard template MRI
#    in Brainstorm; eLORETA; 15,000 sources averaged into the 68 Desikan-Killiany regions.
# P3 Connectivity (Methods, Connectivity Computation): wPLI, 7 to 13 Hz, 600 ms windows with 50%
#    overlap, a 68 x 68 x 979 tensor per person; the static matrix is its mean over windows.
# P4 Graph metrics (Methods, Static Connectivity Metrics; Appendix 2): Brain Connectivity Toolbox,
#    weighted undirected; mean node strength, mean weighted clustering coefficient (geometric mean of
#    triangles) and characteristic path length (CPL, mean shortest weighted path).
# P5 States (Methods, Brain Network States Clustering; Smoothing and Backfitting): lower triangles
#    (2278 values) of all windows of all 138 people concatenated; modified k-means, 200 restarts, 1000
#    iterations, k = 5; backfitting by global map dissimilarity; segments under five windows
#    reassigned to the neighbouring state of highest spatial similarity.
# P6 State metrics (Methods, BNS Metrics and Function; Appendix 3): GCP is the standard deviation of
#    the connectivity values in a window; explained variance of window n is
#    corr(x_n, a_ln)^2 GCP_n^2 / sum GCP^2; coverage, duration and occurrence (number of episodes);
#    strength, clustering coefficient and CPL per window, then mean, SD and coefficient of variation
#    (CV, SD over mean) over the windows of a state.
# P7 Group tests (Methods, Statistical Analysis): two-sample permutation t-tests, 10,000
#    permutations, maximum-statistic FWER correction over the five states within one metric, none
#    across metrics, alpha 0.05. A metric with one value per person (static metrics, total explained
#    variance) has nothing to correct over.
# P8 Correlations (same section): Pearson, same permutation scheme and correction; zeros of symptom
#    scales excluded; residuals of a linear regression on age (all groups) and also chlorpromazine
#    equivalents (medicated FEP); reported only when |r| > 0.5.
#
# OPEN DETAILS that none of the sources fixes, with the readings the text allows. An attempt runs
# the readings that could change an outcome, as the protocol says, and records each as a deviation.
# O1 ICLabel rule for "components classified as non-brain activity": (a) the most probable class is
#    not Brain; (b) EEGLAB's default flags (muscle or eye probability of at least 0.9).
# O2 ASR: the burst threshold is not given, "default settings" points to EEGLAB's default (20).
#    Whether bad time windows were then deleted is not said: (a) kept, which the equal 979 windows per
#    person suggest; (b) deleted by the default rule. How every person comes to 979 windows (about
#    294 s) is not said; taking the first 979 is a standard choice, people with fewer keep what they have.
# O3 Source orientation and averaging: (a) orientation constrained to the cortex, sign-aligned mean
#    (Brainstorm's default); (b) constrained, plain mean. Noise covariance and regularisation: the
#    software's defaults.
# O4 Phase for wPLI: (a) band-pass 7 to 13 Hz and Hilbert on the whole recording, then windows of
#    samples; (b) cross-spectrum within each window. The filter is not named.
# O5 Lengths for CPL: inverse of the weight, the Brain Connectivity Toolbox's convention. Whether
#    matrices are thresholded is not said; no threshold is mentioned, so none is applied.
# O6 k-means input: (a) raw vectors; (b) each window normalised by its GCP. Whether polarity is
#    ignored is not said; the modified k-means it cites ignores it.
# O7 Explained variance per state: Methods define a proportion explained by each state, a sum over its
#    windows; Appendix 3 says "the average of the explained variances of its sample". The range of the
#    residuals in Figure S3 (about -0.1 to 0.2) fits the sum (a); the mean over the state's windows is (b).
# O8 Tails and variances of the t-tests, and tails of the correlation tests: not stated. No directional
#    test is mentioned, so two-tailed; equal variances, the usual form of a two-sample t-test.
# O9 Which variable is residualised: the axes of Figures S3 to S10 are centred on zero for both, so
#    both the metric and the score are. For FEP as a whole, the text gives age alone as covariate.
#
# STATE NUMBERS. k-means returns states in no fixed order, so claims on a numbered state need the
# matching set in bns-topography, and depend on it.
#
# Numbers printed for correlations are recorded under statistics, not expected: they are rounded to
# one digit, and the findings are their sign and significance.
#
# Discrepancies in the paper, for the record. (1) The Methods give mean age 22.9 (SD 4.8) for FEP and
# 22.8 (4.9) for CTR; Table S1 gives them the other way round. (2) Table S1 names Welch's t-test but
# prints 136 degrees of freedom, that of the pooled test. (3) The Results and Discussion place the
# BNS 5 correlations with ATT in unmedicated FEP, the legend of Figure 8 in medicated FEP. (4) Table S4
# lists 11 criteria, the legend inside Figure S11 shows ten (no SV index). (5) The static group
# differences are called significant in the Results; the Discussion says they would not survive
# correction for multiple comparisons. (6) Figure S6 prints a significant correlation of opposite sign
# in medicated FEP (BNS 3 CPL and BIZB, r = -0.6, p = 0.0208) that the text does not mention.
E
cat > $TMPDIR/w/gen.py <<'E'
import yaml,sys,os
W=os.path.dirname(__file__)
C=[]
NC="78 FEP and 60 CTR"; MC="51 medicated FEP and 60 CTR"; UC="27 unmedicated FEP and 60 CTR"
PT="two-sample permutation t-test, 10,000 permutations"; PR="Pearson correlation, permutation test, 10,000 permutations"
FW="maximum-statistic FWER across BNS"
def st(p,rel=None,about=None,test=None,stat=None,cor=None,n=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if cor:d['corrected']=cor
    if n:d['n']=n
    return d
def c(id,statement,source,quote=None,inferred=None,stats=None,expected=None,crit=None,dep=None):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if stats:d['statistics']=stats
    if expected:d['expected']=[dict(quantity=q,value=v,tolerance=t,**({'unit':u} if u else {})) for q,v,t,u in expected]
    if crit:d['criterion']=crit
    if dep:d['depends_on']=dep
    d['datasets']=['openneuro-ds003947','openneuro-ds003944']
    C.append(d)
def corr(items,cor=FW): # (about,r,p)
    return [st(p,about=a,test=PR,stat=f"r = {r}",cor=cor) for a,r,p in items]

c('cohort',"The pooled sample is 78 people with FEP (23 female) and 60 controls (26 female) of similar age, with 51 FEP medicated and 27 unmedicated.",
 "Methods, Participants, paragraphs 1 and 3; Tables S1 and S2",
 quote="The dataset comprised 78 individuals with FEP (23 female; mean age 22.9 ± 4.8 years) and 60 age-matched CTR (26 female; mean age 22.8 ± 4.9 years) ... The FEP group was further subdivided into medicated (n = 51) and unmedicated (n = 27) subgroups",
 stats=[st(0.94,about="age, FEP against CTR",test="Welch's t-test",stat="t136 = 0.07, g = 0.01",n=NC),
        st(0.09,about="sex, FEP against CTR",test="chi-squared test",stat="chi2(1) = 2.84",n=NC)],
 expected=[("FEP participants",78,0,None),("CTR participants",60,0,None),("FEP female",23,0,None),("CTR female",26,0,None),("FEP medicated",51,0,None),("FEP unmedicated",27,0,None),("mean age, FEP",22.9,0.1,"years"),("mean age, CTR",22.8,0.1,"years")],
 crit="Counted over the two datasets together. Counts are exact, so their tolerance is 0; the age tolerance of 0.1 years covers the swap of the two means between the Methods and Table S1. Unmedicated is drug-free plus drug-naive (Table S1, 14 and 13). Reproduced when all counts and both ages match and the t-test on age (Table S1) has p > 0.05. Partially reproduced when the group sizes match but another number does not.")

mc=[("Attention/Vigilance","5.07, g = 0.85",.001,"<"),("Speed of processing","5.67, g = 0.96",.001,"<"),("Working memory","3.48, g = 0.58",.001,"<"),("Verbal learning","5.82, g = 0.99",.001,"<"),("Visual learning","3.13, g = 0.52",.002,None),("Reasoning and problem-solving","3.81, g = 0.64",.001,"<"),("Social cognition","5.71, g = 0.95",.001,"<"),("Overall","6.89, g = 1.15",.001,"<")]
c('tables1-cognition-lower',"FEP score lower than controls on every MCCB domain and on the overall composite, and on WASI full IQ and matrix reasoning, but not on WASI vocabulary.",
 "Supplement, Table S1, WASI and MCCB rows",inferred="Numbers from Table S1 of the supplement; no sentence of the paper states them.",
 stats=[st(p,r,about="MCCB "+a,test="Welch's t-test",stat="t136 = "+s,n=NC) for a,s,p,r in mc]+[
  st(.045,about="WASI full IQ",test="Welch's t-test",stat="t136 = 2.03, g = 0.34",n=NC),
  st(.001,"<",about="WASI matrix reasoning",test="Welch's t-test",stat="t136 = 3.82, g = 0.63",n=NC),
  st(.84,about="WASI vocabulary",test="Welch's t-test",stat="t136 = 0.2, g = 0.03",n=NC)],
 expected=[("MCCB overall, FEP mean",36.8,3.68,None),("MCCB overall, CTR mean",50.1,5.01,None),("MCCB social cognition, FEP mean",44.5,4.45,None),("MCCB social cognition, CTR mean",54.1,5.41,None)],
 crit="Welch's t-test per score, as Table S1's caption names; the pooled test that its 136 degrees of freedom imply is the second reading. How missing scores were handled is not said; they are left out per score. Reproduced when, under one reading, the eight MCCB scores, full IQ and matrix reasoning are lower in FEP at p < 0.05, vocabulary has p > 0.05, and the four means are within tolerance. Partially reproduced when at least eight of the eleven tests agree.")

sy=[("Hallucinations",.14),("Delusions",.45),("Bizarre Behavior",.79),("Positive Formal Thought Disorder",.15),("Affective Flattening or Blunting",.63),("Alogia",.86),("Avolition-Apathy",.31),("Anhedonia-Asociality",.56),("Attention",.85)]
si=[("Hallucinations",.06),("Delusions",.46),("Bizarre Behavior",.39),("Positive Formal Thought Disorder",.88),("Affective Flattening or Blunting",.66),("Alogia",.48),("Avolition-Apathy",.91),("Anhedonia-Asociality",.71),("Attention",.39)]
sp=[("Hallucinations",.22),("Delusions",.96),("Bizarre Behavior",.14),("Positive Formal Thought Disorder",.10),("Affective Flattening or Blunting",.92),("Alogia",.41),("Avolition-Apathy",.16),("Anhedonia-Asociality",.92),("Attention",.14)]
c('tables2-symptoms-not-different',"Medicated and unmedicated FEP do not differ in the presence of SAPS and SANS symptoms, nor in their scores, with or without zero values.",
 "Methods, Statistical Analysis, paragraph 4; Table S2",
 quote="The distribution of symptom presence/absence did not differ significantly between medicated and unmedicated FEP subgroups, nor did psychopathological symptom scores differ between the two subgroups, regardless of the inclusion or exclusion of zero values",
 stats=[st(p,about=a+", presence",test="chi-squared test",n="51 medicated and 27 unmedicated FEP") for a,p in sp]+[st(p,about=a+", score with zeros",test="Welch's t-test",n="51 medicated and 27 unmedicated FEP") for a,p in si]+[st(p,about=a+", score without zeros",test="Welch's t-test",n="FEP with the symptom") for a,p in sy],
 crit="A claim of absence, judged on the tests of Table S2 for the nine SAPS and SANS scales. Presence is a score above zero; chi-squared test on presence (without continuity correction, which the printed chi-squared of 2.22 for 25/26 against 18/9 implies), and Welch's t-tests on scores with and without zeros. Reproduced when none of the 27 tests has p < 0.05; not reproduced when any does. GAS is a separate claim.")
c('tables2-gas-higher-medicated',"The Global Assessment Scale score is higher in medicated than in unmedicated FEP.",
 "Supplement, Table S2, GAS row",inferred="From Table S2 of the supplement; no sentence of the paper states it.",
 stats=[st(.015,test="Welch's t-test",stat="t72 = 2.48, g = 0.55",n="51 medicated and 27 unmedicated FEP")],
 expected=[("GAS, medicated FEP mean",51,5.1,None),("GAS, unmedicated FEP mean",43.5,4.35,None)],
 crit="Welch's t-test (Table S2 caption). Reproduced when medicated FEP are higher at p < 0.05 and both means are within tolerance; partially reproduced when only one of these holds.")

PSD="Absolute power spectral density by Welch's method, 7 to 13 Hz, of the 68 regional time series of steps P1 and P2, in an ANOVA with region as the repeated measure and group and array as between-subject factors, type III sums of squares (Methods, EEG Recordings; Table S3). The paper does not say how a person is assigned an array; the readings are (a) the channel names, matched to the two lists in the supplement; (b) the OpenNeuro dataset. Welch segment length is not given; a standard 2 s with 50% overlap is used. "
c('tables3-array-no-effect',"The two EEG channel arrays do not affect alpha-band power of the source-space regions.",
 "Methods, EEG Recordings; Table S3",quote="This analysis confirmed that the different arrays did not influence the ROIs estimation",
 stats=[st(.197,about="array",test="repeated measures ANOVA, between-subject effect",stat="F(1, 134) = 1.682",n="138 participants"),
        st(.076,about="group by array",test="repeated measures ANOVA, between-subject effect",stat="F(1, 134) = 3.200",n="138 participants")],
 crit=PSD+"A claim of absence. Reproduced when the array effect has p > 0.05, the test the supplement draws the conclusion from; not reproduced otherwise. The interaction is reported too.")
c('tables3-alpha-power-group',"In the same ANOVA, alpha-band power of the source-space regions differs between FEP and controls.",
 "Supplement, Table S3, row 'type'",inferred="From the 'type' row of Table S3; no sentence of the paper comments on it, and the direction is not given.",
 stats=[st(.016,about="group (type)",test="repeated measures ANOVA, between-subject effect",stat="F(1, 134) = 5.920",n="138 participants")],
 crit=PSD+"Reproduced when the group effect has p < 0.05. The direction is reported, not judged.")

c('figs1-nbs-lower-connectivity',"A network-based statistic on the static alpha matrices finds one network of 1694 edges over all 68 regions with lower connectivity in FEP than in controls.",
 "Supplement, Figure S1 (panel A prints the network's size and p); Discussion, Whole-Group Analysis, Group Differences, paragraph 1",
 quote="The NBS analysis provided convergent, though exploratory, support for a trend toward lower alpha connectivity in FEP",
 stats=[st(.05,test="Network-Based Statistic, t-test, 50,000 permutations",corrected:=None,n=NC) if False else st(.05,test="Network-Based Statistic, t-test, 50,000 permutations",n=NC)],
 expected=[("edges in the network",1694,169.4,None),("nodes in the network",68,6.8,None)],
 crit="Shared pipeline, steps P1 to P3, then NBS with a t threshold of 2.5 and 50,000 permutations (Methods, Static Connectivity Metrics). The paper names 'FDR correction', but Figure S1A prints a network with its own p, which is the component test. The readings are (a) NBS component test by extent; (b) by intensity; (c) edge-wise FDR in the NBS toolbox. The contrast is CTR above FEP. Reproduced when, under one reading, there is a single network with p at most 0.05 and both sizes are within tolerance. Partially reproduced when such a network exists with another size.")

ST="Shared pipeline, steps P1 to P4, then the test of P7. "
for k,nm in (('strength','mean node strength'),('clustering','mean clustering coefficient')):
  c(f'fig2-static-{k}-lower',f"Static alpha-band {nm} is lower in FEP than in controls.","Results, FEP vs. CTR, Static Connectivity; Figure 2",
   quote="FEP exhibited significantly lower clustering coefficient, strength, and edge-wise index than CTR",
   stats=[st(.05,"<",test=PT,n=NC)],crit=ST+"Reproduced when the FEP mean is lower with p < 0.05, uncorrected across metrics; not reproduced otherwise.")
c('fig2-static-edgeni-lower',"The edge-wise index (mean connectivity over the edges of the significant NBS network) is lower in FEP than in controls.",
 "Results, FEP vs. CTR, Static Connectivity; Figure 2; Appendix 2, Edgewise index",
 quote="FEP exhibited significantly lower clustering coefficient, strength, and edge-wise index than CTR",
 stats=[st(.05,"<",test=PT,n=NC)],dep=['figs1-nbs-lower-connectivity'],
 crit="Per person, the mean static wPLI over the edges of the network found in figs1-nbs-lower-connectivity (Appendix 2), then the test of P7. Reproduced when the FEP mean is lower with p < 0.05. Not reproduced when it is not, or when NBS gives no network, since the index then does not exist. The edges are chosen for the group difference that is then tested on the same people, so the test is circular; the notes say so.")
c('static-cpl-no-difference',"Static characteristic path length does not differ between FEP and controls.","Results, FEP vs. CTR, Static Connectivity",
 quote="Characteristic path length (CPL) did not differ between groups",stats=[st(.05,">",test=PT,n=NC)],
 crit=ST+"A claim of absence. Reproduced when p > 0.05; not reproduced otherwise. The difference and its direction are reported.")

c('figs11-five-states',"The clustering meta-criterion selects five brain network states as the best solution.",
 "Results, Clustering Results, paragraph 1; Methods, Brain Network States Clustering, paragraph 3; Figure S11B",
 quote="Five distinct BNS were identified from the EEG dynamic connectivity matrices",
 expected=[("number of states with the highest meta-criterion",5,0,None)],
 crit="Step P5 for k = 3 to 7 (200 restarts, 1000 iterations), the 11 validity criteria of Table S4, each ranked over k, and the meta-criterion IQM^2/IQR over criteria (Appendix 4). The tolerance is 0, as the number is a selection. Not fixed by the paper: (a) whether criteria where low is good are reversed before ranking, as the stated aim of agreement implies, or (b) ranked as they are, from lowest to highest as Appendix 4 writes; and whether (c) ranks or (d) values scaled to 0 to 1, as Figure S11A plots, are merged. Appendix 4 restricts the choice to k of 4 or more, while Figure S11 includes 3; both are shown. Reproduced when the maximum is at k = 5 under one combination. The first exploration, k = 2 to 20, is not needed for the claim.")
c('fig3-bns-topography',"Of the five states, two are dominated by default mode nodes (BNS 1 and 3) and three by visual nodes (BNS 2, 4 and 5); BNS 4 is lateralised to the left and BNS 5 to the right hemisphere, and BNS 2 to neither.",
 "Results, Clustering Results; Figure 3",
 quote="BNS 2, 4, and 5 were characterized by greater strength in visual regions. BNS 4 was lateralized to the left hemisphere, whereas BNS 5 showed right-hemisphere lateralization ... BNS 2 showed no significant lateralization. BNS 1 and 3 showed greater strength in DMN nodes",
 crit="Step P5 with k = 5. Node strength of each state's centroid matrix, averaged over the nodes of each of the seven networks of Figure S12 (note that it puts pericalcarine cortex in Other); a network is prevalent when it exceeds the mean plus 1 SD over the seven (Methods, BNS Function). The paper gives no measure of lateralisation; a standard one is used, (left - right)/(left + right) of summed node strength. MATCHING to the paper's numbers, from the Results: among states with VIS the strongest network, the most left-lateralised is BNS 4, the most right-lateralised BNS 5 and the other BNS 2; of the states with DMN the strongest, the one with salience and motor nodes more left-lateralised is BNS 1 and the other BNS 3. Reproduced when VIS is prevalent in three states and DMN in two, with one visual state leaning left and one right. Partially reproduced when both kinds of state occur in other numbers. When the matching is not unique, claims on numbered states are run under every assignment these descriptions allow; the one that fits them best is adopted as an assumption, and when none fits, those claims cannot be judged.")
T='fig3-bns-topography'
DY="Shared pipeline, steps P1 to P7, with states matched as in fig3-bns-topography. "
c('fig4-cpl-cv-bns1-lower',"The coefficient of variation of characteristic path length within BNS 1 is lower in FEP than in controls.",
 "Results, FEP vs. CTR, Dynamic Connectivity, Pairwise Comparisons; Figure 4",
 quote="the only significant difference between FEP and CTR was a lower coefficient of variation of CPL in BNS 1 for FEP",
 stats=[st(.05,"<",test=PT,cor=FW,n=NC)],dep=[T],crit=DY+"Reproduced when the FEP mean is lower with corrected p < 0.05 in BNS 1. Partially reproduced when that holds in the other default mode state only. The five states' results are all shown.")
c('dynamic-no-other-group-difference',"No other state or graph metric differs between FEP and controls; in particular the states' coverage and occurrence are alike in both groups.",
 "Results, FEP vs. CTR, Dynamic Connectivity, Pairwise Comparisons; Discussion, Interpretation of Identified BNS, paragraph 1",
 quote="these five states were observed in both groups without significant differences in coverage",
 stats=[st(.05,">",test=PT,cor=FW,n=NC)],dep=[T],
 crit="Shared pipeline, steps P1 to P7. A claim of absence, over every metric the Methods define other than the CV of CPL in BNS 1: GCP and its CV, explained variance per state and in total, coverage, duration, occurrence, and mean, SD and CV of strength, clustering coefficient and CPL. Reproduced when none has corrected p < 0.05; not reproduced when any does. Coverage and occurrence are reported on their own.")

CO="Shared pipeline, steps P1 to P8{}. "
c('static-no-correlation-whole-group',"Static connectivity metrics correlate with no cognitive or psychopathological score, in FEP as a whole or in controls.",
 "Results, FEP vs. CTR, Correlation Analysis, Static Connectivity",
 quote="No significant correlations were found between static connectivity metrics and cognitive or psychopathological measures in either FEP or CTR",
 stats=[st(.05,">",test=PR,n=NC)],
 crit="Shared pipeline, steps P1 to P4 and P8. A claim of absence, over strength, clustering coefficient, CPL and the edge-wise index (when it exists) with the eight MCCB and three WASI scores in each group, and the nine symptom scales and GAS in FEP. By the paper's rule a correlation counts when p < 0.05 and |r| > 0.5. Reproduced when none counts; not reproduced when any does. Those with p < 0.05 and a smaller |r| are listed.")
c('fig5a-occurrence-bns1-social-cognition',"In controls, but not in FEP, the occurrence of BNS 1 is negatively correlated with the MCCB social cognition score.",
 "Results, FEP vs. CTR, Correlation Analysis, Dynamic Connectivity, paragraph 1; Figure 5A",
 quote="A significant negative correlation was observed between the social cognition score and the mean occurrence of BNS 1 in CTR, but not in FEP",
 stats=[st(.05,"<",about="CTR",test=PR,cor=FW,n="60 CTR"),st(.05,">",about="FEP",test=PR,cor=FW,n="78 FEP")],dep=[T],
 crit=CO.format(", with states matched as in fig3-bns-topography")+"Occurrence is the number of episodes (Methods). Reproduced when in CTR r < -0.5 with corrected p < 0.05 and in FEP p > 0.05. Partially reproduced when CTR has a negative r with p < 0.05 but |r| is at most 0.5, or FEP is significant too.")
c('fig5b-total-ev-pftd',"In FEP, total explained variance is negatively correlated with positive formal thought disorder.",
 "Results, FEP vs. CTR, Correlation Analysis, Dynamic Connectivity, paragraph 2; Figure 5B",
 quote="a significant negative correlation was observed between total explained variance and Positive Formal Thought Disorder (PFTD) scores in FEP",
 stats=[st(.05,"<",test=PR,n="FEP with a PFTD score above zero (29 medicated and 10 unmedicated, Table S2)")],
 crit=CO.format("")+"Zero PFTD scores excluded, residuals on age. Reproduced when r < -0.5 with p < 0.05; partially reproduced when r is negative with p < 0.05 and |r| at most 0.5.")
c('dynamic-no-other-correlation-whole-group',"In the whole groups no other state metric correlates with a cognitive or psychopathological score; none correlates with negative symptoms.",
 "Results, FEP vs. CTR, Correlation Analysis, Dynamic Connectivity, paragraph 3; Discussion, Relationship with Psychopathological Symptoms, paragraph 1",
 quote="No other connectivity-derived features were significantly correlated with cognitive or psychopathological scales",
 stats=[st(.05,">",test=PR,cor=FW,n=NC)],dep=[T],
 crit=CO.format("")+"A claim of absence, over the metrics listed in dynamic-no-other-group-difference and the scores listed in static-no-correlation-whole-group, leaving out the pairs of fig5a and fig5b. A correlation counts when corrected p < 0.05 and |r| > 0.5. Reproduced when none counts; not reproduced when any does.")

c('static-no-subgroup-difference',"Static connectivity does not differ for medicated FEP against controls, unmedicated FEP against controls, or medicated against unmedicated FEP.",
 "Results, Subgroup Analysis, Pairwise Comparisons, Static Connectivity; Figure S1 note",
 quote="No significant differences were observed for any subgroup comparison (medicated FEP vs. CTR, unmedicated FEP vs. CTR, medicated FEP vs. unmedicated FEP)",
 stats=[st(.05,">",test=PT,n="51 medicated FEP, 27 unmedicated FEP and 60 CTR")],
 crit=ST+"A claim of absence, over strength, clustering coefficient and CPL in the three comparisons. NBS with the same settings is run for each too, as the note under Figure S1 reports no significant network. The edge-wise index needs such a network, so it does not exist for the subgroups; computed on the network of all FEP against CTR it is a variant. Reproduced when no test has p < 0.05 and NBS finds no network; not reproduced when any does.")
c('fig6-medicated-total-ev-lower',"Total explained variance is lower in medicated FEP than in controls.",
 "Results, Subgroup Analysis, Pairwise Comparisons, Dynamic Connectivity, paragraph 1; Figure 6, top row",
 quote="Medicated FEP exhibited lower total explained variance and a lower coefficient of variation of CPL in BNS 2 compared to CTR",
 stats=[st(.05,"<",test=PT,n=MC)],crit="Shared pipeline, steps P1 to P7. Total explained variance is the sum over all windows (Methods, Microstate-Derived Metrics). Reproduced when the medicated mean is lower with p < 0.05; not reproduced otherwise.")
c('fig6-medicated-cpl-cv-bns2-lower',"The coefficient of variation of characteristic path length within BNS 2 is lower in medicated FEP than in controls.",
 "Results, Subgroup Analysis, Pairwise Comparisons, Dynamic Connectivity, paragraph 1; Figure 6, top row",
 quote="Medicated FEP exhibited lower total explained variance and a lower coefficient of variation of CPL in BNS 2 compared to CTR",
 stats=[st(.05,"<",test=PT,cor=FW,n=MC)],dep=[T],crit=DY+"Reproduced when the medicated mean is lower with corrected p < 0.05 in BNS 2. Partially reproduced when that holds in another visual state only.")
c('fig6-unmedicated-cpl-cv-bns1-lower',"The coefficient of variation of characteristic path length within BNS 1 is lower in unmedicated FEP than in controls, as in the whole group.",
 "Results, Subgroup Analysis, Pairwise Comparisons, Dynamic Connectivity, paragraph 2; Figure 6, bottom row",
 quote="Unmedicated FEP showed a lower coefficient of variation of CPL in BNS 1 compared to CTR (Fig. 6 , bottom row), replicating the whole-group finding",
 stats=[st(.05,"<",test=PT,cor=FW,n=UC)],dep=[T],crit=DY+"Reproduced when the unmedicated mean is lower with corrected p < 0.05 in BNS 1. Partially reproduced when that holds in the other default mode state only.")
c('dynamic-medicated-unmedicated-no-difference',"No state metric differs between medicated and unmedicated FEP.",
 "Results, Subgroup Analysis, Pairwise Comparisons, Dynamic Connectivity, paragraph 2",
 quote="No significant differences were observed between medicated and unmedicated FEP",
 stats=[st(.05,">",test=PT,cor=FW,n="51 medicated and 27 unmedicated FEP")],
 crit="Shared pipeline, steps P1 to P7. A claim of absence, over all metrics listed in dynamic-no-other-group-difference and the CV of CPL in all states. Reproduced when none has corrected p < 0.05; not reproduced when any does.")

CS=CO.format(", with states matched as in fig3-bns-topography")
ALL="Reproduced when every correlation listed under statistics has the printed sign, |r| > 0.5 and {}p < 0.05. Partially reproduced when at least half of them do."
c('static-no-cognition-correlation-subgroups',"Static connectivity metrics do not correlate with cognitive scores in medicated or unmedicated FEP.",
 "Results, Subgroup Analysis, Correlation Analysis, Cognition",quote="No significant correlations were observed between static connectivity metrics and cognitive measures",
 stats=[st(.05,">",test=PR,n="51 medicated and 27 unmedicated FEP")],
 crit="Shared pipeline, steps P1 to P4 and P8. A claim of absence, over strength, clustering coefficient and CPL with the eight MCCB and three WASI scores in each subgroup. A correlation counts when p < 0.05 and |r| > 0.5. Reproduced when none counts; not reproduced when any does.")
for i,(k,s,b,sg,sym) in enumerate((('fig7a-coverage-bns2-social-cognition','coverage of BNS 2','negative','r < -0.5','A'),('fig7b-occurrence-bns5-social-cognition','occurrence of BNS 5','positive','r > 0.5','B'))):
  c(k,f"In unmedicated FEP the {s} has a {b} correlation with the MCCB social cognition score.",f"Results, Subgroup Analysis, Correlation Analysis, Cognition; Figure 7{sym}",
   quote="In unmedicated FEP, coverage of BNS 2 was negatively correlated with social cognition, whereas mean occurrence of BNS 5 was positively correlated with social cognition",
   stats=[st(.05,"<",test=PR,cor=FW,n="27 unmedicated FEP")],dep=[T],
   crit=CS+f"Reproduced when {sg} with corrected p < 0.05 in unmedicated FEP. Partially reproduced when the sign and p hold with a smaller |r|. Medicated FEP are shown beside them, as in the figure.")
c('figs3-gcp-ev-cognition',"Further state metrics correlate with cognition in the subgroups: explained variance of BNS 2 (negative) and BNS 5 (positive) with social cognition and the CV of GCP in BNS 2 with working memory (negative) in unmedicated FEP, and explained variance of BNS 5 with visual learning (negative) in medicated FEP.",
 "Results, Subgroup Analysis, Correlation Analysis, Cognition; Figure S3",
 quote="Additional correlations between connectivity-derived measures (GCP and explained variance) and social cognition, working memory, and visual learning scores are reported in the supplementary material",
 stats=corr([("unmedicated, BNS 2 explained variance and social cognition","-0.6",.0086),("unmedicated, BNS 5 explained variance and social cognition","0.5",.0476),("unmedicated, BNS 2 CV of GCP and working memory","-0.5",.0424),("medicated, BNS 5 explained variance and visual learning","-0.5",.0014)]),
 dep=[T],crit=CS+ALL.format("corrected "))
def tri(g,sc,ps,r): return [(f"{g}, strength and {sc}",r[0],ps[0]),(f"{g}, clustering coefficient and {sc}",r[1],ps[1]),(f"{g}, CPL and {sc}",r[2],ps[2])]
SC="Shared pipeline, steps P1 to P4 and P8. Zero scores excluded. "
c('figs4-static-pftd-medicated',"In medicated FEP, static strength and clustering coefficient correlate negatively and CPL positively with positive formal thought disorder.",
 "Results, Subgroup Analysis, Positive Symptoms; Figure S4, top row",quote="In medicated FEP, strength and clustering coefficient were negatively correlated, and CPL was positively correlated with PFTD",
 stats=corr(tri("medicated","PFTD",(.0102,.0084,.0068),("-0.5","-0.5","0.5")),None),crit=SC+ALL.format(""))
c('figs4-static-bizb-unmedicated',"In unmedicated FEP, static strength and clustering coefficient correlate negatively and CPL positively with bizarre behavior.",
 "Results, Subgroup Analysis, Positive Symptoms; Figure S4, bottom row",quote="A similar pattern was observed in unmedicated FEP with bizarre behavior (BIZB) scales",
 stats=corr(tri("unmedicated","BIZB",(.0232,.0268,.0298),("-0.5","-0.5","0.5")),None),crit=SC+ALL.format(""))
c('figs5-gcp-bizb-unmedicated',"In unmedicated FEP, GCP in BNS 1 to 4 correlates negatively with bizarre behavior.",
 "Results, Subgroup Analysis, Positive Symptoms; Figure S5, top row",
 quote="Significant correlations with positive symptoms were observed, particularly with BIZB in unmedicated FEP, for connectivity-derived metrics (GCP and explained variance) and graph theory metrics across most BNS",
 stats=corr([(f"unmedicated, GCP of BNS {i} and BIZB",r,p) for i,r,p in ((1,"-0.5",.0402),(2,"-0.6",.014),(3,"-0.6",.0146),(4,"-0.6",.022))]),dep=[T],
 crit=CS+"GCP of a state is its mean over the state's windows. "+ALL.format("corrected ")+" The text also names explained variance, but no figure or number shows which state's; it is reported, not judged.")
c('figs6-graph-bizb-unmedicated',"In unmedicated FEP, CPL of BNS 2 to 5 and the CV of strength and clustering coefficient in BNS 2 correlate positively, and mean strength and clustering coefficient of BNS 4 negatively, with bizarre behavior.",
 "Results, Subgroup Analysis, Positive Symptoms; Figure S6",
 quote="Significant correlations with positive symptoms were observed, particularly with BIZB in unmedicated FEP, for connectivity-derived metrics (GCP and explained variance) and graph theory metrics across most BNS",
 stats=corr([(f"unmedicated, {a} and BIZB",r,p) for a,r,p in (("CPL of BNS 2","0.7",.01),("CPL of BNS 3","0.6",.0164),("CPL of BNS 4","0.7",.0124),("CPL of BNS 5","0.6",.031),("CV of strength in BNS 2","0.6",.0328),("CV of clustering coefficient in BNS 2","0.6",.0158),("strength of BNS 4","-0.6",.041),("clustering coefficient of BNS 4","-0.6",.0456))]),dep=[T],
 crit=CS+ALL.format("corrected ")+" The result without points beyond 1.5 IQR, which a note under the figure mentions, is a variant.")
c('figs5-gcp-cv-bns5-hallucinations',"In unmedicated FEP, the CV of GCP in BNS 5 correlates negatively with hallucination scores.",
 "Results, Subgroup Analysis, Positive Symptoms; Figure S5, bottom row",quote="In BNS 5, the coefficient of variation of GCP was negatively correlated with hallucination scores in unmedicated FEP",
 stats=corr([("unmedicated, CV of GCP in BNS 5 and HALL","-0.6",.021)]),dep=[T],
 crit=CS+"Reproduced when r < -0.5 with corrected p < 0.05 in unmedicated FEP; partially reproduced when the sign and p hold with a smaller |r|.")
c('figs5-total-ev-pftd-medicated',"In medicated FEP, total explained variance correlates negatively with positive formal thought disorder.",
 "Results, Subgroup Analysis, Positive Symptoms; Figure S5, bottom row",quote="In medicated FEP, total explained variance was negatively correlated with PFTD",
 stats=corr([("medicated, total explained variance and PFTD","-0.5",.0094)],None),
 crit=CO.format("")+"Residuals on age and chlorpromazine equivalents. Reproduced when r < -0.5 with p < 0.05 in medicated FEP; partially reproduced when the sign and p hold with a smaller |r|.")
for sc,nm,ps,rr,row in (("ANA","anhedonia-asociality",(.001,.0004,.0004),("-0.7","-0.7","0.7"),"top"),("AVA","avolition-apathy",(.0006,.0004,.0018),("-0.7","-0.7","0.6"),"bottom")):
  c(f'figs7-static-{sc.lower()}-unmedicated',f"In unmedicated FEP, static strength and clustering coefficient correlate negatively and CPL positively with {nm}.",
   f"Results, Subgroup Analysis, Negative Symptoms; Figure S7, {row} row",
   quote="In unmedicated FEP, strength and clustering coefficient were negatively correlated, and CPL was positively correlated with anhedonia-asociality (ANA) and avolition-apathy (AVA) scales",
   stats=corr(tri("unmedicated",sc,ps,rr),None),crit=SC+ALL.format(""))
DQ="The same directional pattern was observed across most BNS for both connectivity-derived and graph theory metrics, with particularly strong correlations for ANA and AVA"
for sc,nm,f,g,t in (("ANA","anhedonia-asociality","S8",(("-0.6",.0052),("-0.6",.0154),("-0.6",.0138),("-0.7",.002),("-0.6",.0118)),("-0.6",.0054)),("AVA","avolition-apathy","S9",(("-0.6",.005),("-0.7",.0024),("-0.6",.0072),("-0.6",.0056),("-0.5",.019)),("-0.5",.0114))):
  c(f'fig{f.lower()}-gcp-{sc.lower()}-unmedicated',f"In unmedicated FEP, GCP in all five states and total explained variance correlate negatively with {nm}.",
   f"Results, Subgroup Analysis, Negative Symptoms; Figure {f}",quote=DQ,
   stats=corr([(f"unmedicated, GCP of BNS {i+1} and {sc}",r,p) for i,(r,p) in enumerate(g)])+corr([(f"unmedicated, total explained variance and {sc}",*t)],None),
   crit=CO.format("")+"GCP of a state is its mean over the state's windows. All five states are tested, so the result does not hang on their numbering. Correction over states applies to GCP, not to total explained variance. "+ALL.format(""))
g=((2,("-0.6","-0.6","0.6"),(.013,.0162,.008)),(3,("-0.7","-0.7","0.7"),(.0034,.0028,.0028)),(4,("-0.7","-0.7","0.7"),(.0002,.0014,.0022)))
c('figs10-graph-ava-unmedicated',"In unmedicated FEP, mean strength and clustering coefficient of BNS 2, 3 and 4 correlate negatively, and their CPL positively, with avolition-apathy.",
 "Results, Subgroup Analysis, Negative Symptoms; Figure S10",quote=DQ,
 stats=corr([x for i,r,p in g for x in tri(f"unmedicated, BNS {i}","AVA",p,r)]),dep=[T],
 crit=CS+ALL.format("corrected ")+" The result without points beyond 1.5 IQR, which a note under the figure mentions, is a variant.")
OP="The paper's text does not say which graph metrics, nor their signs; Figure 8 was not available to this reader. The three the Methods define are tested as state means, the form Figure S10 uses, and the signs are those of the 'same directional pattern' the section describes (strength and clustering coefficient negative, CPL positive). "
c('fig8a-graph-bns5-alogia',"In unmedicated FEP, graph metrics of BNS 5 correlate strongly with alogia.",
 "Results, Subgroup Analysis, Negative Symptoms; Figure 8A",quote="graph theory metrics of BNS 5 showed strong correlations with alogia (ALO) and attention deficit (ATT) in unmedicated FEP",
 stats=[st(.05,"<",test=PR,cor=FW,n="unmedicated FEP with an ALO score above zero (16, Table S2)")],dep=[T],
 crit=CS+OP+"Reproduced when at least two of the three have |r| > 0.5 with corrected p < 0.05 and those signs; partially reproduced when one does. SD and CV are shown as variants.")
c('fig8b-graph-bns5-attention',"In unmedicated FEP, graph metrics of BNS 5 correlate strongly with the SANS attention score.",
 "Results, Subgroup Analysis, Negative Symptoms; Figure 8B",quote="graph theory metrics of BNS 5 showed strong correlations with alogia (ALO) and attention deficit (ATT) in unmedicated FEP",
 stats=[st(.05,"<",test=PR,cor=FW,n="unmedicated FEP with an ATT score above zero (17, Table S2)")],dep=[T],
 crit=CS+OP+"The group is (a) unmedicated FEP, as the Results and Discussion say, or (b) medicated FEP, as the legend of Figure 8 can be read. Reproduced when, in one of these, at least two of the three have |r| > 0.5 with corrected p < 0.05 and those signs; partially reproduced when one does. The notes say which group matches.")
c('fig8b-temporal-bns4-attention',"In medicated FEP, temporal measures of BNS 4 correlate positively with the SANS attention score.",
 "Results, Subgroup Analysis, Negative Symptoms; Figure 8B",quote="In medicated FEP, temporal measures of BNS 4 were positively correlated with ATT",
 stats=[st(.05,"<",test=PR,cor=FW,n="medicated FEP with an ATT score above zero (40, Table S2)")],dep=[T],
 crit=CS+"The text does not say which temporal measures; the Methods name three, coverage, duration and occurrence, and the plural means at least two. Reproduced when at least two have r > 0.5 with corrected p < 0.05; partially reproduced when one does.")

c('figs2-pca-dimensionality',"The 91 connectivity metrics are strongly interdependent: five principal components explain 62% and ten explain 79% of their variance, and their effective dimensionality is 9.6.",
 "Methods, Statistical Analysis, paragraph 6; Appendix 1; Figure S2",
 quote="The first 5 principal components explained 62%, and the first 10 explained 79% of the total variance; the effective dimensionality of the metric space, estimated as the participation ratio of the eigenvalue spectrum, was 9.6",
 expected=[("variance explained by 5 components",62,6.2,"%"),("variance explained by 10 components",79,7.9,"%"),("participation ratio",9.6,0.96,None)],
 crit="Shared pipeline, steps P1 to P6, then PCA over the 138 people and the participation ratio (sum of eigenvalues squared, over the sum of squared eigenvalues). The paper does not list the 91 metrics. 91 is 18 per state for five states plus total explained variance; the Methods name 16 per state at most (mean, SD and CV of strength, clustering coefficient, CPL and GCP; explained variance, coverage, duration, occurrence). The readings are (a) these 16 per state plus total explained variance, 81 in all; (b) the same with SD and CV of duration, 91 in all. Scaling is not stated either, so each is run on (c) z-scored metrics, the usual choice for mixed units, and (d) unscaled ones. Reproduced when all three values are within tolerance under one combination; partially reproduced when two are.")
class D(yaml.SafeDumper):
    def ignore_aliases(self,d):return True
    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,True)
body=yaml.dump(dict(schema_version=2,paper="doi:10.1007/s10548-026-01249-9",claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=98)
t=open(W+'/hdr.txt').read()+body
assert '—' not in t and 'rather' not in t.lower()
open('claims/aubonnet-2026.yaml','w').write(t)
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/gen.py';s=open(p).read()
s=s.replace('''st(.05,test="Network-Based Statistic, t-test, 50,000 permutations",corrected:=None,n=NC) if False else ''','')
s=s.replace("matching set in bns-topography","matching set in fig3-bns-topography");open(p,'w').write(s)
p=p.replace('gen.py','hdr.txt');s=open(p).read().replace("matching set in bns-topography","matching set in fig3-bns-topography");open(p,'w').write(s)
E
python3 $TMPDIR/w/gen.py && python tools/claims_check.py claims/aubonnet-2026.yaml paper/10.1007-s10548-026-01249-9.txt; git status --short; grep -n "'.*: " claims/aubonnet-2026.yaml | head; grep -c "^  criterion" claims/aubonnet-2026.yaml; grep -c "^  statistics" claims/aubonnet-2026.yaml; grep -c "^  inferred" claims/aubonnet-2026.yaml; sed -n 110,175p claims/aubonnet-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/gen.py';s=open(p).read()
s=s.replace("    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,True)\n","")
for a,b in (("from the Results: among","as the Results describe them, is as follows. Among"),("MATCHING to","Matching to"),("cognition in the subgroups: explained","cognition in the subgroups, namely explained"),("strongly interdependent: five","strongly interdependent, as five"),("other than the CV of CPL in BNS 1: GCP","other than the CV of CPL in BNS 1, namely GCP")):
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python3 $TMPDIR/w/gen.py && python tools/claims_check.py claims/aubonnet-2026.yaml paper/10.1007-s10548-026-01249-9.txt
# supplement table text for values printed in Tables S1-S3
python3 -I - <<'E'
import re,os
x=open('/tmp/claude-1001/supp/word/document.xml',encoding='utf8').read()
open('/tmp/claude-1001/w/supp.txt','w').write(re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',x)))
E
echo ---; python tools/claims_check.py claims/aubonnet-2026.yaml paper/10.1007-s10548-026-01249-9.txt $TMPDIR/w/supp.txt
python3 - <<'E'
import yaml
t=open('claims/aubonnet-2026.yaml').read();c=yaml.safe_load(t)['claims']
ids={x['id'] for x in c}
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
def w(o):
    if isinstance(o,str) and ': ' in o: print('COLON',o[:90])
    elif isinstance(o,dict): [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
w(c)
E
sed -n 92,130p claims/aubonnet-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
s=open(W+'gen.py').read();a="Not fixed by the paper: (a) whether";assert a in s
open(W+'gen.py','w').write(s.replace(a,"The paper does not fix (a) whether"))
h=open(W+'hdr.txt').read();a="# one digit, and the findings are their sign and significance.\n";assert a in h
open(W+'hdr.txt','w').write(h.replace(a,a+"# tools/claims_check.py does not find the p-values of Tables S1 to S3 and Figures S3 to S10 in the main\n# text; they were confirmed by reading the supplement's tables and figure images.\n"))
E
python3 $TMPDIR/w/gen.py; python tools/claims_check.py claims/aubonnet-2026.yaml paper/10.1007-s10548-026-01249-9.txt | grep -v "VALUE NOT"; sed -n '/id: figs11/,/datasets/p;/id: figs1-nbs/,/datasets/p;/id: figs2/,$p' claims/aubonnet-2026.yaml; grep -c "—" claims/aubonnet-2026.yaml; grep -ci rather claims/aubonnet-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/aubonnet-2026.yaml` with 43 claims, and the quote checker finds all 40 quotes in the main text. Nothing is committed.

**Text read**
- **Main text:** the PubMed Central version of the article (PMC13569610), including Methods.
- **Supplement:** the docx, with Figures S1–S12, Tables S1–S4 and Appendices 1–4. I read the r and p values inside Figures S3–S10 from the images.
- **Code:** the paper links none (scripts are "available upon reasonable request"), so none was read.
- **Dataset:** I did not look at any dataset files.

**Claims**

| | Count |
|---|---|
| Claims, all resting on both datasets | 43 |
| With a quote | 40 |
| Marked `inferred` (numbers only in supplement tables) | 3 |
| With statistics | 40 (118 p-values) |
| With a criterion | 43 |
| With expected values | 6 |

The checker exits non-zero. It reports 93 p-values as "not found, confirm by reading", because they appear only in the supplement:
- 47 are found when the supplement's text is added to the check.
- The other 46 are printed only inside Figures S3–S10, and I read them from the images.
- There are no schema or quote errors.

**Details the paper leaves open** (readings are in the file's header or in the criteria)
- **Preprocessing:** ICLabel rejection rule (most probable class, or EEGLAB's default flags), and whether bad time windows were deleted or kept. The ASR threshold is not stated, so EEGLAB's default is used.
- **Sources and connectivity:** how sources are averaged into regions (sign-aligned or plain mean), and how phase is computed for wPLI (Hilbert on the whole recording, or per-window spectra). The path-length convention is also unstated, so the toolbox's is used.
- **States:**
  - Whether the k-means input is raw or normalised.
  - Direction and scaling of the validity criteria.
  - Explained variance as a sum or an average.
  - No lateralisation measure is given. I set a standard one, plus a rule for matching states to the paper's BNS numbers.
- **Statistics:**
  - NBS by extent, by intensity or by edge-wise FDR.
  - Test tails are not stated, so two-tailed is used.
  - How each person is assigned to a channel array (channel names or dataset).
  - Which 91 metrics enter the PCA, and how they are scaled.
- **Figure 8:** which graph and temporal metrics are meant. The text places the BNS 5 attention correlations in unmedicated FEP, while the legend can be read as medicated FEP.

**Missing from the paper's files**
- No PDF or image of main Figures 2–8 was supplied, and PMC returned a reCAPTCHA page, which I did not try to get past. Any r or p values printed in those figures are unread. Claims resting on them use the paper's 0.05 threshold as a bound and its |r| > 0.5 reporting rule.
- If you can supply those images, check Figures 5, 7 and 8 first.

The header also lists six inconsistencies within the paper. Examples are mean ages swapped between the Methods and Table S1, and static group differences called significant although the Discussion says they would not survive multiple-comparison correction.

## End of run

33 turns, 4 minutes, $1.94 at API prices, result: success.
