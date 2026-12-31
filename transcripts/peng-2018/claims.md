# peng-2018 · claims · run 52768669676

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims tools; wc paper/*.txt; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md; ls schemas
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2018.00394.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls attempts papers datasets 2>/dev/null | grep -i -E 'peng|5777'; grep -rl "ds005777" --include=* . 2>/dev/null | head; git show --stat HEAD | head -20
```

```
total 13364
drwxr-xr-x  2 runner runner     4096 Dec 30 14:41 .
drwxr-xr-x 20 runner runner     4096 Dec 30 14:42 ..
-rw-r--r--  1 runner runner 13614439 Dec 30 14:41 10.3389-fnhum.2018.00394.supp-Data_Sheet_1.docx
-rw-r--r--  1 runner runner    60151 Dec 30 14:41 10.3389-fnhum.2018.00394.txt
./.git/index
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds005777.yaml
./papers/datasets/peng-2018.yaml
./transcripts/match/openneuro-ds005777/paper-match-report.md
./transcripts/match/openneuro-ds005777/paper-match.md
commit 7bb7904f94a96b3a351a4adb946b53cd42e3d93e
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Wed Dec 30 09:20:00 2026 -0500

    Paper match for OPENNEURO:ds005777: matched
    
    From attempt/openneuro-ds005777 (docs/pipeline.md, step 1).

[... 13 more lines not kept]
```

**Agent**

The supplement is there as a .docx that hasn't been turned into text. I'll extract it in an isolated directory, and read the dataset listing entry.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && unzip -q -o "$OLDPWD/paper/10.3389-fnhum.2018.00394.supp-Data_Sheet_1.docx" && ls -la word/media; cd "$OLDPWD"; mkdir -p $TMPDIR/scr; cat > $TMPDIR/scr/x.py <<'E'
import re,sys,html
x=open(sys.argv[1],encoding='utf8').read()
# drop fallback duplicates, keep para, row, cell structure
x=re.sub(r'<mc:Fallback>.*?</mc:Fallback>','',x,flags=re.S)
x=re.sub(r'<w:tab/>','\t',x)
x=re.sub(r'<a:blip [^>]*r:embed="([^"]+)"[^>]*>',r'[IMG \1]',x)
x=re.sub(r'</w:p>(?=\s*</w:tc>)','',x)
x=re.sub(r'</w:tc>',' | ',x); x=re.sub(r'</w:tr>|</w:p>','\n',x)
print(re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>','',x))))
E
python3 -I $TMPDIR/scr/x.py $TMPDIR/supp/word/document.xml; grep -o 'Id="[^"]*"[^>]*media[^"]*"' $TMPDIR/supp/word/_rels/document.xml.rels; cat papers/datasets/peng-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A25 'peng-2018\|fnhum.2018.00394' papers/manifest.yaml | head -60; ls -t claims | grep -v peng | head -5; grep -l 'fNIRS\|HOMER' claims/*.yaml; which libreoffice soffice pdftotext
```

```
Exit code 1
6690:  - doi: 10.3389/fnhum.2018.00394
6691-    status: stored
6692-    version: as served by PubMed Central
6693-    source: PubMed Central (PMC6186992, open access JATS)
6694-    pdf: false
6695-    supplements: 1
6696-  openneuro-ds005783:
6697-  - doi: 10.1162/imag_a_00424
6698-    status: stored
6699-    version: as served by PubMed Central
6700-    source: PubMed Central (PMC12319941, JATS)
6701-    pdf: false
6702-    supplements: 1
6703-  openneuro-ds005851:
6704-  - doi: 10.1016/j.neurobiolaging.2014.02.008
6705-    status: stored
6706-    version: as served by PubMed Central
6707-    source: PubMed Central (PMC4024196, JATS)
6708-    pdf: false
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp/word/media; python3 -I -c "
from PIL import Image
import glob
for i in range(1,23):
    f=glob.glob(f'image{i}.*')[0]
    if f.endswith('.x.png'): continue
    im=Image.open(f); print(f,im.size)
    im=im.convert('RGB'); im.thumbnail((1500,1500)); im.save(f'image{i}.x.png')
"; cd - >/dev/null; mkdir -p $TMPDIR/web; curl -sS -m 40 -o $TMPDIR/web/p.html -w '%{http_code} %{size_download}\n' https://www.frontiersin.org/articles/10.3389/fnhum.2018.00394/full; curl -sS -m 40 -L -o $TMPDIR/web/p.pdf -w '%{http_code} %{size_download} %{content_type}\n' https://www.frontiersin.org/articles/10.3389/fnhum.2018.00394/pdf; echo $TMPDIR
```

**Agent calls Bash**

```bash
head -c 9000 claims/moffat-2025.yaml; python3 -I - <<'E'
L=[l.strip() for l in open('paper/10.3389-fnhum.2018.00394.txt',encoding='utf8')]
a=max(i for i,l in enumerate(L) if l=='#SUB'); b=L.index('Subtotal')
v=[int(x) for x in L[a:b] if x.isdigit()]
nums=[x for x in v]
i=nums.index(1)
rows=[]
rest=[int(x) for x in L[[k for k in range(a,b) if L[k]=='I'][-1]+1:b] if x.isdigit()]
for k in range(0,len(rest),17): rows.append(rest[k:k+17]); print(rows[-1])
print([sum(c) for c in zip(*rows)])
E
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent**

The publisher's PDF is openly available, which matters because Figures 3 to 9 aren't in the stored text. I'll read their annotations there.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/p.pdf",
 "pages": "3-10"
}
```

```
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
```

**Agent calls Bash**

```bash
which convert magick ffmpeg pdftoppm mutool gs tiff2png; python3 -c "
for m in ('fitz','pypdf','cv2','matplotlib','tifffile','numpy','imageio'):
    try: __import__(m); print(m)
    except Exception as e: pass"; file $TMPDIR/supp/word/media/*.tiff
```

```
/tmp/claude-1001/supp/word/media/image1.tiff: TIFF image data, big-endian, direntries=18, width=1004, height=429, bps=0, compression=LZW, PhotometricInterpretation=RGB, orientation=upper-left
/tmp/claude-1001/supp/word/media/image2.tiff: TIFF image data, big-endian, direntries=18, width=2125, height=941, bps=6, compression=LZW, PhotometricInterpretation=RGB, orientation=upper-left
/tmp/claude-1001/supp/word/media/image3.tiff: TIFF image data, big-endian, direntries=18, width=2125, height=941, bps=6, compression=LZW, PhotometricInterpretation=RGB, orientation=upper-left
/tmp/claude-1001/supp/word/media/image4.tiff: TIFF image data, big-endian, direntries=18, width=2125, height=1379, bps=34, compression=LZW, PhotometricInterpretation=RGB, orientation=upper-left
```

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/lib pillow pymupdf 2>&1 | tail -3; cat > $TMPDIR/scr/r.py <<'E'
import sys; sys.path.insert(0,'/tmp/claude-1001/lib')
import fitz
from PIL import Image
d=fitz.open('/tmp/claude-1001/web/p.pdf')
for i,p in enumerate(d):
    t=p.get_text()
    print(i+1,[l[:70] for l in t.split('\n') if l.startswith(('FIGURE','TABLE'))])
    if 'FIGURE' in t: p.get_pixmap(dpi=170).save(f'/tmp/claude-1001/web/pg{i+1}.png')
open('/tmp/claude-1001/web/p.txt','w').write('\n'.join(p.get_text() for p in d))
for i in range(1,5):
    im=Image.open(f'/tmp/claude-1001/supp/word/media/image{i}.tiff').convert('RGB'); im.thumbnail((1500,1500)); im.save(f'/tmp/claude-1001/web/s{i}.png')
E
python3 -I $TMPDIR/scr/r.py; grep -n '247\|239\|github\|code' $TMPDIR/web/p.txt | head
```

```
/tmp/claude-1001/lib/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
1 []
2 []
3 []
4 ['FIGURE 1 | Experimental design. At each visit, four functional near in', 'FIGURE 2 | Optode arrangement over frontal lobe (medial brodmann area ']
5 []
6 ['TABLE 1 | Number of electrical stimulation trials included in the anal']
7 ['FIGURE 3 | Estimated hemodynamic response functions (HRFs) in the pre-']
8 ['FIGURE 4 | Morphine and Placebo effects on noxious stimuli in medial B']
9 ['FIGURE 5 | HbO contrast maps in the medial BA 10 associated with noxio']
10 ['FIGURE 6 | Morphine and placebo responses to innocuous stimuli in medi']
11 ['FIGURE 7 | Estimated HRFs in the pre-treatment scans in the contralate']
12 ['FIGURE 8 | Morphine and placebo effects on the fNIRS-measured S1 respo']
13 ['FIGURE 9 | HbO contrast maps in the right S1 associated with noxious s']
14 []
15 []
16 []
17 []
361:a total number of 242 noxious stimuli and 239 innocuous
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/s4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image15.png"
}
```

Result: no output.

## Prompt

[Image: original 2125x941, displayed at 2000x886. Multiply coordinates by 1.06 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/pg6.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/s3.png"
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

**Message**

[Image: original 2125x1379, displayed at 2000x1298. Multiply coordinates by 1.06 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image10.png"
}
```

Result: no output.

**Message**

[Image: original 2125x1275, displayed at 2000x1200. Multiply coordinates by 1.06 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image11.png"
}
```

Result: no output.

**Message**

[Image: original 2125x1275, displayed at 2000x1200. Multiply coordinates by 1.06 to map to original image.]

**Agent calls Bash**

```bash
sed -n '/Data Pre-processing/,/^RESULTS/p' $TMPDIR/web/p.txt | head -150 | grep -n -i 'nirs10\|homer\|http' ; python3 -I $TMPDIR/scr/x.py $TMPDIR/supp/word/document.xml > $TMPDIR/scr/supp.txt; wc $TMPDIR/scr/supp.txt
```

```
4:HOMER2 (Huppert et al., 2009) implemented in Matlab
7:function in HOMER2, which monitors the changes in signal
55:This was conducted with the Matlab toolbox nirs10 (Peng et al.,
  62 1464 8860 /tmp/claude-1001/scr/supp.txt
```

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/pw.py <<'E'
import random,math
random.seed(1)
def tcdfsim(n=11,N=200000):
    out=[]
    for _ in range(N):
        z=random.gauss(0,1); c=random.gammavariate((n-1)/2,2); out.append((z,math.sqrt(c/(n-1))))
    return out
s=tcdfsim()
def power(d,crit,two=False): return sum((z+d)/q>crit or (two and (z+d)/q<-crit) for z,q in s)/len(s)
for lab,t in (('p.006 1-tail',3.09),('p.03 1-tail',2.12),('p.03 2-tail',2.53)):
    print(lab,'power 1t',round(power(t,1.812),3),'2t',round(power(t,2.228,True),3))
E
python3 -I $TMPDIR/scr/pw.py
cat > claims/peng-2018.yaml <<'E'
# Claims for Peng et al. (2018), "Morphine Attenuates fNIRS Signal Associated With Painful Stimuli
# in the Medial Frontopolar Cortex (medial BA 10)", Frontiers in Human Neuroscience 12:394,
# doi:10.3389/fnhum.2018.00394, tested on OPENNEURO:ds005777.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC6186992, open access JATS,
# flattened), main text with Methods and legends, and the supplement (Data_Sheet_1.docx,
# Supplementary Figures 1 to 21 and Supplementary Table 1). The stored text holds no main figures
# and no PDF was stored, so Figures 1 to 9 were read from the publisher's open PDF of the same
# article (frontiersin.org). The dataset's data and file list were not looked at. No analysis had
# been run when these criteria were written.
#
# Code. The paper links no analysis code. It names toolboxes only: HOMER2 (Huppert et al., 2009) for
# pre-processing and the HRF, nirs10 (Peng et al., 2014; built on SPM8 and NIRS-SPM) for the GLM, and
# G*Power 3.1 for power. No repository or commit was read. The Methods refer to Peng et al. (2018b)
# for details of the HRF and short separation regression; that paper was not supplied or read.
#
# Data the paper used. 14 healthy right-handed men (22 to 37 years) in a double blind, randomized
# crossover of oral morphine (15 mg) and placebo, two visits 3 weeks to 2 months apart. 11 subjects
# were analysed; three were discarded for unreliable frontal measures and are not identified. Each
# visit has four scans of about 6 min (pre-scan, and 30, 60 and 90 min after the pill), each with six
# noxious (rated 7/10) and six innocuous (3/10) electrical stimuli to the left thumb, 5 s on and 25 s
# rest, random order. CW7 system (TechEn), 690 and 830 nm, 24 channels of 30 mm, with nine 8 mm
# short separation detectors. Channels (Figures 2, 3 and 7): C1 to C8 left lateral PFC, C9 to C16
# medial BA 10, C17 to C24 right S1. VAS ratings come from five randomly selected subjects.
#
# Methods the paper fixes, used by every fNIRS claim (Methods, Data Pre-processing and HRF
# Estimation). Optical density; HOMER2 automatic artifact detection; any stimulus from 20 s before an
# artifact to 5 s after it is left out; no motion correction, except targeted PCA for the placebo
# visit of subject 1; third-order Butterworth low-pass at 0.5 Hz; modified Beer-Lambert law; HbT is
# HbO + HbR. HRF by ordinary least squares on Gaussians (SD 1 s, spacing 1 s), with the most
# correlated short separation channel and a third-order polynomial drift as regressors.
# NORMALIZED HRF: per subject, visit and channel, the four HRFs are divided by the magnitude of the
# pre-scan peak or nadir found 2 to 15 s after the stimulus.
# GLM (Methods, General Linear Model Analysis): the noise- and drift-corrected time course, high-pass
# at 0.01 Hz (4th-order Butterworth) and low-pass with the shape of the canonical HRF, on SPM8
# canonical regressors for noxious and innocuous stimuli and a constant; betas interpolated to
# the frontal, right, left and dorsal views; two-tailed t-test per pixel; group maps by
# precision-weighted averaging, fixed effects, peak-FDR corrected at p < 0.05.
#
# Details the paper leaves open, named by number in the criteria:
#   O1 artifact detection. The HOMER2 thresholds, and what the manual review changed, are not given,
#      nor whether one bad channel removes a stimulus for all channels. Readings (a) the default
#      thresholds of the HOMER2 function, an artifact in any analysed channel of the region removing
#      the stimulus; (b) the same thresholds, channel by channel; (c) exclusion marks made by the
#      authors, if the recordings carry them. Supplementary Table 1 and Table 1 give different
#      noxious counts for the same scans (subject 2, 60 min morphine, 4 against 6), so exclusion
#      was not one list for the whole head. Table 1 is the check on the choice.
#   O2 HRF magnitude. The Figure 4, 6 and 8 legends and the power paragraph average the HRF over a
#      window (7 to 10 s for BA 10, 5 to 7 s for S1); the Results also say "nadir magnitudes" and
#      "nadir values". Readings (a) the window mean; (b) the nadir (peak for S1) within the 2 to 15 s
#      search window. (a) is the better supported for Figures 4, 6 and 8.
#   O3 peak or nadir for normalizing. The paper takes the highest value "of a hemoglobin concentration
#      increase (or the lowest value if a decrease was observed)" without saying how that is decided.
#      Readings (a) per channel, the extreme with the larger absolute value; (b) the nadir for all BA 10
#      channels and the peak for all S1 channels. In both, the divisor is a magnitude, so that a
#      decrease stays negative (Figure 4).
#   O4 combining the two pre-scans. Readings (a) one HRF estimated from both runs together; (b) the
#      mean of the two visits' HRFs.
#   O5 the BA 10 (or S1) area of the subject-level t extremes. The area is shown by a circle in
#      the figures and not defined. Readings (a) all pixels of the interpolated view that lie among the
#      region's eight channels; (b) the eight channels themselves; (c) only the channels selected in
#      the HRF analysis (C10, 14, 15, 16; or C18, 19).
#   O6 the between-visit test. The HRF comparison names no test. Readings (a) a one-tailed paired
#      t-test, as named for the within-visit comparison; (b) a two-tailed paired t-test.
#   O7 which subjects. The three discarded subjects are not identified. If the data hold more than 11,
#      readings (a) the 11 that the data's own marks or Table 1 counts identify; (b) all subjects.
#   O8 GLM degrees of freedom and serial correlation. Not stated; the HRF-shaped low-pass is the
#      precoloring of NIRS-SPM (Ye et al., 2009), so its effective degrees of freedom are used, with
#      ordinary degrees of freedom as a second reading.
#   Standard choices, said to be so: HRF drawn and estimated from 2 s before to 20 s after onset, as
#   in the figures; path length factors at the HOMER2 defaults; short separation correlation taken
#   on the same chromophore. The author records each as a deviation.
# Where readings of a method detail give different outcomes, the protocol's rule applies (Reader, step
# 3). Claims of absence are judged on the paper's test alone, with O2 (a) and O3 (a) and the rest shown
# as variants. No multiple comparison correction is reported for any scan comparison.
#
# Inconsistencies in the paper. The text counts 247 innocuous stimuli in placebo visits, but Table 1
# sums to 248 (62 + 63 + 61 + 62). The Figure 6 legend says "over the S1" for data its title and
# the Results place in medial BA 10; the Results are followed.
#
# Bar heights given as "read off the figure" are the reader's approximate readings. They are for
# comparison and never decide a claim. Not made into claims: the statement that HbO was more
# reliable than HbR and the inconsistent GLM maps for innocuous stimuli (neither is shown), and
# Supplementary Figures 2, 6 to 9, 12 to 14 and 16 to 21, for which the paper states no result.
schema_version: 2
dataset:
  archive: openneuro
  id: ds005777
paper: doi:10.3389/fnhum.2018.00394
claims:
- id: table1-trial-counts
  statement: Data of 11 of the 14 subjects were analysed, with 242 noxious and 239 innocuous stimuli in
    morphine visits and 221 noxious and 247 innocuous stimuli in placebo visits left after artifact
    exclusion.
  source: Results, Data Included in the Analysis, paragraph 1; Table 1
  quote: The data of the remaining 11 subjects ... were included in the subsequent analysis, which
    contained a total number of 242 noxious stimuli and 239 innocuous stimuli during morphine visits and
    221 noxious stimuli and 247 innocuous stimuli during placebo visits after exclusion for artifacts
  expected:
  - quantity: subjects analysed
    value: 11
    tolerance: 0
  - quantity: noxious stimuli kept, morphine visits
    value: 242
    tolerance: 24.2
  - quantity: innocuous stimuli kept, morphine visits
    value: 239
    tolerance: 23.9
  - quantity: noxious stimuli kept, placebo visits
    value: 221
    tolerance: 22.1
  - quantity: innocuous stimuli kept, placebo visits
    value: 247
    tolerance: 24.7
  criterion: Count the stimuli kept after the exclusion rule of the Methods (any stimulus from 20 s
    before an artifact to 5 s after it). Open details are the detection settings (O1) and the
    subjects (O7). Reproduced when the subject count and all four totals are within tolerance under one
    reading. Six stimuli of each kind in 44 scans would give 264 before exclusion, which is itself within
    10% of 242 and 239, so the count per scan is also shown beside Table 1 and the number of stimuli
    removed is reported. Table 1 sums to 248 for the last total, inside the tolerance. The subject count is
    exact, so its tolerance is 0.
- id: fig3a-noxious-ba10-decrease
  statement: Before any drug, noxious stimuli lowered HbO over the medial frontopolar cortex, with HRF
    nadirs significantly below zero in four channels (C10, C14, C15 and C16).
  source: Results, Localized Hemodynamic Response to Electrical Stimuli in Normal Conditions, paragraph
    1; Figure 3A
  quote: the nadir magnitudes of the HRFs to noxious stimuli from four channels (C10, 14, 15 and 16,
    highlighted in yellow in Figure 3A ) in the pre-scans were seen to be statistically lower than zero
    (one-tailed t -test, p < 0.05)
  statistics:
  - about: HRF nadir against zero, each of C10, C14, C15 and C16
    test: one-tailed t-test
    p: 0.05
    p_relation: "<"
    n: 11 subjects, pre-scans of both visits combined
  criterion: HbO HRFs to noxious stimuli, not normalized (Figure 3 is in micromolar), pre-scans of both
    visits combined per subject (O4), channels C9 to C16. One-tailed t-test across subjects of the
    nadir magnitude against zero at p < 0.05, per channel, uncorrected as in the paper. How the nadir is
    measured is open. Readings (a) the mean from 7 to 10 s, the paper's window for BA 10 magnitudes; (b)
    each subject's minimum from 2 to 15 s; (c) each subject's value at the time of the group nadir.
    Reading (b) is biased below zero, so it is shown but cannot carry the claim alone. Reproduced
    when C10, C14, C15 and C16 are all significant; partially reproduced when two or three are; not
    reproduced otherwise. Which of C9, C11, C12 and C13 are significant is reported, as the paper
    finds none. O1 and O7 also apply.
- id: fig3a-innocuous-weaker
  statement: In the pre-scans, innocuous stimuli also lowered HbO in some medial BA 10 channels, but the
    responses were generally much weaker than those to noxious stimuli.
  source: Results, Localized Hemodynamic Response to Electrical Stimuli in Normal Conditions, paragraph
    2; Figure 3A
  quote: Deactivations in the medial BA 10 in response to innocuous stimuli were also observed in some of
    the channels. However, the responses were generally much weaker than those to noxious stimuli
  criterion: The paper reports no test. From the group-average HbO HRFs of Figure 3A (pre-scans of both
    visits combined, O4, not normalized), take the mean from 7 to 10 s, the paper's BA 10 window (Figure 4
    legend), in each channel C9 to C16 for both stimulus types. Reproduced when the noxious response is
    more negative than the innocuous one in most (at least five) of the eight channels, including the
    four highlighted ones, and at least one channel has a negative innocuous response; partially
    reproduced when the noxious response is more negative in most channels but one of the highlighted
    channels fails. "Generally" is read as most channels. A paired comparison across subjects is shown as
    a variant. O1 and O7 also apply.
- id: fig3b-lateral-pfc-no-response
  statement: The left lateral PFC showed no significant HbO change to noxious or innocuous stimuli in the
    pre-scans.
  source: Results, Localized Hemodynamic Response to Electrical Stimuli in Normal Conditions, paragraph
    3; Figure 3B
  quote: we did not obtain any significant change of HbO concentration in the lateral PFC associated with
    either noxious or innocuous stimuli in the pre-scans (Figure 3B )
  criterion: A claim of absence. The sentence names no test; the only channel-wise test the paper names
    for Figure 3 is the t-test of the HRF magnitude against zero at p < 0.05 used for Figure 3A, so
    that is the test. Channels C1 to C8, pre-scans combined (O4), both stimulus types, HRFs not
    normalized, magnitude as the mean from 7 to 10 s. The paper's test is one-tailed for a decrease;
    since "any significant change" covers increases too, a two-tailed test is shown as a variant.
    Reproduced when no channel is significant for either stimulus type; not reproduced when any is. The
    size of the largest response is given either way. O1 and O7 also apply.
- id: fig4c-morphine-60min-attenuation
  statement: In morphine visits, the medial BA 10 HbO decrease to noxious stimuli was significantly
    smaller 60 min after morphine than in the pre-scan.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 2
    (within-visit comparison); Figure 4A and 4C
  quote: reaching the maximum at 60 min after the administration of morphine ( p = 0.006 for HRF
    magnitudes compared with those of the pre-scans from a one-tailed paired t -test)
  statistics:
  - about: HRF magnitude, 60 min post-scan against pre-scan, morphine visits
    test: one-tailed paired t-test
    p: 0.006
    n: 11 subjects
  criterion: Normalized HbO HRFs to noxious stimuli, averaged over C10, C14, C15 and C16 within subject
    (Results, paragraph 1 and Figure 3 text), then the magnitude per scan (O2). One-tailed paired
    t-test across subjects, 60 min against pre-scan, for a less negative value at 60 min. Reproduced
    when p < 0.05. Not reproduced when it is not, or when the difference has the other sign. O1, O3 and O7
    also apply. Under O2 (b) with O3 (b) the pre-scan value is -1 in every channel by construction, which
    the notebook says. Read off Figure 4C, the means are about -0.72 (pre-scan) and -0.16 (60 min).
- id: fig4a-inverted-u
  statement: The attenuation of the BA 10 response after morphine followed an inverted U over time, with
    its maximum at 60 min.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 2; Figure 4A
    and 4C
  quote: such attenuation was seen to exhibit an inverted U-shape, i.e., reaching the maximum at 60 min
    after the administration of morphine
  criterion: The paper reports no test of the shape. Same measure as fig4c-morphine-60min-attenuation,
    group means per scan in morphine visits. Attenuation is the post-scan mean minus the pre-scan mean.
    Reproduced when attenuation is positive at 30, 60 and 90 min and largest at 60 min; partially
    reproduced when it is largest at 60 min but not positive at 30 or at 90 min; not reproduced when the
    largest is at another time. O1, O2, O3 and O7 apply. Read off Figure 4C, the morphine means are
    about -0.72, -0.51, -0.16 and -0.30.
- id: fig4b-placebo-decreases
  statement: In placebo visits, HbO over medial BA 10 clearly decreased after noxious stimuli in all four
    scans.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 2; Figure 4B
  quote: During the visits when placebo was given, the subjects showed clear HbO decreases over the medial
    BA 10 following noxious stimuli in all four scan sessions
  criterion: The paper reports no test for this sentence. Normalized HbO HRF to noxious stimuli averaged
    over C10, C14, C15 and C16 and then over subjects, placebo visits. "Clear" is judged by the paper's own
    test of a decrease (Figure 3 text), a one-tailed t-test across subjects of the 7 to 10 s
    mean below zero at p < 0.05. Reproduced when all four scans pass; partially reproduced when all four
    means are negative but one or more tests fail; not reproduced when any mean is not negative. O1, O3 and
    O7 apply. Read off Figure 4C, the means are about -0.58, -0.63, -0.67 and -0.45.
- id: fig4c-placebo-no-change
  statement: In placebo visits, the BA 10 response to noxious stimuli did not differ significantly between
    the pre-scan and any of the three post-scans.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 2; Figure 4C
  quote: No statistical significance was seen when we compared the nadir values of the pre-scan HRF to
    those of any of the three post-scan HRFs
  criterion: A claim of absence, judged on the paper's within-visit test, the one-tailed paired t-test
    for attenuation at p < 0.05 (paragraph 2), pre-scan against each post-scan, placebo visits, same
    measure as fig4c-morphine-60min-attenuation. The Figure 4C legend gives the 7 to 10 s mean and the
    sentence says "nadir values"; the 7 to 10 s mean decides, and the nadir (O2 b) and a
    two-tailed test are shown as variants. Reproduced when none of the three tests is significant; not
    reproduced when any is. The three differences are reported. O1 and O7 also apply.
- id: fig4c-morphine-vs-placebo-60min
  statement: At 60 min, the BA 10 HbO decrease to noxious stimuli was significantly weaker in morphine
    visits than in placebo visits.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 3
    (between-visit comparison); Figure 4C
  quote: medial BA 10 elicited much weaker deactivation responses to noxious stimuli at 30 min, 60 min and
    90 min after the administration of oral morphine relative to placebo. Statistical significance was
    obtained between 60 min post-scans ( p = 0.03)
  statistics:
  - about: HRF magnitude at 60 min, morphine against placebo visits
    p: 0.03
    n: 11 subjects
  criterion: Same measure as fig4c-morphine-60min-attenuation, 60 min post-scans, morphine against placebo
    within subject. The test is not named (O6). Reproduced when the morphine value is less negative and
    p < 0.05. O1, O2, O3 and O7 also apply.
- id: fig4c-weaker-at-all-post-scans
  statement: BA 10 deactivation to noxious stimuli was weaker after morphine than after placebo at each of
    30, 60 and 90 min.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 3; Figure 4C
  quote: medial BA 10 elicited much weaker deactivation responses to noxious stimuli at 30 min, 60 min and
    90 min after the administration of oral morphine relative to placebo
  criterion: A claim about direction; the paper has significance at 60 min only, which is the claim
    fig4c-morphine-vs-placebo-60min. Same measure, group means. Reproduced when the morphine mean is less
    negative than the placebo mean at all three post-scans; partially reproduced when at two of them,
    60 min included; not reproduced otherwise. O1, O2, O3 and O7 apply. Read off Figure 4C, morphine
    against placebo is about -0.51 and -0.63, -0.16 and -0.67, -0.30 and -0.45.
- id: fig4c-pre-scans-equal
  statement: The BA 10 response to noxious stimuli did not differ between morphine and placebo visits in the
    pre-scans.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 3; Figure 4C
  quote: While no difference in the HRF magnitudes could be found in the pre-scans
  criterion: A claim of absence. Same measure and between-visit comparison as
    fig4c-morphine-vs-placebo-60min, on the pre-scans, at p < 0.05. The paper names no test (O6); as "no
    difference" has no direction, the two-tailed paired t-test decides and the one-tailed tests
    are shown. Reproduced when it is not significant; not reproduced when it is. Normalizing sets each
    pre-scan extreme to one, which hides a difference between visits, so the test on HRFs that are not
    normalized is shown as a variant. O1 and O7 also apply.
- id: fig4-post-hoc-power
  statement: A post hoc power analysis gave a power of 89% for the pre-scan against 60 min comparison within
    morphine visits and 62% for morphine against placebo at 60 min.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 4
  quote: Assuming a significance level of 0.05, we obtained a power of 89% in the within-visit comparison
    ... and a power of 62% in the between-visit comparison
  expected:
  - quantity: power, pre-scan against 60 min, morphine visits
    value: 89
    tolerance: 8.9
    unit: percent
  - quantity: power, morphine against placebo at 60 min
    value: 62
    tolerance: 6.2
    unit: percent
  criterion: Effect sizes from the HRF magnitudes from 7 to 10 s after noxious stimulus onset, as the
    paragraph states, for 11 subjects at alpha 0.05, with the G*Power method for a t-test of paired
    means. The tail is open. Readings (a) one-tailed, the test named for the within-visit
    comparison; (b) two-tailed. Reproduced when both powers are within tolerance under one reading;
    partially reproduced when one is. O1, O3 and O7 also apply. Post hoc power is a function of the p-value,
    so this claim is not independent of the two comparisons it rests on.
  depends_on:
  - fig4c-morphine-60min-attenuation
  - fig4c-morphine-vs-placebo-60min
- id: fig5a-morphine-maps
  statement: In group t-maps, noxious stimuli gave a significant HbO deactivation over medial BA 10 before
    morphine, attenuated at 30 min, absent at 60 min, and back at 90 min with lower absolute t-scores and
    a smaller extent.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 5; Figure 5A
  quote: Before morphine was administered, we observed a significant HbO deactivation over the medial BA 10
    following noxious stimuli. The HbO deactivation in response to pain was attenuated at 30 min after
    morphine was given. At 60 min after morphine administration, no significant HbO deactivation cluster
    could be located in the medial BA 10. The HbO deactivation cluster reappeared at 90 min after morphine
    administration but with much lower absolute values of the t -scores and a much smaller spatial extent
  criterion: Group HbO t-maps for noxious stimuli by the GLM of the Methods, frontal view, fixed-effect
    precision-weighted averaging, peak-FDR corrected at p < 0.05, morphine visits. For each scan record
    whether a significant negative cluster lies in medial BA 10 (O5 a), its minimum t and its area.
    Reproduced when (1) the pre-scan has a cluster, (2) the 30 min minimum t is less negative than the
    pre-scan's, (3) 60 min has no cluster, and (4) 90 min has a cluster with a less negative minimum t and a
    smaller area than the pre-scan. Partially reproduced when (1) holds and 60 min has the least negative
    minimum t of the four scans, but another part fails. The interpolation kernel is not given; if
    the maps cannot be made, the channel-level group t over C9 to C16 with FDR over the channels is shown
    as a variant. O1, O7 and O8 also apply. The colour scale of Figure 5A runs from -2.6 to -7.4.
- id: fig5b-placebo-maps
  statement: In placebo visits, significant HbO deactivation clusters to noxious stimuli were present over
    medial BA 10 in all four scans.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 5; Figure 5B
  quote: During the visits when the subjects received oral placebo, we were able to locate significant HbO
    deactivation clusters over the medial BA 10 in response to noxious stimuli in all of the four scans
  criterion: Same maps and threshold as fig5a-morphine-maps, placebo visits. Reproduced when all four scans
    have a significant negative cluster in medial BA 10; partially reproduced when three do; not
    reproduced otherwise. The minimum t and area per scan are reported, as the paper says no clear trend
    of attenuation was seen. O1, O5, O7 and O8 apply.
- id: fig5c-min-t-within-morphine
  statement: The subjects' minimum t-scores in medial BA 10 were significantly less negative at 60 min and at
    90 min after morphine than in the pre-scan.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 5; Figure 5C
  quote: Statistical significance in the minimum of t -scores of the medial BA 10 deactivations was seen
    between the pre-scans and 60 min post-scans ( p = 0.03 from one-tailed Wilcoxon Signed Rank Test) and
    between the pre-scans and the 90 min post-scans ( p = 0.02)
  statistics:
  - about: minimum t-score, pre-scan against 60 min, morphine visits
    test: one-tailed Wilcoxon signed rank test
    p: 0.03
    n: 11 subjects
  - about: minimum t-score, pre-scan against 90 min, morphine visits
    test: one-tailed Wilcoxon signed rank test
    p: 0.02
    n: 11 subjects
  criterion: From each subject's HbO GLM t-map for noxious stimuli, the minimum t in medial BA 10 (O5) per
    scan. One-tailed Wilcoxon signed rank test across subjects for a less negative value after morphine;
    the test is named for 60 min and taken to be the same for 90 min. Reproduced when both have p < 0.05;
    partially reproduced when one does. O1, O7 and O8 apply. Read off Figure 5C, the morphine means are
    about -3.2, -2.4, -1.9 and -1.9.
- id: fig5c-min-t-morphine-vs-placebo
  statement: At 60 min, the subjects' negative t-scores in medial BA 10 were weaker after morphine than after
    placebo (p = 0.05).
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 6; Figure 5C
  quote: we observed statistically lower negative t -scores in the medial BA 10 at 60 min after the
    administration of morphine than placebo ( p = 0.05)
  statistics:
  - about: minimum t-score at 60 min, morphine against placebo visits
    test: nonparametric test (Results, paragraph 5), not named for this comparison
    p: 0.05
    n: 11 subjects
  criterion: Minimum t as in fig5c-min-t-within-morphine, 60 min post-scans, paired within subject. "Lower
    negative" is read as a smaller absolute value, as Figure 5C shows (about -1.9 for morphine and -3.3 for
    placebo, read off the figure). The test is a Wilcoxon signed rank test, the nonparametric test the
    paper uses for these values. The tail is open. Readings (a) one-tailed, as for the within-visit
    tests; (b) two-tailed. The threshold is p at or below 0.05 after rounding to two decimals, as the
    legend marks p of 0.05 or less. Reproduced when the morphine value is less negative and the test
    passes. O1, O5, O7 and O8 also apply.
- id: fig6-innocuous-no-modulation
  statement: Neither morphine nor placebo changed the medial BA 10 response to innocuous stimuli; no pair of
    scans differed significantly.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 7; Figure 6
  quote: We did not observe a clear modulation pattern of the medial BA 10 response to innocuous stimuli by
    the administration of either morphine or placebo (Figure 6 ) ... no statistical significance between any
    pair of scans
  criterion: A claim of absence. Normalized HbO HRFs to innocuous stimuli over C10, C14, C15 and C16, mean from
    7 to 10 s after onset (Figure 6 legend). The test is not named for this figure; the paper's test for
    the same measure in Figure 4 is the paired t-test at p < 0.05. "Any pair of scans" is read as the six
    pairs of scans within each visit and the four morphine against placebo pairs. As a pair has no set
    direction, a two-tailed test decides and the one-tailed test for attenuation is shown. Reproduced when
    no pair is significant; not reproduced when any is. No correction is applied, as the paper reports
    none. The differences are reported. O1 and O7 also apply. Each HRF is normalized to the pre-scan HRF to
    innocuous stimuli, the reading that fits the Methods, as the paper does not say so.
- id: fig6-innocuous-larger-at-30min
  statement: The HbO decrease to innocuous stimuli tended to be larger 30 min after the pill than in the
    pre-scan, in both morphine and placebo visits.
  source: Results, Effect of Oral Morphine on the HRF of Medial BA 10 Pain Signals, paragraph 7; Figure 6
  quote: the post-scan HRFs showed an even more significant decrease in the HbO response to innocuous stimuli
    compared with the pre-scan HRF in both morphine and placebo visits, specifically at 30 min after
    drug/placebo administration
  criterion: A trend the paper reports without a significant test. Same measure as
    fig6-innocuous-no-modulation, group means. Reproduced when the 30 min mean is more negative than the
    pre-scan mean in both visits; partially reproduced in one visit only. O1, O2, O3 and O7 apply. Read off
    Figure 6C, pre-scan against 30 min is about -0.24 and -0.54 for morphine, -0.15 and -0.37 for placebo.
- id: s1-responders
  statement: Clear HbO increases to noxious stimuli in the contralateral (right) S1 before any drug were found
    in 5 of the 11 subjects (2, 3, 4, 6 and 11), whose data held 93 noxious stimuli in morphine visits and
    91 in placebo visits.
  source: Results, Response to Electrical Stimuli Over the Primary Somatosensory Cortex, paragraph 1;
    Supplementary Table 1
  quote: we located clear HbO increases in the contralateral S1 following noxious stimuli in normal conditions
    ... in 5 out of the 11 subjects (Subject #2, #3, #4, #6 and #11). The HbO data of these five subjects,
    which contained a total number of 93 noxious stimuli in the morphine visits and 91 noxious stimuli in
    the placebo visits
  expected:
  - quantity: subjects with a clear S1 increase
    value: 5
    tolerance: 0.5
  - quantity: noxious stimuli kept in these subjects, morphine visits
    value: 93
    tolerance: 9.3
  - quantity: noxious stimuli kept in these subjects, placebo visits
    value: 91
    tolerance: 9.1
  criterion: The paper does not define "clear". Pre-scan HbO response to noxious stimuli in C17 to C24.
    Readings the text allows (a) a subject whose GLM t-map (two-tailed, p < 0.05, Methods) has a positive
    cluster in right S1 in the pre-scans; (b) a subject whose pre-scan HRF, both visits combined, has a
    positive 5 to 7 s mean over C18 and C19, the channels and window the paper uses for S1.
    Reproduced when, under one reading, five subjects qualify and both stimulus totals are within
    tolerance; partially reproduced when only the count of subjects or only the totals (for the paper's
    five subjects) match. Whether they are the same subjects can be told only if the data keep the
    paper's numbering, or if Table 1 counts identify them. O1 and O7 also apply.
- id: fig7-s1-channels
  statement: In these five subjects, C18 and C19 were the right S1 channels with the strongest HbO increase to
    noxious stimuli in the pre-scans.
  source: Results, Response to Electrical Stimuli Over the Primary Somatosensory Cortex, paragraph 2; Figure
    7
  quote: An initial channel-wise HRF analysis revealed two channels (C18 and C19) that showed the most
    significant HbO response to pain (Figure 7 )
  criterion: HbO HRFs to noxious stimuli in C17 to C24, pre-scans of both visits combined (O4), averaged over
    the five subjects the paper names. The measure behind "most significant" is open. Readings (a) the
    5 to 7 s mean, the S1 window of the Figure 8 legend; (b) the peak from 2 to 15 s; (c) the t-value across
    subjects of (a). Reproduced when C18 and C19 rank first and second of the eight channels, in either
    order; partially reproduced when one of them is in the top two. O1 also applies.
- id: fig8c-s1-morphine-attenuation
  statement: In morphine visits, the right S1 HbO increase to noxious stimuli was significantly smaller at 30
    min and at 60 min than in the pre-scan.
  source: Results, Response to Electrical Stimuli Over the Primary Somatosensory Cortex, paragraph 3; Figure
    8A and 8C
  quote: we obtained statistical significance when comparing the HRF magnitudes (5–7 s after stimulus onset)
    between the pre-scan and the 30 min post-scan ( p = 0.02 from one-tailed paired t -test) and between the
    pre-scan and the 60 min post-scan ( p = 0.02)
  statistics:
  - about: S1 HRF magnitude, pre-scan against 30 min, morphine visits
    test: one-tailed paired t-test
    p: 0.02
    n: 5 subjects
  - about: S1 HRF magnitude, pre-scan against 60 min, morphine visits
    test: one-tailed paired t-test
    p: 0.02
    n: 5 subjects
  criterion: Normalized HbO HRFs to noxious stimuli averaged over C18 and C19, then the mean from 5 to 7 s after
    onset, in the five subjects the paper names (2, 3, 4, 6 and 11). One-tailed paired t-test for a smaller
    value after morphine. Reproduced when both comparisons have p < 0.05; partially reproduced when one
    does. O1 and O3 apply. If the paper's subject numbers cannot be matched, the subjects come from
    s1-responders and the outcome rests on that selection. Read off Figure 8C, the morphine means are about
    0.64, 0.20, 0.21 and 0.49.
  depends_on:
  - s1-responders
- id: fig8c-s1-placebo-no-change
  statement: In placebo visits, the right S1 response to noxious stimuli did not differ significantly between
    scans.
  source: Results, Response to Electrical Stimuli Over the Primary Somatosensory Cortex, paragraph 3; Figure
    8B and 8C
  quote: the administration of an oral placebo seemed to result in a much less significant attenuation of the
    S1 response to pain, with no statistical significance observed between scans
  criterion: A claim of absence, judged on the test the paper uses for S1 magnitudes, the one-tailed paired
    t-test for attenuation at p < 0.05, pre-scan against each post-scan, placebo visits, same subjects,
    channels and window as fig8c-s1-morphine-attenuation. Reproduced when none is significant; not
    reproduced when any is. "Between scans" could also cover pairs of post-scans; these, two-tailed, are
    shown as variants. The differences are reported. With five subjects the test has little power, which the
    notes say.
  depends_on:
  - s1-responders
- id: fig9-s1-maps
  statement: Group t-maps also showed that the right S1 HbO activation to noxious stimuli was attenuated after
    morphine.
  source: Results, Response to Electrical Stimuli Over the Primary Somatosensory Cortex, paragraph 3; Figure 9
  quote: Both the HRF analysis and the contrast maps showed an attenuation of the HbO increase to noxious
    stimuli in the contralateral S1 at the group level with the administration of oral morphine
  criterion: Group HbO t-maps of the five subjects, right view, GLM and group method of the Methods, peak-FDR
    corrected at p < 0.05, or |t| > 3 where peak-FDR finds no threshold (Figure 9 legend). Record for each
    scan of the morphine visits whether right S1 (O5) has a positive cluster, and its maximum t. Reproduced
    when the pre-scan has a cluster and the maximum t is lower at both 30 and 60 min than in the pre-scan;
    partially reproduced when lower at one of them. Figure 9A shows a small cluster at 30 min, none at 60
    min and one again at 90 min; Figure 9B shows a cluster in all four placebo scans; both are compared and
    reported. The paper marks no significant difference in Figure 9C. O1 and O8 also apply.
  depends_on:
  - s1-responders
- id: recovery-90min
  statement: The response to noxious stimuli recovered at 90 min after morphine in both medial BA 10 and right
    S1, which the authors take as evidence against habituation.
  source: Discussion, Limitations, Pain habituation; Figures 4, 5, 8 and 9
  quote: we observed a recovery of the pain response in both the medial BA 10 and the right S1 in the 90 min
    post-scan
  criterion: The paper reports no test. In morphine visits, group mean HRF magnitudes, 7 to 10 s in BA 10
    (C10, C14, C15 and C16) and 5 to 7 s in S1 (C18 and C19), as in the Figure 4 and 8 legends. Recovery is
    read as a larger response at 90 min than at 60 min, that is more negative in BA 10 and more positive in
    S1. Reproduced when both hold; partially reproduced when one does. The group t-maps of Figures 5A and 9A
    are shown as a variant. In Figure 5C the mean minimum t is about the same at 60 and 90 min, so the
    subject-level t-scores are not used to judge. O1, O3 and O7 apply.
  depends_on:
  - s1-responders
- id: figs1-vas-lower-after-morphine
  statement: In five subjects who gave ratings, the pain rating of the noxious stimuli fell after morphine, most
    at 60 min, while placebo visits showed no trend.
  source: Results, Data Included in the Analysis, paragraph 2; Supplementary Figure 1
  quote: We observed lower VAS ratings for electrical pain after the subjects took morphine comparing with the
    ratings prior to morphine administration, with the greatest reduction seen at 60 min post-morphine ... no
    trend in the changes of the VAS rating of the perceived electrical pain was observed during the visits
    when oral placebo was given
  criterion: Mean VAS rating per scan and visit over the five rated subjects. The paper reports no test of the
    trend. Reproduced when, in morphine visits, the 60 min mean is the lowest of the four and the 30 min
    mean is also below the pre-scan, and in placebo visits the lowest post-scan mean is not at 60 min or the
    fall at 60 min is smaller than under morphine. Partially reproduced when only the morphine part
    holds. Read off Supplementary Figure 1, the means are about 5.9, 5.6, 5.4 and 5.9 for morphine and 5.9,
    5.6, 5.8 and 5.8 for placebo, so the 90 min mean is not below the pre-scan in the paper either. Needs
    the ratings; the paper does not say where they are deposited.
- id: figs1-vas-not-significant
  statement: The fall in pain ratings after morphine was larger than after placebo, but the difference between
    the visits was not significant.
  source: Discussion, Pain Rating and BA 10 Response, paragraph 1; Supplementary Figure 1
  quote: the difference between the two visits did not reach statistical significance ( p > 0.05 in one-tailed
    paired t -test)
  statistics:
  - about: decrease in VAS rating, morphine against placebo visits
    test: one-tailed paired t-test
    p: 0.05
    p_relation: ">"
    n: 5 subjects
  criterion: A claim of absence, judged on a one-tailed paired t-test at p < 0.05 of the decrease from the
    pre-scan, morphine against placebo, over the five rated subjects. The scan compared is not stated. 60
    min, where the paper puts the greatest reduction, decides; 30 min, 90 min and the mean of the three
    post-scans are shown as variants. Reproduced when the test is not significant; not reproduced when it
    is. The mean difference and its direction are reported. Needs the ratings, as
    figs1-vas-lower-after-morphine.
- id: figs15-rating-no-effect
  statement: The morphine effect on the BA 10 response to noxious stimuli did not differ in any major way between
    the five subjects who rated their pain and five who did not.
  source: Discussion, Pain Rating and BA 10 Response, paragraph 1; Supplementary Figure 15
  quote: in the small comparison between the five subjects who were asked to rate his pain and five other
    subjects who were not, we did not observe major difference in the brain response modulated by morphine or
    placebo
  criterion: A claim of absence for which the paper names no test; it compares plots of the normalized HRFs.
    The measure is that of fig4c-morphine-60min-attenuation (7 to 10 s mean over C10, C14, C15 and C16),
    morphine visits, per group. Reproduced when both groups show their largest attenuation from the pre-scan
    at 60 min, the pattern panel A shows most clearly; not reproduced when only one group does. In panel B the
    60 and 90 min curves are close, so a group in which 90 min is within one standard error of 60 min counts
    as showing the pattern, and the notes say so. A test between the groups is shown as a variant. Which
    five subjects gave ratings, and which unrated subject was left out as an outlier (Supplementary Figure
    15 legend), are not identified; the ratings would settle the first. For the second, readings (a) each
    unrated subject left out in turn; (b) all six kept. O1, O3 and O7 also apply. The panels carry the
    titles Morphine and Placebo, while the legend says they are the rated and unrated groups; the legend is
    followed and the conflict recorded.
- id: figs3-s5-hbt-ba10
  statement: Total haemoglobin over medial BA 10 behaved like HbO, with a decrease to noxious stimuli that was
    smallest 60 min after morphine and present in all four placebo scans.
  source: Supplementary Figures 3 and 5; cited in Results, Response to Electrical Stimuli Over the Prefrontal
    Cortex
  inferred: No sentence states this. It is read from the curves of Supplementary Figure 3 and the circled
    clusters of Supplementary Figure 5; the text only refers the reader to these figures for HbT.
  criterion: Normalized HbT HRFs to noxious stimuli (HbT is HbO + HbR, Methods) over C10, C14, C15 and C16,
    mean from 7 to 10 s, the paper's BA 10 window, group means. Reproduced when the morphine mean at 60 min is
    the least negative of the four morphine scans and all four placebo means are negative; partially
    reproduced when one of the two holds. The group t-maps (GLM as in fig5a-morphine-maps) are shown
    beside Supplementary Figure 5, which circles a deactivation cluster in all eight scans, 60 min after
    morphine included. O1, O2, O3 and O7 apply.
- id: figs4-hbr-ba10
  statement: HbR gave only small activation clusters to noxious stimuli in medial BA 10, found at 30 min after
    morphine and in the placebo pre-scan and 30 min scan.
  source: Supplementary Figure 4; cited in Results, Response to Electrical Stimuli Over the Prefrontal Cortex
  inferred: No sentence says which scans have clusters. It is read from the circles in Supplementary Figure 4,
    whose legend says identified HbR activation clusters are circled.
  criterion: Group HbR t-maps for noxious stimuli, GLM and group method of the Methods, frontal view (the
    legend says "right view", but the maps are frontal), peak-FDR corrected at p < 0.05. For each of the
    eight scans, whether medial BA 10 (O5 a) has a significant positive cluster. Reproduced when the three
    circled scans have one and the other five do not; partially reproduced when six or seven of the eight
    scans agree with the figure; not reproduced otherwise. O1, O7 and O8 also apply.
- id: figs10-hbr-s1
  statement: In right S1, HbR fell in response to noxious stimuli before morphine, and the deactivation cluster was
    absent at 60 min.
  source: Supplementary Figure 10; cited in Results, Response to Electrical Stimuli Over the Primary
    Somatosensory Cortex, paragraph 1
  inferred: No sentence states this. It is read from the circled clusters of Supplementary Figure 10A.
  criterion: Group HbR t-maps for noxious stimuli of the five S1 subjects, right view, peak-FDR corrected at p <
    0.05, or |t| > 3 where peak-FDR finds no threshold (Supplementary Figure 10 legend). Reproduced when right
    S1 (O5) has a negative cluster in the morphine pre-scan and none at 60 min; partially reproduced when the
    pre-scan has one and the 60 min cluster is smaller with a less negative minimum t. The placebo maps,
    all circled in panel B, are reported. O1 and O8 also apply.
  depends_on:
  - s1-responders
E
python3 -m pip list 2>/dev/null | grep -i -E 'yaml|jsonschema'; cp $TMPDIR/scr/supp.txt $TMPDIR/supp.txt; python tools/claims_check.py claims/peng-2018.yaml paper/10.3389-fnhum.2018.00394.txt; grep -n -i 'rather\|—' claims/peng-2018.yaml; awk 'length>118' claims/peng-2018.yaml | head; git status --short; python3 -c "
import yaml;c=yaml.safe_load(open('claims/peng-2018.yaml'))['claims'];print(len(c),*[(k,sum(k in x for x in c)) for k in ('quote','inferred','statistics','expected','criterion')])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/f.py <<'E'
import re
p='claims/peng-2018.yaml'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("  quote: we located clear HbO increases","  quote: 'we located clear HbO increases")
r("    the placebo visits\n  expected:","    the placebo visits'\n  expected:")
r("    value: 5\n    tolerance: 0.5\n","    value: 5\n    tolerance: 0\n")
r("""which is itself within
    10% of 242 and 239, so the count""","""which is itself within
    10% of 242 and of 247, so the count""")
r("""numbering, or if Table 1 counts identify them. O1""","""numbering, or if Table 1 counts identify them. The subject count is exact, so its tolerance is 0. O1""")
r("""comparison; (b) two-tailed. Reproduced when both powers""","""comparison; (b) two-tailed. By the reader's arithmetic from the printed p of 0.006 with 11 subjects, a
    one-tailed test gives about 89% and a two-tailed power about 80%, so (a) fits the paper better for the
    within-visit value. Reproduced when both powers""")
a=t.index("    morphine visits, per group. Reproduced when both groups show"); b=t.index("A test between the groups is shown as a variant. Which")
t=t[:a]+"""    morphine visits, per group. No major difference is read as the morphine effect being present in both
    groups. Reproduced when, in each group, the 60 min mean is less negative than the pre-scan mean; not
    reproduced when only one group shows it. The size of the attenuation in each group is reported. """+t[b:]
open(p,'w').write(t)
E
python3 -I $TMPDIR/scr/f.py; python tools/claims_check.py claims/peng-2018.yaml paper/10.3389-fnhum.2018.00394.txt; grep -n -i 'rather\|—' claims/peng-2018.yaml; ls -la scripts; git status --short --ignored | head -30; git log -1 --format=%h; python3 -c "
import yaml;c=yaml.safe_load(open('claims/peng-2018.yaml'))['claims'];print(len(c),*[(k,sum(k in x for x in c)) for k in ('quote','inferred','statistics','expected','criterion')],sum(len(x.get('statistics',[])) for x in c))
import re
for x in c: 
  if '#' in x.get('quote',''): print(x['quote'][-120:])"
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/peng-2018.yaml` is written with 30 claims. The checker finds all 27 quotes, all 9 p-values and no schema problems. Nothing was committed, and I did not look at the dataset's data or file list.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC6186992), including Methods and legends.
- **Supplement:** `Data_Sheet_1.docx`, with Figures S1 to S21 and Table S1. I read its text and the panels the claims use.
- **Main figures:** the stored text has none and no PDF was supplied, so I read Figures 1 to 9 from the publisher's open PDF.
- **Code:** the paper links no analysis code. It only names HOMER2, nirs10 and G*Power.

**Claims**

| Part | Claims |
|---|---|
| Quote | 27 |
| Inferred, from supplementary figures (HbT and HbR) | 3 |
| Statistics | 7 (9 tests) |
| Expected values | 3 |
| Criterion | 30 |

Bar heights read off figures are marked approximate and never decide a claim.

**Details the paper leaves open, with the readings named**
- **O1, artifact detection:** HOMER2 default thresholds by region, the same by channel, or the authors' own exclusion marks if the data carry them.
- **O2, HRF magnitude:** the window mean (7 to 10 s for BA 10, 5 to 7 s for S1), or the nadir or peak.
- **O3, normalizing extreme:** the larger absolute deviation, or the nadir for BA 10 and the peak for S1.
- **O4, combining the two pre-scans:** one joint estimate, or the mean of the two visits.
- **O5, the area for t extremes:** pixels among the region's eight channels, the eight channels themselves, or only the selected channels.
- **O6, the between-visit HRF test:** a one-tailed or a two-tailed paired t-test.
- **O7, which 11 of 14 subjects:** those that marks in the data or the Table 1 counts identify, or all subjects.
- **O8, GLM degrees of freedom:** effective (precoloring) or ordinary.
- **Single claims:** these have their own readings:
  - the nadir measure in Figure 3A
  - what counts as a "clear" S1 response, and the S1 channel ranking
  - the tail of the power analysis and of the 60 min t-score test
  - the outlier left out of Figure S15

For the VAS test, the scan compared is not stated. I set 60 min as deciding and show the others as variants.

**Missing from the paper**
- The identities of the three discarded subjects, the five who gave ratings and the Figure S15 outlier.
- Where the VAS ratings are deposited; three claims need them or the raters' identities.
- The interpolation kernel for the t-maps.
- Peng et al. (2018b), cited for HRF details, was not supplied and I did not read it.

**Inconsistencies in the paper, recorded in the file**
- The text gives 247 innocuous placebo stimuli, but Table 1 sums to 248.
- The Figure 6 legend says S1 for BA 10 data.
- The Figure S4 legend says "right view" for frontal maps.
- The Figure S15 panel titles conflict with its legend.

## End of run

39 turns, 5 minutes, $1.90 at API prices, result: success.
