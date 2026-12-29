# kim-2010 · claims · run 52333087712

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rl -i "kim-2010\|sex-differences-hearing-loss" --include=* . --exclude-dir=.git | head
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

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
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc docs/protocol.md; grep -n '^#' docs/protocol.md; cat papers/datasets/kim-2010.yaml; cat papers/match/physionet-sex-differences-hearing-loss.yaml; grep -n -B3 -A12 "sex-differences-hearing" targets/physionet.json papers/manifest.yaml papers/keys.yaml
```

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

```
total 24
drwxr-xr-x  2 runner runner  4096 Dec 28 16:18 .
drwxr-xr-x 20 runner runner  4096 Dec 28 16:18 ..
-rw-r--r--  1 runner runner 13665 Dec 28 16:18 10.3342-ceo.2010.3.1.27.txt
  819  8295 50016 docs/protocol.md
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
[... 94 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 375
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
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/README* 2>/dev/null | head -60; cat transcripts/match/physionet-sex-differences-hearing-loss/paper-match.md | head -80; grep -A30 -n '"id": "sex-differences-hearing-loss"' targets/physionet.json | head -5; grep -il "ANCOVA" claims/*.yaml | head -5
```

````
# physionet-sex-differences-hearing-loss · paper-match · run 52329204979

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/physionet-sex-differences-hearing-loss.yaml; ls -la paper/ | head -30; grep -n -A60 -i "step 1\|^## 1" docs/pipeline.md | head -120; python - <<'E'
import json
d=json.load(open('targets/physionet.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'sex-differences-hearing-loss' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

[... 71 more lines not kept]
````

**Agent**

The stored text has only the captions of Tables 1 and 2, not their contents, and there is no PDF. I'll check whether the open access copy it came from (PMC2848315) has the tables.

**Agent calls Bash**

```bash
cd "$TMPDIR"; mkdir -p pmc; for u in "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2848315/fullTextXML" "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2848315"; do curl -sSL -m 60 -w '%{http_code} %{size_download}\n' -o pmc/$(echo $u|cut -c9-15).xml "$u"; done; ls -la pmc; python3 -I - pmc/*.xml <<'E'
import sys,re
for f in sys.argv[1:]:
    t=open(f,errors='replace').read()
    print(f,len(t),t.count('<table'))
    for m in re.findall(r'(?s)<(?:table-wrap|fig)\b.*?</(?:table-wrap|fig)>',t): print(m[:9000]); print('---')
E
```

**Agent calls Bash**

```bash
cd  grep -ln "table.*not in the\|tables are missing\|table bodies\|Table.*image" claims/*.yaml | head; head -45 claims/gado-2025.yaml
```

```
200 41624
200 38412
total 92
drwxr-xr-x 2 runner runner  4096 Dec 28 16:18 .
drwx------ 7 runner runner  4096 Dec 28 16:18 ..
-rw-r--r-- 1 runner runner 38412 Dec 28 16:18 eutils..xml
-rw-r--r-- 1 runner runner 41624 Dec 28 16:18 www.ebi.xml
pmc/eutils..xml 38404 3
<fig id="F1" position="float" orientation="portrait"><label>Fig. 1</label><caption><p>Flowchart for the exclusion of subjects. <sup>*</sup>Indicates that many male subjects were excluded because of a positive history of military service.</p></caption><graphic xmlns:xlink="http://www.w3.org/1999/xlink" position="float" orientation="portrait" xlink:href="ceo-3-27-g001.jpg"/></fig>
---
<fig id="F2" position="float" orientation="portrait"><label>Fig. 2</label><caption><p>The average pure-tone audiogram for different age groups by decade in men and women.</p></caption><graphic xmlns:xlink="http://www.w3.org/1999/xlink" position="float" orientation="portrait" xlink:href="ceo-3-27-g002.jpg"/></fig>
---
<fig id="F3" position="float" orientation="portrait"><label>Fig. 3</label><caption><p>Rate of change in pure-tone thresholds for men and women. The slope of the linear regression line was compared between men and women. Error bars are ± 1 SD. Statistical significance at <italic toggle="yes">P</italic>&lt;0.05 and <italic toggle="yes">P</italic>&lt;0.01 are indicated by <sup>*</sup> and <sup>**</sup>, respectively.</p></caption><graphic xmlns:xlink="http://www.w3.org/1999/xlink" position="float" orientation="portrait" xlink:href="ceo-3-27-g003.jpg"/></fig>
---
<table-wrap id="T1" position="float" orientation="portrait"><label>Table 1</label><caption><p>Summary of threshold (dB HL) data showing means and 95 % confidence intervals (CI) by age groups</p></caption><graphic xmlns:xlink="http://www.w3.org/1999/xlink" position="float" orientation="portrait" xlink:href="ceo-3-27-i001.jpg"/></table-wrap>
---
<table-wrap id="T2" position="float" orientation="portrait"><label>Table 2</label><caption><p>Sex and age effects: re
[... 13 more lines not kept]
```

```
claims/ammann-2025.yaml
claims/armstrong-2026.yaml
claims/bardsley-2018.yaml
claims/bayles-2018.yaml
claims/bayles-2019.yaml
claims/berg-2020.yaml
claims/calvigioni-2023.yaml
claims/capurro-2026.yaml
claims/curic-2024.yaml
claims/dana-2016.yaml
# Claims for Gado & Gamer (2025), "Studying the influence of single social interactions on
# approach and avoidance behavior: A multimodal investigation in immersive virtual reality",
# Behavior Research Methods, doi:10.3758/s13428-025-02627-0, tested on OSF:mc85y.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC12031922, open access JATS,
# flattened), main text with Methods, Results and figure legends, and the supplement
# (13428_2025_2627_MOESM1_ESM.pdf, Supplementary file 1, from the publisher's site; Supplementary
# Methods, Figures S1 to S11 legends, Tables S1 to S11; the text cites a Figure S12 for the
[... 35 more lines not kept]
```

**Agent**

The tables are images in the source. I'll get those published images and read them.

**Agent calls Bash**

```bash
cd "$TMPDIR/pmc"; b=https://cdn.ncbi.nlm.nih.gov/pmc/blobs/48c0/2848315
for p in 3575d488a3e0/ceo-3-27-i001 a48d198145f5/ceo-3-27-i002 f7e867b249ec/ceo-3-27-g003 71f6a2107d87/ceo-3-27-g002 e425cd03481f/ceo-3-27-g001; do curl -sSL -m 60 -w '%{http_code} %{size_download}\n' -o $(basename $p).jpg $b/$p.jpg; done; md5sum *.jpg; file *.jpg; pwd; python3 -c "import PIL;print(PIL.__version__)"
```

```
Exit code 1
200 169178
200 42034
200 36989
200 55007
200 46085
e425cd03481f5bce7872b6828285bb43  ceo-3-27-g001.jpg
71f6a2107d871d4ec0d792564833d306  ceo-3-27-g002.jpg
f7e867b249ec9a1e759b2ac832309322  ceo-3-27-g003.jpg
3575d488a3e0ebc8bd5550cc50a5c42c  ceo-3-27-i001.jpg
a48d198145f56e854921a671f79622ea  ceo-3-27-i002.jpg
ceo-3-27-g001.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 72x72, segment length 16, baseline, precision 8, 435x350, components 3
ceo-3-27-g002.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 72x72, segment length 16, baseline, precision 8, 657x232, components 3
ceo-3-27-g003.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 72x72, segment length 16, baseline, precision 8, 456x362, components 3
ceo-3-27-i001.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 72x72, segment length 16, baseline, precision 8, 661x794, components 3
ceo-3-27-i002.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 72x72, segment length 16, baseline, precision 8, 496x238, components 3
/tmp/claude-1001/pmc
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL;print(PIL.__version__)
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in calvigioni-2023 bayles-2018 capurro-2026; do head -60 claims/$f.yaml | grep -n -i -B2 -A4 "table.*image\|tables are missing\|table.*not in the"; done
```

```
6-# Text read. The version of record as served by PubMed Central (PMC13091574, JATS), full text with
7-# Results, legends and Methods, and the supplement (PDF, 26 pages, Supplementary Results, Figures S1 to
8:# S4, Tables S1 to S15). There is no PDF of the main article, so no main figure image was read (Figures
9-# 2 to 4 from their legends and the Results); Figure S2 was read as an image. The stored text has an
10-# empty reference list; references 46 to 48, 61 and 62 were read from the same article's XML at Europe PMC.
11-# Quotes whose source is the Supplementary Results come from the supplement PDF, which has no .txt under
12-# paper/. To check them, extract the PDF's text (PyMuPDF, get_text(sort=True)) and give it to
```

**Agent**

MD5 sums match the ones in the article's XML. Reading the images.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/ceo-3-27-i001.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/ceo-3-27-i002.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/ceo-3-27-g003.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/ceo-3-27-g002.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/ceo-3-27-g001.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -n -i "partial" docs/protocol.md; sed -n 60,110p claims/gado-2025.yaml; ls claims/johnson-2017.yaml && sed -n '/^schema_version/,/^claims/p' claims/johnson-2017.yaml
curl -sSL -m 60 -o "$TMPDIR/p.html" -w '%{http_code}\n' https://physionet.org/content/sex-differences-hearing-loss/1.0.0/; python3 -I - "$TMPDIR/p.html" <<'E'
import sys,re,html
t=open(sys.argv[1]).read();t=re.sub(r'(?s)<(script|style).*?</\1>','',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s*\n\s*','\n',t)
i=t.find('Abstract');j=t.find('Files\n',i+3000);print(t[i:i+9000])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  cat > "$TMPDIR/gen.py" <<'E'
import sys
F=["0.25","0.5","1","2","4","8"]
M={"0.25":"16.3 14.3 18.3 17.5 16.0 19.0 18.9 16.9 20.9 23.8 20.9 26.8","0.5":"12.3 10.7 13.9 14.1 12.7 15.5 15.0 13.2 16.7 19.1 16.0 22.3","1":"10.2 8.5 11.9 12.9 11.2 14.5 15.3 13.5 17.1 18.8 15.2 22.5","2":"6.4 4.4 8.4 11.1 9.7 12.5 14.3 12.0 16.6 22.7 18.2 27.2","4":"11.9 8.8 15.0 22.2 19.0 25.5 25.7 21.9 29.4 41.0 31.4 50.5","8":"14.8 11.2 18.3 25.4 22.1 28.7 31.7 27.2 36.1 57.9 49.0 66.8"}
W={"0.25":"13.9 12.4 15.4 15.8 15.0 16.5 17.4 16.7 18.1 19.5 18.5 20.6 22.7 20.7 24.6","0.5":"11.5 9.9 13.1 12.0 11.3 12.8 12.9 12.2 13.6 16.1 15.0 17.2 20.4 18.3 22.4","1":"8.5 7.1 9.9 10.1 9.4 10.7 10.6 9.9 11.2 14.9 13.8 16.0 21.4 19.4 23.3","2":"5.6 3.7 7.6 7.9 7.2 8.7 9.4 8.6 10.1 14.5 13.2 15.8 20.4 18.2 22.6","4":"5.7 3.8 7.5 9.6 8.7 10.6 12.1 11.2 13.1 19.2 17.6 20.7 29.4 26.6 32.2","8":"6.9 4.2 9.6 13.1 12.0 14.1 16.9 15.6 18.1 29.4 27.3 31.5 45.7 42.2 49.3"}
def tab(d,sex,dec):
    o=[]
    for f in F:
        v=list(map(float,d[f].split()))
        for i,a in enumerate(dec):
            m,l,h=v[3*i:3*i+3]
            assert abs((l+h)/2-m)<=0.11,(sex,f,a,m,l,h)
            o.append(f"  - quantity: {sex} aged {a}, mean threshold at {f} kHz (printed 95% CI {l} to {h})\n    value: {m}\n    tolerance: {max(m-l,h-m):.1f}\n    unit: dB HL")
    return "\n".join(o)
t=open(sys.argv[1]).read()
t=t.replace("@MEN@",tab(M,"men",["30-39","40-49","50-59","60-69"])).replace("@WOMEN@",tab(W,"women",["20-29","30-39","40-49","50-59","60-69"]))
open(sys.argv[2],"w").write(t)
E
cat > "$TMPDIR/t.yaml" <<'E'
# Claims for Kim, Lim, Hong et al. (2010), "Sex Differences in a Cross Sectional Study of Age-related
# Hearing Loss in Korean", Clinical and Experimental Otorhinolaryngology 3(1), 27,
# doi:10.3342/ceo.2010.3.1.27, tested on PhysioNet sex-differences-hearing-loss.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC2848315, open access JATS, flattened), main
# text with Methods, Results and legends. No supplement is mentioned in it, and no PDF was
# supplied. The stored text holds only the captions of Tables 1 and 2, because the JATS
# carries both tables as images. The reader fetched the images of Tables 1 and 2 and
# Figures 1 to 3 from PubMed Central's image server (names and MD5 sums as in Europe PMC's XML of
# the article) and read them by eye. Table numbers below therefore cannot be found by
# tools/claims_check.py in the stored text. The images are small (Table 1 is 661 by 794 pixels); every
# mean read from Table 1 lies at the middle of its confidence interval to within rounding.
#
# Code. The paper links no code and names no statistics software.
#
# Data the paper used. Clients of the Health Promotion Center, Daegu Fatima Hospital, Daegu, Korea,
# January 2004 to September 2005. 3,470 completed a hearing questionnaire (1,947 men, 1,523 women).
# Excluded were foreigners, repeated testers, incomplete questionnaires, a history of otorrhea,
# ototoxic drugs, head injury, noisy job or military service, and asymmetric hearing (more than 15 dB
# between ears at 0.5, 1 or 2 kHz). Kept were 1,116 subjects, 214 men and 902 women, aged 15 to
# 83, mean age 47.6 (men) and 46 (women) years. Subjects per decade from 10-19 to 80-89 (Table 1)
# are 3, 5, 41, 78, 57, 26, 4, 0 men and 2, 41, 242, 313, 193, 96, 13, 2 women. Measured variables are
# sex, age and the pulsed pure-tone threshold (dB HL, 5 dB steps) of each ear at 0.25, 0.5, 1, 2, 4
# and 8 kHz.
#
# The dataset, from its archive page only (no data file was opened). It describes a later, larger
# collection by the same protocol (910 men and 3,174 women, January 2004 to April 2010, ages 18 to
# 80), says that some of its data were used for this paper, and documents 14 columns (sex, age,
# six thresholds per ear) with no test date. The paper's sample may therefore not be separable.
#
# Methods common to the criteria, with their place in the paper:
# - Threshold. "The average threshold of both ears for each subject expressed in dB HL (hearing
#   level) at each of 6 frequencies was used for analyses" (Statistical methods, paragraph 1). The
#   Abstract says the slope was estimated "for each ear"; the Methods are followed, and
#   regressions on each ear are a variant.
# - Sample. All included subjects of each sex, every age (Subjects, paragraph 2).
# - Rate of change. The slope of a linear regression line of threshold on age, per sex and frequency
#   (Statistical methods, paragraph 4), in dB per year.
# - Sex and age effects. "One-way analysis of covariance (ANCOVA)" at each frequency, "with sex as a
#   grouping factor and age as a covariate" (Statistical methods, paragraph 3; Results, Sex and age
#   effects). The Results call it an ANCOVA "of the rate of change in pure-tone thresholds", but a
#   subject has one threshold and no rate, and the aim given is "sex differences after adjusting for
#   age effects", so the dependent variable is the threshold. No sex by age term is mentioned.
#   Table 2 heads its values "Correlation coefficient (r)", but they run from -6.654 to 1.093, so
#   they cannot be correlations; they are read as the model's coefficients, dB for sex (men = 1,
#   women = 2, so negative means lower thresholds in women) and dB per year for age.
# - Significance. The only levels printed are P<0.05 and P<0.01 (Figure 3 legend) and P<0.001 (Table 2
#   footnote, Results). Sidedness and any correction for multiple comparisons are not mentioned;
#   tests are taken as two-sided and uncorrected, which is standard when nothing is said.
#
# Table 1 has a printing error in the men's columns. At 1 and 8 kHz their means and intervals
# stand one row too high. The 80-89 rows at 0.5 and 4 kHz, with no men, carry means (6.7 and 3.3) that
# belong to the 10-19 rows at 1 and 8 kHz, and the 70-79 rows at 1 and 8 kHz are blank though they have
# 4 men. Figure 2A plots the values moved down one row (at 8 kHz about 6, 15, 25, 32 and 58 dB HL for
# 20-29 to 60-69). The claims use the corrected rows.
#
# Grades. Where a criterion counts frequencies or cells to tell reproduced from partially reproduced,
# the counting rule is the reader's, fixed before any analysis; the paper has no such rule.
schema_version: 2
paper: doi:10.3342/ceo.2010.3.1.27
claims:
- id: threshold-age-correlation
  statement: Hearing threshold correlates with age at every tested frequency (0.25 to 8 kHz) in men
    and in women, with thresholds higher at older ages.
  source: Results, Sex and frequency effects on rate of threshold change, paragraph 1
  quote: There was a significant correlation between age and hearing threshold for each frequency in
    men and women ( P <0.001)
  statistics:
  - about: age against hearing threshold, each frequency, men and women separately
    test: correlation (type not named)
    p: 0.001
    p_relation: "<"
    n: 214 men and 902 women
  criterion: Per sex and frequency, the correlation across subjects between age and the two-ear average
    threshold (Statistical methods, paragraph 1). The paper does not name the coefficient. The
    readings are (a) Pearson, which goes with the linear regression reported in the same
    paragraph, and (b) Spearman. Reproduced when all 12 correlations are positive with p < 0.001,
    the paper's level; partially reproduced when 6 to 11 are; not reproduced below 6.
- id: fig2-thresholds-rise-by-decade
  statement: Average hearing thresholds rise with age, decade by decade, in both men and women at all
    six frequencies.
  source: Results, Sex- and age-specific reference levels for hearing thresholds, paragraph 1; Figure 2
  quote: Average hearing thresholds increased with age in both men and women for all of the tested
    frequencies
  criterion: Mean of the two-ear average threshold (Statistical methods, paragraph 1) per sex,
    frequency and decade of age, for the decades Figure 2 draws, 20-29 to 60-69 in men and 20-29 to
    70-79 in women. Reproduced when, for all 12 combinations of sex and frequency, the mean of each
    decade is higher than that of the decade before, as in the paper's Figure 2 and Table 1.
    Partially reproduced when some step does not rise but the oldest decade drawn is higher than the
    youngest in all 12. Not reproduced otherwise. Decades the figure leaves out (10-19, 80-89, and
    70-79 in men) hold 0 to 4 subjects each in the paper and are not judged.
- id: table1-men-reference-levels
  statement: Reference mean thresholds for men aged 30 to 69, by decade and frequency, run from 6.4 dB
    HL (30-39, 2 kHz) to 57.9 dB HL (60-69, 8 kHz).
  source: Table 1, men; Results, Sex- and age-specific reference levels for hearing thresholds,
    paragraph 1
  inferred: Numbers from Table 1, read from its image. No sentence states them; the Results only say
    that means and 95% confidence intervals are summarized in Table 1. The 1 and 8 kHz rows are moved
    down one row to correct a printing error (see the opening comment).
  expected:
@MEN@
  criterion: Mean of the two-ear average threshold (Statistical methods, paragraph 1) of the men in
    each decade of age. Each tolerance is the half-width of the printed 95% confidence interval.
    Reproduced when all 24 means are within tolerance; partially reproduced when 12 to 23 are; not
    reproduced below 12. The other decades have no interval in Table 1 (3 to 5 men each) and are not
    judged. For 1 and 8 kHz the values are the corrected rows, which Figure 2A supports; the
    comparison with the rows as printed is shown as a variant and does not decide the outcome.
- id: table1-women-reference-levels
  statement: Reference mean thresholds for women aged 20 to 69, by decade and frequency, run from 5.6
    dB HL (20-29, 2 kHz) to 45.7 dB HL (60-69, 8 kHz).
  source: Table 1, women; Results, Sex- and age-specific reference levels for hearing thresholds,
    paragraph 1
  inferred: Numbers from Table 1, read from its image. No sentence states them; the Results only say
    that means and 95% confidence intervals are summarized in Table 1.
  expected:
@WOMEN@
  criterion: Mean of the two-ear average threshold (Statistical methods, paragraph 1) of the women in
    each decade of age. Each tolerance is the half-width of the printed 95% confidence interval.
    Reproduced when all 30 means are within tolerance; partially reproduced when 15 to 29 are; not
    reproduced below 15. The other decades have no interval in Table 1 (2 to 13 women each) and are
    not judged.
- id: table2-sex-effect-high-frequencies
  statement: After adjusting for age, sex has a significant effect on hearing threshold at 4 and 8 kHz,
    where women hear better than men (sex coefficients -6.654 and -4.903 dB, men = 1, women = 2).
  source: Results, Sex and age effects on hearing threshold, paragraph 1; Table 2
  quote: the sex effect (state the actual effect) was significant at 4 and 8 kHz
  statistics:
  - about: sex effect at 4 kHz
    test: one-way ANCOVA, sex as grouping factor, age as covariate
    statistic: coefficient = -6.654
    p: 0.001
    p_relation: "<"
    n: 214 men and 902 women
  - about: sex effect at 8 kHz
    test: one-way ANCOVA, sex as grouping factor, age as covariate
    statistic: coefficient = -4.903
    p: 0.001
    p_relation: "<"
    n: 214 men and 902 women
  expected:
  - quantity: sex coefficient at 4 kHz (women minus men, adjusted for age)
    value: -6.654
    tolerance: 0.6654
    unit: dB
  - quantity: sex coefficient at 8 kHz (women minus men, adjusted for age)
    value: -4.903
    tolerance: 0.4903
    unit: dB
  criterion: Per frequency, a linear model of the two-ear average threshold on sex and age with no
    interaction (Statistical methods, paragraphs 1 and 3; Table 2). Reproduced when, at both 4 and 8
    kHz, the sex coefficient is negative with p < 0.001 (Table 2 footnote) and within 10% of the
    printed value. Partially reproduced when it is negative and significant at p < 0.05 at one or
    both frequencies but the rest does not hold. Not reproduced otherwise. That the printed values
    are coefficients of this model is a reading of Table 2, whose heading calls them correlations
    (see the opening comment).
- id: table2-no-sex-effect-low-frequencies
  statement: After adjusting for age, sex has no significant effect on hearing threshold at 0.25, 0.5, 1
    and 2 kHz.
  source: Table 2; Results, Sex and age effects on hearing threshold, paragraph 1
  inferred: Table 2, read from its image, prints "Not significant" for the sex effect at these four
    frequencies. The Results only say that the effect was significant at 4 and 8 kHz.
  criterion: A claim of absence, judged on the paper's test, the ANCOVA of
    table2-sex-effect-high-frequencies, at each of the four frequencies. Reproduced when the sex effect
    is not significant at any of them, partially reproduced when it is significant at one or two, not
    reproduced when at three or four. The paper does not state the level below which Table 2 calls an
    effect significant. The readings are (a) p < 0.05, the largest level the paper uses (Figure 3
    legend), and (b) p < 0.001, the only level in Table 2. The coefficient and its 95% confidence
    interval are given at each frequency either way, because a sample larger than the paper's can
    find smaller effects.
- id: table2-age-effect-all-frequencies
  statement: With sex in the model, age has a significant effect on hearing threshold at all six
    frequencies, growing from 0.246 dB per year at 0.25 kHz to 1.093 dB per year at 8 kHz.
  source: Results, Sex and age effects on hearing threshold, paragraph 1; Table 2
  quote: the age effect (state the age effect) was significant at all the tested frequencies
  statistics:
  - about: age effect, each of the six frequencies
    test: one-way ANCOVA, sex as grouping factor, age as covariate
    p: 0.001
    p_relation: "<"
    n: 214 men and 902 women
  expected:
  - quantity: age coefficient at 0.25 kHz
    value: 0.246
    tolerance: 0.0246
    unit: dB/year
  - quantity: age coefficient at 0.5 kHz
    value: 0.269
    tolerance: 0.0269
    unit: dB/year
  - quantity: age coefficient at 1 kHz
    value: 0.350
    tolerance: 0.035
    unit: dB/year
  - quantity: age coefficient at 2 kHz
    value: 0.442
    tolerance: 0.0442
    unit: dB/year
  - quantity: age coefficient at 4 kHz
    value: 0.681
    tolerance: 0.0681
    unit: dB/year
  - quantity: age coefficient at 8 kHz
    value: 1.093
    tolerance: 0.1093
    unit: dB/year
  criterion: The age coefficient of the ANCOVA of table2-sex-effect-high-frequencies, per frequency.
    Reproduced when all six are positive with p < 0.001 (Table 2 footnote) and within 10% of the
    printed values. Partially reproduced when all six are positive with p < 0.001 but one or more is
    outside its tolerance. Not reproduced otherwise.
- id: fig3-rates-of-change
  statement: Thresholds rise by 0.28 dB per year at 0.25 kHz and 1.27 dB per year at 8 kHz in men, and by
    0.24 and 1.05 dB per year in women.
  source: Results, Sex and frequency effects on rate of threshold change, paragraph 2; Figure 3
  quote: The rate of change ranged from increases of 0.28 dB per year at 0.25 kHz to 1.27 dB per year
    at 8 kHz in men and from 0.24 dB per year at 0.25 kHz to 1.05 dB per year at 8 kHz in women
  expected:
  - quantity: men, slope of threshold on age at 0.25 kHz
    value: 0.28
    tolerance: 0.028
    unit: dB/year
  - quantity: men, slope of threshold on age at 8 kHz
    value: 1.27
    tolerance: 0.127
    unit: dB/year
  - quantity: women, slope of threshold on age at 0.25 kHz
    value: 0.24
    tolerance: 0.024
    unit: dB/year
  - quantity: women, slope of threshold on age at 8 kHz
    value: 1.05
    tolerance: 0.105
    unit: dB/year
  criterion: The slope of a linear regression of the two-ear average threshold on age, separately in men
    and women (Statistical methods, paragraphs 1 and 4). Reproduced when all four slopes are within
    tolerance; partially reproduced when all four are positive and one to three are within tolerance;
    not reproduced otherwise. The slopes at the other four frequencies are shown beside Figure 3, which
    is the only place the paper gives them.
- id: fig3-faster-change-at-high-frequencies
  statement: The rate of threshold change with age is greater at the higher frequencies.
  source: Discussion, paragraph 1; Figure 3
  quote: this cross-sectional study revealed greater rates of threshold change in the higher
    frequencies
  criterion: From the regression slopes of fig3-rates-of-change, at all six frequencies. "Higher
    frequencies" is read as 4 and 8 kHz, the ones the same sentence goes on to call "above 2 kHz".
    Reproduced when, in each sex, the slopes at 4 and at 8 kHz are both greater than the slope at every
    frequency from 0.25 to 2 kHz; partially reproduced when that holds in one sex only; not reproduced
    otherwise. The paper reports no test of this comparison. Whether the slope rises at every step from
    0.25 to 8 kHz is reported as a variant and not judged, because in Figure 3 the men's slope is
    slightly lower at 0.5 than at 0.25 kHz.
- id: fig3-men-faster-high-frequencies
  statement: Men have a significantly greater rate of threshold change with age than women at 4 and 8
    kHz.
  source: Results, Sex and frequency effects on rate of threshold change, paragraph 2; Figure 3
  quote: Men had a significantly greater rate of change at 4 and 8 kHz than women
  statistics:
  - about: slope, men against women, 4 kHz (two asterisks in Figure 3)
    test: comparison of linear regression slopes (test not named)
    p: 0.01
    p_relation: "<"
    n: 214 men and 902 women
  - about: slope, men against women, 8 kHz (one asterisk in Figure 3)
    test: comparison of linear regression slopes (test not named)
    p: 0.05
    p_relation: "<"
    n: 214 men and 902 women
  criterion: The slopes of fig3-rates-of-change compared between men and women at 4 and at 8 kHz. The
    paper says only that "slope differences between men and women were also evaluated" (Statistical
    methods, paragraph 4) and that "the slope of the linear regression line was compared between men
    and women" (Figure 3 legend). The readings of the test are (a) the sex by age interaction in one
    linear model of threshold on sex, age and their product, which pools the residual variance, and (b)
    the difference of the two separately fitted slopes over the square root of the sum of their squared
    standard errors. Reproduced when the men's slope is greater with p < 0.05 (Figure 3 legend) at both
    frequencies; partially reproduced when at one only; not reproduced otherwise. Whether p < 0.01 at 4
    kHz is reported.
- id: fig3-no-slope-difference-low-frequencies
  statement: The rate of threshold change with age does not differ significantly between men and women
    at 0.25, 0.5, 1 and 2 kHz.
  source: Figure 3; Results, Sex and frequency effects on rate of threshold change, paragraph 2
  inferred: Figure 3 marks a significant difference only at 4 and 8 kHz, and the Results name only those
    two frequencies. No sentence states that the other four did not differ.
  criterion: A claim of absence, judged on the slope comparison of fig3-men-faster-high-frequencies, with
    the same two readings of the unnamed test, at p < 0.05, the lowest bar Figure 3 marks. Reproduced when
    no difference is significant at any of the four frequencies, partially reproduced when one or two
    are, not reproduced when three or four are. The slope difference and its 95% confidence interval
    are given at each frequency either way, because a sample larger than the paper's can find smaller
    differences.
E
grep -n -A12 '<contrib ' $TMPDIR/pmc/www.ebi.xml | grep -o '<surname>[^<]*' ; grep -o '<fpage>[^/]*/fpage><lpage>[^<]*' $TMPDIR/pmc/www.ebi.xml | head -1
python3 $TMPDIR/gen.py $TMPDIR/t.yaml claims/kim-2010.yaml && python tools/claims_check.py claims/kim-2010.yaml paper/*.txt; grep -c "—\|rather" claims/kim-2010.yaml; git status --short; sed -n 515,526p docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent**

The check passes, but I typed the author list in the header from memory, so I'm correcting it from the article's XML. I'm also adding the dependencies between the slope claims.

**Agent calls Bash**

```bash
cd  python3 -I - "$TMPDIR/pmc/www.ebi.xml" <<'E'
import re,sys
t=open(sys.argv[1]).read();f=t[:t.find('<body')]
print(re.findall(r'<contrib .*?<surname>(.*?)</surname>\s*<given-names[^>]*>(.*?)<',f,re.S), re.findall(r'<volume>.*?</lpage>',f,re.S)[:1])
E
python3 - <<'E'
p='claims/kim-2010.yaml';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("Claims for Kim, Lim, Hong et al. (2010)","Claims for Kim et al. (2010)")
r("the lowest bar Figure 3 marks","the least strict level in the Figure 3\n    legend")
d="  depends_on:\n  - %s\n"
for i,dep in [("fig3-faster-change-at-high-frequencies","fig3-rates-of-change"),("fig3-men-faster-high-frequencies","fig3-rates-of-change"),("fig3-no-slope-difference-low-frequencies","fig3-rates-of-change")]:
    k=t.index("- id: "+i); c=t.index("  criterion:",k); t=t[:c]+d%dep+t[c:]
open(p,'w').write(t)
import yaml
for c in yaml.safe_load(t)['claims']: print(c['id'],len(c.get('expected',[])),'crit' if 'criterion' in c else '-', 'stat' if 'statistics' in c else '-','q' if 'quote' in c else 'inf')
E
python tools/claims_check.py claims/kim-2010.yaml paper/*.txt; head -12 claims/kim-2010.yaml; sed -n '/table1-men/,/table1-women/p' claims/kim-2010.yaml | head -30; awk 'length>112' claims/kim-2010.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/kim-2010.yaml` with 11 claims. It passes `tools/claims_check.py` with 0 problems. I did not commit it or open any data file.

**Text read**
- I read the PubMed Central version of the article (PMC2848315): main text, Methods, Results and legends. It mentions no supplement and links no code, and no PDF was supplied.
- **Tables 1 and 2 are missing from the stored text**, which has only their captions because the source carries both as images. I downloaded those images and Figures 1 to 3 from PubMed Central's image server. Their MD5 sums match the article's XML at Europe PMC.
- I read the table numbers by eye from small images, so the checker cannot confirm them. The second reader should check them against the images, and storing the images or a PDF under `paper/` would help.

**Claims**

| | Number of claims |
|---|---|
| With a quote | 7 |
| Marked `inferred` | 4 |
| With statistics | 4 (6 p-values) |
| With expected values | 5 (66 values, 54 of them Table 1 means) |
| With a criterion | 11 |

**Problems in the paper**
- **Table 1, men, 1 and 8 kHz:** the values are printed one row too high, so decades with no men carry means. Figure 2A supports moving them down one row, and the claims use the corrected rows. The rows as printed are a variant.
- **Table 2:** the heading says "Correlation coefficient (r)", but the values run from -6.654 to 1.093. I read them as model coefficients.
- **Ears:** the Abstract says "each ear", while the Methods average both ears. I followed the Methods; each ear alone is a variant.

**Details the paper leaves open**
- **Correlation type:** Pearson or Spearman.
- **Test comparing men's and women's slopes:** a sex by age interaction, or the slope difference over its combined separate standard errors.
- **Level behind "Not significant" in Table 2:** p < 0.05 or p < 0.001.
- **"Higher frequencies":** read as 4 and 8 kHz, from the same sentence's "above 2 kHz".
- **Sidedness and multiple-comparison correction:** not mentioned, so taken as two-sided and uncorrected.

The rules separating reproduced from partially reproduced are mine, and the file's opening comment says so for the counting rules.

**For the author run:** the archive page describes a larger collection (910 men and 3,174 women, to April 2010) with no test date column. The paper's 214 men and 902 women may not be separable from it. The larger sample could also make small differences significant in the two claims of no difference, so those criteria ask for effect sizes and confidence intervals as well.

## End of run

20 turns, 3 minutes, $1.08 at API prices, result: success.
