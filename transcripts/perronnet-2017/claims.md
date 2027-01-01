# perronnet-2017 · claims · run 52884101302

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims | head -80; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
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

**Agent calls Glob**

```json
{
 "pattern": "paper/**"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "perronnet|ds002336"
}
```

```
Found 7 files
transcripts/match/openneuro-ds002336/paper-match.md
transcripts/match/openneuro-ds002336/paper-match-report.md
targets/openneuro.json
papers/match/openneuro-ds002336.yaml
papers/keys.yaml
papers/manifest.yaml
papers/datasets/perronnet-2017.yaml
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2017.00193.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "papers/datasets/perronnet-2017.yaml"
}
```

```
1	# The datasets this paper is tested on (docs/paper-first.md).
2	schema_version: 1
3	paper: doi:10.3389/fnhum.2017.00193
4	title: Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task
5	datasets:
6	- archive: openneuro
7	  id: ds002336
8	  relation: primary
9
```

**Agent calls Read**

```json
{
 "file_path": "papers/match/openneuro-ds002336.yaml"
}
```

**Agent calls Glob**

```json
{
 "pattern": "schemas/claims*"
}
```

```
schemas/claims.schema.json
```

```
1	# Whether each paper OpenNeuro:ds002336 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
2	schema_version: 1
3	dataset:
4	  archive: openneuro
5	  id: ds002336
6	date: '2026-12-31'
7	papers:
8	- doi: 10.3389/fnhum.2017.00193
9	  relation: metadata
10	  checks:
11	    text: true
12	    title_in_text: true
13	    names_this: false
14	    names_others: []
15	  verdict: primary
16	  by: agent
17	  reason: The paper names no dataset, but its ten subjects, six simultaneous EEG-fMRI runs, scanner and EEG settings are those the archive describes, and the archive cites it for the acquisition methods. The file list also shows the paper's own gaps, with no MIpre or MIpost runs for two subjects and no EEG for those runs in one more.
18	  evidence:
19	  - source: Methods
20	    quote: "Ten right-handed NF-naïve healthy volunteers with no prior MI-NF experience"
[... 9 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "perronnet",
 "path": "papers/manifest.yaml",
 "output_mode": "content",
 "context": 12
}
```

```
No matches found
```

**Agent**

The extracted text drops the display equations that define the laterality indices. I'll check the schema, then look for those equations in the published version.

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

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent calls WebFetch**

```json
{
 "url": "https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2017.00193/full",
 "prompt": "Quote verbatim (LaTeX is fine) every numbered display equation in \"Real-time data processing\" (EEG laterality index, normalized band power, fMRI laterality index). Also list any Supplementary Material section, data or code availability statement, and links to code."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5397479/",
 "prompt": "Quote verbatim every display equation in \"Real-time data processing\" (EEG laterality index, normalized band power nLbp, fMRI laterality index). List any Supplementary Material, code or data availability, and URLs of figure images for Figures 5 to 9."
}
```

**Agent calls Bash**

```bash
curl -sS -m 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5397479" -o $TMPDIR/p.xml; ls -l $TMPDIR/p.xml; grep -o '<disp-formula.*</disp-formula>' $TMPDIR/p.xml | head -c 9000; grep -o '<supplementary-material.*' $TMPDIR/p.xml | head -c 500; grep -o '<graphic[^>]*>' $TMPDIR/p.xml
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The equations come through in the official XML, which lists no supplement. I'll try for the figure images next, since Figure 9 holds test results that the text leaves out.

**Agent calls Bash**

```bash
cd $TMPDIR; for n in 4 5 6 7 8 9; do for u in "https://www.frontiersin.org/files/Articles/248138/fnhum-11-00193-HTML/image_m/fnhum-11-00193-g00$n.jpg" "https://europepmc.org/articles/PMC5397479/bin/fnhum-11-00193-g000$n.jpg"; do curl -sSL -m 40 -o f$n.jpg -w "%{http_code} %{content_type} %{size_download} $u\n" "$u"; file f$n.jpg; done; done
curl -sSL -m 60 -A "Mozilla/5.0" https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2017.00193/full | grep -oE 'https?://[^" ]*(g00[0-9]|pdf|github)[^" ]*' | sort -u | head -40
curl -sS -m 60 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC5397479"
grep -oE '(github|gitlab|osf\.io|zenodo|supplementary)[^<]{0,80}' p.xml | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for n in 4 5 6 7 8 9; do curl -sSL -m 60 -A "Mozilla/5.0" -o $TMPDIR/g$n.png "https://www.frontiersin.org/api/ipx/w=1432&f=png&v=5/https://www.frontiersin.org/files/Articles/252238/xml-images/fnhum-11-00193-g000$n.webp"; file $TMPDIR/g$n.png; done; echo $TMPDIR
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g8.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
try:
    from scipy import stats as s
    for t,d in [(4.4832,8),(4.1067,8),(3.3351,8),(3.845,8),(2.3389,8),(3.0138,7),(2.8855,7),(4.0439,7),(6.5824,6)]: print(t,d,2*s.t.sf(t,d))
    for d in (8,16): print('F',d,s.f.sf(5.4,2,d))
except ImportError:
    print('no scipy'); print('F16',(1+2*5.4/16)**-8,'F8',(1+2*5.4/8)**-4)
