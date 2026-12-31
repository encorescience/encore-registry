# tso-2018 · claims · run 52833578096

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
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
ls -la paper claims tools; wc paper/*.txt; cat tools/claims_check.py; wc claims/fouke-2025.yaml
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
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 214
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
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls tools; wc tools/claims_check.py; ls claims | grep -i tso
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "paper/10.1371-journal.pone.0196503.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/x"; cd "$TMPDIR/x" && unzip -qo "$OLDPWD"/paper/*.docx && python3 -I -c "
import re,html
s=open('word/document.xml',encoding='utf8').read()
s=re.sub(r'</w:tc>',' | ',s);s=re.sub(r'</w:p>|</w:tr>','\n',s)
print(html.unescape(re.sub(r'<[^>]+>','',s)))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls papers | head; ls papers/datasets | grep -i tso; cat papers/datasets/tso-2018.yaml; grep -rn -A12 "ds001339" papers/*.yaml targets* 2>/dev/null | cut -c1-600 | head -60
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
[... 383 more lines not kept]
```

**Agent**

The text gives no code link, and Table 2 is garbled around the left amygdala row. There's no PDF, so I'll check the published article for that table, Fig 3 and the availability statement.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/p"; cd "$TMPDIR/p"
curl -sSL -m 60 -o a.xml "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0196503&type=manuscript"; ls -la a.xml; head -c 300 a.xml; echo
curl -sSL -m 60 -o e.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5933734/fullTextXML"; ls -la e.xml; head -c 200 e.xml; echo
curl -sSL -m 60 -o g3.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0196503.g003"; ls -la g3.png; file g3.png
```

**Agent calls Bash**

```bash
head -c 5000 claims/watson-2016.yaml; grep -lE "neurosynth|NeuroSynth" claims/*.yaml | head; grep -ln "SPM" claims/*.yaml | head -5
```

Result: the fetched text is not kept.

```
# Claims for Watson, Levenstein, Greene, Gelinas & Buzsaki (2016), Neuron 90, 839-852, "Network
# homeostasis and state dynamics of neocortical sleep", doi:10.1016/j.neuron.2016.03.036, tested on
# DANDI:000041 and CRCNS:fcx-1.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-15,
# protocol as stated in docs/protocol.md (Reader). It replaces the two per-dataset files
# claims/watson-2016/000041.yaml and claims/watson-2016/crcns-fcx-1.yaml; ids are reused where the
# finding is the same (see "Ids" below).
#
# Text read: the accepted author manuscript in PubMed Central (PMC4873379, NIHMS776601), in
# paper/10.1016-j.neuron.2016.03.036.txt: Introduction, Results, Discussion, Experimental Procedures,
# the legends of Figures 1 to 6 and the Highlights; with supplement 1 (NIHMS776601-supplement-1:
# Table S1, the legends of Figures S1 to S5, the Supplemental Experimental Procedures, and the figure
# pages as extracted text) and supplement 2 (artwork of Figure 1 only, as extracted text). The version
# of record was not read. There is no PDF of the main paper, so values printed only inside Figures 2
# to 5 (the per-sextile R and p of Fig. 3B and 4A-B iv, the n of each triplet class and the asterisks
# of Fig. 5B, the significance marks of Fig. 2F) were not read; claims on those figures rest on the
# Results and legends. Page 7 of the supplement PDF (Figure S5) was rendered to read its panel titles
# and printed R and p, which the text extraction separates from their panels.
#
# Code. The paper links no analysis code. Its methods name MATLAB, KlustaKwik, Klusters, the
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/p"; python3 -I - <<'E'
import re
s=open('a.xml',encoding='utf8').read()
i=s.find('Data Availability'); print(s[i-200:i+900]); 
for m in re.finditer(r'(?i)github|osf\.io|openneuro|openfmri|figshare|script|\bcode\b',s): print(m.start(), s[max(0,m.start()-100):m.end()+100].replace('\n',' '))
t=[m.group(0) for m in re.finditer(r'<table-wrap .*?</table-wrap>',s,re.S)]
for x in t:
  x=re.sub(r'</t[dh]>',' | ',x); x=re.sub(r'</tr>','\n',x); print(re.sub(r'<[^>]+>','',x)); print('====')
i=s.find('Beta estimates of the social'); print(re.sub('<[^>]+>','',s[i:i+1500]))
E
```

```
y.</funding-statement>
</funding-group>
<counts>
<fig-count count="3"/>
<table-count count="2"/>
<page-count count="13"/>
</counts>
<custom-meta-group>
<custom-meta id="data-availability">
<meta-name>Data Availability</meta-name>
<meta-value>Data of the NeuroSynth meta-analysis can be found at <ext-link ext-link-type="uri" xlink:href="http://neurosynth.org/analyses/terms/social/" xlink:type="simple">http://neurosynth.org/analyses/terms/social/</ext-link>. Data of the independent study is available from <ext-link ext-link-type="uri" xlink:href="https://openneuro.org/datasets/ds001339/versions/00001" xlink:type="simple">https://openneuro.org/datasets/ds001339/versions/00001</ext-link> (DOI: <ext-link ext-link-type="uri" xlink:href="https://doi.org/10.5281/zenodo.1210217" xlink:type="simple">10.5281/zenodo.1210217</ext-link>).</meta-value>
</custom-meta>
</custom-meta-group>
</article-meta>
</front>
<body>
<sec id="sec001" sec-type="intro">
<title>Introduction</title>
<p>Social cognition—the cognitive processes involved in processing information about self, other people, interpersonal r
16850 . Data of the independent study is available from <ext-link ext-link-type="uri" xlink:href="https://openneuro.org/datasets/ds001339/versions/00001" xlink:type="simple">https://openneuro.org/datasets/ds001339/v
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR/p/g3.png; curl -sSL -m 60 -o $TMPDIR/p/g1.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0196503.g001"; curl -sSL -m 60 -o $TMPDIR/p/g2.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0196503.g002"; file $TMPDIR/p/*.png
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g3.png"
}
```

Result: no output.

## Prompt

[Image: original 2220x1611, displayed at 2000x1451. Multiply coordinates by 1.11 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g1.png"
}
```

Result: no output.

**Message**

[Image: original 1622x2352, displayed at 1379x2000. Multiply coordinates by 1.18 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g2.png"
}
```

Result: no output.

**Agent**

The figures print the Bayes factors, and the published Table 2 itself lacks the left amygdala row label. Next I'll get the cited references for the cluster-level and Bayesian methods.

**Agent calls Bash**

```bash
cd "$TMPDIR/p"; python3 -I -c "
import re
s=open('a.xml',encoding='utf8').read()
for n in (24,26,30,31,32):
  m=re.search(r'<ref id=\"pone.0196503.ref0%d\">.*?</ref>'%n,s,re.S); print(n,re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',m.group(0))))"
```

```
24  24 Yarkoni T , Poldrack RA , Nichols TE , Van Essen DC , Wager TD . Large-scale automated synthesis of human functional neuroimaging data . Nat Methods . 2011 ; 8 ( 8 ): 665 – 70 . doi: 10.1038/nmeth.1635 21706013 
26  26 Taylor SF , Welsh RC , Chen AC , Velander AJ , Liberzon I . Medial frontal hyperactivity in reality distortion . Biol Psychiatry . 2007 ; 61 ( 10 ): 1171 – 8 . doi: 10.1016/j.biopsych.2006.11.029 17434455 
30  30 Worsley KJ , Friston KJ . Analysis of fMRI Time-Series Revisited—Again . Neuroimage . 1995 Sep ; 2 ( 3 ): 173 – 81 . doi: 10.1006/nimg.1995.1023 9343600 
31  31 Morey RD, Rouder JN. BayesFactor: Computation of Bayes Factors for Common Designs. R package version 0.9.12–2. [Internet]. 2015. 
32  32 Jeffreys H . Theory of probability . Oxford : Oxford University Press, Clarendon Press ; 1961 .
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "claims/tso-2018.yaml",
 "content": "# Claims for Tso, Rutherford, Fang, Angstadt & Taylor (2018), PLOS ONE 13(5), e0196503, \"The 'social\n# brain' is highly sensitive to the mere presence of social information: An automated meta-analysis\n# and an independent study\", doi:10.1371/journal.pone.0196503, tested on OPENNEURO:ds001339.\n# Written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"), 2026-12-30,\n# protocol as stated in docs/protocol.md (Reader).\n#\n# Text read: the version of record as served by PubMed Central (PMC5933734), full text including the\n# Methods, both tables and all legends, in paper/10.1371-journal.pone.0196503.txt, and the only\n# supplement, S1 Table (the IAPS image numbers per condition). There is no PDF under paper/ and the\n# text garbles Table 2 and leaves out the figures and the data availability statement, so these were\n# read from the publisher's copy of the same article (journals.plos.org, article XML and the images of\n# Figures 1 to 3). Bayes factors in Figure 3 are printed numbers in that image.\n#\n# Code. The paper links no analysis code. It names SPM8, SPM12, FSL (mcflirt) and the anovaBF command\n# of the R package BayesFactor. Every method below is from the text, a legend or a table, or is named\n# as open. The data availability statement gives the dataset (openneuro ds001339 version 00001,\n# doi:10.5281/zenodo.1210217) and the NeuroSynth page of the term \"social\".\n#\n# Data the paper used, as it reports them (Materials and methods). Fifteen healthy participants, one\n# lost to archival errors, so 14 (4 female), 23 to 50 years (mean 38.6, SD 10.1). Appraisal task with\n# 120 IAPS images, 60 social and 60 non-social, each with 20 negative, 20 neutral and 20 positive\n# images (listed in S1 Table), and 4 kinds of blank (BL) image. Blocks of 20 s, 4 images of 5 s each;\n# 30 IAPS blocks in 5 runs (6 per run), alternating with BL blocks; a button press when a judgment was\n# formed. After scanning, valence and arousal ratings of every IAPS image on 7-point scales. GE 3T\n# Signa, reverse spiral, TR 2000 ms, TE 30 ms, 40 slices of 3 mm, 120 volumes per run after 4 discarded\n# volumes; T1-weighted overlay and 3D SPGR. The dataset is titled \"SocialBrain\" on the archive, with\n# 14 subjects and MRI data.\n#\n# Outside data. The NeuroSynth map of the term \"social\" (http://neurosynth.org/analyses/terms/social/)\n# defines the ROIs of Figure 3 and one side of the overlap of Figure 2. The paper gives no version of\n# the database or map; it gives the number of studies, 1,000, which identifies the release to look for.\n#\n# Shared method details, used by the criteria below.\n# M1. Preprocessing (fMRI acquisition and processing, paragraph 2). SPM8 and FSL; slice timing by sinc\n#   interpolation; realignment to the 10th volume of each scan (mcflirt); runs with movement over 1\n#   voxel or 2 degrees within a scan discarded (the paper lost 1 run of 1 subject); coregistration to\n#   the high resolution T1; normalization to MNI152 with 3 mm isotropic voxels; 6 mm isotropic Gaussian\n#   smoothing. Open, because the paper says only \"spatially normalized to the MNI152 brain\", is the\n#   normalization algorithm. Readings (a) the SPM8 normalization of the T1 applied to the functional\n#   volumes; (b) the FSL registration of the T1 to MNI152 applied to them. Both packages are named.\n#   The reference slice is also open; use a standard choice and say so. Whether movement is measured\n#   against the reference volume or between volumes is open; the reading that discards 1 run of 1\n#   subject, as reported, is the paper's.\n# M2. First level (Statistical analyses, paragraph 1). SPM12; 128 s high pass filter; 2 regressors\n#   (social, non-social) convolved with the canonical hemodynamic response; 24 motion regressors (6\n#   parameters, their first derivatives, and the quadratic terms of both); BL blocks as implicit\n#   baseline. The regressors are the 20 s blocks of the design (Appraisal task, paragraph 1). Serial\n#   correlations and run constants are not mentioned; the SPM12 defaults are the standard choice.\n# M3. Second level, whole brain (Statistical analyses, paragraph 3). The t map of the social minus\n#   non-social contrast over the 14 participants. The paper does not name the design; a one-sample t\n#   test on the contrast images and a paired t test on the two condition images are the same test.\n#   Clusters are formed at voxel p < .005 uncorrected and kept at FDR-corrected cluster p < .05 from\n#   Gaussian random field theory, in the social > non-social direction, which is the one Table 2\n#   reports. Clusters are those of SPM12 (its default connectivity, as SPM12 is the named software).\n# M4. NeuroSynth ROIs (Automated meta-analysis). The reverse inference map of \"social\", FDR-corrected\n#   p < 0.01; the clusters of at least 100 voxels at 2 mm (11 of them), downsampled to 3 mm. Open are\n#   the connectivity that defines a cluster, with readings 6, 18 or 26 neighbours, of which the one\n#   that gives 135 clusters and 11 of at least 100 voxels is the paper's; and the interpolation of the\n#   downsampling, with readings (a) nearest neighbour and (b) linear interpolation of the z map with\n#   the threshold kept, of which the one closer to the cluster sizes of Table 1 is the better\n#   supported. If the map with 1,000 studies cannot be had, a later map of the same term is a\n#   substitute, and an outcome that uses it rests on an assumption.\n# M5. ROI values (Statistical analyses, paragraph 4). Each ROI mask is applied to the first-level\n#   social (vs. baseline) and non-social (vs. baseline) contrasts, and \"the first eigenvector of beta\n#   estimates\" is extracted. The paper does not say over which images the eigenvector is taken.\n#   Readings (a) the 28 images of both conditions together, giving one value per participant and\n#   condition; (b) the 14 images of each condition separately. The SPM12 eigenvariate (its sign and\n#   scale convention) is the standard choice. The plain ROI mean is shown as a variant.\n# M6. Bayes factors (Statistical analyses, paragraph 4). anovaBF of the R package BayesFactor, a model\n#   with Socialness as fixed factor against a null model, with subject as a random factor in both. The\n#   prior scales are not given; the defaults of anovaBF are the standard choice. The random seed is\n#   not given and is also a standard choice. Bands are those of the paper, > 1 favours the Social\n#   effect model, 3 to 10 substantial, 10 to 30 strong, 30 to 100 very strong, > 100 decisive.\nschema_version: 2\npaper: doi:10.1371/journal.pone.0196503\nclaims:\n- id: fig1a-ratings-matched\n  statement: The participants' own valence and arousal ratings of the images did not differ\n    significantly between the social and non-social conditions.\n  source: Figure 1A and its legend; Materials and methods, Appraisal task, paragraph 2\n  quote: Subjective valance ( p = .647) and arousal ratings ( p = .464) by the participants did not\n    differ significantly between the social and non-social conditions\n  statistics:\n  - about: valence ratings, social against non-social\n    test: not named\n    p: 0.647\n  - about: arousal ratings, social against non-social\n    test: not named\n    p: 0.464\n  criterion: A claim of absence. Ratings are the post-scan 7-point ratings (Appraisal task, paragraph\n    2), with images assigned to conditions by S1 Table. The paper names neither the test nor its unit.\n    Figure 1A points to a paired comparison of participant means, because the arousal bars differ by\n    about 0.06 with standard errors of about 0.3, which an unpaired test would not bring to p = .464.\n    The claim is judged on a two-sided paired t test over participants of each participant's mean\n    rating per condition (the same test as the main effect of a repeated-measures ANOVA on condition\n    and valence category). It is reproduced when p is at least 0.05 for both valence and arousal, and\n    not reproduced when either is below. The 0.05 level is the usual one; the paper says only \"did not\n    differ significantly\". The choice of test is an assumption. The other reading, an unpaired t test\n    over the 120 images of each image's mean rating, is shown as a variant. The mean differences and\n    the p-values are reported next to .647 and .464.\n- id: fig1b-appraisal-time\n  statement: The time participants took to appraise an image in the scanner did not differ\n    significantly between the social and non-social conditions.\n  source: Figure 1B and its legend; Materials and methods, Appraisal task, paragraph 1\n  quote: Image appraisal time in the scanner did not differ significantly between the social and\n    non-social conditions ( p = .856)\n  statistics:\n  - about: appraisal time, social against non-social\n    test: not named\n    p: 0.856\n  criterion: A claim of absence. Appraisal time is read as the time from image onset to the button\n    press that signals a judgment (Appraisal task, paragraph 1). The paper names neither the test nor\n    its unit. Figure 1B points to a paired comparison of participant means, because the bars differ by\n    about 20 ms with standard errors of about 400 ms, which an unpaired test would put near p = .97.\n    The claim is judged on a two-sided paired t test over participants of each participant's mean time\n    per condition, reproduced when p is at least 0.05 (the usual level; the paper states none) and not\n    reproduced when it is below. The choice of test is an assumption. How images without a press were\n    treated is open; they are left out, and their number is given. Participant medians in place of\n    means, and an unpaired t test over images, are shown as variants.\n- id: neurosynth-eleven-clusters\n  statement: The NeuroSynth reverse inference map of the term \"social\" (1,000 studies, FDR-corrected p\n    < 0.01) has 135 significant clusters, 11 of them of at least 100 voxels, which lie in dorsomedial\n    and ventromedial prefrontal cortex, posterior cingulate cortex, bilateral amygdala, right fusiform\n    gyrus, bilateral occipito-temporal junction, bilateral temporal pole and right inferior frontal\n    gyrus.\n  source: Materials and methods, Automated meta-analysis; Results, Whole-brain analyses, paragraph 1\n  quote: The activation map was thresholded at FDR-corrected p < 0.01 by default, yielding 135\n    significant clusters. The majority of the clusters were very small in terms of voxel size (< 10\n    voxels). Eleven clusters were ≥ 100 voxels in size ... From the NeuroSynth data, 11 clusters were\n    identified as \"social\" brain regions in the literature\n  data: elsewhere\n  where: NeuroSynth, term \"social\", http://neurosynth.org/analyses/terms/social/ (no version given; the\n    paper reports 1,000 studies)\n  expected:\n  - quantity: significant clusters in the map at 2 mm\n    value: 135\n    tolerance: 13.5\n    unit: clusters\n  - quantity: clusters of at least 100 voxels at 2 mm\n    value: 11\n    tolerance: 1.1\n    unit: clusters\n  criterion: As M4 in the opening comment, on the map at its original 2 mm resolution, under each\n    connectivity (6, 18 or 26 neighbours). Reproduced when both counts are within tolerance under one\n    of them and the large clusters include each of the 11 regions, a region being present when a large\n    cluster contains its centre of mass in Table 1 or a voxel within 3 mm of it (one voxel of the\n    resolution at which Table 1 reports). Partially reproduced when the regions are present and a\n    count is not within tolerance.\n- id: table1-neurosynth-values\n  statement: At 3 mm resolution the 11 NeuroSynth clusters have the peak z values (6.11 to 9.25), sizes\n    (69 to 494 voxels) and centres of mass listed in Table 1.\n  source: Table 1\n  inferred: Numbers from Table 1; the Results name the regions and cite the table, but no sentence\n    states the values.\n  data: elsewhere\n  where: NeuroSynth, term \"social\", http://neurosynth.org/analyses/terms/social/ (no version given; the\n    paper reports 1,000 studies)\n  depends_on:\n  - neurosynth-eleven-clusters\n  expected:\n  - {quantity: dmPFC peak Z, value: 9.25, tolerance: 0.925}\n  - {quantity: dmPFC cluster size, value: 494, tolerance: 49.4, unit: voxels}\n  - {quantity: vmPFC peak Z, value: 7.04, tolerance: 0.704}\n  - {quantity: vmPFC cluster size, value: 193, tolerance: 19.3, unit: voxels}\n  - {quantity: R OTJ peak Z, value: 7.26, tolerance: 0.726}\n  - {quantity: R OTJ cluster size, value: 288, tolerance: 28.8, unit: voxels}\n  - {quantity: L OTJ peak Z, value: 6.91, tolerance: 0.691}\n  - {quantity: L OTJ cluster size, value: 177, tolerance: 17.7, unit: voxels}\n  - {quantity: PCC peak Z, value: 9.25, tolerance: 0.925}\n  - {quantity: PCC cluster size, value: 165, tolerance: 16.5, unit: voxels}\n  - {quantity: R temporal pole peak Z, value: 7.24, tolerance: 0.724}\n  - {quantity: R temporal pole cluster size, value: 209, tolerance: 20.9, unit: voxels}\n  - {quantity: L temporal pole peak Z, value: 6.50, tolerance: 0.65}\n  - {quantity: L temporal pole cluster size, value: 195, tolerance: 19.5, unit: voxels}\n  - {quantity: R IFG / OFC peak Z, value: 8.13, tolerance: 0.813}\n  - {quantity: R IFG / OFC cluster size, value: 107, tolerance: 10.7, unit: voxels}\n  - {quantity: R amygdala peak Z, value: 7.82, tolerance: 0.782}\n  - {quantity: R amygdala cluster size, value: 103, tolerance: 10.3, unit: voxels}\n  - {quantity: L amygdala peak Z, value: 6.82, tolerance: 0.682}\n  - {quantity: L amygdala cluster size, value: 74, tolerance: 7.4, unit: voxels}\n  - {quantity: R fusiform peak Z, value: 6.11, tolerance: 0.611}\n  - {quantity: R fusiform cluster size, value: 69, tolerance: 6.9, unit: voxels}\n  criterion: As M4, after downsampling to 3 mm, under both interpolations. The centres of mass (mm) are\n    dmPFC -1.6, 54.2, 27.6; vmPFC 1.9, 47.2, -14.9; R OTJ 52.3, -51.0, 12.5; L OTJ -52.8, -60.0, 18.6;\n    PCC -0.7, -55.5, 34.0; R temporal pole 52.0, 3.4, -27.4; L temporal pole -45.5, 13.1, -23.6; R IFG\n    49.8, 28.7, -2.1; R amygdala 19.9, -2.0, -18.8; L amygdala -20.8, -4.7, -18.0; R fusiform 43.2,\n    -44.5, -21.4, each with a tolerance of 3 mm per axis, one voxel, since 10% has no meaning for a\n    coordinate. Whether the centre of mass is weighted by z is open; both readings are allowed.\n    Reproduced when, under one interpolation, all peaks, sizes and centres are within tolerance.\n    Partially reproduced when that holds for at least 6 of the 11 clusters.\n- id: table2-social-regions\n  statement: In the independent study, social images elicited significantly higher activation than\n    non-social images in medial prefrontal cortex (ventral and dorsal), posterior cingulate cortex,\n    bilateral amygdala extending to hippocampus and anterior temporal cortex, bilateral\n    occipito-temporal junction extending to the fusiform gyri, right superior parietal cortex and left\n    superior/middle frontal gyrus.\n  source: Results, Whole-brain analyses, paragraph 2; Table 2\n  quote: social images, compared with nonsocial images, elicited significantly higher activation in a\n    number of brain areas, including mPFC extending across ventral and dorsal areas, PCC, bilateral\n    amygdala extending to hippocampus and anterior temporal cortex/temporal pole, bilateral OTJ\n    extending to fusiform gyri, right superior parietal cortex, and left superior/middle frontal gyrus\n  statistics:\n  - about: every cluster of Table 2, social against non-social\n    test: t map of the social minus non-social contrast, cluster level by Gaussian random field theory\n    p: 0.05\n    p_relation: \"<\"\n    corrected: FDR\n    n: 14 participants\n  criterion: As M1, M2 and M3 in the opening comment, under both normalizations of M1. A region is found\n    when a significant cluster contains the first peak of its row in Table 2 or a voxel within 6 mm of\n    it. The paper gives no matching rule; 6 mm is its smoothing kernel. The nine peaks are mPFC -6, 56,\n    -14 and -6, 56, 16 (ventral and dorsal, counted as one region that needs both); L amygdala -36,\n    -7, -20; R OTJ 48, -73, 4; L OTJ / fusiform -54, -73, 7; PCC -3, -46, 22; R amygdala /\n    hippocampus / temporal pole 33, -1, -20; R superior parietal 30, -43, 67; R fusiform 42, -61, -20;\n    L superior / middle frontal -18, 32, 40. Reproduced when all nine regions are found. Partially\n    reproduced when five to eight are. Not reproduced otherwise. The paper sets no such grades; they\n    are a majority rule stated here before the analysis. Significant clusters outside these regions\n    are listed.\n- id: table2-cluster-values\n  statement: The social minus non-social clusters have the sizes (66 to 1006 voxels) and peak z values\n    (3.75 to 5.14 for the first peak of each cluster) listed in Table 2, the largest being in left and\n    right occipito-temporal junction and posterior cingulate cortex.\n  source: Table 2\n  inferred: Numbers from Table 2; the Results name the regions and cite the table, but no sentence\n    states the values.\n  depends_on:\n  - table2-social-regions\n  expected:\n  - {quantity: mPFC cluster size, value: 210, tolerance: 21, unit: voxels}\n  - {quantity: mPFC peak Z, value: 4.01, tolerance: 0.401}\n  - {quantity: \"L amygdala peak Z at -36, -7, -20\", value: 4.64, tolerance: 0.464}\n  - {quantity: R OTJ cluster size, value: 695, tolerance: 69.5, unit: voxels}\n  - {quantity: R OTJ peak Z, value: 5.14, tolerance: 0.514}\n  - {quantity: L OTJ / fusiform cluster size, value: 1006, tolerance: 100.6, unit: voxels}\n  - {quantity: L OTJ / fusiform peak Z, value: 5.06, tolerance: 0.506}\n  - {quantity: PCC cluster size, value: 704, tolerance: 70.4, unit: voxels}\n  - {quantity: PCC peak Z, value: 4.67, tolerance: 0.467}\n  - {quantity: R amygdala / hippocampus / temporal pole cluster size, value: 144, tolerance: 14.4, unit: voxels}\n  - {quantity: R amygdala / hippocampus / temporal pole peak Z, value: 3.85, tolerance: 0.385}\n  - {quantity: R superior parietal cluster size, value: 66, tolerance: 6.6, unit: voxels}\n  - {quantity: R superior parietal peak Z, value: 3.85, tolerance: 0.385}\n  - {quantity: R fusiform cluster size, value: 91, tolerance: 9.1, unit: voxels}\n  - {quantity: R fusiform peak Z, value: 3.75, tolerance: 0.375}\n  - {quantity: L superior / middle frontal cluster size, value: 84, tolerance: 8.4, unit: voxels}\n  - {quantity: L superior / middle frontal peak Z, value: 4.04, tolerance: 0.404}\n  criterion: As M1, M2 and M3, under both normalizations of M1, for the clusters matched by the rule of\n    table2-social-regions. The published table prints the peak at -36, -7, -20 (Z 4.64) as a further\n    peak of the mPFC cluster of 210 voxels, with no name or size of its own. Readings (a) the row of\n    a separate left amygdala cluster lost its name and size, which the Results support by naming the\n    amygdala bilaterally, and the higher Z than the first mPFC peak also suggests; (b) it is a peak of\n    the mPFC cluster, as printed. Only its Z is tested under either. Reproduced when all 17 values\n    are within tolerance under one normalization; partially reproduced when at least 9 are. The\n    further peaks of each cluster are shown and not judged.\n- id: fig2-map-overlap\n  statement: The NeuroSynth \"social\" map and the social minus non-social map of the independent study\n    overlap in medial prefrontal cortex, posterior cingulate cortex, bilateral amygdala, right fusiform\n    gyrus, bilateral occipito-temporal junction and bilateral temporal pole, while the right inferior\n    frontal gyrus is significant only in NeuroSynth.\n  source: Figure 2 and its legend; Results, Whole-brain analyses, paragraph 3\n  quote: Overall, the social brain regions identified using the NeuroSynth data and our data showed a\n    strong resemblance ... Regions significant in both our data and the NeuroSynth results are labeled\n    in white, those significant only in NeuroSynth are labelled in yellow\n  data: with_inputs\n  depends_on:\n  - neurosynth-eleven-clusters\n  - table2-social-regions\n  criterion: The conjunction of Statistical analyses, paragraph 3, with both maps binarized at their\n    thresholds (M3 and M4, at 3 mm) and the voxels above threshold in both kept. In Figure 2 the white\n    labels are mPFC, PCC, L.Amyg, R.Amyg, R.Fusi, L.OTJ, R.OTJ, L.TempP and R.TempP, and the only yellow\n    label is R.IFG. \"Supra-threshold\" for the study's map can be read as (a) voxels in clusters\n    significant at FDR-corrected p < .05, or (b) all voxels at uncorrected p < .005. Reproduced when,\n    under one reading, each of the nine white-labelled regions has at least one voxel in the\n    conjunction (mPFC through the dmPFC or the vmPFC cluster) and the R IFG cluster has none. Partially\n    reproduced when at least five of the nine do. The paper gives no number for the \"strong\n    resemblance\"; the overlapping voxels per region are reported and not judged.\n- id: fig3-social-higher-all-rois\n  statement: In all 11 NeuroSynth ROIs, social images elicited higher activation than non-social images.\n  source: Results, ROI paragraph (last paragraph of the Results); Figure 3\n  quote: In all 11 ROIs, social images elicited higher activation than non-social images\n  data: with_inputs\n  depends_on:\n  - neurosynth-eleven-clusters\n  expected:\n  - quantity: ROIs with a higher mean beta for social than for non-social images\n    value: 11\n    tolerance: 0\n    unit: ROIs\n  criterion: As M1, M2, M4 and M5 in the opening comment, comparing the mean over the 14 participants of\n    the ROI value for social (vs. baseline) and non-social (vs. baseline), under both readings of M5\n    and both normalizations of M1. The tolerance is 0 because the finding is that every ROI shows it.\n    Reproduced when all 11 do, partially reproduced when 6 to 10 do. The sizes of the bars are not\n    printed and are not judged.\n- id: fig3-bf-nine-of-eleven\n  statement: Bayesian evidence favoured a Social effect in 9 of the 11 NeuroSynth ROIs, and was\n    substantial or stronger (Bayes factor > 3) in all 9, namely dmPFC, vmPFC, PCC, right fusiform gyrus,\n    bilateral occipito-temporal junction, right temporal pole and bilateral amygdala.\n  source: Results, ROI paragraph (last paragraph of the Results); Figure 3\n  quote: Bayesian evidence favored the presence of a Social effect (Bayes factor > 1) in 9 out of the 11\n    regions (i.e., all but R IFG and L temporal pole). The evidence for a Social effect was\n    \"substantial\" or stronger (Bayes factor > 3) in all of these 9 regions-dmPFC, vmPFC, PCC, R\n    fusiform gyrus, bilateral OTJ, R temporal pole, and bilateral amygdala\n  data: with_inputs\n  depends_on:\n  - neurosynth-eleven-clusters\n  criterion: As M1, M2, M4, M5 and M6 in the opening comment, under both readings of M5 and both\n    normalizations of M1. Reproduced when the Bayes factor is above 3, with social higher, in each of\n    the nine named ROIs. Partially reproduced when it is above 1, with social higher, in at least five\n    of the nine. Not reproduced otherwise. The other two ROIs are judged in\n    fig3-no-credible-effect-ifg-ltp.\n- id: fig3-no-credible-effect-ifg-ltp\n  statement: The right inferior frontal gyrus and the left temporal pole did not show a credible social\n    effect in the independent data.\n  source: Discussion, paragraph 3; Results, ROI paragraph (last paragraph of the Results); Figure 3\n  quote: Some brain regions from the NeuroSynth map did not show a credible social effect in the\n    independent data, such as the left temporal pole and right IFG\n  data: with_inputs\n  depends_on:\n  - neurosynth-eleven-clusters\n  criterion: A claim of absence, judged on the paper's test, the Bayes factor of M6 on the ROI values of\n    M5, at the paper's threshold of 1. Reproduced when the Bayes factor is 1 or lower in both ROIs,\n    partially reproduced when it is in one, and not reproduced when it is above 1 in both. The paper's\n    values, 0.61 and 0.91, lie above 0.33, so by its own bands they are not substantial support for the\n    null model; the claim is only that a Social effect is not favoured. The difference in beta is\n    reported for both.\n- id: fig3-bayes-factor-values\n  statement: The Bayes factors for a Social effect are 7.38 in dmPFC, 3.02 in vmPFC, 0.61 in right IFG,\n    387.32 in PCC, 27.19 in right fusiform gyrus, 583402.3 in left and 185.87 in right\n    occipito-temporal junction, 0.91 in left and 3.22 in right temporal pole, and 4.95 in left and 3.59\n    in right amygdala.\n  source: Figure 3, line and printed values (right y-axis)\n  inferred: Numbers printed in the image of Figure 3; the Results give only the thresholds they pass.\n  data: with_inputs\n  depends_on:\n  - neurosynth-eleven-clusters\n  expected:\n  - {quantity: Bayes factor dmPFC, value: 7.38, tolerance: 0.738}\n  - {quantity: Bayes factor vmPFC, value: 3.02, tolerance: 0.302}\n  - {quantity: Bayes factor R IFG, value: 0.61, tolerance: 0.061}\n  - {quantity: Bayes factor PCC, value: 387.32, tolerance: 38.732}\n  - {quantity: Bayes factor R fusiform, value: 27.19, tolerance: 2.719}\n  - {quantity: Bayes factor L OTJ, value: 583402.3, tolerance: 58340.23}\n  - {quantity: Bayes factor R OTJ, value: 185.87, tolerance: 18.587}\n  - {quantity: Bayes factor L temporal pole, value: 0.91, tolerance: 0.091}\n  - {quantity: Bayes factor R temporal pole, value: 3.22, tolerance: 0.322}\n  - {quantity: Bayes factor L amygdala, value: 4.95, tolerance: 0.495}\n  - {quantity: Bayes factor R amygdala, value: 3.59, tolerance: 0.359}\n  criterion: As M1, M2, M4, M5 and M6, under both readings of M5 and both normalizations of M1.\n    Reproduced when all 11 values are within tolerance under one combination of readings. Partially\n    reproduced when all 11 fall in the paper's evidence band of the printed value (below 1 for R IFG and\n    L temporal pole; 3 to 10 for dmPFC, vmPFC, R temporal pole and both amygdalae; 10 to 30 for R\n    fusiform; above 100 for PCC and both OTJ). Bayes factors change steeply with small changes in the\n    data, so the values are shown on a log scale as well.\n- id: discussion-tpj-absent\n  statement: The temporo-parietal junction, often implicated in theory of mind, did not show up in the\n    NeuroSynth \"social\" map or in the social minus non-social map of the independent study.\n  source: Discussion, paragraph 3\n  quote: some brain regions that are often implicated in social cognitive processes (e.g., TPJ as\n    involved in theory of mind) did not show up in either the NeuroSynth map or our data\n  data: with_inputs\n  depends_on:\n  - neurosynth-eleven-clusters\n  - table2-social-regions\n  criterion: A claim of absence on the thresholded maps of M3 and M4, by the paper's thresholds (cluster\n    FDR-corrected p < .05 and FDR-corrected p < 0.01). It would be reproduced when no significant voxel\n    of either map lies in the TPJ. The paper gives no coordinates, atlas or mask for the TPJ, and does\n    not say how it is told apart from the occipito-temporal junction clusters, whose centres of mass\n    (52.3, -51.0, 12.5 and -52.8, -60.0, 18.6) and peak at 54, -40, 16 lie close to where the TPJ is\n    usually placed. The only reading the text allows is that of the labels, by which no cluster of\n    Table 1 or Table 2 is called TPJ, and that is not a test. Without a definition from the paper the\n    claim cannot be decided from the data.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/tso-2018.yaml paper/10.1371-journal.pone.0196503.txt; grep -nE "—|rather" claims/tso-2018.yaml; grep -o '<contrib contrib-type="author".*</name>' $TMPDIR/p/a.xml | head; grep -oE "<surname>[^<]+" $TMPDIR/p/a.xml | head -8; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/tso-2018.yaml",
 "old_string": "anovaBF of the R package BayesFactor, a model\n#   with",
 "new_string": "anovaBF of the R package BayesFactor (reference\n#   31 gives version 0.9.12-2), a model with"
}
```

```
The file claims/tso-2018.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/tso-2018.yaml paper/10.1371-journal.pone.0196503.txt; git status --short claims; awk 'length>112' claims/tso-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/tso-2018.yaml` with 12 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from PubMed Central (PMC5933734): full text with Methods, tables and legends. I also read the only supplement, S1 Table (IAPS image numbers).
- `paper/` has no PDF, its text garbles Table 2, and it lacks the figures and data availability statement. I read those from the publisher's public copy at journals.plos.org, and the file's opening comment says so.
- The paper links no analysis code. I did not look at the dataset's data or files.

**Claims**

| | Count |
|---|---|
| Claims | 12 |
| With quotes | 9 |
| With an `inferred` note (Table 1, Table 2 and Figure 3 values) | 3 |
| With statistics | 3 (4 p-values) |
| With criteria | 12 |
| With expected values | 5 |

- **By data used:** four claims use the dataset alone, six also need the NeuroSynth map, and two rest on NeuroSynth only.
- **My own rules:** the paper gives no "partially reproduced" grades and no rule for matching peaks. I set these before any analysis: mostly a majority rule, and a 6 mm match equal to the smoothing kernel.

**Details left open, with the readings named**
- **Ratings and appraisal time (Fig 1):** the test and its unit are not named. I judge on a paired t test over participants, which the error bars support. An unpaired test over images is a variant. This choice rests on an assumption.
- **Preprocessing (all fMRI claims):** the normalization algorithm is not given; the readings are SPM8 or FSL. The reference slice and the way movement was measured are also open.
- **NeuroSynth map:** no version is given, only the count of 1,000 studies.
  - Cluster connectivity: 6, 18 or 26 neighbours.
  - Downsampling: nearest neighbour or linear.
  - Centre of mass: weighted by z or not.
- **Overlap (Fig 2):** "supra-threshold" can mean voxels in significant clusters, or all voxels at p < .005. "Strong resemblance" has no measure.
- **ROI values (Fig 3):** the eigenvector can be taken over both conditions together or each separately.
- **Bayes factors (Fig 3):** the prior scales and seed are not given, so `anovaBF` defaults are used.

**Missing from the paper**
- **Left amygdala in Table 2:** the published table itself gives this peak no name or cluster size. Only its Z value (4.64) is tested.
- **Temporo-parietal junction:** the paper says it was absent from both maps but gives no coordinates or mask. That claim cannot be decided as written.
- **Bar heights in Figures 1 and 3:** these are not printed, so they are not expected values.

## End of run

26 turns, 3 minutes, $1.14 at API prices, result: success.
