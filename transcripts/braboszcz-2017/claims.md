# braboszcz-2017 · claims · run 53113821789

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py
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

**Agent calls Bash**

```bash
ls -la paper claims | head -40; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} p&&/^## /{exit} p' docs/protocol.md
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
 "file_path": "paper/10.1371-journal.pone.0170647.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers/datasets/ | grep -iv yaml; cat papers/datasets/braboszcz-2017.yaml; grep -l "schema_version: 2" claims/*.yaml | head -3; head -45 claims/aftanas* claims/alagapan-2016.yaml
```

```
Exit code 1
paper:
total 88
drwxr-xr-x  2 runner runner  4096 Jan  1 08:50 .
drwxr-xr-x 20 runner runner  4096 Jan  1 08:50 ..
-rw-r--r--  1 runner runner 80895 Jan  1 08:50 10.1371-journal.pone.0170647.txt

papers/datasets/:
total 3328
drwxr-xr-x 2 runner runner 36864 Jan  1 08:36 .
drwxr-xr-x 4 runner runner  4096 Jan  1 08:36 ..
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0170647
title: Increased Gamma Brainwave Amplitude Compared to Control in Three Different Meditation Traditions
datasets:
- archive: openneuro
  id: ds003969
  relation: primary
claims/abadchi-2020.yaml
[... 49 more lines not kept]
```

**Agent**

The stored text shows no supplement or data statement, so I'm checking the publisher's record for those, for any code link, and for the figures.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p && cd $TMPDIR/p
curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5261734/fullTextXML" -o j.xml; ls -l j.xml
grep -oE '<supplementary-material.{0,600}' j.xml | head; echo ---; grep -oE '<custom-meta.{0,900}' j.xml | head -5; echo ---; grep -oE '<ext-link[^>]*>[^<]*' j.xml | sort -u | head -40; echo; grep -oE '<graphic[^>]*>' j.xml
grep -oE '<table-wrap .*</table-wrap>' j.xml | head -c 6000
for i in 3 4 5 6; do curl -sSL -m 60 "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0170647.g00$i" -o f$i.png; done; file f*.png; pwd
```

**Agent calls Bash**

```bash
cd $TMPDIR/p 2>/dev/null; curl -sSL -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds003969\"){latestSnapshot{tag description{Name DatasetDOI ReferencesAndLinks} readme}}}"}' | head -c 6000
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

There is no supplement and no analysis-code link in the JATS. I'll check the data statement and view the figures at a readable size.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/p; grep -oiE '.{200}(data availab|data are available|all relevant data|github|zenodo|sccn).{300}' j.xml | head -8; echo ---; grep -oE '<notes.{0,1500}' j.xml | head -c 3000; grep -oE '</ref-list>.*' j.xml | head -c 1500
python3 -c "
from PIL import Image
for i in (4,5,6):
    im=Image.open(f'f{i}.png'); im.thumbnail((1800,1800)); im.save(f's{i}.png')