E
grep -n -B2 -A6 claims_check .github/workflows/*.yml | head -60; python -c "import yaml,jsonschema"
```

```
no scipy
F16 0.016139181624683387 F8 0.03278902862707623
```

**Agent calls Bash**

```bash
python - <<'E'
from math import *
def p(t,d,n=200000):
    c=gamma((d+1)/2)/sqrt(d*pi)/gamma(d/2); h=t/n
    f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    return 1-2*h*(sum(f(i*h) for i in range(1,n))+(f(0)+f(t))/2)
for t,d in [(4.4832,8),(4.1067,8),(3.3351,8),(3.845,8),(2.3389,8),(3.0138,7),(6.5824,6)]: print(t,d,round(p(t,d),5))
E
grep -rn "claims_check" .github docs/agents tools --include=* | head
```

```
4.4832 8 0.00205
4.1067 8 0.00341
3.3351 8 0.01031
3.845 8 0.00491
2.3389 8 0.0475
3.0138 7 0.01956
6.5824 6 0.00059
docs/agents/claims-check.md:5:1. Run `python tools/claims_check.py {claims} paper/<text>.txt`: it validates the file and checks every quote word for word and every recorded p-value and interval against the text.
docs/agents/claims.md:7:Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.
docs/agents/answer.md:5:For each question not yet answered: check the claim against the paper and decide whether the claims file misreads it. Where it does, amend the claim (its statement, source, quote, expected values or criterion, as the paper shows), and say in the question's `answer` what changed and why, quoting the passage briefly. Where it does not, leave the claim as it is and say in `answer` why it stands. A question that only asks for a method detail the claims file lacks is not yours to settle: the author takes such details from the paper (Author, step 1.6); say so in `answer` and change nothing. Set `answered: {date}` on each question. Check quotes with `python tools/claims_check.py`.
tools/claims_check.py:3:    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
tools/entry.py:260:        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
tools/entry.py:322:        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import textwrap
H = '''# Claims for Perronnet, Lecuyer, Mano, Bannier, Lotte, Clerc & Barillot (2017), "Unimodal Versus
# Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task", Frontiers in Human Neuroscience 11:193.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, from PubMed Central (PMC5397479), as the flattened
# text under paper/, in full. That text drops the four display equations of "Real-time data
# processing" and all figure content, so these were read from the publisher's own copies: the
# equations from the article's JATS XML at PubMed Central, and Figures 4 to 9 from the images on the
# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.
# The article's XML lists no supplementary material, and the paper links no code and no data
# deposit, so there was no code to read. The papers it cites for methods (Chiew et al. 2012, Neuper et al. 2006,
# Blankertz et al. 2008, Ramoser et al. 2000, Maumet 2013) were not read. The dataset's data and
# files were not looked at.
#
# Data the paper used. Ten right-handed healthy volunteers new to neurofeedback (NF), mean age 28 (SD
# 5.7), two female. One session each of simultaneous 64-channel EEG (5 kHz, reference FCz, ground
# AFz) and 3T fMRI (EPI, TR 2 s, TE 23 ms, 2 x 2 x 4 mm, 32 slices), with a 1 mm T1 MPRAGE. Six runs
# of alternating 20 s rest and 20 s task (10 volumes each): MLOC, right-hand clenching at 1 Hz (5 min
# 20 s); MI_pre, motor imagery without NF (3 min 20 s); NF1, NF2, NF3, motor imagery with NF (6 min
# 40 s each); MI_post, motor imagery without NF (3 min 20 s). The three NF runs are the conditions A
# (EEG-NF), B (fMRI-NF) and C (EEG-fMRI-NF), in an order counterbalanced over participants; NF1 to
# NF3 name the same runs by the order they were made in, so that order is needed for each
# participant. A questionnaire was filled in at the end.
#
# Participants per test. MI_pre and MI_post are missing for two of the ten. One of those two was
# excluded from the offline analysis for motion artifacts, which leaves 9 for the NF runs and 8 for
# fMRI tests with MI_pre or MI_post. The EEG of MI_pre and MI_post of one more was lost, which leaves
# 7 for EEG tests with those runs. The questionnaire counts are over all 10.
#
# Slips in the paper that bear on the claims.
# - NF1 fMRI laterality is t(8) = 4.4832, p = 0.0020 in the Results and Figure 9, and t(8) = 4.1067,
#   p = 0.0026 in the Figure 5 legend. A two-sided p for the first is 0.0020 and for the second is
#   0.0034, so the first is self-consistent.
# - NF2 EEG laterality is t(8) = 2.3389, p = 0.0441, but the two-sided p for that t is 0.048.
#   The p printed is also that of another test, t(6) = 2.5392. Both values are below 0.05.
# - The ANOVA is given as F(2, 8) = 5.4, p = 0.0162. That p belongs to F(2, 16), the degrees of
#   freedom of a one-way repeated measures ANOVA on 9 participants.
# - The Figure 4 legend prints "p > 0.05" for the threshold the text gives as p < 0.05.
# - The Results cite "Figure 5" for the post-hoc fMRI comparison that Figure 6 shows.
# - Figure 9 labels the laterality features "online"; the Methods say they are offline indices.
# - The Methods say PSC values were standardized for the EEG tests too; the Figure 8 legend says ERD.
#
# How the criteria are arranged. The shared method of each measure is written once, in the claim that
# first uses it, and the other claims name that claim: group maps in fig4-motor-execution, fMRI
# laterality in fig5-fmri-laterality-nf1, post-hoc fMRI in fig6-anova-condition, EEG laterality in
# fig7-eeg-laterality-nf2, post-hoc EEG in fig9-posthoc-eeg-nf-above-zero. Where a method has several
# open details, the first reading listed for each forms the main analysis, and the other readings
# are run by changing one detail at a time. The t and F values are recorded under statistics and not
# under expected, since the claims rest on direction and significance.
schema_version: 2
paper: doi:10.3389/fnhum.2017.00193
claims:
'''
out=[H]
def block(k,v,ind):
    w=textwrap.fill(' '.join(v.split()),width=100-ind-2,break_long_words=False,break_on_hyphens=False)
    out.append(' '*ind+k+': >-\n'+textwrap.indent(w,' '*(ind+2))+'\n')
def T(about,test,stat,p,n,rel=None):
    return dict(about=about,test=test,statistic=stat,p=p,p_relation=rel,n=n)
def C(id,statement,source,quote=None,inferred=None,stats=(),dep=(),expected=(),criterion=None):
    out.append(f'- id: {id}\n')
    block('statement',statement,2); block('source',source,2)
    if quote: block('quote',quote,2)
    if inferred: block('inferred',inferred,2)
    if stats:
        out.append('  statistics:\n')
        for s in stats:
            first=True
            for k,v in s.items():
                if v is None or (k=='about' and len(stats)==1): continue
                if k=='p_relation': v=f'"{v}"'
                out.append(('  - ' if first else '    ')+f'{k}: {v}\n'); first=False
    if expected:
        out.append('  expected:\n')
        for q,v,t,u in expected:
            out.append(f'  - quantity: {q}\n    value: {v}\n    tolerance: {t}\n    unit: {u}\n')
    if criterion: block('criterion',criterion,2)
    out.append('  data: dataset\n')
    if dep:
        out.append('  depends_on:\n'+''.join(f'  - {d}\n' for d in dep))
PT='paired t-test'; OT='one-sample t-test against 0'
N9,N8,N7='9 participants','8 participants','7 participants'
TEND='''Partially reproduced when the direction holds with p from 0.05 to below 0.1, the band Figure 9
calls a tendency. Not reproduced otherwise.'''

# ---------- group maps
C('fig4-motor-execution','''Executing right-hand clenching activates the primary motor cortex, the premotor cortex and the
cerebellum at group level.''','Results, fMRI data analysis, paragraph 2',
'''The motor execution revealed significant activations ( p < 0.05, FWE-corrected) in the primary motor cortex (M1), in the
premotor cortex and in the cerebellum.''',
stats=[T('','second-level GLM, TASK > REST','',0.05,N9+' (after the exclusion in Offline analysis)','<')],
criterion='''Group map of TASK > REST for the MLOC run. From Methods, fMRI data analysis: SPM8-based pipeline
(AutoMRI, proprietary) with slice-time correction, realignment, co-registration to the T1, 8 mm Gaussian
smoothing; first-level GLM with the canonical HRF for the task and its temporal and dispersion derivatives;
normalization to MNI; second level "grouped using a mixed effects linear model"; family-wise error (FWE)
correction at p < 0.05 with cluster size > 10 voxels. Nine participants, as Methods, Offline analysis excludes
one. Reproduced when M1, premotor cortex and cerebellum each hold suprathreshold voxels; partially reproduced
when one or two do. Open details, none fixed by the paper.
(1) Which participant was excluded. It is one of the two without MI_pre and MI_post, excluded for motion
artifacts. Readings are (a) the one of the two with the larger head motion, (b) the other.
(2) The group model. Readings are (a) a one-sample t-test on the participants' canonical-HRF contrast images,
(b) a mixed effects model that also uses the first-level variances.
(3) The level of the FWE correction. Readings are (a) voxel level with an extent above 10 voxels, (b) cluster level.
(4) How regions were named. The paper gives region names and Brodmann areas without an atlas. Readings are the
same regions in (a) a macroanatomical atlas, (b) a Brodmann or cytoarchitectonic atlas. A region counts when a surviving
cluster has voxels in it. The side is not stated for this finding, so either side counts, and both are reported.
The voxel size after normalization, which the extent threshold depends on, is also not stated; the SPM8
default of 2 mm is a standard choice, and the acquired voxel size is shown as a variant.''')
G='''Group maps, participants, threshold, open details and their readings as in fig4-motor-execution, one map for each NF
condition (Methods, fMRI data analysis). '''
C('fig4-all-nf-premotor-sma','''Motor imagery with neurofeedback activates the left and right premotor cortex and the left and right
supplementary motor area in all three NF conditions.''','Results, fMRI data analysis, paragraph 2; Figure 4',
'''All NF conditions exhibited significant activations ( p < 0.05, FWE corrected) in the left and right premotor cortex (PMC) and
in the left and right supplementary motor area (SMA).''',
stats=[T('','second-level GLM, TASK > REST','',0.05,N9,'<')],
criterion=G+'''There are 12 cases (left and right premotor cortex and left and right SMA, in A, B and C). Reproduced
when all 12 hold suprathreshold voxels; partially reproduced when at least one of the four regions does so in all
three conditions; not reproduced otherwise.''')
C('fig4-fmri-feedback-right-network','''The two conditions with fMRI feedback (fMRI-NF and EEG-fMRI-NF) activate the right inferior frontal
gyrus, right inferior parietal lobule, right insula, right supramarginal gyrus and right superior temporal gyrus. The paper
does not list these regions for EEG-NF.''','Results, fMRI data analysis, paragraph 2; Figure 4',
'''fMRI-NF and EEG-fMRI-NF exhibited significant activations ( p < 0.05, FWE corrected) in the right inferior frontal gyrus (pars
ocularis, BA44), right inferior parietal lobule (BA40), right insula (BA47), in the right supramarginal gyrus (BA2), right
superior temporal gyrus (BA42).''',
stats=[T('','second-level GLM, TASK > REST','',0.05,N9,'<')],
criterion=G+'''There are 10 cases (five regions in B and in C). Reproduced when all 10 hold suprathreshold voxels;
partially reproduced when at least 5 do; not reproduced otherwise. Which of the five regions EEG-NF activates is reported and
does not decide the outcome, since the paper is silent on it.''')
C('fig4-fmri-nf-insula-visual','''fMRI-NF activates the left insula and the right visual cortex. The paper lists these regions for no
other condition.''','Results, fMRI data analysis, paragraph 2; Figure 4',
'fMRI-NF exhibited significant activations in the left insula (BA47) and in right visual cortex (BA 19).',
criterion=G+'''Reproduced when both regions hold suprathreshold voxels in B; partially reproduced when one does. The
same regions in A and C are reported and do not decide the outcome.''')
C('fig4-bimodal-m1-mtg-ipl','''EEG-fMRI-NF activates the right primary motor cortex, the right middle temporal gyrus and the left
inferior parietal lobule. The paper lists these regions for no other NF condition.''','Results, fMRI data analysis, paragraph 2; Figure 4',
'''EEG-fMRI-NF exhibited significant activations in the right primary motor cortex (BA3), in the right middle temporal gyrus
(BA37), left IPL (BA40).''',
criterion=G+'''Reproduced when all three regions hold suprathreshold voxels in C; partially reproduced when one or two
do. The paper labels the first region both primary motor cortex and BA3, which is somatosensory, so voxels in the right precentral
or postcentral gyrus count, and each is reported. The same regions in A and B are reported and do not decide the outcome.''')
C('fig4-bimodal-more-widespread','''Group activations are larger and more widespread during EEG-fMRI-NF than during EEG-NF or
fMRI-NF.''','Figure 4 legend',
'EEG-fMRI-NF activations are visually larger and more widespread than EEG-NF or fMRI-NF activations.',
criterion=G+'''The paper judges this by eye from the thresholded maps. The measure here is the number of
suprathreshold voxels in clusters of more than 10 voxels in each map, a count of what the figure shows. Reproduced when C has
more than A and more than B; partially reproduced when it exceeds only one of them. The number of clusters is reported too.''')

# ---------- fMRI laterality
C('fig5-fmri-laterality-nf1','''In the first NF run, whichever its condition, the fMRI laterality index between left and right primary
motor cortex during the task is significantly above zero.''',
'Results, fMRI data analysis, paragraph 3; Figure 5 (right); Figure 9 (fMRI online, NF1)',
'''The fMRI laterality change was significant in NF1 run [ t (8) = 4.4832, p = 0.0020].''',
stats=[T('NF1 against 0, as in the Results and Figure 9',OT,'t(8) = 4.4832',0.002,N9),
       T('NF1 against 0, as in the Figure 5 legend',OT,'t(8) = 4.1067',0.0026,N9)],
criterion='''The index is fMRI_lat(v) = Bleft(v)/mean Bleft(previous rest) - Bright(v)/mean Bright(previous rest)
(Methods, Real-time data processing, last equation), with B the mean signal of the ROI at volume v and the rest mean taken over
the last six volumes of the previous rest block. The left ROI is a box of 9 x 9 x 3 voxels (18 x 18 x 12 mm) centered on the left
M1 voxel with the highest t in the MLOC run, and the right ROI is its mirror image in the sagittal plane (Methods, Protocol,
paragraph after the run list). NF blocks are averaged over their last six volumes of 10 (Methods, fMRI data
analysis), then over blocks, giving one value per participant and run. The test is a t-test against zero (Figure 9,
"Different from 0"), two-sided, as the printed t and p imply. Reproduced when the NF1 mean is above zero with p < 0.05.
'''+TEND+''' The Figure 5 bar for NF1, read by eye, is about 0.19 in percent, for comparison only.
Open details.
(1) The excluded participant, readings as in fig4-motor-execution.
(2) Smoothing in time. The online index was averaged over the last three volumes, and the Methods do not say whether the offline
index was. Readings are (a) no such averaging, (b) averaging over the current and two previous volumes.
(3) The images. Readings are (a) slice-time corrected and realigned images without spatial smoothing, as for the online index,
(b) the same images after the 8 mm smoothing of the offline pipeline.
(4) The mirror plane. Readings are (a) the midline of the image grid, (b) the participant's anatomical midline.
(5) The left M1 search area for the peak, which is not defined. Readings are (a) the left precentral gyrus of an
atlas, (b) the left precentral and postcentral gyri. If the dataset supplies the ROI masks used in the experiment, those
are the paper's ROIs and settle (4) and (5). Otherwise the MLOC t-map comes from the first-level GLM of the Methods, in place of
the scanner console's map.
Figure 9 calls this feature "online". If the dataset holds the scores computed during the runs, the same test on them
is shown as a variant; the Methods' offline index decides.''')
FL='''Laterality index, participants, open details and readings as in fig5-fmri-laterality-nf1. '''
C('fig5-fmri-laterality-declines','''The fMRI laterality index falls over the NF runs and is significantly higher in the first NF run than in
the third.''','Results, fMRI data analysis, paragraph 3; Figure 5 (right); Figure 9 (fMRI online, NF1 vs NF3)',
'''fMRI laterality change was significantly different between NF1 and NF3 [ t (8) = 3.3351, p = 0.0103], which suggests that fMRI
laterality tended to worsen over the course of the experiment.''',
stats=[T('',PT,'t(8) = 3.3351',0.0103,N9)],
criterion=FL+'''Runs are taken in the order they were made. Two-sided paired t-test of NF1 against NF3 (Methods, fMRI data
analysis). Reproduced when NF1 is higher with p < 0.05. '''+TEND)
C('fig5-fmri-laterality-no-condition-difference','''The fMRI laterality index does not differ significantly between any two of the three NF
conditions, and it varies widely between participants.''','Results, fMRI data analysis, paragraph 3; Figure 5 (left); Figure 9 (fMRI online, Inter NF conditions)',
'''fMRI laterality in the primary motor cortex showed high variability across subjects. Therefore the comparison between each pair
of conditions did not show any significant difference.''',
criterion=FL+'''A claim of absence, judged on the paper's test, two-sided paired t-tests of A against B, B against C and A
against C at p < 0.05 with no correction for multiple comparisons, as none is mentioned (Methods, fMRI data analysis).
Reproduced when none is significant, not reproduced when any is. The mean differences, the standard deviation of each condition and the
repeated measures ANOVA the Methods name are reported.''')
C('fig5-eeg-nf-right-m1-negative','''During EEG-NF the group mean activity is negative in the right motor ROI and close to zero in the left motor
ROI, which explains why the fMRI laterality is higher in EEG-NF than in EEG-fMRI-NF.''','Results, fMRI data analysis, paragraph 3',
'''the higher level of activity observed during EEG-NF (A) as compared to EEG-fMRI-NF (C) is due to the fact that the group mean activity
during EEG-NF was negative in the right hemisphere ROI, though it was close to zero in the left hemisphere ROI''',
criterion=FL+'''For condition A, the activity of each ROI is its own term of the index minus 1 (signal over the previous rest
baseline, minus 1), averaged as the index is. The paper gives no test and no size for "close to zero". Reproduced when, in A, the group mean
is negative in the right ROI, the left mean is smaller in absolute value than the right mean, and the mean laterality is higher in A than in C;
partially reproduced when the right mean is negative and one of the other two holds; not reproduced otherwise. One-sample t-tests of
each ROI are reported.''')
C('fig9-fmri-laterality-nf1-above-mipre','''The fMRI laterality index is significantly higher in the first NF run than in the motor imagery run before
neurofeedback.''','Figure 9 (fMRI online, NF1 vs MI_pre)',
inferred='Read from the cell of the table in Figure 9; no sentence of the text states this comparison.',
stats=[T('',PT,'t(7) = 3.0138',0.0196,N8)],
criterion=FL+'''The index in MI_pre is computed over its imagery blocks in the same way. Two-sided paired t-test over the
participants with MI_pre. Reproduced when NF1 is higher with p < 0.05. '''+TEND)

# ---------- posthoc fMRI
C('fig6-anova-condition','''The level of fMRI activation in each participant's strongest left motor cluster depends on the NF
condition.''','Results, fMRI data analysis, paragraph 4; Figure 6 (left)',
'One-way repeated measure ANOVA yielded a significant effect of the NF conditions [ F (2, 8) = 5.4; p = 0.0162].',
stats=[T('','one-way repeated measures ANOVA','F(2, 8) = 5.4',0.0162,N9)],
criterion='''Post-hoc fMRI measure, from Methods, fMRI data analysis. For each participant a GLM is run on the concatenation of
MI_pre, the three NF runs and MI_post (only the NF runs for a participant without MI_pre), and the ROI is a 3 x 3 x 3 voxel box around the maximum of the
T-map (TASK > REST, p < 0.05 FWE corrected, k > 10), constrained to the left motor area. In each run the registered signal is high-pass
filtered (100 s), averaged in the ROI and turned into percent signal change (Broi(v) - m)/m, with m the mean of Broi over the run, then
averaged over the last six volumes of each task block and over blocks. The test is a one-way repeated measures ANOVA over A, B and C on 9
participants. Reproduced when p < 0.05 for the condition effect; partially reproduced when p is from 0.05 to below 0.1 (the band Figure 9 calls a
tendency); not reproduced otherwise. The printed p fits degrees of freedom (2, 16), those of this design, and not the printed (2, 8).
Open details.
(1) The excluded participant, readings as in fig4-motor-execution.
(2) The left motor area. Readings are (a) the left precentral gyrus, (b) the left precentral gyrus with the left premotor cortex and
left SMA, as the group maps peak there.
(3) Spatial smoothing of the signal averaged in the ROI, called only "registered". Readings are (a) realigned images without smoothing, (b) with the
8 mm smoothing.
(4) Standardization. "PSC values were standardized to z-scores" does not say over what. Readings are (a) over all
participants and runs together, which leaves every ANOVA and paired t-test as on the raw values, (b) within each participant over that
participant's runs. Standardizing within each condition is not a reading, as it would make every condition mean zero.
(5) The model of the concatenated runs. A separate baseline and high-pass filter for each run, with the regressors of the first-level
GLM, is a standard choice.
A participant with no voxel above the threshold takes the unthresholded maximum in the same area, and is reported.''')
PF='''Post-hoc fMRI measure, open details and readings as in fig6-anova-condition. '''
C('fig6-bimodal-above-eeg-nf','''Activation of the strongest motor cluster is significantly higher during EEG-fMRI-NF than during
EEG-NF.''','Results, fMRI data analysis, paragraph 4; Figure 6 (left)',
'''post-hoc fMRI activations were significantly higher during the EEG-fMRI-NF condition as compared to the EEG-NF condition [ t (8) =
3.8450, p = 0.0049]''',stats=[T('',PT,'t(8) = 3.8450',0.0049,N9)],
criterion=PF+'''Two-sided paired t-test of C against A on 9 participants. Reproduced when C is higher with p < 0.05. '''+TEND+'''
The Figure 6 bars, read by eye, are about 0.47 (A), 0.63 (B) and 0.71 (C) in percent, for comparison only.''')
C('fig6-fmri-nf-not-above-eeg-nf','''Unlike EEG-fMRI-NF, fMRI-NF does not give significantly higher motor fMRI activation than
EEG-NF.''','Conclusion; Figure 9 (fMRI posthoc, A vs B)',
'''we found that MI-related hemodynamic activity was higher during EEG-fMRI-NF than during EEG-NF, unlike fMRI-NF''',
criterion=PF+'''A claim of absence, judged on the paper's test, the two-sided paired t-test of B against A on 9 participants
at p < 0.05. Reproduced when it is not significant, not reproduced when it is. Figure 9 gives it as "n.s. tendency (p < 0.1)", so whether p is
below 0.1 is reported, as are the mean difference and the test of B against C, which Figure 9 gives as not significant.''')
C('fig6-nf-above-mipre','''Motor fMRI activation is significantly higher during fMRI-NF and during EEG-fMRI-NF than during motor imagery
before neurofeedback.''','Results, fMRI data analysis, paragraph 4; Figure 6 (left)',
'''post-hoc fMRI-NF activations were significantly higher than MI_pre activations [ t (7) = 4.0439, p = 0.0049]. EEG-fMRI-NF activations
were significantly higher than MI_pre activations [ t (7) = 4.2320, p = 0.0039]''',
stats=[T('fMRI-NF against MI_pre',PT,'t(7) = 4.0439',0.0049,N8),T('EEG-fMRI-NF against MI_pre',PT,'t(7) = 4.2320',0.0039,N8)],
criterion=PF+'''Two-sided paired t-tests over the 8 participants with MI_pre. Reproduced when both conditions are higher with
p < 0.05; partially reproduced when one is, or when both are higher with p < 0.1 (the band Figure 9 calls a tendency); not reproduced otherwise. EEG-NF against
MI_pre, not significant in Figure 9, is reported.''')
C('fig6-bimodal-above-mipost','''Motor fMRI activation is significantly higher during EEG-fMRI-NF than during motor imagery after
neurofeedback.''','Results, fMRI data analysis, paragraph 4; Figure 6 (left)',
'''EEG-fMRI-NF activations were significantly higher than MI_pre activations [ t (7) = 4.2320, p = 0.0039] and significantly higher than
MI_post activations [ t (7) = 2.8855, p = 0.0235]''',stats=[T('',PT,'t(7) = 2.8855',0.0235,N8)],
criterion=PF+'''Two-sided paired t-test of C against MI_post over the 8 participants with MI_post. Reproduced when C is higher with
p < 0.05. '''+TEND)
C('fig6-first-runs-above-mipre','''Motor fMRI activation is significantly higher in the first and in the second NF run than during motor imagery before
neurofeedback.''','Results, fMRI data analysis, paragraph 4; Figure 6 (right)',
'''NF1 activations were significantly higher than MI_pre activations [ t (7) = 3.4530, p = 0.0106]. NF2 activations were significantly higher than
MI_pre activations [ t (7) = 3.8277''',
stats=[T('NF1 against MI_pre',PT,'t(7) = 3.4530',0.0106,N8),T('NF2 against MI_pre',PT,'t(7) = 3.8277',0.0065,N8)],
criterion=PF+'''Runs are taken in the order they were made. Two-sided paired t-tests over the 8 participants with MI_pre. Reproduced
when both runs are higher with p < 0.05; partially reproduced when one is, or when both are higher with p < 0.1 (the band Figure 9 calls a tendency); not
reproduced otherwise. NF3 against MI_pre, a tendency in Figure 9, is reported. The text prints the second p as "0.0.0065"; Figure 9 has 0.0065.''')
MOD='''MI-related hemodynamic and electrophysiological activity are modulated both during unimodal EEG-NF and fMRI-NF and during bimodal
EEG-fMRI-NF'''
C('fig9-posthoc-fmri-nf-above-zero','''Motor fMRI activation during the task is significantly above zero in each of the three NF
conditions.''','Conclusion; Figure 9 (fMRI posthoc, Different from 0)',MOD,
stats=[T('EEG-NF against 0',OT,'t(8) = 6.7503',0.0001,N9),T('fMRI-NF against 0',OT,'t(8) = 4.6955',0.0016,N9),T('EEG-fMRI-NF against 0',OT,'t(8) = 5.5974',0.0005,N9)],
criterion=PF+'''Two-sided t-test against zero for each of A, B and C on 9 participants. Reproduced when all three means are above
zero with p < 0.05; partially reproduced when one or two are. The test is on the values before standardization, since a z-score's zero is the mean of the values
standardized and not the absence of activation. The t and p values are in Figure 9 only.''')

# ---------- EEG laterality
C('fig7-eeg-laterality-nf2','''In the second NF run, whichever its condition, the EEG laterality index between C1 and C2 in the mu band (8 to 12 Hz)
is significantly above zero.''','Results, EEG data analysis, paragraph 1; Figure 7 (right); Figure 9 (EEG online, NF2)',
'The EEG laterality change was significant in the second NF run [ t (8) = 2.3389, p = 0.0441].',
stats=[T('',OT,'t(8) = 2.3389',0.0441,N9)],
criterion='''The index is eeg_lat(t) = (nLbp(t) - nRbp(t))/(nLbp(t) + nRbp(t)), with nLbp(t) = mean Lbp(previous rest)/Lbp(t) and nRbp
likewise, so that a desynchronization gives a value above 1. Lbp and Rbp are the 8 to 12 Hz band powers at a bipolar derivation around C1 and C2,
and the rest mean leaves out the first and last second of the previous rest block (Methods, Real-time data processing, equations 1 to 3 and the text after them). Offline
cleaning, from Methods, EEG data analysis, is gradient and cardioballistic artifact correction by the artifact subtraction method, down-sampling to 200
Hz, an 8 to 30 Hz zero phase Butterworth filter (48 db slope), 1 s segments, and removal of segments affected by motion. NF blocks are averaged from their
first to their nineteenth second, then over blocks. The test is a t-test against zero (Figure 9, "Different from 0"), two-sided, on 9 participants. Reproduced
when the NF2 mean is above zero with p < 0.05. '''+TEND+'''
Open details.
(1) The excluded participant, readings as in fig4-motor-execution.
(2) The bipolar derivation, whose electrodes are not named. Readings are (a) the pair in front of and behind each electrode, FC1 - CP1 and FC2 - CP2, (b) the
pair on either side of it, C3 - Cz and C4 - Cz, (c) the channels C1 and C2 alone, as Figure 1C and the Results speak of laterality between C1 and C2.
(3) The power window. The online index used 2 s windows, the offline data are cut in 1 s segments. Readings are (a) one power value for each
1 s segment, (b) 2 s windows.
(4) Removal of segments affected by motion, for which no rule is given. Readings are (a) the segments marked as bad in the dataset, if it marks any, (b) a standard
peak-to-peak amplitude limit, chosen without looking at the result and stated as an assumption, (c) no removal.
The settings of the offline artifact correction are not given either. If the dataset holds EEG already corrected by the authors, that is used; otherwise the
settings of the online correction (2,000 ms gradient template, four templates for drift, average of 10 pulses, window -100 to 700 ms) stand in for them.
If the dataset holds the scores computed during the runs, the same test on them is shown as a variant, as Figure 9 calls this feature "online".''')
EL='''Laterality index, participants, open details and readings as in fig7-eeg-laterality-nf2. '''
C('fig7-eeg-laterality-improves-ns','''The EEG laterality index tends to rise over the NF runs, but not significantly.''',
'Results, EEG data analysis, paragraph 1; Figure 7 (right)',
'These results also suggest, however without significance, that EEG laterality tended to improve over the course of the experiment.',
criterion=EL+'''Runs are taken in the order they were made. The paper does not say how the tendency is measured. In Figure 7 the means are about
0.018, 0.044 and 0.033, read by eye, so a rise at every step is not meant, and the measure is the mean of NF3 minus that of NF1, which has the sign of the linear trend
over three runs. The tests are the two-sided paired t-tests between the runs at p < 0.05 (Methods, EEG data analysis). Reproduced when NF3 is above NF1 and no pair of
runs differs significantly; partially reproduced when NF3 is significantly above NF1; not reproduced otherwise. Figure 9 gives NF1 against NF2 as a tendency
(p < 0.1), which is reported.''')
C('fig7-eeg-laterality-no-condition-difference','''The EEG laterality index does not differ significantly between any two of the three NF conditions, and it varies
widely between participants.''','Results, EEG data analysis, paragraph 1; Figure 7 (left); Figure 9 (EEG online, Inter NF conditions)',
'''the EEG laterality between C1 and C2 in the μ band showed high variability across subjects. Therefore, the comparison between each pair of
conditions did not show any significant difference.''',
criterion=EL+'''A claim of absence, judged on the paper's test, two-sided paired t-tests of A against B, B against C and A against C at p < 0.05, with no
correction, as none is mentioned (Methods, EEG data analysis). Reproduced when none is significant, not reproduced when any is. The mean differences, the standard deviation of
each condition and the repeated measures ANOVA the Methods name are reported.''')
C('discussion-asymmetric-tendency','''Over the three NF runs EEG laterality tends to improve while fMRI laterality tends to worsen, which the authors take to
suggest that in bimodal NF one feature, possibly the harder one to control, is regulated more.''','Discussion, paragraph 3; Figures 5 and 7 (right)',
'Throughout the consecutive NF runs, EEG laterality tended to improve while fMRI laterality tended to worsen.',
dep=['fig5-fmri-laterality-declines','fig7-eeg-laterality-improves-ns'],
criterion='''Uses the run means of fig5-fmri-laterality-declines and fig7-eeg-laterality-improves-ns, under their readings. Reproduced when the mean of NF3 minus NF1 is
positive for EEG laterality and negative for fMRI laterality; partially reproduced when one of the two holds. The directions alone are judged, as the paper calls them
tendencies. The authors' explanation is an interpretation the paper does not test, and it is not judged.''')

# ---------- posthoc EEG
C('fig9-posthoc-eeg-nf-above-zero','''Task-related change in mu power over the motor regions, after common spatial pattern (CSP) filtering, is
significantly above zero in each of the three NF conditions.''','Conclusion; Figure 9 (EEG posthoc, Different from 0)',MOD,
stats=[T('EEG-NF against 0',OT,'t(8) = 6.8726',0.0001,N9),T('fMRI-NF against 0',OT,'t(8) = 7.1497',0.0001,N9),T('EEG-fMRI-NF against 0',OT,'t(8) = 6.8361',0.0001,N9)],
criterion='''Post-hoc EEG measure, from Methods, EEG data analysis. The EEG is cleaned as in fig7-eeg-laterality-nf2. For each participant CSP filters that best separate mu power between
rest and NF blocks are computed on the concatenation of MI_pre, the three NF runs and MI_post (only the NF runs for a participant without MI_pre), on 18 channels (C3, C4, FC1, FC2, CP1,
CP2, FC5, FC6, CP5, CP6, C1, C2, FC3, FC4, CP3, CP4, C5, C6). If the eigenvalue of the filter that maximizes rest power is greater than the inverse of the eigenvalue of the filter that maximizes
NF power, the first filter is used and the measure is (REST - bandpower)/REST; otherwise the second is used and the measure is (bandpower - REST)/REST. Bandpower is the 8 to 12
Hz power of the filtered data from the periodogram, and REST its average over all rest blocks of the run. Values are averaged from the first to the nineteenth second of each task block, then over
blocks. The test is a two-sided t-test against zero for each of A, B and C on 9 participants, on the values before standardization, as in fig9-posthoc-fmri-nf-above-zero. Reproduced when all three means
are above zero with p < 0.05; partially reproduced when one or two are. The t and p values are in Figure 9 only.
Open details.
(1) The excluded participant and (2) the removal of segments affected by motion, readings as in fig7-eeg-laterality-nf2.
(3) The band of the data the CSP is computed on. Readings are (a) 8 to 12 Hz, as the filters are to separate mu power, (b) the 8 to 30 Hz of the cleaned data.
(4) Standardization, for the paired tests and the ANOVA of the claims that use this measure, readings as in fig6-anova-condition.
The eigenvalues are read as ratios of rest to NF variance, the only form in which one is compared with the inverse of the other. Normalizing each block's covariance by its trace or not is a detail
the paper leaves out; the unnormalized average is used as a standard choice and the other is shown.''')
PE='''Post-hoc EEG measure, open details and readings as in fig9-posthoc-eeg-nf-above-zero. '''
C('fig8-posthoc-eeg-no-difference','''Post-hoc EEG activation does not differ significantly between the three NF conditions, nor between the three NF runs in
order.''','Figure 8 legend; Results, EEG data analysis, paragraph 1',
'There was no significant differences between the three NF conditions (A, B, C) nor between the three NF runs (NF1, NF2, NF3).',
criterion=PE+'''A claim of absence, judged on the paper's test, two-sided paired t-tests between each pair of conditions and each pair of runs on 9 participants at p < 0.05, with no
correction, as none is mentioned (Methods, EEG data analysis). Reproduced when none of the six is significant, not reproduced when any is. The mean differences and the two repeated measures ANOVAs
the Methods name are reported.''')
def multi(cond):
    return PE+f'''Two-sided paired t-tests over the 7 participants with EEG of MI_pre and MI_post. Reproduced when {cond} with p < 0.05; partially reproduced when some but not all are, or when all
are higher with p < 0.1 (the band Figure 9 calls a tendency); not reproduced otherwise.'''
C('fig8-eeg-nf-above-no-nf','''Post-hoc EEG activation is significantly higher during EEG-NF than during motor imagery without neurofeedback, both before and
after the NF runs.''','Results, EEG data analysis, paragraph 1; Figure 8 (left)',
'''post-hoc EEG-NF activations were significantly higher than MI_pre activations [ t (6) = 3.7907, p = 0.0091] and significantly higher than MI_post activations [ t (6) =
2.5392, p = 0.0441]''',stats=[T('EEG-NF against MI_pre',PT,'t(6) = 3.7907',0.0091,N7),T('EEG-NF against MI_post',PT,'t(6) = 2.5392',0.0441,N7)],
criterion=multi('A is higher than MI_pre and than MI_post, each'))
C('fig8-fmri-nf-above-no-nf','''Post-hoc EEG activation is significantly higher during fMRI-NF than during motor imagery without neurofeedback, both before
and after the NF runs.''','Results, EEG data analysis, paragraph 1; Figure 8 (left)',
'''Post-hoc fMRI-NF activations were significantly higher than MI_pre activations [ t (6) = 6.5824, p = 0.0006] and significantly higher than MI_post activations [ t (6) =
2.5195, p = 0.0453]''',stats=[T('fMRI-NF against MI_pre',PT,'t(6) = 6.5824',0.0006,N7),T('fMRI-NF against MI_post',PT,'t(6) = 2.5195',0.0453,N7)],
criterion=multi('B is higher than MI_pre and than MI_post, each'))
C('fig8-bimodal-above-mipre','''Post-hoc EEG activation is significantly higher during EEG-fMRI-NF than during motor imagery before
neurofeedback.''','Results, EEG data analysis, paragraph 1; Figure 8 (left)',
'Post-hoc EEG-fMRI-NF activations were significantly higher than MI_pre activations [ t (6) = 3.7269, p = 0.0098].',
stats=[T('',PT,'t(6) = 3.7269',0.0098,N7)],
criterion=PE+'''Two-sided paired t-test of C against MI_pre over the 7 participants with EEG of MI_pre. Reproduced when C is higher with p < 0.05. '''+TEND+''' C against MI_post, not significant in Figure 9, is reported.''')
C('fig8-nf-runs-above-mipre','''Post-hoc EEG activation is significantly higher in each of the three NF runs, taken in order, than during motor imagery before
neurofeedback.''','Results, EEG data analysis, paragraph 1; Figure 8 (right)',
'''NF1 activations were significantly higher than MI_pre activations [ t (6) = 3.1184, p = 0.0206]. NF2 activations were significantly higher than MI_pre activations [ t (6) =
4.8018, p = 0.0030]. NF3 activations were significantly higher than MI_pre activations [ t (6) = 6.1116, p = 0.0009]''',
stats=[T('NF1 against MI_pre',PT,'t(6) = 3.1184',0.0206,N7),T('NF2 against MI_pre',PT,'t(6) = 4.8018',0.003,N7),T('NF3 against MI_pre',PT,'t(6) = 6.1116',0.0009,N7)],
criterion=multi('NF1, NF2 and NF3 are each higher than MI_pre'))
C('fig8-nf3-above-mipost','''Post-hoc EEG activation is significantly higher in the third NF run than during motor imagery after
neurofeedback.''','Results, EEG data analysis, paragraph 1; Figure 8 (right)',
'''NF3 activations were significantly higher than MI_pre activations [ t (6) = 6.1116, p = 0.0009] and significantly higher than MI_post activations [ t (6) = 3.2035, p =
0.0185]''',stats=[T('',PT,'t(6) = 3.2035',0.0185,N7)],
criterion=PE+'''Two-sided paired t-test of NF3 against MI_post over the 7 participants with EEG of MI_post. Reproduced when NF3 is higher with p < 0.05. '''+TEND+''' NF1 and NF2 against MI_post, not significant in
Figure 9, are reported.''')
C('fig9-imagery-without-nf-above-zero','''During motor imagery without neurofeedback, before and after the NF runs, the post-hoc fMRI activation is significantly above zero while the
post-hoc EEG activation is not.''','Figure 9 (EEG posthoc and fMRI posthoc, Different from 0, MI_pre and MI_post)',
inferred='Read from four cells of the table in Figure 9; no sentence of the text states these tests.',
stats=[T('fMRI, MI_pre against 0',OT,'t(7) = 5.4097',0.001,N8),T('fMRI, MI_post against 0',OT,'t(7) = 5.9860',0.0005,N8)],
criterion='''Post-hoc fMRI measure as in fig6-anova-condition and post-hoc EEG measure as in fig9-posthoc-eeg-nf-above-zero, with their open details and readings. Two-sided t-tests against zero on the values
before standardization, over 8 participants for fMRI and 7 for EEG. Reproduced when both fMRI means are above zero with p < 0.05 and neither EEG test is significant; partially reproduced when both fMRI tests
hold and an EEG test is significant, or when one fMRI test holds and neither EEG test is significant; not reproduced otherwise.''')

# ---------- questionnaire
Q=''' Counted from the questionnaire answers of all 10 participants (Results, Questionnaire). The counts are whole numbers of people, so the tolerance is zero. The paper gives neither the wording of the
questions nor the answer scale. If the dataset holds answers on a scale, the readings for a "yes" are (a) any answer on that side of the midpoint, (b) the scale's own label for it.'''
P='participants'
QS='Results, Questionnaire'
C('questionnaire-one-task','''Seven of ten participants did not feel that the bimodal EEG-fMRI-NF run asked them to perform two regulation
tasks.''',QS,'Seven participants out of 10 reported that they did not feel like they had to perform two regulation tasks.',
expected=[('participants who did not feel they had two regulation tasks',7,0,P)],criterion='Reproduced when the count matches.'+Q)
C('questionnaire-fmri-easier','''Six participants found fMRI easier to control than EEG, three found EEG easier, and one found no
difference.''',QS,'Six participants found that fMRI was easier to control than EEG; three found that EEG was easier; one found no difference.',
expected=[('participants who found fMRI easier',6,0,P),('participants who found EEG easier',3,0,P),('participants who found no difference',1,0,P)],
criterion='Reproduced when all three counts match; partially reproduced when they differ but more participants found fMRI easier than EEG.'+Q)
C('questionnaire-equal-attention','''Eight of ten participants paid the same attention to both dimensions of the bimodal feedback, and the other two looked more at the one that was
harder for them to control.''',QS,
'''Eight participants out of ten reported to have paid the same attention to both dimensions during the EEG-fMRI-NF condition, the two others reported they looked more are the dimension that was harder
for them to control''',
expected=[('participants who paid the same attention to both dimensions',8,0,P),('participants who looked more at the harder dimension',2,0,P)],
criterion='Reproduced when both counts match; partially reproduced when one does.'+Q)
C('questionnaire-fmri-update-slow','''Five of ten participants found the update rate of the fMRI feedback slow.''',QS,
'Five participants out of 10 reported that fMRI update rate was slow.',
expected=[('participants who found the fMRI update rate slow',5,0,P)],criterion='Reproduced when the count matches.'+Q)
s=''.join(out).replace('    statistic: \n','')
open('claims/perronnet-2017.yaml','w').write(s)
E
python $TMPDIR/gen.py; python tools/claims_check.py claims/perronnet-2017.yaml paper/10.3389-fnhum.2017.00193.txt
grep -nE '—|\brather\b' -i claims/perronnet-2017.yaml; awk 'length>101' claims/perronnet-2017.yaml | wc -l
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/perronnet-2017.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')],len({x['id'] for x in c}))
E
git status --short | head; head -110 claims/perronnet-2017.yaml | tail -55
```

Result: not kept, because it reads the paper's text.

**Agent**

The eight values the checker flags are printed only inside the Figure 9 image, and all eight match the table I read there. I'll note that in the file header and check the author list against the XML.

**Agent calls Bash**

```bash
grep -oE '<contrib contrib-type="author".{0,400}' $TMPDIR/p.xml | grep -oE '<surname>[^<]*' | tr '\n' ' '
python - <<'E'
p='claims/perronnet-2017.yaml'
s=open(p).read()
a="# journal's page. Figure 9 is a table of every t-test and is the only place some results are given.\n"
assert a in s
s=s.replace(a,a+'''# The eight p-values tools/claims_check.py does not find in the text (in the three claims whose ids
# start with "fig9-posthoc" or "fig9-fmri", and in fig9-imagery-without-nf-above-zero) are printed
# there and were confirmed by reading it.
'''.replace('in the three claims whose ids\n# start with "fig9-posthoc" or "fig9-fmri", and in fig9-imagery-without-nf-above-zero','in the four claims whose ids start\n# with "fig9"'))
open(p,'w').write(s)
E
python tools/claims_check.py claims/perronnet-2017.yaml paper/10.3389-fnhum.2017.00193.txt | tail -1; head -30 claims/perronnet-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/perronnet-2017.yaml` with 34 claims. All 32 quotes pass the checker and the file fits the schema. The checker still exits non-zero because it can't find eight p-values in the text. Those are printed only in the image of Figure 9, and I confirmed each one there.

## Text read
- **Version:** the version of record (PMC5397479), read in full from the text under `paper/`.
- **Gaps in that text:** it drops the four equations defining the laterality indices, and all figure content; there is no PDF. I read the equations from PubMed Central's XML and Figures 4 to 9 from the journal's page.
- **Supplement and code:** the XML lists no supplement, and the paper links no code or data deposit.
- **Not read:** the methods papers it cites, and the dataset's data and files.

## Claims

| | Count |
|---|---|
| Claims | 34 |
| With a quote | 32 |
| With an `inferred` note (Figure 9 only) | 2 |
| With statistics | 20 |
| With expected values (questionnaire counts, zero tolerance) | 4 |
| With a criterion | 34 |

Most claims are judged on direction and significance. "Partially reproduced" often uses p < 0.1, the band Figure 9 calls a tendency.

## Details the paper leaves open, with the readings named
- **Excluded participant:** one of the two without `MI_pre` and `MI_post`; either the one with more head motion, or the other.
- **Group maps:**
  - one-sample or full mixed-effects model
  - voxel-level or cluster-level FWE correction
  - macroanatomical or Brodmann-type atlas
- **fMRI laterality:**
  - with or without averaging over three volumes
  - unsmoothed or smoothed images
  - mirror plane at the image midline or the anatomical midline
  - peak search in the precentral gyrus alone, or with the postcentral gyrus
- **Post-hoc fMRI:**
  - left motor area as the precentral gyrus alone, or with premotor cortex and SMA
  - unsmoothed or smoothed signal
  - z-scores over all values, or within each participant
- **EEG laterality:**
  - derivation as FC1-CP1/FC2-CP2, C3-Cz/C4-Cz, or C1/C2 alone
  - 1 s or 2 s power windows
  - motion rejection by the dataset's marks, a standard amplitude limit, or none
- **Post-hoc EEG:** spatial filters computed on 8 to 12 Hz or 8 to 30 Hz data; z-scoring as for fMRI.
- **Questionnaire:** how a scaled answer counts as "yes".

## Missing from the paper
- Offline EEG artifact-correction settings; the online settings stand in.
- The questionnaire's wording and answer scale.
- The analysis pipeline, AutoMRI, is proprietary.

## Errors in the paper, noted in the file
- **NF1 fMRI laterality:** t is 4.4832 in the Results and Figure 9 but 4.1067 in the Figure 5 legend. Only the first agrees with its p-value.
- **NF2 EEG laterality:** the printed p of 0.0441 should be about 0.048 for its t; still below 0.05.
- **ANOVA:** the p-value for F(2, 8) fits (2, 16) degrees of freedom.

## End of run

30 turns, 4 minutes, $1.76 at API prices, result: success.
