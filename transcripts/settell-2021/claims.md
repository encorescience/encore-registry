# settell-2021 · claims · run 52005869781

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
<persisted-output>
Output too large (92.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4bdfcda-2919-418e-8df0-571b40e91658/tool-results/bn0y2l03q.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
wc paper/*.txt; cat paper/*.txt | head -c 70000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f4bdfcda-2919-418e-8df0-571b40e91658/tool-results/bwz80m4d7.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/*.txt
```

**Agent calls Bash**

```bash
head -c 28000 claims/fouke-2025.yaml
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
cat tools/claims_check.py | head -c 28000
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
 "file_path": "docs/protocol.md",
 "offset": 28,
 "limit": 172
}
```

```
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
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cat schemas/claims.schema.json; grep -ln "archive: sparc" claims/*.yaml | head; grep -n -i "sparc" docs/archives.md | head -40
```

```
total 84
drwxr-xr-x  2 runner runner  4096 Dec 26 20:58 .
drwxr-xr-x 20 runner runner  4096 Dec 26 20:58 ..
-rw-r--r--  1 runner runner 12046 Dec 26 20:58 10.3389-fnins.2021.676680.supp-Image_1.pdf
-rw-r--r--  1 runner runner 63387 Dec 26 20:58 10.3389-fnins.2021.676680.txt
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
[... 339 more lines not kept]
```

**Agent**

The text has everything except the body of Table 1 (only its caption and footnote survive). I'll check the registry's metadata for this paper, and whether the open-access XML has the table.

**Agent calls Bash**

```bash
cat papers/datasets/settell-2021.yaml; grep -n -A12 "settell" papers/keys.yaml | head -30; head -60 claims/wang-2019.yaml; grep -il "table.*\(not in the text\|missing\|lacks\)" claims/*.yaml | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnins.2021.676680
title: In vivo Visualization of Pig Vagus Nerve “Vagotopy” Using Ultrasound
datasets:
- archive: sparc
  id: '252'
  relation: primary
551:  10.3389/fnins.2021.676680: settell-2021
552-  10.3389/fnins.2022.869426: holtze-2022
553-  10.3389/fnins.2024.1406814: khazaei-2024
554-  10.3389/fnmol.2023.1148219: lenz-2023
555-  10.3389/fnsys.2013.00098: pasquereau-2013
556-  10.3389/fnsys.2018.00065: johnson-2019
557-  10.3389/fphys.2016.00425: timme-2016-criticality
558-  10.3389/fphys.2017.00555: bhogal-2017
559-  10.3389/fphys.2018.01001: behar-2018
560-  10.3389/fphys.2026.1898182: zynudheen-2026
561-  10.3389/fpsyt.2019.00513: modi-2019
562-  10.3389/fpsyt.2023.1164208: sedlinska-2023
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/px && curl -sS -m 60 -o $TMPDIR/px/a.xml -w '%{http_code}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8660563/fullTextXML; ls -la $TMPDIR/px; grep -o '<table-wrap.*</table-wrap>' $TMPDIR/px/a.xml | head -c 9000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/px && python3 -I - a.xml <<'E'
import re,sys
s=open(sys.argv[1]).read()
for m in re.finditer(r'<table-wrap.*?</table-wrap>',s,re.S): print(m.group(0)[:6000])
print(re.findall(r'<supplementary-material.{0,400}',s,re.S)[:3])
print(set(re.findall(r'https?://[^"<\s]*(?:github|osf|sparc|doi)[^"<\s]*',s)))
i=s.find('Settell M. L'); print([s[m.start()-100:m.start()+500] for m in re.finditer('SPARC Portal|Pennsieve|26275',s)][:4])
E
```

```
<table-wrap id="T1" position="float"><?disp-level 3?><label>TABLE 1</label><caption><p>Responses for the location of the stimulating contact from each volunteer, based on the subject videos provided.</p></caption><table frame="hsides" rules="groups" cellspacing="5" cellpadding="5"><tbody><tr><td valign="top" align="left" rowspan="1" colspan="1">
<graphic xmlns:xlink="http://www.w3.org/1999/xlink" content-type="image" xlink:href="fnins-15-676680-t001.jpg"><?cloudpmc-path blobs/1a52/8660563/881616e21b97/fnins-15-676680-t001.jpg?><?cloudpmc-bucket cdn?><?image-server-status NEVER_LOAD?></graphic>
</td></tr></tbody></table><table-wrap-foot><fn id="fn5"><p>
<italic>Stimulating contact location refers to the analog clock face placed over the vagus nerve in the ultrasound video (see <xref rid="VM1" ref-type="supplementary-material">Supplementary Tutorial and Test Videos</xref>). Average responses are given with standard deviation for each of the three subjects, along with the approximate best location as determined by histology (yellow rows).</italic>
</p></fn></table-wrap-foot></table-wrap>
['<supplementary-material id="VM1" position="float"><media xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="Video_1.MP4" mimetype="video" mime-subtype="mp4"><?cloudpmc-path 1a52/8660563/683758afefb7/Video_1.MP4?><?cloudpmc-bucket app?><?size 4516801?><caption><p>Click here for additional data file.</p></caption></media></supplementary-material><supplementary-material id="VM2" position="float"><media xmlns:xlink="htt', '<supplementary-material id="VM3" position="float"><media xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="Video_3.MP4" mimetype="video" mime-subtype="mp4"><?cloudpmc-path 1a52/8660563/a7d9f86ade4d/Video_3.MP4?><?cloudpmc-bucket app?><?size 2557008?><caption><p>Click here for additional data file.</p></caption></media></supplementary-material><supplementary-material id="VM4" position="float"><media xmlns:xlink="htt', '<supplementary-material id="VM5" position=
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "table.*\(not in the text\|missing\|lacks\|image\)" claims/*.yaml | head -12 | cut -c1-300
```

```
claims/armstrong-2026.yaml:865:  - Open. Tables S2 and S3 are images with no extracted text and were not read; the DDM values rest on the main text.
claims/atanas-2023.yaml:1611:  - Not settled, Table S1 is not in the text, so the class encodings of Fig. 4A rest on the two readings
claims/bardsley-2018.yaml:9:# Supplementary Tables 1 to 3). The images of the main figures were not supplied, so values printed
claims/bayles-2018.yaml:580:  - Checked without change. All values of Tables 1 to 3 in expected and statistics, the counts by sign and chromosome from Table 3, and the points, directions and stars of the images of Figures S1 and S2.
claims/bayles-2019.yaml:9:# Figs and S1 Table (100 most expressed genes per sex). The images of Figures 1 to 5 and of Tables 1
claims/bayles-2019.yaml:603:  - table1-stellate-no-other-differences, criterion. Added that no sentence names the right NE to dopamine ratio; it is read from the missing asterisk in Table 1.
claims/bayles-2019.yaml:610:  - No change. Asterisks and values read from Figures 1 to 5 and Tables 1 and 2 were compared with the images at the publisher's site and agree. The counts from Table 2 (22 and 20, 16 and 26) and S1 Table (99) were recounted and agree.
claims/berg-2020.yaml:82:# 385-cell table with the feature needed (a statsmodels formula drops missing values per
claims/bezaire-2016.yaml:1090:  - fig6c-pyr-pyr-connections, Figure 6 supplement 1C says doubling increased the theta frequency, and Table 7 gives a theta peak of 9.8 Hz against 7.8 Hz; this expected value and its test were missing and are added.
claims/calvigioni-2023.yaml:513:  inferred: Counts read from the n columns of Supplementary Tables 7 and 8 (images in the supplement
claims/calvigioni-2023.yaml:886:    Supplementary Table 6 (an image in the supplement PDF).
claims/cecchini-2023.yaml:996:  - fig2e-optimal-choice-trial. Added the interval of TE:L1 (-2.63 to -1.47, Table 2), which was missing.
```

**Agent calls Bash**

```bash
curl -sS -m 40 'https://api.pennsieve.io/discover/datasets/252' | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('name','description','version','doi','tags','fileCount','modelCount','size'): print(k,d.get(k))"
```

Result: the fetched text is not kept.

**Agent**

Table 1 is an image in the source XML. That makes it part of the paper I can view, so I'll fetch it and the figures, plus the supplement list.

**Agent calls Bash**

```bash
cd $TMPDIR/px && grep -o 'cloudpmc-path blobs/[^?]*\.jpg' a.xml | sed 's/cloudpmc-path //' | sort -u > l; cat l; xargs -P 8 -I{} sh -c 'curl -sS -m 40 -A "Mozilla/5.0" -o $(basename {}) -w "%{http_code} {}\n" https://cdn.ncbi.nlm.nih.gov/pmc/{}' < l; file *.jpg; grep -o 'xlink:href="[^"]*\.\(MP4\|mp4\|pdf\|PDF\|docx\)"' a.xml | sort | uniq -c
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
echo $TMPDIR; python3 -c "import PIL" && cd $TMPDIR/px && python3 -I -c "
from PIL import Image
for n in ('t001','g005','g006','g007'):
    i=Image.open(f'fnins-15-676680-{n}.jpg'); i.resize((i.width*2,i.height*2),3).save(n+'.png')"
```

```
Exit code 1
/tmp/claude-1001
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Bash**

```bash
ls $TMPDIR/px/*
```

```
/tmp/claude-1001/px/a.xml
/tmp/claude-1001/px/fnins-15-676680-g001.jpg
/tmp/claude-1001/px/fnins-15-676680-g002.jpg
/tmp/claude-1001/px/fnins-15-676680-g003.jpg
/tmp/claude-1001/px/fnins-15-676680-g004.jpg
/tmp/claude-1001/px/fnins-15-676680-g005.jpg
/tmp/claude-1001/px/fnins-15-676680-g006.jpg
/tmp/claude-1001/px/fnins-15-676680-g007.jpg
/tmp/claude-1001/px/fnins-15-676680-t001.jpg
/tmp/claude-1001/px/l
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-t001.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-g005.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-g006.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-g007.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-g001.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-g002.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-g004.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/fnins-15-676680-g003.jpg"
}
```

Result: no output.

**Agent**

The table and figures are readable, so nothing essential is missing. I'll write the claims file now.

**Agent calls Bash**

```bash
echo "with dataset: $(grep -l '^dataset:' claims/*.yaml | wc -l) of $(ls claims/*.yaml | wc -l)"
cat > claims/settell-2021.yaml <<'E'
# Claims for Settell, Skubal, Chen et al. (2021), Front Neurosci 15:676680, "In vivo
# Visualization of Pig Vagus Nerve 'Vagotopy' Using Ultrasound", on SPARC dataset 252.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record, open access full text as served by Europe PMC (PMC8660563),
# with Methods, Results, Discussion and legends (paper/10.3389-fnins.2021.676680.txt), and the
# supplement's caption list (Image_1.pdf). The supplied text has no body for Table 1, which the
# publisher prints as an image. That image and the images of Figures 1 to 7 were read at PubMed
# Central (fnins-15-676680-t001.jpg and g001 to g007.jpg). The twelve supplementary videos (3-D
# videos of cadaver subjects 1 to 3 and live subjects 1 to 3, test videos and tutorial videos of
# subjects 1 to 3) were not supplied and were not opened, because they show the recordings
# themselves. The tutorial videos hold the instructions given to the volunteers, so any rule
# stated only there is not in this file.
#
# Code: the paper links none. It names Vevolab (B-mode export), Fiji (conversion to v3draw) and
# vaa3D (3-D reconstruction), with no scripts or settings.
#
# Archive: only the title, description, tags and record counts of dataset 252 (version 1) were
# read. They describe ultrasound images of the pig vagus nerve from within the surgical pocket,
# tagged ultrasound and histology, with 6 animal subjects and 3 samples.
#
# Data the paper used. Domestic swine (Yorkshire/Landrace), right cervical vagus nerve.
# Live subjects, n=3 (2F/1M, 41 +- 1.71 kg), Vevo 3100, pocket filled with mineral oil, scanned
# from the nodose ganglion (NG) caudally. Cadaver subjects, n=3 (2F/1M, 33 +- 14.7 kg), Vevo 2100,
# saline, scanned from the superior cervical ganglion (SCG) caudally. One subject was imaged both
# live and post-mortem in saline (Figure 3). The Discussion counts "in vivo, n = 3" in mineral oil
# and "in vivo, n = 1" in saline, so it is not clear whether this subject is one of the three live
# ones. Transducer MX700, 50 MHz, 35 um axial and 70 um lateral nominal resolution, 9 x 10 mm
# window, 1 to 2 mm above the nerve, moved by a stepper motor over about 10 to 12 cm. Plane by
# plane B-mode volumes. In cadavers, wire fiducials under the nerve (seen as artifacts in the
# ultrasound) and histology dye mark the SCG, the NG and the cervical site of the clinical cuff,
# and pair ultrasound planes with 5 um Gomori's trichrome sections imaged at 20x. Nine volunteers
# each had one cadaver subject as tutorial and gave a clock-face position for a hypothetical
# contact on the other two, so six responses per subject (Table 1). Subjects 1 to 3 of Figures 5
# to 7 and Table 1 are the cadaver subjects.
#
# Table 1 as printed (clock times on the face laid over the nerve)
#   Subject 1, volunteers 1, 2, 3, 5, 7, 9 gave 6:00, 5:00, 7:00, 7:00, 6:45, 1:00
#     average 5:27, SD 2:18, approximate best location 6:45
#   Subject 2, volunteers 3, 4, 5, 6, 7, 8 gave 6:00, 1:30, 5:00, 5:00, 5:45, 6:00
#     average 4:52, SD 1:42, approximate best location 5:00
#   Subject 3, volunteers 1, 2, 4, 6, 8, 9 gave 8:00, 5:30, 8:00, 8:00, 8:00, 5:00
#     average 7:05, SD 1:25, approximate best location 10:15
# In `expected`, clock times are decimal hours (5:27 is 5.45).
#
# The paper reports no statistical test, p-value or confidence interval, so no claim has
# `statistics`. The image findings were judged by eye. The paper gives no brightness threshold,
# no fascicle counting rule, no number of readers for them and no score of agreement with
# histology. These gaps are named as open in each criterion they touch.
#
# One point to watch. The legend of Figure 1 points to the video of Cadaver Subject 1 for panels
# D to F, but the photograph in 1B and the section in 1G and 1H appear to be those of Subject 2
# in Figure 6A and 6C.
#
# Left out: that single fascicles could not be matched one to one between ultrasound and
# histology. Only the abstract says so.
schema_version: 2
paper: doi:10.3389/fnins.2021.676680
claims:
- id: fig1-bimodal-paired-histology
  statement: At the wire fiducial within the surgical window of a representative cadaver subject,
    the ultrasound cross section shows two separate groupings of vagal fascicles, sensory and
    motor, and the paired histology section shows the same two groupings.
  source: Figure 1D to 1H and legend
  quote: (G,H) A representative, paired histology section (5 μm, Gomori’s trichrome) showing the
    bimodal organization of the vagus nerve within the surgical window, at the wire fiducial marker,
    indicating the bimodal sensory and motor fascicular organization
  criterion: Method from the paper. The ultrasound plane is the one with the wire artifact at the
    cervical cuff site, and the section is the one marked by dye at the same site (Methods,
    Ultrasound, last paragraph). The sensory grouping is the one traced from the pseudo-unipolar
    cell plane of the nodose ganglion (Figure 1E and 1F legend), and the sympathetic trunk, traced
    from the SCG, is left out of both groupings. Reproduced when both images show two groupings of
    fascicles in the same arrangement around the nerve (in Figure 1, motor ventral and sensory
    dorsal). Open, the paper gives no measure of bimodality and no score of agreement. The readings
    are (a) an observer sees two groupings with a dividing line between them in each image, as the
    outlines of Figure 1F and 1H show, and (b) as (a), with the grouping traced plane by plane from
    the nodose ganglion landing on the grouping called sensory. Also open, which subject this is
    (the legend names Cadaver Subject 1, and the images appear to match Subject 2 in Figure 6), so
    both are examined.
- id: bimodal-along-cervical-vagus
  statement: The bimodal organization of the vagus nerve, known from histology, can be seen in
    ultrasound at various points along the cervical vagus nerve, in three live and three cadaver
    subjects.
  source: Results, Ultrasound of the Vagus Nerve to Identify Key Anatomical Features, paragraph 1
  quote: This bimodal organization, while previously shown in histology, could be visualized at
    various points along the length of the cervical VN [see Supplementary Material for the full 3D
    ultrasound videos, n = 3 (live), and n = 3 (cadaver)]
  criterion: In the full ultrasound volume of each of the six subjects, start at the nodose ganglion,
    where the pseudo-unipolar cell region is one grouping and the fascicles above it are the other
    (same paragraph), and follow both caudally. Reproduced when two groupings are visible at more
    than one point along the cervical nerve in all six subjects. Partially reproduced when this
    holds in some of the six. Open, the paper does not say which points were examined. The readings
    are (a) any two or more planes caudal to the nodose ganglion, and (b) the planes that include
    the cuff site, marked by the wire artifact in cadavers. The paper judged this by eye and gives
    no measure.
- id: trace-afferents-to-cuff
  statement: With ultrasound, the afferent fascicles arising from the pseudo-unipolar cell region of
    the nodose ganglion can be traced into the cervical vagus nerve, to the region of the
    stimulating cuff.
  source: Results, Ultrasound of the Vagus Nerve to Identify Key Anatomical Features, paragraph 1;
    Figures 5A, 6A and 7A
  quote: using ultrasound we were able to trace the afferent fascicles arising from the
    pseudo-unipolar cell groupings, beginning at the nodose ganglia into the cervical region of the
    vagus nerve
  criterion: Per subject, follow the grouping that arises from the pseudo-unipolar cell region plane
    by plane in the cranial to caudal direction, as the volunteers were told to do (Methods,
    Ultrasound Video Analysis), to the plane of wire fiducial two in cadavers. Reproduced when the
    grouping can be followed without a break and, in the three cadaver subjects, ends on the
    grouping marked sensory in the paired histology (Figures 5C, 6C and 7C). Open, the paper names
    no tracing algorithm or stopping rule, and does not state the number of subjects in this
    sentence. The readings are (a) the three cadaver subjects, which have the fiducial and
    histology, and (b) all six subjects, with the live ones followed to the caudal end of the scan.
- id: fig1ij-3d-reconstruction
  statement: The ultrasound images have enough resolution to build 3-D reconstructions in which key
    features can be identified, including the nodose ganglion, the superior laryngeal nerve
    extending ventromedially, the vagal trunk, and the sympathetic trunk running parallel to it
    along its dorsomedial side.
  source: Results, Ultrasound of the Vagus Nerve to Identify Key Anatomical Features, paragraph 1;
    Figure 1I and 1J
  quote: Ultrasound videos were of sufficient resolution to generate 3-D reconstructions suitable to
    identify key features at a place of known functional organization at the nodose ganglia, and
    trace associated fascicles to their location at the stimulating cuff region
  criterion: B-mode images stacked into a volume and rendered in 3-D, as the paper did with Vevolab,
    Fiji and vaa3D (Methods, Ultrasound Video Analysis). Reproduced when the volume of Subject 1
    shows the nodose ganglion, the superior laryngeal nerve leaving it ventromedially, the vagal
    trunk, and the sympathetic trunk running parallel on the dorsomedial side (Figure 1I legend).
    Open, the rendering settings, which are not given and for which a standard choice is used, and
    which Subject 1 is meant. The readings are (a) Cadaver Subject 1, which the superior cervical
    ganglion in the panel supports, since only cadavers were scanned from there, and (b) Live
    Subject 1.
- id: fig2-nodose-hypoechoic
  statement: The pseudo-unipolar cells of the nodose ganglion appear in ultrasound as a single large
    circular hypoechoic region, shown in two live subjects and one cadaver subject.
  source: Results, Ultrasound of the Vagus Nerve to Identify Key Anatomical Features, paragraph 1;
    Figure 2A to 2C
  quote: The pseudo-unipolar cells of the nodose were identified via ultrasound as a single large
    fascicle, or large circular hypoechoic region within the nodose ganglia
  criterion: In ultrasound planes through the nodose ganglion of two live subjects and one cadaver
    subject (Figure 2 legend). Reproduced when each shows one large, roughly circular region within
    the ganglion that is darker than the tissue around it. Open, the paper gives no brightness
    measure, and does not say which subjects are shown. The readings of hypoechoic are (a) seen by
    eye as darker, as the paper judged it, and (b) a lower mean grey level inside the region than in
    the nerve tissue around it. The subjects are read as any two live and one cadaver, and all six
    are shown.
- id: fig2cd-nodose-histology
  statement: In a cadaver subject, the paired histology section shows that the hypoechoic region of
    the nodose ganglion is the region of pseudo-unipolar cells, with the motor efferent fascicles as
    a separate grouping beside it.
  source: Figure 2C and 2D and legend
  quote: (C) Ultrasound of the nodose ganglion in a cadaver with paired histology slice demonstrating
    the pseudo-unipolar cell region (D) Histology slice at a larger scale with zoomed region of
    pseudo-unipolar cells (white arrows) and surrounding satellite cells
  criterion: The section is paired with the ultrasound plane by the nodose ganglion fiducial and dye
    (Methods, Ultrasound, last paragraph). Reproduced when the section shows one large region filled
    with pseudo-unipolar cell bodies and satellite cells at the place of the hypoechoic region, and
    a separate set of small fascicles where the red arrow marks the motor efferent region. Open,
    the cadaver subject is not named, so each cadaver with a nodose section is examined, and the
    match of position is by eye, as in the paper.
- id: fig3-live-cadaver-fascicles
  statement: Fascicles are clearly visible in ultrasound of the vagus nerve of the same subject both
    live and post-mortem.
  source: Results, Ultrasound of the Vagus Nerve to Identify Key Anatomical Features, paragraph 2;
    Figure 3
  quote: To ensure that fascicular structure and organization in both live and cadaver models was
    clear and easily identifiable, we directly compared the vagus nerve of one subject both pre and
    post-mortem ... Insets are demonstrating clear visualization of fascicles in both states
  criterion: Ultrasound cross sections of one subject imaged live and after death. Reproduced when
    individual fascicles, as dark round profiles, can be made out inside the nerve in both states.
    Open, the paper gives no measure of clarity, no fascicle count and no level along the nerve. It
    was judged by eye at one plane per state, and that is the reading used. The claim needs the
    subject that has both scans, both made in saline (Methods, Ultrasound; Discussion, paragraph 3).
- id: resolution-independent-of-state
  statement: Fascicle resolution differed slightly between a few subjects, independent of whether
    they were live or post-mortem, and in both states the motor efferent and sensory afferent
    groupings could be traced into the cervical vagus nerve.
  source: Discussion, Limitations, paragraph 2
  quote: A slight difference in resolution of fascicles was noted between a few subjects, independent
    of live or post-mortem state ... in both states, fascicles were clearly identifiable and motor
    efferent and sensory afferent groupings could be traced into the cVN
  depends_on:
  - trace-afferents-to-cuff
  criterion: Across the three live and three cadaver subjects. Reproduced when fascicles can be made
    out and both groupings followed into the cervical nerve in subjects of both states, and the
    subjects with poorer resolution are not all of one state. Open, the paper names no measure of
    resolution and does not say which subjects differed. It reports a visual impression, and that is
    the reading used. A numeric measure of sharpness would be the author's own, and can only be
    shown beside it.
- id: fig4a-sln-visible
  statement: In a live subject, ultrasound shows the superior laryngeal nerve branching
    ventromedially off the nodose ganglion, with fascicles visible within it.
  source: Results, Ultrasound of the Superior and Recurrent Laryngeal Branches, paragraph 1; Figure 4A
  quote: Despite these branches being smaller in diameter than the compound VN, we were able to locate
    both within the surgical window both visually and using ultrasound, with clear visualization of
    fascicular structure. The SLN extends ventromedially from the NG
  criterion: Ultrasound of one live subject at the level of the nodose ganglion (Figure 4 legend, n =
    1). Reproduced when a branch smaller than the vagus nerve leaves the ganglion ventromedially and
    at least two fascicles can be made out in it (Figure 4A marks two with green arrows). Open, the
    subject is not named, so each live subject is examined and the claim holds if one shows it, as
    the paper calls it representative. Visibility was judged by eye.
- id: fig4b-rln-visible
  statement: In a live subject, ultrasound shows the recurrent laryngeal nerve running parallel to
    the vagus nerve along the esophagus, with fascicles visible within it.
  source: Results, Ultrasound of the Superior and Recurrent Laryngeal Branches, paragraph 1; Figure 4B
  quote: The RLN was identified as running parallel to the vagus nerve along the esophagus and
    inserting into the cricoarytenoid muscle. It contained far fewer fascicles, but was clearly
    visible
  criterion: Ultrasound of one live subject over the esophageal groove (Figure 4B legend, n = 1).
    Reproduced when a small nerve is seen there and fascicles can be made out in it (Figure 4B marks
    three with green arrows). Open, the subject and the position of the scan are not given, so each
    live subject with such a scan is examined and the claim holds if one shows it. Visibility was
    judged by eye. The insertion into the muscle was found by dissection and is not judged on the
    ultrasound.
- id: fig4-fewer-fascicles-in-branches
  statement: The laryngeal branches contain fewer fascicles than the nerve they are compared with,
    the recurrent laryngeal nerve far fewer, and the superior laryngeal nerve fewer than the vagal
    trunk.
  source: Results, Ultrasound of the Superior and Recurrent Laryngeal Branches, paragraph 1;
    Discussion, Avoiding Off-Target Effects by Identifying Off-Target Nerves, paragraph 1
  quote: It contained far fewer fascicles, but was clearly visible ... Though the SLN is smaller and
    contains fewer fascicles than the vagal trunk
  criterion: Fascicles counted in ultrasound cross sections of the live subject of Figure 4.
    Reproduced when the superior laryngeal nerve has fewer fascicles than the vagal trunk, and the
    recurrent laryngeal nerve has fewer than its comparison. Open, what the recurrent laryngeal nerve
    is compared with. The readings are (a) the superior laryngeal nerve, the subject of the sentences
    before, and (b) the vagal trunk. Also open, how fascicles are counted and how many fewer is far
    fewer. The paper gives no counts, so the counts are reported and only their order is judged.
- id: fiducial-distances
  statement: The planes where volunteers placed the contact lie at wire fiducial two, 0.62, 0.69 and
    1.9 cm from the superior laryngeal nerve's origin at the nodose ganglion in subjects 1, 2 and 3.
  source: Figure 5A, Figure 6A and Figure 7A, photographs and legends
  quote: is at wire fiducial two [0.62 cm from the superior laryngeal coming off of the nodose
    ganglion ... is at wire fiducial two [0.69 cm from the superior laryngeal coming off of the
    nodose ganglion ... is at wire fiducial two [1.9 cm from the superior laryngeal coming off of the
    nodose ganglion
  expected:
  - quantity: subject 1, distance from the superior laryngeal branch point to wire fiducial two
    value: 0.62
    tolerance: 0.062
    unit: cm
  - quantity: subject 2, distance from the superior laryngeal branch point to wire fiducial two
    value: 0.69
    tolerance: 0.069
    unit: cm
  - quantity: subject 3, distance from the superior laryngeal branch point to wire fiducial two
    value: 1.9
    tolerance: 0.19
    unit: cm
  criterion: Reproduced when all three distances are within tolerance (10%), partially when one or two
    are. Open, how the distance was measured. The readings are (a) on the surgical photograph against
    the ruler in it, as the brackets in panel A of the three figures suggest, and (b) along the
    ultrasound scan, from the plane where the superior laryngeal nerve leaves the ganglion to the
    plane of the wire artifact.
- id: table1-average-subjects-1-2
  statement: The volunteers' average contact position was 5:27 (SD 2:18) in subject 1 and 4:52 (SD
    1:42) in subject 2 on the clock face laid over the nerve.
  source: Table 1, columns Subject 1 and Subject 2
  inferred: Numbers from Table 1, printed as an image. No sentence states them.
  expected:
  - quantity: subject 1, average contact position (5:27)
    value: 5.45
    tolerance: 0.02
    unit: clock hours
  - quantity: subject 1, standard deviation of contact position (2:18)
    value: 2.3
    tolerance: 0.02
    unit: clock hours
  - quantity: subject 2, average contact position (4:52)
    value: 4.87
    tolerance: 0.02
    unit: clock hours
  - quantity: subject 2, standard deviation of contact position (1:42)
    value: 1.7
    tolerance: 0.02
    unit: clock hours
  criterion: Mean and standard deviation of the six recorded responses per subject. The tolerance is
    about one minute of clock time, the precision printed, because the same responses are
    summarized and nothing is sampled again. The Methods do not say how clock times were averaged.
    The arithmetic mean and the sample standard deviation (n - 1) of the times in decimal hours give
    the printed values from the printed responses, so they are the method used. A circular mean is a
    variant. The test needs the responses of the volunteers. New placements by another reader are
    not this test.
- id: table1-average-subject-3
  statement: The volunteers' average contact position in subject 3 was 7:05 (SD 1:25) on the clock
    face laid over the nerve.
  source: Table 1, column Subject 3
  inferred: Numbers from Table 1, printed as an image. No sentence states them.
  expected:
  - quantity: subject 3, average contact position (7:05)
    value: 7.08
    tolerance: 0.02
    unit: clock hours
  - quantity: subject 3, standard deviation of contact position (1:25)
    value: 1.42
    tolerance: 0.02
    unit: clock hours
  criterion: As table1-average-subjects-1-2, with the same method, the same reason for the tolerance
    and the same need for the volunteers' own responses.
- id: table1-best-location
  statement: The approximate best contact location, as determined by histology, was 6:45 in subject 1,
    5:00 in subject 2 and 10:15 in subject 3.
  source: Table 1, last row, and its footnote; blue circles in Figures 5C, 6C and 7C
  quote: along with the approximate best location as determined by histology (yellow rows)
  expected:
  - quantity: subject 1, approximate best location (6:45)
    value: 6.75
    tolerance: 0.5
    unit: clock hours
  - quantity: subject 2, approximate best location (5:00)
    value: 5.0
    tolerance: 0.5
    unit: clock hours
  - quantity: subject 3, approximate best location (10:15)
    value: 10.25
    tolerance: 0.5
    unit: clock hours
  criterion: On the histology section of wire fiducial two, with the clock face oriented as in panel C
    of Figures 5 to 7. The tolerance is half of one clock hour because the paper calls the location
    approximate and the face has hourly marks, and 10% of a clock position would depend on where
    zero is put. Open, the rule for the best location. The readings are (a) the
    point on the face farthest from the motor efferent fascicles, as the volunteers were asked to
    aim for (Introduction, last paragraph), and (b) the point on the face at the approximate
    mid-point of the sensory mode, close to its fascicles (Results, Quantification, paragraph 2).
    Also open, how the ellipse of the clock face is fitted to the nerve, for which the ellipses drawn
    in panel C are the guide.
- id: fig56-five-of-six-traced
  statement: In subjects 1 and 2, five of six volunteers traced the sensory afferent region from the
    nodose ganglion to the cuff site successfully.
  source: Results, Quantification of Fascicular Organization Using Volunteers, paragraph 1; Table 1;
    Figures 5 and 6
  quote: In subject 1 and 2, five of six volunteers were able to successfully trace the sensory
    afferent region from the nodose ganglia
  expected:
  - quantity: subject 1, volunteers with a successful placement, of 6
    value: 5
    tolerance: 0
    unit: volunteers
  - quantity: subject 2, volunteers with a successful placement, of 6
    value: 5
    tolerance: 0
    unit: volunteers
  criterion: Each volunteer's recorded clock position is laid on the histology section of wire fiducial
    two and compared with the sensory and motor groupings there (Methods, Ultrasound Video Analysis).
    A count of people is matched exactly, so the tolerance is 0. Open, the rule for success, which
    the paper does not state. The contact sits on the clock face around the nerve and the
    groupings lie inside it. The readings are (a) the position is on the sensory side of the line that
    divides the two groupings (the black dashed line of Figures 5C and 6C, which the legends do not
    explain), extended to the clock face, and (b) the position is nearer to the sensory grouping than
    to the motor grouping. The test needs the volunteers' own responses.
- id: fig56-average-in-sensory-region
  statement: In subjects 1 and 2 the average contact position fell well within the sensory afferent
    region identified by histology, opposite the motor efferent fascicles.
  source: Results, Quantification of Fascicular Organization Using Volunteers, paragraph 1; Figures 5B,
    5C, 6B and 6C
  quote: with the average contact placed well within the sensory afferent region as identified via
    histology, opposite the motor efferent grouping of fascicles
  depends_on:
  - table1-average-subjects-1-2
  criterion: The average position of each subject (yellow circle) is laid on the histology section of
    wire fiducial two. Reproduced when it is in the sensory region in both subjects, partially when in
    one. Open, what being in the region means for a point on the clock face. The readings are the two
    of fig56-five-of-six-traced, (a) the sensory side of the dividing line and (b) nearer to the
    sensory than to the motor grouping. "Well within" has no threshold in the paper, so the clock
    distance from the average to the dividing line is reported and not judged.
- id: fig56-clustered-one-outlier
  statement: In subjects 1 and 2 placements were largely consistent across volunteers, tightly
    clustered around the ideal point identified by histology, except for one clear outlier in each
    on the opposite, motor side.
  source: Results, Quantification of Fascicular Organization Using Volunteers, paragraph 1; Figures 5
    and 6; Table 1
  quote: Electrode placements were largely consistent across evaluators in these two subjects, with
    one clear outlier, likely placed in error, on the opposite mode ... the placement by the remaining
    evaluators was tightly clustered around the ideal placement point as identified by histology
  depends_on:
  - table1-best-location
  criterion: From the six recorded responses per subject. Reproduced when, in each subject, exactly one
    response is on the motor side of the dividing line of Figures 5C and 6C and the other five are
    clustered around the best location. Open, the paper gives no outlier test and no measure of
    clustering. The readings of clustered are (a) all five are on the same side as the best location,
    and (b) all five are nearer to the best location than the outlier is, by distance around the clock
    face. The largest distance of the five from the best location is reported. The sentence can be
    read as one outlier per subject or one in all, and Table 1 (1:00 in subject 1, 1:30 in subject 2)
    supports one per subject.
- id: fig7-four-of-six-correct
  statement: In subject 3, four of six volunteers placed the contact correctly, and these placements
    were clustered at the only realistic location for an electrode.
  source: Results, Quantification of Fascicular Organization Using Volunteers, paragraph 2; Figure 7;
    Table 1
  quote: Four out of six volunteers were able to correctly place the stimulating cuff for subject
    three, with these placements clustered at the only realistic location an electrode could be placed
  expected:
  - quantity: subject 3, volunteers with a correct placement, of 6
    value: 4
    tolerance: 0
    unit: volunteers
  criterion: Each recorded clock position is laid on the histology section of wire fiducial two of
    subject 3. A count of people is matched exactly, so the tolerance is 0. Open, the rule for a
    correct placement. The readings are (a) on the sensory side of the dividing line (black dashed
    line of Figure 7C) extended to the clock face, (b) nearer to the sensory than to the motor
    grouping, and (c) at the accessible location the text describes, which it gives as "the group
    (8:00)" and as "closer to 7 o'clock". The test needs the volunteers' own responses.
- id: fig7-average-in-sensory-region
  statement: In subject 3 the average position of all six volunteers was still within the sensory
    afferent region of the nerve.
  source: Results, Quantification of Fascicular Organization Using Volunteers, paragraph 2; Figure 7B
    and 7C
  quote: Across all six evaluators the average placement was still within the sensory afferent region
    of the nerve
  depends_on:
  - table1-average-subject-3
  criterion: The average of all six responses is laid on the histology section of wire fiducial two of
    subject 3. Reproduced when it is in the sensory region. Open, what being in the region means for a
    point on the clock face, with the same two readings as fig56-average-in-sensory-region.
- id: fig7-undissected-tissue
  statement: In subject 3 a large amount of undissected fat and connective tissue, visible in the
    ultrasound, covers the optimal location (10:15), so the most accessible placement in vivo would be
    closer to 7 o'clock, away from the optimum.
  source: Results, Quantification of Fascicular Organization Using Volunteers, paragraph 2; Figure 7B
    and 7C
  quote: In the third subject, there was an extensive amount of undissected fat and connective tissue,
    as can be seen in the ultrasound video ... despite the “optimal placement” (10:15) being distant
    from the group (8:00), the most accessible placement in vivo , would be closer to 7 o’clock
  depends_on:
  - table1-best-location
  criterion: In the ultrasound plane of wire fiducial two of subject 3, with the clock face as in
    Figure 7B. Reproduced when tissue outside the nerve lies against the clock face at 10:15 and the
    face is free of it near 7 o'clock. The green dashed line of Figure 7B and 7C marks the tissue cut
    away for histology. Open, the paper gives no measure of the amount of tissue or of access, and
    judged both by eye, which is the reading used.
E
python tools/claims_check.py claims/settell-2021.yaml paper/10.3389-fnins.2021.676680.txt
grep -n -i '—\|–\|\brather\b' claims/settell-2021.yaml; git status --short; grep -o '<surname>[^<]*' $TMPDIR/px/a.xml | head -4
python3 -I - <<'E'
import statistics as s
for x in ([6,5,7,7,6.75,1],[6,1.5,5,5,5.75,6],[8,5.5,8,8,8,5]): print(s.mean(x),s.stdev(x),s.pstdev(x))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/settell-2021.yaml` with 21 claims. The checker reports 0 problems, and I did not commit anything.

**Text read**
- I read the version of record (Europe PMC, PMC8660563), including the Methods, legends and Discussion, plus the supplement's caption list (`Image_1.pdf`).
- The supplied text had no body for Table 1, because the publisher prints it as an image. I read that image and Figures 1 to 7 from PubMed Central.
- For the dataset, I read only its archive title, description, tags and record counts.
- The paper links no code.

**Counts**

| Item | Claims |
|---|---|
| Total | 21 |
| With a quote | 19 |
| `inferred` (numbers only in Table 1) | 2 |
| With expected values | 6 |
| With statistics | 0 (the paper reports no test, p-value or interval) |
| With a criterion | 21 |

**Left open by the paper, with the readings named**
- **Image findings (two groupings, visibility, resolution):** these were judged by eye, with no measure given. The file says so in each criterion.
    - Hypoechoic is read as darker by eye, or as a lower mean grey level.
    - Bimodality is read as two groupings seen in each image, with or without tracing from the nodose ganglion.
- **Which planes or subjects:**
    - The planes along the nerve are any two or more, or the cuff site.
    - Tracing covers the three cadavers or all six subjects.
    - "Subject 1" in Figure 1I is the cadaver or the live one.
- **"Successful" or "within the sensory region":** either the sensory side of the dividing line, or nearer to the sensory than the motor grouping. Subject 3 has a third reading, the accessible location at about 7:00 to 8:00.
- **"Tightly clustered":** either on the same side as the best location, or nearer to it than the outlier is.
- **Best location:** either farthest from the motor fascicles, or the mid-point of the sensory mode. I set the tolerance at half a clock hour and gave the reason in the file.
- **"Far fewer" fascicles in the recurrent laryngeal nerve:** compared with the superior laryngeal nerve, or with the vagal trunk.
- **Fiducial distances:** measured on the photograph, or along the scan.
- **Averaging of clock times:** the Methods do not say. The arithmetic mean and sample SD reproduce Table 1, so the file uses them.

**Missing or unclear**
- **Videos:** the 12 supplementary videos were not supplied, and I did not open them because they show the recordings themselves. Any rule given to volunteers only in the tutorial videos is therefore not in the file.
- **Volunteer claims:** most need the volunteers' own responses, which are printed in Table 1 and copied into the opening comment.
- **Figure 1:** the legend names Cadaver Subject 1, but panels B, G and H appear to match Subject 2 in Figure 6.
- **Left out:** the statement that fascicles could not be matched one to one appears only in the abstract, so it has no claim.

## End of run

29 turns, 3 minutes, $1.16 at API prices, result: success.