" || which convert ffmpeg
```

**Agent calls Bash**

```bash
curl -sSL -m 60 "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0170647" | sed 's/<[^>]*>/ /g' | grep -iE -A4 'data availability|supporting information' | head -30
```

```
Exit code 1
tanashetty for their help in recruiting Vipassana practitioners and Tracy Brandmeyer for her help in proofreading an earlier version of the manuscript.</p></sec><sec id="notes1" disp-level="1"><title>Data Availability</title><p>Data for this publication are available on Zenodo: <ext-link xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="http://doi.org/10.5281/zenodo.57911" ext-link-type="uri">http://doi.org/10.5281/zenodo.57911</ext-link>.</p></sec><sec id="funding-statement1" xml:lang="en" disp-level=
---
<notes notes-type="article-notes"><sec id="historyarticle-meta1" sec-type="history" disp-level="2"><p>Received 2016 Jul 6; Accepted 2016 Dec 22; Collection date 2017.</p></sec></notes></front><body><sec id="sec001" disp-level="1"><title>Introduction</title><p>Scientific publications on meditation have dramatically increased over the last decade [<xref rid="pone.0170647.ref001" ref-type="bibr">1</xref>]. The recent interest in these ancient mental practices is concomitant with the development of new brain imaging technologies as well as the incorporation of mindfulness, one of the core psychological components of these practices, into psychotherapeutic and clinical interventions [<xref rid="pone.0170647.ref002" ref-type="bibr">2</xref>, <xref rid="pone.0170647.ref003" ref-type="bibr">3</xref>]. Together these studies have demonstrated the beneficial effects of meditative practices on perception [<xref rid="pone.0170647.ref004" ref-type="bibr">4</xref>, <xref rid="pone.0170647.ref005" ref-type="bibr">5</xref>], cognition [<xref rid="pone.0170647.ref006" ref-type="bibr">6</xref>, <xref rid="pone.0170647.ref007" ref-type="bibr">7</xref>], emotional processing [<xref rid="pone.0170647.ref008" ref-type="bibr">8</xref>, <xref rid="pone.0170647.ref009" ref-type="bibr">9</xref>], and neuroplasticity [<xref rid="pone.0170647.ref010" ref-type="bibr">10</xref>–<xref rid="pone.0170647.ref012" ref-type="bibr">12</xref>]. A recent meta-analysis of neuroimaging s
[... 5 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/p
(curl -sSL -m 40 https://zenodo.org/api/records/57911 | python3 -I -c "
import json,sys
d=json.load(sys.stdin); m=d.get('metadata',d); print(m.get('title'),d.get('doi'),m.get('description'),m.get('related_identifiers'),m.get('notes'),sep='\n')") &
for i in 4 5 6; do curl -sSL -m 40 "https://journals.plos.org/plosone/article/figure/image?size=medium&id=10.1371/journal.pone.0170647.g00$i" -o m$i.png & done; wait; file m*.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f4.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f6.png"
}
```

Result: no output.

## Prompt

[Image: original 4191x4017, displayed at 1960x1879. Multiply coordinates by 2.14 to map to original image.]

Result: no output.

**Message**

[Image: original 4200x4723, displayed at 1779x2000. Multiply coordinates by 2.36 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f5.png"
}
```

Result: no output.

**Message**

[Image: original 2998x4813, displayed at 1246x2000. Multiply coordinates by 2.41 to map to original image.]

**Agent**

Zenodo holds one piece of the paper's own code, the boxplot R script. I'll read that script only, no data files, and enlarge Fig 4A/B to read the marked electrodes.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/p
curl -sSL -m 40 "https://zenodo.org/api/records/57911/files/R_code_boxplot.r/content" -o code.r; head -c 4000 code.r; echo; md5sum code.r
cat > crop.py <<'E'
import zlib,struct,sys
def rd(p):
    b=open(p,'rb').read();i=8;d=b''
    while i<len(b):
        n,=struct.unpack('>I',b[i:i+4]);t=b[i+4:i+8]
        if t==b'IHDR':w,h=struct.unpack('>II',b[i+8:i+16])
        if t==b'IDAT':d+=b[i+8:i+8+n]
        i+=12+n
    return w,h,zlib.decompress(d)
def crop(p,x0,y0,x1,y1,o):
    w,h,r=rd(p);s=w*3;prev=bytearray(s);out=[]
    for y in range(y1):
        k=y*(s+1);f=r[k];c=bytearray(r[k+1:k+1+s])
        if f==1:
            for i in range(3,s):c[i]=(c[i]+c[i-3])&255
        elif f==2:
            for i in range(s):c[i]=(c[i]+prev[i])&255
        elif f==3:
            for i in range(s):c[i]=(c[i]+(((c[i-3] if i>2 else 0)+prev[i])>>1))&255
        elif f==4:
            for i in range(s):
                a=c[i-3] if i>2 else 0;u=prev[i];q=prev[i-3] if i>2 else 0
                e=a+u-q;pa,pb,pc=abs(e-a),abs(e-u),abs(e-q)
                c[i]=(c[i]+(a if pa<=pb and pa<=pc else u if pb<=pc else q))&255
        prev=c
        if y>=y0:out.append(b'\0'+bytes(c[x0*3:x1*3]))
    def ch(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(o,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',x1-x0,len(out),8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(out)))+ch(b'IEND',b''))
crop('f4.png',100,230,2600,930,'a.png')
E
timeout 120 python3 -I crop.py; file a.png
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sSL -m 40 https://zenodo.org/api/records/57911 | python3 -I -c "
import json,sys
for f in json.load(sys.stdin).get('files',[]): print(f['key'],f['size'])"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/a.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Message**

[Image: original 2500x700, displayed at 2000x560. Multiply coordinates by 1.25 to map to original image.]

**Agent calls Bash**

```bash
cd /tmp/claude-1001/p; for f in R_code_ANOVA.r R_code_boxplot.R; do echo "== $f"; curl -sSL -m 40 "https://zenodo.org/api/records/57911/files/$f/content" | tee $f; echo; md5sum $f; done
```

Result: the fetched text is not kept.

**Agent**

The deposit's two R scripts settle the ANOVAs, so I have what I need to write the file.

**Agent calls Bash**

```bash
cat > claims/braboszcz-2017.yaml <<'E'
# Claims for Braboszcz, Cahn, Levy, Fernandez & Delorme (2017), PLoS ONE, "Increased Gamma
# Brainwave Amplitude Compared to Control in Three Different Meditation Traditions",
# doi:10.1371/journal.pone.0170647. Dataset OPENNEURO:ds003969.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC5261734, JATS flattened), in
# paper/10.1371-journal.pone.0170647.txt: main text, Materials and Methods, Tables 1 to 3 and the
# figure legends. The JATS lists no supplementary material. No PDF was supplied. Tables 1 and 2 were
# also read in the JATS at Europe PMC, and Figures 3 to 6 as images at the publisher's site. Values
# read off a figure are marked as such and are approximate.
#
# Code read. The data availability statement (in the JATS, not in the stored text) points to Zenodo
# doi:10.5281/zenodo.57911. That record holds two short R scripts, R_code_ANOVA.r (md5 c54e3cd6...)
# and R_code_boxplot.R (md5 450b009c...), both read. No EEG processing, permutation or correlation
# code is there. By its description and file list the record also holds the preprocessed EEG, the
# 60-110 Hz and 7-11 Hz spectra and per-subject median power tables; none of these was opened. They
# are outside the OpenNeuro dataset. An author who uses them (for example to identify the 64
# subjects) uses an outside input.
#
# Data the paper used. Recorded at the Meditation Research Institute, Rishikesh, India: 20 Vipassana
# (VIP), 27 Himalayan Yoga (HYT) and 20 Isha Shoonya Yoga (ISY) meditators and 32 controls (CTR).
# Analysed: 16 per group, 64 in all, matched on gender and age; 5 women in CTR and VIP, 2 in HYT and
# ISY; in each group 8 did mind wandering first and 8 meditation first. Two 20 min blocks, eyes
# closed. The meditation block is 10 min of breath focus (BRE) then 10 min of the tradition's own
# practice (MED; controls kept to breath focus). The instructed mind-wandering block (IMW) is two
# 10 min halves of the same task. BioSemi ActiveTwo, 64 scalp channels plus mastoids and EOG, 1024 Hz.
# Questionnaires before the experiment (habitual state) and after each block: depth of meditation
# and thought density (10-point scales), and relaxation and hindrance items of the MEDEQ (1 to 4).
# The archive describes four blocks, two of meditation and two of thinking, the first meditation
# block being breath counting and the second tradition-specific.
#
# Methods fixed by the paper, cited in the criteria as M1 to M8, with what each leaves open.
# M1 Subjects. Four groups of 16 matched on gender and age, with the counts of women and of block
#    orders above (Participants). Open: which subjects. The paper gives no list and no matching
#    algorithm. Readings: (a) the 64 subjects, if the dataset or the Zenodo record identifies them;
#    (b) groups of 16 drawn to meet the stated gender, order and age constraints (Table 1); (c) all
#    recorded subjects. (a) is the paper's own analysis and decides when it is available.
# M2 Data. The last 10 min of MED against the last 10 min of IMW (Statistics; Figure 2 legend).
#    "Combined" means both of these together (Gamma frequency band activity, paragraph 1).
# M3 Preprocessing (Data processing and artifact rejection). Right mastoid reference; 1024 to 256
#    Hz; 1 Hz high-pass IIR filter, order 6, transition bandwidth 0.3 Hz; pop_rejcont with 1 s
#    epochs, 0.5 s overlap, 8 contiguous epochs, limits 17 dB in 0-10 Hz and 14 dB in 35-128 Hz;
#    visual check, limits changed by 1 to 5 dB in rare cases; 0 to 18 bad electrodes removed by hand
#    (mean 5); Infomax ICA, one to five eye and temporal muscle components subtracted by eye.
#    Open: the subjects' changed limits, removed electrodes and removed components, which are not
#    listed, so any automatic stand-in for the visual steps is an assumption. Open: whether removed
#    electrodes were (a) interpolated or (b) left missing.
# M4 Spectra. 1 s epochs without overlap, Hanning window, FFT, squared amplitude, 10*log10, per
#    channel and condition (Data processing, last paragraph). Statistics are on the log power
#    (Statistics, paragraph 2). The region around 50 Hz is excluded (Figure 3 legend). Open: the log
#    of the mean over epochs, or the mean of the log; the first is the order of the paper's text
#    (log last), the second is a variant.
# M5 Median band power. "Median 60-110 Hz gamma power over the frontal and parieto-occipital
#    electrodes" (Gamma frequency band activity, paragraph 1). Open, with readings:
#    Parieto-occipital electrodes, never listed: (a) the electrodes that differ from controls in Fig
#    4A, which the correlation section gives as the reason for its choice. Read off the image, those
#    marked in all three maps are CP1, CPz, P7, P5, P3, P1, Pz, P2, P10, PO7, PO3, POz, PO4, PO8, O1,
#    Oz, O2 and Iz; (b) every P, PO, O and Iz electrode of the 64-channel cap; (c) PO and O only.
#    Frontal electrodes, never listed: (a) Fp, AF and F; (b) the same with FC.
#    Order of averaging: (i) one median over all electrode and frequency bins; (ii) mean over the
#    band at each electrode, then the median over electrodes.
#    Combined condition: (i) mean of the MED and IMW log spectra; (ii) epochs of both pooled.
# M6 Permutation tests (Statistics, paragraph 2). Fieldtrip, 2000 resamples, paired t within group,
#    unpaired t between groups, two-tailed, cluster correction over electrodes with triangulation
#    neighbours, maxsum, cluster-forming p = 0.05. Applied to the band's power at each of the 64
#    electrodes. Open: whether a two-tailed cluster p < 0.05 is (a) 0.05 in each tail or (b) 0.025
#    in each tail. Open: band power at an electrode as (a) mean or (b) median over the band's bins.
# M7 ANOVAs (Statistics, paragraph 1; R_code_ANOVA.r). One-way Welch ANOVA by WRS2 t1way with no
#    trimming (tr=0), which also gives the "explanatory measure of effect size". Mixed design, group
#    between and condition within, by WRS2 bwtrim with tr=0. The script calls this the classical
#    mixed ANOVA, and the paper reports classical degrees of freedom such as F(3,60), but bwtrim
#    does not assume equal variances and gives its own degrees of freedom. The classical mixed ANOVA
#    of the Methods decides; bwtrim is a variant.
# M8 Correlation (Statistics, paragraph 4). Skipped Pearson correlation of the Robust Correlation
#    toolbox (Pernet et al.), bivariate outliers removed, significant when the 95% bootstrap CI
#    excludes 0. Meditation experience is the log of lifetime hours; the axis of Fig 4D (6 to 12)
#    shows the natural log, and the base does not change r. Number of bootstrap samples not stated;
#    the toolbox default is a standard choice.
# M9 Questionnaires and demographics. Wilcoxon rank-sum between groups, signed-rank within a group
#    (Statistics, last paragraph). No correction is mentioned. Two-tailed p is used ("by default",
#    said of the EEG statistics).
#
# Where a criterion names a set of readings, the rules of docs/protocol.md on readings apply. F
# values are printed to one digit, so they are recorded under statistics and the criteria rest on
# significance. Significance is p < 0.05 unless the criterion says otherwise.
#
# Inconsistencies in the paper. Table 2's columns are headed Habitual and Exp. for all four measures,
# but the text gives the thought density values as after MED and after IMW; the relaxation and
# hindrance columns fit MED and IMW as well. The gamma over low frequency ratio is given as 60-110 Hz
# and as 60-100 Hz. The boxplot script titles the gamma plot "during meditation", the Fig 4C legend
# says combined MED and IMW. Parieto-occipital values in Fig 4D reach about 43 dB, above the
# largest value in Fig 4C (about 40), though both are said to show the same measure.
schema_version: 2
paper: doi:10.1371/journal.pone.0170647
claims:
- id: table1-age
  statement: The four groups of 16 did not differ in age (means 45, 49, 40 and 47 years in CTR, HYT,
    ISY and VIP).
  source: Results, Demographic and psychometric data, paragraph 1; Table 1
  quote: There was no significant difference in age between groups (Wilcoxon rank-sum test, p>0.1)
  statistics:
  - about: age, between groups
    test: Wilcoxon rank-sum test
    p: 0.1
    p_relation: ">"
    n: 16 subjects per group
  expected:
  - quantity: mean age, CTR
    value: 45
    tolerance: 4.5
    unit: years
  - quantity: mean age, HYT
    value: 49
    tolerance: 4.9
    unit: years
  - quantity: mean age, ISY
    value: 40
    tolerance: 4.0
    unit: years
  - quantity: mean age, VIP
    value: 47
    tolerance: 4.7
    unit: years
  criterion: A claim of absence. Subjects as in M1. Wilcoxon rank-sum test (M9) on age for each of
    the six pairs of groups. Reproduced when no pair has p < 0.05 and the four means are within
    tolerance; partially reproduced when no pair differs but a mean is outside tolerance; not
    reproduced when a pair differs. Whether every p also exceeds the paper's 0.1 is reported.
- id: table1-meditation-experience
  statement: Vipassana and Himalayan yoga meditators had more lifetime hours of meditation than Isha
    Shoonya meditators (9201 and 15475 against 2625 hours on average), and did not differ from each
    other.
  source: Results, Demographic and psychometric data, paragraph 1; Table 1
  quote: both the Vipassana and Himalayan yoga group spent significantly more hours in meditation than
    the Isha shoonya group (Wilcoxon rank-sum test, p<0.005). There was no significant difference in
    meditation experience between the Himalayan yoga and Vipassana group
  statistics:
  - about: VIP and HYT each against ISY
    test: Wilcoxon rank-sum test
    p: 0.005
    p_relation: "<"
    n: 16 subjects per group
  expected:
  - quantity: mean lifetime hours, HYT
    value: 15475
    tolerance: 1547.5
    unit: hours
  - quantity: mean lifetime hours, ISY
    value: 2625
    tolerance: 262.5
    unit: hours
  - quantity: mean lifetime hours, VIP
    value: 9201
    tolerance: 920.1
    unit: hours
  criterion: Subjects as in M1; lifetime hours as estimated from the subjects' reports of daily
    practice and retreats (Participants). Rank-sum tests (M9). Reproduced when VIP and HYT each exceed
    ISY at p < 0.05, HYT and VIP do not differ at p < 0.05, and the means are within tolerance;
    partially reproduced when the tests hold but a mean does not, or when one of the two differences
    from ISY holds.
- id: table2-depth-ratings
  statement: After the meditation block meditators rated their depth of meditation at 6.3 (HYT), 7.5
    (ISY) and 6.0 (VIP) on the 10-point scale, against habitual ratings of 6.9, 7.0 and 5.1.
  source: Results, Meditation depth and thought density rating; Table 2
  quote: the Himalayan yoga group reported an average meditative depth of 6.3 ± 1.8 (habitual meditative
    state rated 6.9 ± 1.3), the Isha shoonya group 7.5 ± 1.1 (habitual meditative state rated 7.0 ±
    0.9), and the Vipassana group 6.0 ± 1.8 (habitual meditative state rated 5.1 ± 1.8)
  expected:
  - quantity: mean depth after meditation, HYT
    value: 6.3
    tolerance: 0.63
  - quantity: mean depth after meditation, ISY
    value: 7.5
    tolerance: 0.75
  - quantity: mean depth after meditation, VIP
    value: 6.0
    tolerance: 0.6
  - quantity: mean habitual depth, HYT
    value: 6.9
    tolerance: 0.69
  - quantity: mean habitual depth, ISY
    value: 7.0
    tolerance: 0.7
  - quantity: mean habitual depth, VIP
    value: 5.1
    tolerance: 0.51
- id: depth-not-different-from-habitual
  statement: Within each meditator group the depth of meditation reached in the experiment did not
    differ significantly from the habitual depth, with a trend towards deeper meditation than usual
    in the Isha Shoonya group.
  source: Results, Meditation depth and thought density rating
  quote: No significant differences were found between reported depth of meditation (during the
    experiment) relative to the reported depth of habitual meditation with the exception of a trend
    for the Isha shoonya group towards experiencing a deeper state of meditation than usual during
    the experiment (Wilcoxon signed-rank test, p = 0.05)
  statistics:
  - about: ISY, experiment against habitual depth
    test: Wilcoxon signed-rank test
    p: 0.05
    n: 16 ISY subjects
  criterion: A claim of absence, on the paper's test, the signed-rank test within each group (M9).
    Reproduced when p is not below 0.05 in HYT and VIP and ISY is at most a trend, which for a p
    printed as 0.05 is taken as p from 0.045 to 0.10 with the experiment deeper; partially reproduced
    when HYT and VIP show no difference but ISY falls outside that range; not reproduced when HYT or
    VIP differs.
- id: habitual-depth-between-groups
  statement: Isha Shoonya and Himalayan yoga meditators reported a deeper habitual state of meditation
    than Vipassana meditators, and did not differ from each other.
  source: Results, Meditation depth and thought density rating
  quote: Both the Isha shoonya and the Himalayan yoga groups reported a significantly deeper habitual
    state of meditation than the Vipassana group (Wilcoxon rank-sum test, p<0.01) with no significant
    difference found between the Isha shoonya and Himalayan yoga group
  statistics:
  - about: ISY and HYT each against VIP
    test: Wilcoxon rank-sum test
    p: 0.01
    p_relation: "<"
    n: 16 subjects per group
  - about: ISY against HYT
    test: Wilcoxon rank-sum test
    p: 0.6
    n: 16 subjects per group
  criterion: Rank-sum tests (M9) on the habitual depth rating. Reproduced when ISY and HYT each exceed
    VIP at p < 0.05 and ISY and HYT do not differ; partially reproduced when one of the two
    differences from VIP holds.
- id: experiment-depth-isha-over-vipassana
  statement: After the meditation block the Isha Shoonya group reported deeper meditation than the
    Vipassana group, and no other pair of meditator groups differed.
  source: Results, Meditation depth and thought density rating
  quote: After the meditation period, the reported depth of meditation was significantly higher in the
    Isha shoonya group as compared to the Vipassana group (Wilcoxon rank-sum test, p<0.01). No other
    significant differences were found between the groups on this measure
  statistics:
  - about: ISY against VIP
    test: Wilcoxon rank-sum test
    p: 0.01
    p_relation: "<"
    n: 16 subjects per group
  criterion: Rank-sum tests (M9) on the depth rating after the meditation block, for the three pairs of
    meditator groups. Reproduced when ISY exceeds VIP at p < 0.05 and HYT differs from neither;
    partially reproduced when ISY exceeds VIP but another pair also differs.
- id: thought-density-lower-after-meditation
  statement: All three meditator groups reported lower thought density after meditation than after mind
    wandering (HYT 4.5 against 6.6, ISY 4.3 against 7.2, VIP 4.1 against 6.0).
  source: Results, Meditation depth and thought density rating; Table 2
  quote: Ratings of thought density were significantly lower for all three groups after the meditation
    period than after the instructed mind-wandering period
  statistics:
  - about: HYT, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.01
    n: 16 HYT subjects
  - about: ISY, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.01
    p_relation: "<"
    n: 16 ISY subjects
  - about: VIP, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.01
    n: 16 VIP subjects
  expected:
  - quantity: mean thought density after meditation, HYT
    value: 4.5
    tolerance: 0.45
  - quantity: mean thought density after mind wandering, HYT
    value: 6.6
    tolerance: 0.66
  - quantity: mean thought density after meditation, ISY
    value: 4.3
    tolerance: 0.43
  - quantity: mean thought density after mind wandering, ISY
    value: 7.2
    tolerance: 0.72
  - quantity: mean thought density after meditation, VIP
    value: 4.1
    tolerance: 0.41
  - quantity: mean thought density after mind wandering, VIP
    value: 6.0
    tolerance: 0.6
  criterion: Signed-rank test within each group (M9; the text names the test for within-group
    comparisons in Statistics). Reproduced when all three groups are lower after meditation at p <
    0.05 and the means are within tolerance; partially reproduced when the tests hold but a mean
    does not, or when one or two groups show the effect.
- id: thought-density-control-no-difference
  statement: Controls' thought density did not differ significantly between the meditation and mind
    wandering periods (4.7 against 6.2).
  source: Results, Meditation depth and thought density rating; Table 2
  quote: No significant difference were found within the control group between ratings of thought density
    after the meditation period as compared to the instructed mind-wandering period (mean score after
    meditation 4.7 ± 2.0, mean score after IMW ... 6.2 ± 2.3)
  expected:
  - quantity: mean thought density after meditation, CTR
    value: 4.7
    tolerance: 0.47
  - quantity: mean thought density after mind wandering, CTR
    value: 6.2
    tolerance: 0.62
  criterion: A claim of absence, on the signed-rank test within the control group (M9). Reproduced when p
    is not below 0.05 and both means are within tolerance; partially reproduced when p is not below
    0.05 but a mean is outside; not reproduced when p < 0.05.
- id: relaxation-higher-after-meditation
  statement: Isha Shoonya and Vipassana meditators scored higher on the relaxation items after meditation
    than after mind wandering, while the Himalayan yoga and control groups showed no difference.
  source: Results, Relaxation and hindrance scores, paragraph 1; Table 2
  quote: the Isha shoonya and Vipassana groups have significantly higher scores after the meditation
    period as compared to instructed mind-wandering period ... The Himalayan yoga and control groups
    showed no significant differences on these items
  statistics:
  - about: ISY, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.0005
    p_relation: "<"
    n: 16 ISY subjects
  - about: VIP, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.001
    p_relation: "<"
    n: 16 VIP subjects
  criterion: Signed-rank test within each group (M9) on the relaxation score of the MEDEQ items
    (Psychometric data collection). The paper does not say how items are combined. The readings are
    (a) the sum of a subject's items, which suits Table 2's means of 10 to 13 on a 1 to 4 scale, and
    (b) all items of all subjects pooled as separate pairs, which would suit p-values as small as
    these with 16 subjects. Reproduced when ISY and VIP are higher after meditation at p < 0.05 and
    HYT and CTR do not differ; partially reproduced when one of ISY and VIP shows the effect, or both
    do and HYT or CTR also differs.
- id: relaxation-between-groups
  statement: After meditation the Isha Shoonya and Vipassana groups scored higher on relaxation than the
    control and Himalayan yoga groups, and Isha Shoonya higher than Vipassana.
  source: Results, Relaxation and hindrance scores, paragraph 2; Table 2
  quote: After the meditation period, both the Isha shoonya and Vipassana groups scored higher on the
    relaxation items than the controls and Himalayan yoga groups ... significantly higher in the Isha
    shoonya group compared to the Vipassana group (p = 0.04)
  statistics:
  - about: ISY and VIP each against CTR
    test: Wilcoxon rank-sum test
    p: 0.0005
    p_relation: "<"
    n: 16 subjects per group
  - about: VIP against HYT
    test: Wilcoxon rank-sum test
    p: 0.01
    p_relation: "<"
    n: 16 subjects per group
  - about: ISY against HYT
    test: Wilcoxon rank-sum test
    p: 0.0001
    p_relation: "<"
    n: 16 subjects per group
  - about: ISY against VIP
    test: Wilcoxon rank-sum test
    p: 0.04
    n: 16 subjects per group
  criterion: Rank-sum tests (M9) on the relaxation score after meditation, with the two readings of the
    score given in relaxation-higher-after-meditation. For ISY against VIP the paper writes of "the
    difference of score after the meditation period", which can be (i) the score after meditation or
    (ii) the change from mind wandering. Reproduced when all five comparisons are significant at p <
    0.05 in the stated direction; partially reproduced when three or four are.
  depends_on:
  - relaxation-higher-after-meditation
- id: hindrance-within-groups
  statement: Hindrance scores were lower after meditation than after mind wandering in the Vipassana and
    Isha Shoonya groups, higher in the Himalayan yoga group, and no different in controls.
  source: Results, Relaxation and hindrance scores, paragraphs 3 and 4; Table 2
  quote: for both Vipassana and Isha shoonya groups, scores were significantly lower after meditation than
    after instructed mind-wandering ... Scores of the Himalayan yoga group were significantly higher
    after meditation than after instructed mind-wandering ... There were no significant difference in
    hindrance item scores after meditation and instructed mind-wandering session for the control group
  statistics:
  - about: VIP, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.0001
    p_relation: "<"
    n: 16 VIP subjects
  - about: ISY, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.0001
    p_relation: "<"
    n: 16 ISY subjects
  - about: HYT, after MED against after IMW
    test: Wilcoxon signed-rank test
    p: 0.01
    p_relation: "<"
    n: 16 HYT subjects
  criterion: Signed-rank test within each group (M9) on the hindrance score, with the two readings of a
    score given in relaxation-higher-after-meditation. Reproduced when VIP and ISY are lower and HYT
    higher after meditation at p < 0.05 and CTR does not differ; partially reproduced when two of the
    three effects hold.
- id: himalayan-drowsiness-mind-wandering
  statement: Himalayan yoga meditators scored higher on the drowsiness and mind-wandering items after
    meditation than after mind wandering, and after meditation scored higher on them than all other
    groups.
  source: Discussion, Psychometric data, paragraph 2
  quote: Himalayan yoga meditators scored higher on both these items after meditation than after instructed
    mind-wandering while within the meditation session they scored higher than all other groups of
    meditators and controls
  criterion: The paper names no test for this post-hoc analysis and gives no values. The tests of M9 are
    used, signed-rank within HYT and rank-sum of HYT against each other group, on each of the two
    items. Open is whether "higher" means (a) a significant difference or (b) a higher mean.
    Reproduced when all eight comparisons hold; partially reproduced when the within-group increase
    holds for both items but a comparison with another group does not.
- id: fig3-bands-differ-in-meditation
  statement: During meditation the groups' EEG power differs in two frequency ranges between 2 and 110 Hz,
    gamma at 60 to 110 Hz and alpha at 7 to 11 Hz (shown at electrode Oz).
  source: Results, Spectral analysis, paragraph 1; Figure 3
  quote: Significant differences were observed between groups during the meditation period in the EEG
    spectral power, namely in the 60–110 Hz gamma frequency range and in the 7–11 Hz alpha frequency
    range
  statistics:
  - test: non-paired permutation t-test corrected for multiple comparisons
    p: 0.05
    p_relation: "<"
    n: 16 subjects per group
  criterion: Subjects, data, preprocessing and spectra as in M1 to M4, MED only, 2 to 110 Hz in 1 Hz bins
    without the region around 50 Hz. Permutation tests at each frequency as in M6. The paper does not
    say which groups are compared. The readings are (a) any of the six pairs of groups; (b) each
    meditator group against controls for gamma and VIP against the others for alpha, as in its later
    tests. Figure 3 shows Oz, so the result is read at Oz. Reproduced when more than half of the 1 Hz
    bins in each of the two ranges are significant; partially reproduced when this holds for one
    range. The significant bins outside the two ranges are reported.
- id: no-med-imw-difference-within-groups
  statement: Within groups, EEG power did not differ significantly between the meditation and mind
    wandering periods.
  source: Results, Spectral analysis, paragraph 2
  quote: No significant difference within groups was found for comparison between the meditation and
    instructed mind-wandering periods
  criterion: A claim of absence, on the paper's test, the paired permutation t-test with cluster
    correction over electrodes (M6), MED against IMW in each of the four groups, for 60-110 Hz and 7-11
    Hz power (M1 to M4). Reproduced when no cluster has p < 0.05 in any group and band; not reproduced
    when one does. The largest difference per group is reported. A test at every frequency from 2 to
    110 Hz is shown as a variant. The abstract's lower 10-11 Hz power in HYT is judged apart, in
    himalayan-lower-high-alpha.
- id: gamma-trait-anova-parieto-occipital
  statement: With meditation and mind wandering combined, median 60-110 Hz power over parieto-occipital
    electrodes differs between the four groups.
  source: Results, Gamma frequency band activity, paragraph 1
  quote: found a significant effect of the group for the gamma power over parieto-occipital electrodes
    location (F(3,33) = 3, p = 0.03, explanatory measure of effect size = 0.39)
  statistics:
  - about: effect of group, parieto-occipital electrodes
    test: one-way Welch's ANOVA
    statistic: F(3,33) = 3, explanatory measure of effect size = 0.39
    p: 0.03
    n: 64 subjects, 16 per group
  criterion: Subjects, data, preprocessing and spectra as in M1 to M4; each subject's median gamma power
    for the combined condition as in M5, with its readings; one-way Welch ANOVA without trimming (M7).
    Reproduced when the group effect has p < 0.05. The effect size of t1way is reported beside 0.39.
- id: gamma-trait-anova-frontal-none
  statement: With the two conditions combined, median 60-110 Hz power over frontal electrodes does not
    differ between the groups.
  source: Results, Gamma frequency band activity, paragraph 1
  quote: but not for the gamma power over the frontal location (F(3,33) = 1, p = 0.36)
  statistics:
  - about: effect of group, frontal electrodes
    test: one-way Welch's ANOVA
    statistic: F(3,33) = 1
    p: 0.36
    n: 64 subjects, 16 per group
  criterion: A claim of absence. As gamma-trait-anova-parieto-occipital, over the frontal electrodes (M5,
    with its two readings of the set). Reproduced when the Welch ANOVA (M7) gives p of 0.05 or more;
    not reproduced when p < 0.05. F and the group means are given either way.
- id: fig4a-gamma-trait-topography
  statement: With the two conditions combined, each meditator group has higher 60-110 Hz power than
    controls over parieto-occipital electrodes.
  source: Results, Gamma frequency band activity, paragraph 1; Figure 4A
  quote: Increased 60–110 Hz power over parieto-occipital electrodes was found in each group of meditators
    when compared to controls
  statistics:
  - about: HYT, ISY and VIP each against CTR
    test: non-paired permutation t-test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  criterion: M1 to M4, combined condition as in M5; unpaired permutation t-test at the 64 electrodes with
    cluster correction (M6), each meditator group against CTR. "Over parieto-occipital electrodes" is
    judged on reading (b) of the set in M5 (P, PO, O and Iz), since reading (a) is this figure's own
    result. Figure 4A marks nearly all of them, and no number is stated, so half is used as the
    dividing line. Reproduced when in all three contrasts a significant cluster with higher power in
    meditators covers at least half of the set; partially reproduced when this holds in one or two.
- id: fig4a-isha-central-frontal
  statement: In the combined condition only the Isha Shoonya group also has higher 60-110 Hz power than
    controls over central and frontal electrodes.
  source: Results, Gamma frequency band activity, paragraph 1; Figure 4A
  quote: additional increase over central and frontal electrodes was found for the Isha shoonya group only
  statistics:
  - about: ISY against CTR, central and frontal electrodes
    test: non-paired permutation t-test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  depends_on:
  - fig4a-gamma-trait-topography
  criterion: From the tests of fig4a-gamma-trait-topography. In Figure 4A the ISY map marks midline and
    left frontal and fronto-central sites (Fpz, AFz, F1, Fz, F2, FC3, FC1 and FCz, read off the image)
    and the HYT and VIP maps mark no frontal or fronto-central electrode, though each marks one central
    electrode (Cz in HYT, C1 in VIP). Reproduced when the significant cluster includes frontal (Fp, AF,
    F or FC) and central (C) electrodes in ISY and no frontal electrode in HYT or VIP; partially
    reproduced when ISY shows both but HYT or VIP also has a frontal electrode.
- id: fig4c-gamma-distribution
  statement: In the combined condition the median gamma power of each meditator group is higher than the
    gamma power of most control subjects.
  source: Results, Gamma frequency band activity, paragraph 1; Figure 4C
  quote: despite a large individual variability within groups, the median gamma power in the three
    meditators groups is higher than the gamma power in most of the control subjects
  criterion: Each subject's median 60-110 Hz power over parieto-occipital electrodes, combined condition
    (M1 to M5, with the readings of M5). Reproduced when each of the three group medians exceeds the
    values of more than half of the control subjects; partially reproduced when one or two do. The
    group medians read off Figure 4C are about 27 dB (CTR), 31 (HYT), 31.5 (ISY) and 30.7 (VIP), given
    for comparison only, as absolute power depends on the scaling of the spectrum. The paper's boxplot
    script titles this plot "during meditation", so MED alone is shown as a variant.
- id: gamma-mixed-anova-group
  statement: In a group by condition (meditation, mind wandering) ANOVA, gamma power differs between groups
    over parieto-occipital electrodes but not over frontal electrodes.
  source: Results, Gamma frequency band activity, paragraph 2
  quote: We found a between-group effect on the median gamma in parieto-occipital electrodes location
    (F(3,60) = 3, p = 0.02) but not for frontal location (F(3,60) = 1, p = 0.1)
  statistics:
  - about: group effect, parieto-occipital electrodes
    test: mixed design ANOVA
    statistic: F(3,60) = 3
    p: 0.02
    n: 64 subjects, 16 per group
  - about: group effect, frontal electrodes
    test: mixed design ANOVA
    statistic: F(3,60) = 1
    p: 0.1
    n: 64 subjects, 16 per group
  criterion: M1 to M5 for MED and IMW apart; mixed design ANOVA as in M7. Reproduced when the group effect
    has p < 0.05 over parieto-occipital and p of 0.05 or more over frontal electrodes; partially
    reproduced when it is significant over both; not reproduced when it is absent over
    parieto-occipital electrodes.
- id: gamma-mixed-anova-condition
  statement: The condition (meditation or mind wandering) has only a marginal effect on gamma power over
    posterior electrodes, none over frontal electrodes, and does not interact with group.
  source: Results, Gamma frequency band activity, paragraph 2
  quote: The condition had a marginal effect when considering gamma power over posterior electrodes (F(1,60)
    = 3, p = 0.07) and no effect when considering frontal electrodes (F(1,60) = 0.6, p = 0.41). There
    was no group-by-condition interaction effect
  statistics:
  - about: condition effect, posterior electrodes
    test: mixed design ANOVA
    statistic: F(1,60) = 3
    p: 0.07
    n: 64 subjects
  - about: condition effect, frontal electrodes
    test: mixed design ANOVA
    statistic: F(1,60) = 0.6
    p: 0.41
    n: 64 subjects
  - about: group by condition interaction, posterior electrodes
    test: mixed design ANOVA
    statistic: F(3,60) = 0.7
    p: 0.52
    n: 64 subjects
  - about: group by condition interaction, frontal electrodes
    test: mixed design ANOVA
    statistic: F(3,60) = 2.1
    p: 0.11
    n: 64 subjects
  depends_on:
  - gamma-mixed-anova-group
  criterion: A claim of absence, from the ANOVAs of gamma-mixed-anova-group. Reproduced when none of the
    four effects has p < 0.05; not reproduced when any has. Whether the posterior condition effect is
    marginal (p from 0.05 to 0.10) is reported and does not decide, and its direction, which the paper
    does not give, is reported.
- id: fig4b-gamma-during-meditation
  statement: During meditation alone, each meditator group has higher 60-110 Hz power than controls over
    frontal, midline and occipital electrodes.
  source: Results, Gamma frequency band activity, paragraph 2; Figure 4B
  quote: we observed higher 60–110 Hz gamma power in all of the meditator groups as compared to the control
    group over the frontal, midline and occipital electrode sites
  statistics:
  - about: HYT, ISY and VIP each against CTR, MED
    test: non-paired permutation t-test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  criterion: M1 to M4, MED only; the test of M6 for each meditator group against CTR. Reproduced when in
    all three contrasts the significant electrodes, with higher power in meditators, include frontal
    (Fp, AF or F), midline (z) and occipital (PO or O) sites; partially reproduced when all three
    regions are found in one or two groups, or the occipital sites alone in all three.
- id: gamma-imw-trend
  statement: During mind wandering alone, each meditator group shows only a trend for higher gamma power than
    controls over occipital electrodes.
  source: Results, Gamma frequency band activity, paragraph 2
  quote: we observed a trend for increased gamma over occipital electrodes when comparing each of the three
    meditators groups to the control group
  statistics:
  - about: HYT against CTR, IMW
    test: non-paired permutation t-test
    p: 0.06
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  - about: VIP and ISY each against CTR, IMW
    test: non-paired permutation t-test
    p: 0.08
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  criterion: M1 to M4, IMW only; the test of M6 for each meditator group against CTR. A trend is a p from
    0.05 to 0.10, which holds the paper's three bounds. Reproduced when in all three contrasts the
    cluster over occipital (PO or O) electrodes has higher power in meditators and p from 0.05 to 0.10;
    partially reproduced when the direction holds in all three and p < 0.10 in at least one, including
    a p < 0.05, which would be stronger than the paper reports.
- id: gamma-breath-focus-condition-effect
  statement: Among meditators, gamma power differs between breath focus and the tradition's own meditation,
    with no effect of group and no interaction.
  source: Results, Gamma frequency band activity, paragraph 3
  quote: leading to significant effect of condition (F(1,45) = 7, p = 0.01). However, the group effect and the
    group by condition interaction was not significant (respectively F(2,45) = 0.05, p = 0.9 and F(2,45)
    = 0.8, p = 0.4)
  statistics:
  - about: condition effect, breath focus against meditation
    test: mixed design ANOVA
    statistic: F(1,45) = 7
    p: 0.01
    n: 48 meditators, 16 per group
  - about: group effect
    test: mixed design ANOVA
    statistic: F(2,45) = 0.05
    p: 0.9
    n: 48 meditators
  - about: group by condition interaction
    test: mixed design ANOVA
    statistic: F(2,45) = 0.8
    p: 0.4
    n: 48 meditators
  criterion: M1, M3, M4 and M5; the three meditator groups; the first 10 min of the meditation block
    (breath focus) against the last 10 min; mixed design ANOVA as in M7. The text does not name the
    electrodes, but R_code_ANOVA.r runs this test on the variable Posterior, so the parieto-occipital
    set of M5 is used. Reproduced when the condition effect has p < 0.05 with lower power in
    meditation, and group and interaction do not; partially reproduced when the condition effect holds
    and one of the others is also significant.
- id: gamma-lower-than-breath-focus-hyt-isy
  statement: Himalayan yoga and Isha Shoonya meditators have lower 60-110 Hz power in meditation than in
    breath focus, over centro-occipital and fronto-central electrodes respectively, and Vipassana
    meditators show no difference.
  source: Results, Gamma frequency band activity, paragraph 3; Table 3
  quote: both Himalayan yoga and Isha shoonya showed decreased 60–110 Hz power in meditation compared to
    breath focus. This effect was observed over centro-occipital electrodes for the Himalayan yoga and
    over fronto-central electrodes for the Isha shoonya group ... The Vipassana group did not show any
    significant difference
  statistics:
  - about: HYT and ISY, meditation against breath focus
    test: permutation of paired t-test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  criterion: M1, M3 and M4; the paired test of M6 within each meditator group, last against first 10 min of
    the meditation block. Reproduced when a significant cluster of lower power in meditation includes
    central or occipital electrodes in HYT and frontal or central electrodes in ISY, and VIP has no
    significant cluster; partially reproduced when one of the two decreases is found, or both are and
    VIP also differs.
- id: gamma-low-ratio-hyt-over-ctr
  statement: The ratio of 60-110 Hz to 2-11 Hz power is higher in the Himalayan yoga group than in controls,
    both during meditation and during mind wandering.
  source: Results, Gamma frequency band activity, paragraph 5
  quote: significantly higher 60–100 Hz over 2–11 Hz power ratio for Himalayan yoga group compared to control
    group only, both during meditation (p<0.005) and during instructed mind-wandering (p<0.05
  statistics:
  - about: HYT against CTR, MED
    test: two-tailed student t-test with 15 degrees of freedom
    p: 0.005
    p_relation: "<"
    corrected: Bonferroni
    n: 16 subjects per group
  - about: HYT against CTR, IMW
    test: two-tailed student t-test with 15 degrees of freedom
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 16 subjects per group
  criterion: M1 to M4, MED and IMW apart; two-tailed t-test, Bonferroni corrected. Open, with readings.
    Band, (a) 60-110 Hz as the ratio is defined, (b) 60-100 Hz as the result is worded. Ratio, (a) of
    linear power, (b) of power in dB. Electrodes, not named, (a) all 64, (b) the parieto-occipital set
    of M5. Test, 15 degrees of freedom for two groups of 16 means (a) a paired test over matched
    subjects, possible only if the pairs are known, while the groups as described call for (b) an
    unpaired test with 30. Number of comparisons, (a) the three meditator groups against controls, (b)
    all six pairs. Reproduced when HYT exceeds CTR at corrected p < 0.05 in both conditions; partially
    reproduced when in one.
- id: gamma-low-ratio-no-other-difference
  statement: The gamma to low-frequency power ratio does not differ from controls in the Isha Shoonya and
    Vipassana groups, nor between meditator groups.
  source: Results, Gamma frequency band activity, paragraph 5
  quote: The Isha shoonya and Vipassana groups showed no significant differences from the control group with
    regards to the 60–100 Hz over 2–11 Hz power ratio and there was no significant difference either when
    comparing each group of meditator in a pairwise fashion
  depends_on:
  - gamma-low-ratio-hyt-over-ctr
  criterion: A claim of absence, on the Bonferroni-corrected two-tailed t-tests of
    gamma-low-ratio-hyt-over-ctr, for the other five pairs of groups in MED and in IMW. Reproduced when
    none has corrected p < 0.05; not reproduced when any has.
- id: gamma-low-ratio-no-state-effect
  statement: The gamma to low-frequency power ratio does not differ between meditation and mind wandering in
    any group.
  source: Results, Gamma frequency band activity, paragraph 5
  quote: No significant differences were observed between the meditation and instructed mind-wandering
    condition in any of the groups
  depends_on:
  - gamma-low-ratio-hyt-over-ctr
  criterion: A claim of absence. The ratio as in gamma-low-ratio-hyt-over-ctr, with its readings, MED
    against IMW within each group by a paired two-tailed t-test, for which 15 degrees of freedom is
    right, Bonferroni corrected over the four groups (the paper names the approach but not this count).
    Reproduced when no group has corrected p < 0.05; not reproduced when any has.
- id: fig5d-muscle-components-no-difference
  statement: The activity of the temporal muscle independent components shows no group or condition effect.
  source: Results, Analysis of muscular and ocular artifactual activity, paragraph 2; Figure 5B and 5D
  quote: No significant group or condition effect was found in the activity of the temporal muscles artifact
    components
  criterion: A claim of absence. Components from the ICA of M3, picked by eye for temporal muscle and
    clustered over subjects by scalp map correlation with the Corrmap plugin; the paper's cluster has 30
    components (18 right, 12 left) from 24 subjects. Spectra as in M4, left and right pooled (Figure
    5D). The component choice and the Corrmap threshold are not given, and the test is not named; the
    permutation t-tests of M6, without electrodes to cluster over, are the paper's default for EEG
    data. Open is whether the test is made (a) at each frequency or (b) on the median 60-110 Hz power.
    Reproduced when neither groups nor MED against IMW differ at p < 0.05 after correction; not
    reproduced when either does.
- id: muscle-components-no-gamma-correlation
  statement: The activity of the temporal muscle components does not correlate with 60-110 Hz EEG power across
    the 24 subjects in the cluster.
  source: Results, Analysis of muscular and ocular artifactual activity, paragraph 2
  quote: No significant correlation was found between the 60–110 Hz power and the activity of the cluster of
    artifactual independent components (Skipped Pearson r = −0.12, CI = [-0.5 0.33])
  statistics:
  - test: skipped Pearson correlation
    statistic: r = -0.12
    ci:
      level: 0.95
      low: -0.5
      high: 0.33
    n: 24 subjects
  depends_on:
  - fig5d-muscle-components-no-difference
  criterion: A claim of absence. Skipped Pearson correlation (M8) of each subject's median component power
    with median 60-110 Hz EEG power in the combined condition (M5). Open are the components' band, (a)
    60-110 Hz or (b) the whole spectrum ("median spectral activity"), and the EEG electrodes, which are
    not named here, (a) the parieto-occipital set or (b) all. Reproduced when the 95% bootstrap CI
    includes 0; not reproduced when it does not.
- id: fig5c-eye-components-no-group-difference
  statement: The spectral power of the eye movement independent components does not differ between the four
    groups.
  source: Results, Analysis of muscular and ocular artifactual activity, paragraph 3; Figure 5A and 5C
  quote: No significant spectral frequency power difference was observed for this ICA cluster between the 4
    groups
  criterion: A claim of absence. Eye components from the ICA of M3, picked by eye (high amplitude over
    frontal sites, smooth 1/f spectrum) and clustered with Corrmap; the paper's cluster has 53 (14 CTR,
    14 VIP, 14 HYT, 11 ISY). Figure 5C shows MED. Spectra as in M4. The Corrmap threshold is not given
    and the test is not named; the unpaired permutation t-test of M6 is used between groups, (a) at each
    frequency, corrected, or (b) on median 60-110 Hz power. Reproduced when no pair of groups differs at
    corrected p < 0.05; not reproduced when one does.
- id: eye-components-control-imw-higher
  statement: In controls only, the eye movement components have higher power from 25 to 110 Hz during mind
    wandering than during meditation; Vipassana meditators show a trend at 11 to 17 Hz and the other two
    groups show nothing.
  source: Results, Analysis of muscular and ocular artifactual activity, paragraph 4
  quote: within the control group only, the spectral frequency power of the related ICA cluster is higher
    during instructed mind-wandering than during meditation in the range from 25 to 110 Hz (p<0.001)
  statistics:
  - about: CTR, IMW against MED, 25-110 Hz
    p: 0.001
    p_relation: "<"
    n: 14 CTR subjects
  - about: VIP, IMW against MED, 11-17 Hz
    p: 0.06
    p_relation: "<"
    n: 14 VIP subjects
  depends_on:
  - fig5c-eye-components-no-group-difference
  criterion: Components as in fig5c-eye-components-no-group-difference. The test is not named here; the
    paired permutation t-test is the paper's test for conditions within a group (M6). Open is whether it
    is made (a) at each frequency from 2 to 110 Hz, corrected, or (b) on mean power in the stated range.
    Reproduced when IMW exceeds MED in CTR over 25-110 Hz at p < 0.05 and no other group differs at p <
    0.05; partially reproduced when CTR shows it and another group does too. The VIP trend is reported
    and does not decide.
- id: fig5e-eye-components-correlate-with-gamma
  statement: Among meditators, 60-110 Hz power in the eye components correlates positively with 60-110 Hz EEG
    power over parieto-occipital electrodes.
  source: Results, Analysis of muscular and ocular artifactual activity, paragraph 5; Figure 5E
  quote: We observed a positive correlation between the activity of the cluster of IC corresponding to eye
    blinks and the activity of the 60–110 Hz frequency range power over parieto-occipital electrodes
  statistics:
  - test: skipped Pearson correlation
    statistic: r = 0.33
    ci:
      level: 0.95
      low: 0.10
      high: 0.56
    n: meditators with a component in the cluster (39 by the counts given)
  expected:
    quantity: skipped Pearson r
    value: 0.33
    tolerance: 0.23
  depends_on:
  - fig5c-eye-components-no-group-difference
  criterion: Median 60-110 Hz power of each meditator's eye component against the same subject's median
    parieto-occipital gamma power, combined condition (M5; Figure 5E axes), skipped Pearson correlation
    (M8). The tolerance is the half-width of the paper's CI. Reproduced when r is within tolerance and
    its 95% CI excludes 0; partially reproduced when r is within tolerance but the CI includes 0.
- id: fig5f-eye-components-not-with-experience
  statement: 60-110 Hz power in the eye components does not correlate with meditation experience.
  source: Results, Analysis of muscular and ocular artifactual activity, paragraph 5; Figure 5F
  quote: the activity of this cluster of artifactual ICs did not correlate with the meditation experience of
    the corresponding meditator participants (Pearson skipped r = -0.006, CI = [-0.29 0.30])
  statistics:
  - test: skipped Pearson correlation
    statistic: r = -0.006
    ci:
      level: 0.95
      low: -0.29
      high: 0.30
    n: meditators with a component in the cluster (39 by the counts given)
  depends_on:
  - fig5c-eye-components-no-group-difference
  criterion: A claim of absence. Median 60-110 Hz power of each meditator's eye component, combined condition,
    against log lifetime hours (Figure 5F axes), skipped Pearson correlation (M8). Reproduced when the
    95% CI includes 0; not reproduced when it does not.
- id: fig4d-gamma-correlates-with-experience
  statement: Across the three meditator groups, 60-110 Hz power over parieto-occipital electrodes in the
    combined condition correlates positively with the log of lifetime meditation hours.
  source: Results, Gamma activity correlation with meditation experience, paragraph 2; Figure 4D
  quote: A positive correlation was found between the length of experience of meditation (expressed in log of
    hours) and the 60–110 Hz gamma power over parieto-occipital electrodes for the combined meditation and
    IMW conditions (see Fig 4D , skipped Pearson’s r = 0.33, CI = [0.06 0.53])
  statistics:
  - test: skipped Pearson correlation
    statistic: r = 0.33
    ci:
      level: 0.95
      low: 0.06
      high: 0.53
    n: 48 meditators, less the bivariate outliers removed
  expected:
    quantity: skipped Pearson r
    value: 0.33
    tolerance: 0.2
  criterion: The 48 meditators of M1; median gamma power in the combined condition over parieto-occipital
    electrodes (M2 to M5, with the readings of M5); log lifetime hours; skipped Pearson correlation (M8).
    The tolerance is the shorter side of the paper's CI. Reproduced when r is within tolerance and its
    95% CI excludes 0; partially reproduced when r is within tolerance but the CI includes 0. The legend
    speaks of one outlier while the image shows two red dots; the number removed is reported.
- id: gamma-experience-imw-only
  statement: The correlation of parieto-occipital gamma power with meditation experience is also found in the
    mind wandering condition alone.
  source: Results, Gamma activity correlation with meditation experience, paragraph 3
  quote: a positive correlation between gamma power over parieto-occipital electrodes and meditation experience
    was also found in the instructed mind-wandering only condition (skipped Pearson’s r = 0.31, CI = [0.01
    0.55])
  statistics:
  - test: skipped Pearson correlation
    statistic: r = 0.31
    ci:
      level: 0.95
      low: 0.01
      high: 0.55
    n: 48 meditators, less the bivariate outliers removed
  expected:
    quantity: skipped Pearson r
    value: 0.31
    tolerance: 0.24
  criterion: As fig4d-gamma-correlates-with-experience, for IMW alone. The tolerance is the shorter side of
    the paper's CI. Reproduced when r is within tolerance and its 95% CI excludes 0; partially reproduced
    when r is within tolerance but the CI includes 0.
- id: gamma-experience-med-only-none
  statement: In the meditation condition alone, gamma power does not correlate significantly with meditation
    experience.
  source: Results, Gamma activity correlation with meditation experience, paragraph 3
  quote: we failed to find a correlation with meditation experience when using the 60–110 Hz gamma power during
    meditation only (skipped Pearson’s r = 0.15, CI = [-0.12 0.42])
  statistics:
  - test: skipped Pearson correlation
    statistic: r = 0.15
    ci:
      level: 0.95
      low: -0.12
      high: 0.42
    n: 48 meditators, less the bivariate outliers removed
  criterion: A claim of absence. As fig4d-gamma-correlates-with-experience, for MED alone. Reproduced when the
    95% CI of the skipped Pearson correlation (M8) includes 0; not reproduced when it does not. r is given
    either way.
- id: alpha-mixed-anova
  statement: 7-11 Hz power differs between groups, with no effect of condition and no interaction.
  source: Results, Alpha frequency band activity, paragraph 1
  quote: We found a significant effect of group (F(3,60) = 3, p = 0.02) but not of condition (F1,60) = 1.3, p =
    0.2) and no significant group by condition interaction (F3,60) = 1, p = 0.3)
  statistics:
  - about: group effect
    test: mixed design ANOVA
    statistic: F(3,60) = 3
    p: 0.02
    n: 64 subjects, 16 per group
  - about: condition effect
    test: mixed design ANOVA
    statistic: F(1,60) = 1.3
    p: 0.2
    n: 64 subjects
  - about: group by condition interaction
    test: mixed design ANOVA
    statistic: F(3,60) = 1
    p: 0.3
    n: 64 subjects
  criterion: M1 to M4; mixed design ANOVA as in M7 on each subject's 7-11 Hz power in MED and IMW. The text
    does not say over which electrodes or how the band is summarised; Figure 6B uses the median over all
    electrodes, which is taken here, with the two orders of averaging of M5 as readings. Reproduced when
    the group effect has p < 0.05 and condition and interaction do not; partially reproduced when the
    group effect holds and one of the others is also significant.
- id: fig6a-vipassana-alpha-meditation
  statement: During meditation the Vipassana group has higher 7-11 Hz power than the control, Isha Shoonya and
    Himalayan yoga groups, at all electrodes.
  source: Results, Alpha frequency band activity, paragraph 1; Figure 6A
  quote: during the meditation period the 7–11 Hz power in the Vipassana group was greater than in the control
    group ... the Isha shoonya group ... and the Himalayan yoga group ... These differences were significant
    at all electrode sites when comparing Vipassana to each of the other groups
  statistics:
  - about: VIP against CTR, MED
    test: non-paired permutation t-test
    p: 0.01
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  - about: VIP against ISY, MED
    test: non-paired permutation t-test
    p: 0.01
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  - about: VIP against HYT, MED
    test: non-paired permutation t-test
    p: 0.005
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  criterion: M1 to M4, MED only, 7-11 Hz; the unpaired test of M6 for VIP against each other group. Reproduced
    when in all three contrasts a cluster with higher power in VIP has p < 0.05 and covers all 64
    electrodes; partially reproduced when all three are significant but not at every electrode, or one or
    two are significant. Whether the paper's stricter levels (0.01, and 0.005 for HYT) are met is reported.
- id: fig6b-alpha-distribution
  statement: During meditation all but three Vipassana meditators have higher median 7-11 Hz power than most of
    the participants in the other groups.
  source: Results, Alpha frequency band activity, paragraph 1; Figure 6B
  quote: except for three participants, meditators in the Vipassana group had higher 7–11 Hz power than most of
    the participants in the other groups
  expected:
    quantity: Vipassana meditators whose alpha power is not above that of most other participants
    value: 3
    tolerance: 1
    unit: subjects
  criterion: Median 7-11 Hz power over all electrodes in MED (Figure 6B legend; M1 to M4, orders of averaging as
    in M5). Count the VIP subjects whose value does not exceed that of more than half of the participants in
    the other groups, which can be read as (a) the 48 others pooled or (b) each of the three groups.
    Reproduced when the count is 3, give or take 1 (10% of 3 is less than one subject, so one subject is the
    smallest usable tolerance).
- id: vipassana-alpha-mind-wandering
  statement: During mind wandering too the Vipassana group has higher 7-11 Hz power than each other group, mainly
    at frontal and central sites against controls and Isha Shoonya and at all sites against Himalayan yoga.
  source: Results, Alpha frequency band activity, paragraph 2
  quote: During the instructed mind-wandering period, we observed higher 7–11 Hz power in the Vipassana group
    compared to the control group ... mainly at frontal and fronto-central electrodes sites ... the Isha
    shoonya group ... over frontal and central electrodes sites ... and the Himalayan yoga group ... at all
    electrodes sites
  statistics:
  - about: VIP against CTR, ISY and HYT, each, IMW
    test: non-paired permutation t-test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based
    n: 16 subjects per group
  criterion: M1 to M4, IMW only, 7-11 Hz; the unpaired test of M6 for VIP against each other group. Reproduced
    when all three contrasts have a cluster with higher power in VIP at p < 0.05, including frontal (Fp, AF,
    F or FC) electrodes against CTR and ISY and all electrodes against HYT; partially reproduced when all
    three are significant with another extent, or one or two are significant.
- id: vipassana-alpha-no-state-effect
  statement: In the Vipassana group alpha power does not differ between meditation and mind wandering.
  source: Discussion, Alpha activity, paragraph 3
  quote: no significant differences were found between alpha amplitude during meditation and the control
    mind-wandering task in the Vipassana group
  criterion: A claim of absence, on the paired permutation t-test with cluster correction (M6) of 7-11 Hz power,
    MED against IMW, in the 16 VIP subjects (M1 to M4). Reproduced when no cluster has p < 0.05; not
    reproduced when one does.
- id: himalayan-lower-high-alpha
  statement: Himalayan yoga meditators show a state-related decrease of 10-11 Hz power during meditation.
  source: Discussion, Alpha activity, paragraph 3; Abstract
  quote: The observed state-related decrease in high alpha (10–11 Hz) power in the Himalayan yoga group
  criterion: The Results report no such test, and state that no group differs between meditation and mind
    wandering, so what the decrease is relative to is open. The readings are (a) MED against IMW within HYT,
    which is what "state-related" means elsewhere in the paper; (b) MED against breath focus within HYT; (c)
    HYT against the other groups during MED, which the abstract's wording allows ("lower 10-11 Hz activity in
    the Himalayan yoga group during meditation only"). 10-11 Hz power (M1 to M4) with the permutation tests
    of M6, paired for (a) and (b) and unpaired for (c). Reproduced when a cluster of lower power in HYT during
    meditation has p < 0.05, in (c) against each of the other groups.
E
python tools/claims_check.py claims/braboszcz-2017.yaml paper/10.1371-journal.pone.0170647.txt
grep -nE '—|\brather\b|M1 to M8' claims/braboszcz-2017.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/braboszcz-2017.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])
ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short; grep -oE '<surname>[^<]*' /tmp/claude-1001/p/j.xml | head -6
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i '33s/M1 to M8/M1 to M9/' claims/braboszcz-2017.yaml && python tools/claims_check.py claims/braboszcz-2017.yaml paper/10.1371-journal.pone.0170647.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/braboszcz-2017.yaml`. The quote checker reports 0 problems.

**Text read**
- I read the PubMed Central version of record (PMC5261734): main text, Methods, Tables 1 to 3 and figure legends. It lists no supplement, and no PDF was supplied.
- I checked Tables 1 and 2 against the JATS XML and viewed Figures 3 to 6 on the publisher's site.
- **Code:** the data availability statement is missing from the stored text. It points to Zenodo 57911, which holds two R scripts, for the ANOVAs and the boxplot, and I read both. I listed that record's file names but opened no data file. For ds003969 I read only the title, README and reference link.

**Counts**

| Claims | With quote | With statistics | With criterion | With expected values |
|---|---|---|---|---|
| 43 | 43 | 31 | 42 | 9 |

The one claim without a criterion, `table2-depth-ratings`, is settled by its expected values.

**Details the paper leaves open, with the readings named**
- **Which 64 subjects:** identified by the dataset or Zenodo; groups redrawn to the stated constraints; or all recorded subjects.
- **Preprocessing by eye:** the removed electrodes, removed components and changed thresholds are not listed, so any stand-in is an assumption. Removed electrodes may be interpolated or left missing.
- **Parieto-occipital electrodes:** those marked in all three Fig 4A maps (read off the image); all P, PO, O and Iz; or PO and O only.
- **Frontal electrodes:** Fp, AF and F, with or without FC.
- **Power measures:** the order of averaging, how MED and IMW are combined, and mean or median band power per electrode.
- **Cluster test:** 0.05 or 0.025 per tail.
- **Fig 3:** which groups are compared.
- **Gamma to low-frequency ratio:** the band (60-110 or 60-100 Hz), linear or dB, the electrodes, paired or unpaired (the paper's 15 degrees of freedom imply paired), and the Bonferroni count.
- **Artifact components:** the clustering threshold, the test and the band.
- **Questionnaires:** how relaxation and hindrance items are combined.
- **Himalayan yoga 10-11 Hz decrease:** what it is relative to. It appears only in the Abstract and Discussion, and the Results report no such test.

**Registry choices, not the paper's:** a few dividing lines are mine, because the paper gives no number. They are half of the electrode set for Fig 4A, more than half of the bins for Fig 3, and p from 0.05 to 0.10 for a trend. The Fig 4A line is flagged in its criterion; the other two are stated there but not marked as registry choices.

**Inconsistencies noted in the file**
- Table 2's column headings do not fit the text.
- The boxplot script and the Fig 4C legend name different conditions.
- Fig 4C and Fig 4D show different value ranges for the same measure.
- The ANOVA script's function is not the classical mixed ANOVA that the reported degrees of freedom imply. The Methods version decides, and the script's is a variant.

**Missing from the paper:** the subject list, the electrode lists, the preprocessing records, and the EEG, permutation and correlation code. None of these stopped a claim from being written.

## End of run

27 turns, 5 minutes, $1.75 at API prices, result: success.
