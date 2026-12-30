# lanfranco-2025 · claims · run 50728802638

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; head -30 paper/*.txt; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2503629122.txt",
 "offset": 30,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2503629122.txt",
 "offset": 279,
 "limit": 600
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text with Methods and the SI appendix is present. Next I'll check the dataset record and how other claims files handle code that sits in the dataset itself.

**Agent calls Bash**

```bash
cat papers/datasets/lanfranco-2025.yaml 2>/dev/null; ls | head -30; grep -rl "fm96c" --include=*.yaml --include=*.json . 2>/dev/null | grep -v transcripts | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1073/pnas.2503629122
title: Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception
datasets:
- archive: osf
  id: fm96c
  relation: primary
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/osf-fm96c.yaml; python3 -c "
import json;d=json.load(open('targets/osf.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import sys
for t in (items if isinstance(items,list) else items.values()):
  if 'fm96c' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
"; grep -n -i "osf" docs/archives.md | head -30
```

```
# Whether each paper OSF:fm96c names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: fm96c
date: '2026-12-21'
papers:
- doi: 10.1073/pnas.2503629122
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - OSF:6uzga
  verdict: primary
  by: agent
  reason: The paper's data statement gives this OSF project as its data and code, and the project shares the paper's title, authors and its Experiment 1, 2, 3 and control folders. OSF:6uzga, the other dataset the checks found, is the dockerHDDM software preprint cited as a reference, not data.
  evidence:
  - source: Data, Materials, and Software Availability
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; ls schemas; grep -l "osf" claims/*.yaml | head -3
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

[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"; head -40 claims/elliott-2026.yaml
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
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print(list(s['properties']))"
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 83 more lines not kept]
```

**Agent**

Text is complete (main, Methods, SI). I'll check the SI figure pages for details the text leaves out (asynchrony levels in Experiments 2 and 3, direction in Fig. S3A).

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2503629122.supp-pnas.2503629122.sapp.pdf",
 "pages": "9-11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import fitz
d=fitz.open('paper/10.1073-pnas.2503629122.supp-pnas.2503629122.sapp.pdf')
for i in [6,7,8,9,10]:
  d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')
print('ok')"; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import pypdfium2" 2>&1; pip list 2>/dev/null | grep -i -E "pdf|mupdf|pillow"; which mutool gs convert magick
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
```

**Agent calls Bash**

```bash
pip install --target $TMPDIR/py pymupdf -q 2>&1 | tail -2; PYTHONPATH=$TMPDIR/py python3 -c "
import fitz,os
d=fitz.open('paper/10.1073-pnas.2503629122.supp-pnas.2503629122.sapp.pdf')
for i in [6,7,8,9,10]:
  d[i].get_pixmap(dpi=100).save(os.environ['TMPDIR']+f'/p{i+1}.png')
print('ok')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9.png"
}
```

Result: no output.

**Agent calls Write**

```json
{
 "file_path": "claims/lanfranco-2025.yaml",
 "content": "# Claims for Lanfranco, Katyal, Hagerdal, Luan, Nos and Ehrsson (2025), PNAS 122,\n# \"Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception\",\n# doi:10.1073/pnas.2503629122, tested on OSF:fm96c (relation primary).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or\n# files; only its title and description on the archive were read.\n#\n# Text read: the version of record as open access JATS from Europe PMC (PMC12704745), with main\n# text, figure legends, Materials and Methods, and its one supplement, the SI Appendix\n# (pnas.2503629122.sapp.pdf: SI Materials and Methods, Figs. S1 to S5, Tables S1 and S2), read as\n# extracted text. SI pages 9 to 11 (Figs. S3 to S5) were opened as images to read axis labels the\n# text does not give: the asynchrony levels of Experiments 2 and 3, and which experiment is higher\n# in Fig. S3A. The main-text figures were not available as images; their legends were read.\n#\n# Code. The paper gives one place for code, \"The data along with custom code can be accessed\n# through the Open Science Framework (https://osf.io/fm96c/)\", which is the dataset itself. It was\n# not opened, under the rule that a reader does not look at the dataset's files, so no choice below\n# is settled from the paper's code. The author may read that code and should follow it where the\n# claims below name a detail as open, citing it. The SI names the published toolboxes the analysis\n# adapted, Maniscalco and Lau's type-2 SDT code (columbia.edu/~bsm2105/type2sdt) for meta-d' by\n# maximum likelihood and Fleming's HMeta-d (github.com/metacoglab/HMeta-d) for the hierarchical\n# M-ratio, and for Experiment 3 HDDM (Wiecki et al. 2013) run through dockerHDDM (OSF:6uzga, a\n# software preprint, not data) and the v-ratio of Desender et al. (2022).\n#\n# Data the paper used (Materials and Methods; SI Materials and Methods). Healthy adults who passed\n# a rubber hand illusion (RHI) inclusion test (Botvinick and Cohen questionnaire, Table S1; mean\n# of Q1 to Q3 above 1 and more than 1 above the mean of Q4 to Q9). Each trial, three robot arms\n# tapped the hidden real right index finger and two right rubber hands; one rubber hand was tapped\n# synchronously with the real hand, the other at an asynchrony; the participant chose which rubber\n# hand felt most like their own (2AFC, left or right arrow, 3 s window), then rated the clarity of\n# that experience on a 3-point Perceptual Awareness Scale (PAS; 1 unclear, 2 vague, 3 clear).\n# - Experiment 1. 32 of 38 recruited. Six taps in 12 s; asynchronies 18, 31, 52, 88 and 150 ms;\n#   the asynchronous hand left in half the trials and right in the other half; 300 trials (six\n#   blocks of 60, 60 per asynchrony).\n# - Control Experiment 1. 32 of 35. As Experiment 1 with both rubber hands rotated 90 degrees\n#   clockwise.\n# - Control Experiment 2. 32 of 33. As Experiment 1 with two wooden blocks in place of the rubber\n#   hands; the task is to report which block was tapped synchronously (visuotactile simultaneity)\n#   and rate clarity on the PAS.\n# - Experiment 2. 44 of 53 (main text; the SI says 45; the ANOVA degrees of freedom, 6 and 258,\n#   fit 44). As Experiment 1 with 3, 6 or 9 touches (6, 12 or 18 s) crossed with four asynchronies,\n#   18, 36, 72 and 144 ms (Fig. S4 axes; no sentence lists them).\n# - Experiment 3. 99 recruited, 75 passed inclusion, 65 kept after excluding those with more than\n#   5% missing responses; post-decision response times of the first 24 were lost, leaving 41 for\n#   the v-ratio. Stimulation up to 30 s (about 15 touches), stopped at the 2AFC response, which\n#   was to be made as soon as ownership was felt; PAS within 3 s, as fast as possible; 480 trials\n#   (eight blocks of 60); asynchronies 18, 36, 72 and 144 ms (Fig. S5 axes). Measured per trial:\n#   decision response time from the first touch to the 2AFC response, and post-decision time from\n#   the 2AFC response to the PAS rating.\n#\n# Measures, from the Methods and SI Methods.\n# - Body ownership sensitivity d' per participant and condition, 2AFC formula\n#   d' = (1/sqrt 2)(Z(H) - Z(FA)); a hit is choosing the right rubber hand when it was synchronous,\n#   a false alarm choosing the right rubber hand when the left was synchronous. Bias\n#   C = -(1/2)(Z(H) + Z(FA)), positive meaning a bias toward the left rubber hand. Zero counts are\n#   avoided by \"adding or subtracting half a trial\".\n# - Perceptual awareness sensitivity meta-d' by maximum likelihood (Maniscalco and Lau), from the\n#   2AFC choice and the PAS rating; metacognitive (PAS) bias from the same fit.\n# - Perceptual awareness efficiency M-ratio (meta-d'/d') by hierarchical Bayesian estimation\n#   (HMeta-d, JAGS, three chains of 10,000 iterations with 1,000 burn-in); conditions compared by\n#   whether the 95% HDI of the difference of group-level log M-ratio includes zero.\n# - Statistics. Frequentist and Bayesian repeated-measures ANOVAs, Greenhouse-Geisser correction\n#   where Mauchly's test shows a violation of sphericity; one-sided one-sample t-tests against 0;\n#   Bayesian t-tests with a Cauchy prior of width 0.707; Bayesian ANOVAs with r scales 0.5 fixed,\n#   1 random, 0.354 covariates. Experiment 3 in R and JASP, ANOVAs followed by Tukey HSD.\n#\n# Details the paper leaves open, with the readings each criterion names:\n# - Edge correction. (a) only rates of 0 or 1 are moved by half a trial (Macmillan and Creelman,\n#   the reference cited); (b) half a trial added to every cell (log-linear).\n# - The d' that the tables report. The Methods give the 2AFC formula; the note to Table S2 and the\n#   legend of Fig. S3 say the values come from the maximum likelihood type-2 SDT fit, whose d' is\n#   Z(H) - Z(FA) without the 1/sqrt 2. Both are named where a d' value is matched.\n# - meta-d' fit. Whether the fit pads the response counts (none, or the type2sdt default of\n#   1/(2 times the number of ratings) per cell), and which stimulus is S1 (left or right\n#   synchronous); the second cannot change meta-d'.\n# - Hierarchical M-ratio. (a) a separate group fit per condition, differences taken between the\n#   group-level posteriors; (b) one repeated-measures fit over the conditions (the paper says \"a\n#   Bayesian hierarchical model ... adapted for multiple comparisons\").\n# - Single-subject M-ratio for the Bayesian ANOVAs. The maximum likelihood meta-d'/d' of each\n#   participant and condition (Table S2 gives these for Experiment 1).\n# - Experiment 2 post hoc tests after the touch effect. (a) Tukey HSD, as the main-text Methods\n#   name for ANOVAs on \"number of touches\"; (b) paired t-tests, Bonferroni corrected.\n# - Experiment 2 per touch level tests against zero. (a) d' and meta-d' from all trials of a touch\n#   level, pooled over asynchronies; (b) the mean over asynchronies of the per-condition values.\n# - Experiment 3 HDDM. Accuracy coding (upper bound the choice of the synchronous hand) or stimulus\n#   coding with a free starting point; drift and boundary vary with asynchrony (as Fig. 5B and C\n#   show both by asynchrony); treatment of missing and outlying response times.\n# - Experiment 3 v-ratio. The main text defines it as post-decisional drift (PAS) over the 2AFC\n#   drift, the SI as the inverse; Desender et al. (2022), the method cited, define post-decision\n#   drift over decision drift, read here as the main reading. How the post-decision model is fitted\n#   follows that method.\n# - Experiment 3 ANOVAs, called \"one-way ANOVA\" in Fig. S5. Their error degrees of freedom (120,\n#   156, 176) do not match a repeated-measures design on 65 or 41 participants; (a) a one-way\n#   ANOVA on per-participant values with asynchrony as a between-groups factor; (b) a one-way\n#   repeated-measures ANOVA.\n# - Fig. S5C names the second asynchrony 36 ms in its legend and axis; the main text names none\n#   for Experiment 3.\n#\n# Inconsistencies in the paper, recorded and not resolved here. The text says the 31 ms meta-d'\n# Bayes factor exceeds 10 while Fig. 2F gives 6.8 to 11.6 across priors and the Fig. 2E legend\n# calls it substantial; Control Experiment 2's 88 ms effect is printed d = 0.183 with t(31) = 2.206,\n# where t/sqrt(32) would give about 0.39; Experiment 2's meta-d' asynchrony effect has\n# Greenhouse-Geisser degrees of freedom (2.22, 86.95) whose ratio, 39, does not match 44\n# participants; the Fig. S2B legend calls the null hypothesis \"body ownership d' > 0\"; the Fig. S2D\n# legend's sentence on PAS frequencies is garbled.\nschema_version: 2\npaper: doi:10.1073/pnas.2503629122\nclaims:\n- id: exp1-dprime-increases\n  statement: In Experiment 1, body ownership sensitivity (d') increases with visuotactile\n    asynchrony from 18 to 150 ms (repeated-measures ANOVA, F(4, 124) = 56.2, p < 0.001, partial\n    eta squared 0.644).\n  source: Results, The Sense of Body Ownership Is Sensitive to Asynchronies in Visuotactile\n    Stimulation Starting from 30 ms, paragraph 1; Figure 2A\n  quote: The results from the RHI discrimination task revealed that body ownership sensitivity\n    significantly increased across visuotactile asynchronies ranging from 18 to 150 ms\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(4, 124) = 56.2, partial eta squared = 0.644\n    p: 0.001\n    p_relation: \"<\"\n    n: 32 participants\n  expected:\n  - quantity: F of the asynchrony effect on d'\n    value: 56.2\n    tolerance: 5.62\n  - quantity: partial eta squared of the asynchrony effect on d'\n    value: 0.644\n    tolerance: 0.0644\n  criterion: d' per participant and asynchrony by the 2AFC formula of the Methods (hits and false\n    alarms as defined there; edge correction under reading a or b of the opening comment). A\n    one-way repeated-measures ANOVA over the five asynchronies, Greenhouse-Geisser corrected when\n    Mauchly's test is significant (SI Methods, Statistical analyses). Reproduced when p < 0.001\n    and the F and partial eta squared are within tolerance under a reading; partially reproduced\n    when p < 0.001 and d' rises from 18 to 150 ms but the values are out of tolerance. F and\n    partial eta squared do not depend on the 1/sqrt 2 scaling.\n- id: exp1-dprime-above-chance-from-31ms\n  statement: In Experiment 1, body ownership d' is above zero at 31, 52, 88 and 150 ms of\n    asynchrony (at 31 ms t(31) = 4.79, p < 0.001, d = 0.85), with Bayes factors above 100 in favour\n    of above-chance sensitivity at each of these.\n  source: Results, The Sense of Body Ownership Is Sensitive to Asynchronies in Visuotactile\n    Stimulation Starting from 30 ms, paragraph 1; Figure 2A to 2C\n  quote: Importantly, body ownership showed above-chance sensitivity at 31-ms of visuotactile\n    asynchrony t 31 = 4.79 , P < 0 . 001 , d = 0.85\n  statistics:\n  - about: d' at 31 ms against zero\n    test: one-sided one-sample t-test\n    statistic: t(31) = 4.79, d = 0.85\n    p: 0.001\n    p_relation: \"<\"\n    n: 32 participants\n  expected:\n  - quantity: t of d' against zero at 31 ms\n    value: 4.79\n    tolerance: 0.479\n  - quantity: Cohen's d of d' against zero at 31 ms\n    value: 0.85\n    tolerance: 0.085\n  criterion: Per asynchrony, a one-sided one-sample t-test of participants' d' against 0, and a\n    one-sided Bayesian one-sample t-test with a Cauchy prior of width 0.707 (Methods, Statistical\n    analyses). Reproduced when p < 0.05 at each of 31, 52, 88 and 150 ms, BF+0 > 100 at each, and\n    the 31 ms t and d are within tolerance. Partially reproduced when the four t-tests are\n    significant but a Bayes factor or the 31 ms values miss. The Fig. 2C ranges of BF+0 over\n    priors (31 ms 1,029 to 1,198; 52 ms 7.36e5 to 7.44e5; 88 ms 2.66e8 to 2.67e8; 150 ms 7.58e8\n    to 7.65e8) are reported against the values found.\n- id: exp1-dprime-chance-at-18ms\n  statement: In Experiment 1, body ownership d' at 18 ms of asynchrony does not differ from zero\n    (t(31) = 1.01, p = 0.159, d = 0.18), with anecdotal Bayesian support for the null.\n  source: Results, The Sense of Body Ownership Is Sensitive to Asynchronies in Visuotactile\n    Stimulation Starting from 30 ms, paragraph 1; Figure 2A and 2B\n  quote: but not at 18-ms of asynchrony t 31 = 1.01 , P = 0 . 159 , d = 0.18\n  statistics:\n  - test: one-sided one-sample t-test\n    statistic: t(31) = 1.01, d = 0.18\n    p: 0.159\n    n: 32 participants\n  criterion: A claim of absence, judged on the paper's test, a one-sided one-sample t-test of the\n    18 ms d' against 0 at alpha 0.05. Reproduced when p >= 0.05, not reproduced when p < 0.05; t,\n    d and BF+0 (Cauchy width 0.707) are reported either way.\n- id: exp1-metad-increases\n  statement: In Experiment 1, perceptual awareness sensitivity (meta-d') increases with\n    visuotactile asynchrony from 18 to 150 ms (F(4, 124) = 10, p < 0.001, partial eta squared\n    0.244).\n  source: Results, Perceptual Awareness Is Sensitive to Body Ownership Discrimination Starting from\n    30 ms of Visuotactile Asynchrony, paragraph 1; Figure 2D\n  quote: We found that perceptual awareness sensitivity significantly increased across degrees of\n    visuotactile asynchrony in the 18 to 150 ms range (repeated-measures ANOVA) F ( 4 , 124 ) = 10\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(4, 124) = 10, partial eta squared = 0.244\n    p: 0.001\n    p_relation: \"<\"\n    n: 32 participants\n  expected:\n  - quantity: F of the asynchrony effect on meta-d'\n    value: 10\n    tolerance: 1.0\n  - quantity: partial eta squared of the asynchrony effect on meta-d'\n    value: 0.244\n    tolerance: 0.0244\n  criterion: meta-d' per participant and asynchrony by maximum likelihood from the 2AFC choices and\n    3-point PAS ratings (Maniscalco and Lau, as the SI Methods cite; fit padding none or the\n    toolbox default, opening comment). A one-way repeated-measures ANOVA over the five\n    asynchronies with Greenhouse-Geisser correction when needed. Reproduced when p < 0.001 and F\n    and partial eta squared are within tolerance under a reading; partially reproduced when p <\n    0.001 only.\n- id: exp1-metad-above-chance-from-31ms\n  statement: In Experiment 1, meta-d' is above zero at 31, 52, 88 and 150 ms of asynchrony (at 31\n    ms t(31) = 2.82, p = 0.004, d = 0.5), with Bayes factors above 10 except at 52 ms (BF+0 =\n    4.5).\n  source: Results, Perceptual Awareness Is Sensitive to Body Ownership Discrimination Starting from\n    30 ms of Visuotactile Asynchrony, paragraph 1; Figure 2D to 2F\n  quote: Crucially, perceptual awareness sensitivity was above-chance from 31-ms of visuotactile\n    asynchrony t 31 = 2.82 , P = 0 . 004 , d = 0.5 ... (all BF +0 > 10, except for the 52-ms\n    condition which yielded BF +0 = 4.5\n  statistics:\n  - about: meta-d' at 31 ms against zero\n    test: one-sided one-sample t-test\n    statistic: t(31) = 2.82, d = 0.5\n    p: 0.004\n    n: 32 participants\n  expected:\n  - quantity: t of meta-d' against zero at 31 ms\n    value: 2.82\n    tolerance: 0.282\n  - quantity: Cohen's d of meta-d' against zero at 31 ms\n    value: 0.5\n    tolerance: 0.05\n  - quantity: BF+0 of meta-d' at 52 ms\n    value: 4.5\n    tolerance: 0.45\n  criterion: Per asynchrony, a one-sided one-sample t-test of meta-d' against 0 and a one-sided\n    Bayesian t-test (Cauchy width 0.707). Reproduced when p < 0.05 at each of 31, 52, 88 and 150\n    ms and the 31 ms t and d are within tolerance. The Bayes factors are reported against the\n    text and Fig. 2F (31 ms 6.8 to 11.6, 52 ms 2.18 to 4.53, 88 ms 7,684 to 8,368, 150 ms 726 to\n    859 across priors); since the text's \"above 10\" and Fig. 2F disagree for 31 ms, the Bayes\n    factors decide partial reproduction only, when the t-tests hold but the 52 ms BF+0 is out of\n    tolerance.\n- id: exp1-metad-chance-at-18ms\n  statement: In Experiment 1, meta-d' at 18 ms of asynchrony does not differ from zero (t(31) =\n    -0.346, p = 0.634, d = -0.06).\n  source: Results, Perceptual Awareness Is Sensitive to Body Ownership Discrimination Starting from\n    30 ms of Visuotactile Asynchrony, paragraph 1; Figure 2D\n  quote: but not at 18-ms of asynchrony t 31 = - 0.346 , P = 0 . 634 , d = - 0.06\n  statistics:\n  - test: one-sided one-sample t-test\n    statistic: t(31) = -0.346, d = -0.06\n    p: 0.634\n    n: 32 participants\n  criterion: A claim of absence, judged on the paper's one-sided one-sample t-test of the 18 ms\n    meta-d' against 0 at alpha 0.05. Reproduced when p >= 0.05, not reproduced when p < 0.05; t\n    and d reported either way.\n- id: exp1-table-s2-means\n  statement: Experiment 1 mean d' at 18, 31, 52, 88 and 150 ms is 0.065, 0.268, 0.449, 0.941 and\n    1.535, and mean meta-d' is -0.026, 0.240, 0.244, 0.573 and 0.766.\n  source: SI Appendix, Table S2\n  inferred: Numbers from Table S2 (means and SDs of d', meta-d' and M-ratio by asynchrony, from the\n    maximum likelihood type-2 SDT fit); no sentence states them.\n  expected:\n  - quantity: mean d' at 18 ms\n    value: 0.065\n    tolerance: 0.0065\n  - quantity: mean d' at 31 ms\n    value: 0.268\n    tolerance: 0.0268\n  - quantity: mean d' at 52 ms\n    value: 0.449\n    tolerance: 0.0449\n  - quantity: mean d' at 88 ms\n    value: 0.941\n    tolerance: 0.0941\n  - quantity: mean d' at 150 ms\n    value: 1.535\n    tolerance: 0.1535\n  - quantity: mean meta-d' at 18 ms\n    value: -0.026\n    tolerance: 0.0026\n  - quantity: mean meta-d' at 31 ms\n    value: 0.240\n    tolerance: 0.024\n  - quantity: mean meta-d' at 52 ms\n    value: 0.244\n    tolerance: 0.0244\n  - quantity: mean meta-d' at 88 ms\n    value: 0.573\n    tolerance: 0.0573\n  - quantity: mean meta-d' at 150 ms\n    value: 0.766\n    tolerance: 0.0766\n  criterion: Tolerances are 10% of each mean; the SDs of Table S2 (d' 0.365, 0.317, 0.353, 0.559,\n    0.871; meta-d' 0.433, 0.481, 0.604, 0.587, 0.930) are the spread of participants, not an\n    uncertainty of the mean, and are matched to 10% as well. The d' can be (a) the maximum\n    likelihood fit's d', Z(H) - Z(FA), as the table note says, or (b) the Methods' 2AFC d', with\n    the 1/sqrt 2; each with edge correction a or b, and meta-d' with fit padding none or the\n    toolbox default (opening comment). Reproduced when at least 8 of the 10 means are within\n    tolerance under one reading; partially reproduced for 5 to 7; not reproduced below 5.\n- id: exp1-table-s2-mratio\n  statement: Experiment 1 mean single-subject M-ratio (maximum likelihood) at 18, 31, 52, 88 and\n    150 ms is -0.518, 0.365, 0.829, 0.633 and 0.638, with SDs of 2.194, 3.086, 2.33, 0.639 and 0.775.\n  source: SI Appendix, Table S2\n  inferred: Numbers from Table S2; no sentence states them. The table note says these estimates are\n    noisy and that the hierarchical model was used for the M-ratio hypotheses.\n  expected:\n  - quantity: mean M-ratio at 18 ms\n    value: -0.518\n    tolerance: 0.0518\n  - quantity: mean M-ratio at 31 ms\n    value: 0.365\n    tolerance: 0.0365\n  - quantity: mean M-ratio at 52 ms\n    value: 0.829\n    tolerance: 0.0829\n  - quantity: mean M-ratio at 88 ms\n    value: 0.633\n    tolerance: 0.0633\n  - quantity: mean M-ratio at 150 ms\n    value: 0.638\n    tolerance: 0.0638\n  criterion: M-ratio per participant and asynchrony as meta-d'/d' of the maximum likelihood fit,\n    averaged over participants. Ratios with a d' near zero dominate these means, so the values\n    depend strongly on the edge correction and fit padding; every reading of the opening comment\n    is run. Reproduced when at least 4 of 5 means are within tolerance under one reading;\n    partially reproduced for 2 or 3.\n- id: exp1-mratio-constant\n  statement: In Experiment 1, perceptual awareness efficiency (M-ratio, hierarchical Bayesian\n    estimate) does not differ between asynchronies; every pairwise difference of the group\n    posteriors has a 95% HDI including zero.\n  source: Results, The Proportion of Body Ownership Information that Reaches Conscious Awareness Is\n    Constant Across Visuotactile Asynchronies, paragraph 1; Figure 2G and 2H\n  quote: Consistent with this, we found that all pairwise comparisons between asynchrony conditions\n    (31 ms vs. 18 ms, 52 ms vs. 31 ms, and so on) encompassed zero\n  criterion: A claim of absence, judged on the paper's test. HMeta-d hierarchical fit (JAGS, three\n    chains of 10,000 iterations, 1,000 burn-in; SI Methods), group-level log M-ratio per\n    asynchrony, under reading a (separate fit per condition) or b (one repeated-measures fit) of\n    the opening comment. Reproduced when the 95% HDI of the difference includes zero for every\n    pair of adjacent asynchronies (the pairs Fig. 2H shows); not reproduced when any excludes\n    zero. The other pairs, and the posterior means, are reported. Because the outcome of an\n    absence claim rests on the paper's test and the fit structure is open, both readings are run\n    and the outcome is marked as resting on the reading adopted when they differ.\n- id: exp1-mratio-bayes-anova\n  statement: In Experiment 1, a Bayesian one-way ANOVA on single-subject M-ratios supports no\n    difference between asynchronies (BF01 = 6.199).\n  source: Results, The Proportion of Body Ownership Information that Reaches Conscious Awareness Is\n    Constant Across Visuotactile Asynchronies, paragraph 1\n  quote: A Bayesian one-way ANOVA on the single-subject M-ratio indices supported the observed null\n    difference between asynchronies ( BF 01 = 6.199)\n  expected:\n  - quantity: BF01 of asynchrony on single-subject M-ratio\n    value: 6.199\n    tolerance: 0.62\n  criterion: Single-subject M-ratio as meta-d'/d' of the maximum likelihood fit (Table S2's\n    values); a Bayesian repeated-measures ANOVA with r scale 0.5 for the fixed effect and 1 for\n    the random participant effect (SI Methods, Statistical analyses), as JASP computes it.\n    Reproduced when BF01 is within tolerance under a reading of the opening comment; partially\n    reproduced when BF01 > 3 (moderate evidence for the null) but out of tolerance; not\n    reproduced when BF01 <= 3.\n- id: exp1-bias-left\n  statement: In Experiment 1, the rubber hand bias does not vary across asynchronies (F(4, 124) =\n    0.375, p = 0.826) and is above zero at every asynchrony (all p < 0.004), favouring the left\n    rubber hand, nearer the body midline.\n  source: SI Appendix, Figure S1A\n  quote: Rubber hand bias did not vary significantly across degrees of visuotactile asynchrony\n    (F(4, 124) = 0.375, p= .826), but it was significantly above zero with all degrees of\n    visuotactile asynchrony (all p < 0.004)\n  statistics:\n  - about: asynchrony effect on bias\n    test: repeated-measures ANOVA\n    statistic: F(4, 124) = 0.375\n    p: 0.826\n  - about: bias against zero at each asynchrony\n    test: one-sample t-test\n    p: 0.004\n    p_relation: \"<\"\n  criterion: C = -(1/2)(Z(H) + Z(FA)) per participant and asynchrony (Methods), positive toward the\n    left hand. The absence of variation is judged on a one-way repeated-measures ANOVA at alpha\n    0.05 (reproduced when p >= 0.05). The above-zero part holds when a one-sample t-test against 0\n    gives p < 0.05 at all five asynchronies with positive means. Reproduced when both parts hold;\n    partially reproduced when one does. The sidedness of the bias t-test is not stated; the\n    Methods give one-sided tests for sensitivity, so one-sided is used and two-sided is reported.\n- id: exp1-pas-bias-none\n  statement: In Experiment 1, the PAS (metacognitive) bias does not vary across asynchronies\n    (F(2.28, 70.53) = 2.34, p = 0.091) and does not differ from zero at any asynchrony (all p >\n    0.057).\n  source: SI Appendix, Figure S1B\n  quote: Metacognitive bias did not vary significantly across degrees of visuotactile asynchrony\n    (F(2.28, 70.53) = 2.34, p= .091). PAS report bias did not depart significantly from zero with\n    any degrees of visuotactile asynchrony (all p > 0.057)\n  statistics:\n  - about: asynchrony effect on PAS bias\n    test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.28, 70.53) = 2.34\n    p: 0.091\n  - about: PAS bias against zero at each asynchrony\n    test: one-sample t-test\n    p: 0.057\n    p_relation: \">\"\n  criterion: A claim of absence, judged on the paper's tests at alpha 0.05. Metacognitive bias from\n    the maximum likelihood type-2 fit (SI Methods); the Methods do not define it further, so the\n    fit's type-2 criterion bias is used, and the two candidate definitions the meta-d' toolbox\n    gives (mean type-2 criterion and the type-2 criteria relative to the type-1 criterion) are\n    run. Reproduced when the repeated-measures ANOVA and all five two-sided t-tests against 0 give\n    p >= 0.05; not reproduced when any is significant.\n- id: ce1-dprime-chance\n  statement: With rubber hands rotated 90 degrees (Control Experiment 1), body ownership d' does\n    not vary with asynchrony (F(4, 124) = 0.03, p = 0.99) and never departs from chance (all p >\n    0.329, all BF+0 < 0.27).\n  source: Results, Control Experiment 1 Validates that the Psychophysical Findings Are Driven by\n    Body Ownership Processing, paragraph 1; SI Appendix, Figure S2A to S2C\n  quote: As expected, we found that body ownership sensitivity was unaffected by the degree of\n    asynchrony F ( 4 , 124 ) = 0.03 , P = 0 . 99 , η p 2 = 0 and that it never departed from chance\n    (all P > 0.329; all BF +0 < 0.27\n  statistics:\n  - about: asynchrony effect on d'\n    test: repeated-measures ANOVA\n    statistic: F(4, 124) = 0.03, partial eta squared = 0\n    p: 0.99\n    n: 32 participants\n  - about: d' against zero at each asynchrony\n    test: one-sided one-sample t-test\n    p: 0.329\n    p_relation: \">\"\n  criterion: A claim of absence, judged on the paper's tests. d' as in Experiment 1. Reproduced when\n    the repeated-measures ANOVA gives p >= 0.05 and no one-sided one-sample t-test against 0 gives\n    p < 0.05; not reproduced otherwise. The BF+0 values (Cauchy width 0.707) are reported against\n    the bound 0.27.\n- id: ce1-pas-unclear\n  statement: With rotated rubber hands, PAS ratings show an overwhelming preference for \"unclear\"\n    (1) at every asynchrony.\n  source: Results, Control Experiment 1 Validates that the Psychophysical Findings Are Driven by\n    Body Ownership Processing, paragraph 1; SI Appendix, Figure S2D\n  quote: Notably, perceptual awareness reports across all degrees of visuotactile asynchrony\n    conditions exhibited an overwhelming preference for \"unclear feeling\" (1 on the PAS\n  criterion: Fig. S2D plots the mean number of ratings of each PAS level per asynchrony. The paper\n    sets no threshold for \"overwhelming\". Readings, (a) the mean count of rating 1 exceeds those of\n    2 and of 3 at every asynchrony; (b) rating 1 is more than half of all ratings at every\n    asynchrony. Reproduced when the result holds under a reading; the proportions of each rating\n    are reported per asynchrony.\n- id: ce2-simultaneity-dprime\n  statement: In Control Experiment 2 (wooden blocks, simultaneity task), visuotactile simultaneity\n    sensitivity increases with asynchrony (F(2.12, 65.621) = 36.512, p < 0.001, partial eta squared\n    0.541) and is above zero at every asynchrony (all t(31) > 2.58, all p < 0.007; BF+0 at 18 ms\n    6.224).\n  source: Results, Control Experiment 2 Confirms that Conscious Access Findings Are Specific to Body\n    Ownership, paragraph 1; Figure 3A to 3C\n  quote: We found that visuotactile simultaneity sensitivity increased across visuotactile\n    asynchronies ( F (2.12, 65.621) = 36.512, P < 0.001, ηp 2 = 0.541), showing above-chance\n    sensitivity at all asynchronies all t 31 > 2.58 , all P < 0 . 007\n  statistics:\n  - about: asynchrony effect on simultaneity d'\n    test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.12, 65.621) = 36.512, partial eta squared = 0.541\n    p: 0.001\n    p_relation: \"<\"\n    n: 32 participants\n  - about: simultaneity d' against zero at each asynchrony\n    test: one-sided one-sample t-test\n    statistic: all t(31) > 2.58\n    p: 0.007\n    p_relation: \"<\"\n  expected:\n  - quantity: F of the asynchrony effect on simultaneity d'\n    value: 36.512\n    tolerance: 3.65\n  - quantity: partial eta squared of the asynchrony effect\n    value: 0.541\n    tolerance: 0.0541\n  - quantity: BF+0 of simultaneity d' at 18 ms\n    value: 6.224\n    tolerance: 0.622\n  criterion: d' as in Experiment 1, a hit being the choice of the right block when it was\n    synchronous. Reproduced when the ANOVA gives p < 0.001 with F and partial eta squared within\n    tolerance, and every one-sided t-test against 0 gives p < 0.05 with t > 2.58; partially\n    reproduced when the ANOVA and t-tests are significant but values miss tolerance. BF+0 at 18 ms\n    is reported against 6.224 (Fig. 3C gives 3.96 to 7.4 over priors).\n- id: ce2-metad-flat\n  statement: In Control Experiment 2, perceptual awareness sensitivity does not vary significantly\n    with asynchrony (F(2.44, 75.67) = 2.125, p = 0.116, partial eta squared 0.064).\n  source: Results, Control Experiment 2 Confirms that Conscious Access Findings Are Specific to Body\n    Ownership, paragraph 1; Figure 3D\n  quote: Perceptual awareness sensitivity did not vary significantly across visuotactile\n    asynchronies F ( 2.44 , 75.67 ) = 2.125 , P = 0 . 116 , η p 2 = 0.064\n  statistics:\n  - test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.44, 75.67) = 2.125, partial eta squared = 0.064\n    p: 0.116\n    n: 32 participants\n  criterion: A claim of absence, judged on the paper's repeated-measures ANOVA (Greenhouse-Geisser\n    when Mauchly's test is significant) on maximum likelihood meta-d' at alpha 0.05. Reproduced\n    when p >= 0.05; not reproduced when p < 0.05; F and partial eta squared reported either way.\n- id: ce2-metad-above-chance-52-88\n  statement: In Control Experiment 2, meta-d' is above zero only at 52 ms (t(31) = 1.72, p = 0.048)\n    and 88 ms (t(31) = 2.206, p = 0.017), not at 18, 31 or 150 ms (150 ms p = 0.059).\n  source: Results, Control Experiment 2 Confirms that Conscious Access Findings Are Specific to Body\n    Ownership, paragraph 1; Figure 3D legend\n  quote: showing above-chance sensitivity only at 52 ( t (31) = 1.72, P = 0.048, ( d = (0.303) and\n    88 ms of asynchrony ( t (31) = 2.206, P = 0.017\n  statistics:\n  - about: meta-d' at 52 ms against zero\n    test: one-sided one-sample t-test\n    statistic: t(31) = 1.72, d = 0.303\n    p: 0.048\n  - about: meta-d' at 88 ms against zero\n    test: one-sided one-sample t-test\n    statistic: t(31) = 2.206, d = 0.183\n    p: 0.017\n  - about: meta-d' at 150 ms against zero\n    test: one-sided one-sample t-test\n    p: 0.059\n  expected:\n  - quantity: t of meta-d' at 52 ms\n    value: 1.72\n    tolerance: 0.172\n  - quantity: t of meta-d' at 88 ms\n    value: 2.206\n    tolerance: 0.221\n  criterion: One-sided one-sample t-tests of meta-d' against 0 per asynchrony at alpha 0.05.\n    Reproduced when p < 0.05 at 52 and 88 ms and p >= 0.05 at 18, 31 and 150 ms, with both t\n    within tolerance; partially reproduced when the pattern of significance holds with t out of\n    tolerance, or when it differs at one asynchrony only (the 52 and 150 ms p-values are near\n    0.05). The printed d = 0.183 at 88 ms does not follow from t(31) = 2.206 and is not matched.\n- id: ce2-mratio-88-above-52\n  statement: In Control Experiment 2, M-ratio is credibly higher at 88 ms than at 52 ms (95%\n    credible interval of the difference excludes zero), and no other pair of asynchronies differs.\n  source: Results, Control Experiment 2 Confirms that Conscious Access Findings Are Specific to Body\n    Ownership, paragraph 1; Figure 3G and 3H\n  quote: Perceptual awareness efficiency varied between 52 and 88 ms of visuotactile asynchrony,\n    with a credibly higher M-ratio for the latter\n  criterion: HMeta-d hierarchical fit as in Experiment 1 (reading a or b of the opening comment).\n    Reproduced when the 95% HDI of the difference of group log M-ratio, 88 minus 52 ms, lies above\n    zero and the HDIs of the other adjacent pairs (18 to 31, 31 to 52, 88 to 150 ms; Fig. 3H) include\n    zero; partially reproduced when the 88 against 52 ms difference holds and another pair also\n    excludes zero.\n- id: exp1-vs-ce2-mratio\n  statement: Perceptual awareness efficiency is higher for body ownership (Experiment 1) than for\n    visuotactile simultaneity (Control Experiment 2) (mixed ANOVA, experiment effect F(1, 62) =\n    5.33, p = 0.024, partial eta squared 0.079).\n  source: Results, Control Experiment 2 Confirms that Conscious Access Findings Are Specific to Body\n    Ownership, paragraph 1; SI Appendix, Figure S3C\n  quote: Importantly, perceptual awareness efficiency was significantly higher for body ownership\n    (Experiment 1) than for visuotactile simultaneity (Control Experiment 2; SI Appendix , Fig. S3 ).\n    A mixed repeated-measures ANOVA revealed a significant main effect of the experiment F ( 1 , 62\n    ) = 5.33 , P = 0 . 024 , η p 2 = 0.079\n  statistics:\n  - about: experiment effect on M-ratio\n    test: mixed repeated-measures ANOVA\n    statistic: F(1, 62) = 5.33, partial eta squared = 0.079\n    p: 0.024\n    n: 32 and 32 participants\n  - about: asynchrony effect on M-ratio\n    test: mixed repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.45, 151.95) = 3.25, partial eta squared = 0.05\n    p: 0.032\n  expected:\n  - quantity: F of the experiment effect on M-ratio\n    value: 5.33\n    tolerance: 0.533\n  - quantity: partial eta squared of the experiment effect\n    value: 0.079\n    tolerance: 0.0079\n  criterion: Single-subject M-ratio from the maximum likelihood type-1 and type-2 fit (Fig. S3\n    legend); a mixed ANOVA with experiment between subjects and the five asynchronies within,\n    Greenhouse-Geisser corrected. Reproduced when the experiment effect has p < 0.05 with the\n    Experiment 1 mean higher and F and partial eta squared within tolerance under a reading of the\n    opening comment; partially reproduced when p < 0.05 and Experiment 1 is higher but the values\n    miss tolerance.\n- id: exp1-vs-ce2-dprime\n  statement: Visuotactile simultaneity sensitivity (Control Experiment 2) is higher than body\n    ownership sensitivity (Experiment 1) (experiment effect F(1, 62) = 8.1, p = 0.006), both rise\n    with asynchrony (F(2.23, 138.31) = 84.47, p < 0.001), and there is no interaction (F(4, 248) =\n    1.66, p = 0.16).\n  source: SI Appendix, Figure S3A\n  quote: A mixed repeated-measures ANOVA revealed a main effect of degree of asynchrony (F(2.23,\n    138.31) = 84.47, p< .001, ηp2 = 0.58), and a significant difference between body ownership\n    sensitivity (Experiment 1) and visuotactile simultaneity sensitivity (Control Experiment 2),\n    (F(1, 62) = 8.1, p= .006, ηp2 = 0.116). No interaction was observed (F(4, 248) = 1.66, p= .16\n  statistics:\n  - about: experiment effect on d'\n    test: mixed repeated-measures ANOVA\n    statistic: F(1, 62) = 8.1, partial eta squared = 0.116\n    p: 0.006\n  - about: asynchrony effect on d'\n    test: mixed repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.23, 138.31) = 84.47, partial eta squared = 0.58\n    p: 0.001\n    p_relation: \"<\"\n  - about: experiment by asynchrony interaction\n    test: mixed repeated-measures ANOVA\n    statistic: F(4, 248) = 1.66\n    p: 0.16\n  expected:\n  - quantity: F of the experiment effect on d'\n    value: 8.1\n    tolerance: 0.81\n  criterion: d' from the maximum likelihood fit (Fig. S3 legend) per participant and asynchrony; a\n    mixed ANOVA, experiment between and asynchrony within. The direction, Control Experiment 2\n    higher, is read from the Fig. S3A plot; no sentence states it. Reproduced when the experiment\n    effect has p < 0.05 with Control Experiment 2 higher, F within tolerance, the asynchrony effect\n    p < 0.001, and the interaction p >= 0.05; partially reproduced when the experiment effect and\n    direction hold and another part fails.\n- id: exp1-vs-ce2-metad-same\n  statement: Perceptual awareness sensitivity does not differ between Experiment 1 and Control\n    Experiment 2 (F(1, 62) = 0.011, p = 0.918), while it rises with asynchrony (F(2.53, 156.76) =\n    7.961, p < 0.001).\n  source: SI Appendix, Figure S3B\n  quote: A mixed repeated-measures ANOVA showed a main effect of degree of asynchrony (F(2.53,\n    156.76) = 7.961, p< .001, ηp2 = 0.114), but no difference between Experiment 1 and Control\n    Experiment 2 (F(1, 62) = 0.011, p= .918\n  statistics:\n  - about: experiment effect on meta-d'\n    test: mixed repeated-measures ANOVA\n    statistic: F(1, 62) = 0.011, partial eta squared = 0\n    p: 0.918\n  - about: asynchrony effect on meta-d'\n    test: mixed repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.53, 156.76) = 7.961, partial eta squared = 0.114\n    p: 0.001\n    p_relation: \"<\"\n  criterion: The absence of an experiment effect is judged on the paper's mixed ANOVA on maximum\n    likelihood meta-d' at alpha 0.05 (reproduced when p >= 0.05, with the effect size reported);\n    the asynchrony effect must also give p < 0.001 for full reproduction, else partial.\n- id: exp2-dprime-touches\n  statement: In Experiment 2, body ownership d' increases with the number of touches (3, 6, 9;\n    F(1.615, 69.442) = 22.323, p < 0.001, partial eta squared 0.342), the increase being\n    significant between three and six touches.\n  source: Results, A Close Relationship Holds Between Body Ownership and Perceptual Awareness as the\n    RHI Emerges, paragraph 1; Figure 4A; SI Appendix, Figure S4F\n  quote: As expected, using a repeated-measures ANOVA, we found that body ownership sensitivity\n    significantly increased with the number of touches F ( 1.615 , 69.442 ) = 22.323 , P < 0 . 001\n    , η p 2 = 0 . 342\n  statistics:\n  - test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(1.615, 69.442) = 22.323, partial eta squared = 0.342\n    p: 0.001\n    p_relation: \"<\"\n    n: 44 participants\n  expected:\n  - quantity: F of the touch effect on d'\n    value: 22.323\n    tolerance: 2.23\n  - quantity: partial eta squared of the touch effect on d'\n    value: 0.342\n    tolerance: 0.0342\n  criterion: d' per participant, touch level and asynchrony as in Experiment 1; a two-way\n    repeated-measures ANOVA (touches 3 by asynchrony 4), Greenhouse-Geisser corrected when needed\n    (Methods, Experiment 2, Analyses). Reproduced when the touch effect has p < 0.001 with F and\n    partial eta squared within tolerance, and the three against six touch post hoc comparison is\n    significant at p < 0.05 with six higher (post hoc reading a or b of the opening comment);\n    partially reproduced when the main effect holds but values or the post hoc miss.\n- id: exp2-dprime-asynchrony\n  statement: In Experiment 2, body ownership d' increases with asynchrony (F(1.955, 84.044) =\n    43.179, p < 0.001, partial eta squared 0.501), replicating Experiment 1.\n  source: Results, A Close Relationship Holds Between Body Ownership and Perceptual Awareness as the\n    RHI Emerges, paragraph 1; SI Appendix, Figure S4A to S4D\n  quote: We also replicated the Experiment 1's finding that body ownership sensitivity\n    significantly increased across degrees of visuotactile asynchrony ( F (1.955, 84.044) = 43.179,\n    P < 0.001, ηp 2 = 0.501)\n  statistics:\n  - test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(1.955, 84.044) = 43.179, partial eta squared = 0.501\n    p: 0.001\n    p_relation: \"<\"\n    n: 44 participants\n  expected:\n  - quantity: F of the asynchrony effect on d'\n    value: 43.179\n    tolerance: 4.32\n  - quantity: partial eta squared of the asynchrony effect on d'\n    value: 0.501\n    tolerance: 0.0501\n  criterion: The asynchrony effect of the two-way repeated-measures ANOVA of exp2-dprime-touches.\n    Reproduced when p < 0.001 with F and partial eta squared within tolerance; partially reproduced\n    when p < 0.001 only.\n- id: exp2-dprime-no-interaction\n  statement: In Experiment 2, there is no interaction between number of touches and asynchrony on\n    body ownership d' (F(6, 258) = 1.631, p = 0.139).\n  source: Results, A Close Relationship Holds Between Body Ownership and Perceptual Awareness as the\n    RHI Emerges, paragraph 1\n  quote: There was no interaction between the number of touches and the degree of visuotactile\n    asynchrony ( F ( 6 , 258 ) = 1.631 , P = 0 . 139 , η p 2 = 0 . 037 )\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(6, 258) = 1.631, partial eta squared = 0.037\n    p: 0.139\n    n: 44 participants\n  criterion: A claim of absence, judged on the interaction term of the paper's two-way\n    repeated-measures ANOVA at alpha 0.05 (uncorrected degrees of freedom, as printed; the\n    Greenhouse-Geisser p is reported as a variant). Reproduced when p >= 0.05; not reproduced when\n    p < 0.05.\n- id: exp2-metad-touches\n  statement: In Experiment 2, meta-d' increases with the number of touches (F(2, 86) = 4.02, p =\n    0.018, partial eta squared 0.089), being higher for six than for three touches.\n  source: Results, A Close Relationship Holds Between Body Ownership and Perceptual Awareness as the\n    RHI Emerges, paragraph 1; Figure 4D; SI Appendix, Figure S4K\n  quote: Notably, perceptual awareness sensitivity also significantly increases with the number of\n    touches ( F ( 2 , 86 ) = 4.02 , P = 0 . 018 , η p 2 = 0 . 089 )\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(2, 86) = 4.02, partial eta squared = 0.089\n    p: 0.018\n    n: 44 participants\n  expected:\n  - quantity: F of the touch effect on meta-d'\n    value: 4.02\n    tolerance: 0.402\n  - quantity: partial eta squared of the touch effect on meta-d'\n    value: 0.089\n    tolerance: 0.0089\n  criterion: meta-d' per participant, touch level and asynchrony by maximum likelihood; two-way\n    repeated-measures ANOVA. Reproduced when the touch effect has p < 0.05 with F and partial eta\n    squared within tolerance and the six against three touch post hoc comparison is significant\n    with six higher (reading a or b of the opening comment); partially reproduced when the main\n    effect is significant but the post hoc or values miss. The Fig. S4K plot shows nine touches\n    lower than six; no test of that pair is claimed.\n- id: exp2-metad-asynchrony\n  statement: In Experiment 2, meta-d' increases with asynchrony (F(2.22, 86.95) = 22, p < 0.001,\n    partial eta squared 0.339).\n  source: Results, A Close Relationship Holds Between Body Ownership and Perceptual Awareness as the\n    RHI Emerges, paragraph 1; SI Appendix, Figure S4G to S4J\n  quote: We also found that perceptual awareness sensitivity significantly increased across degrees\n    of visuotactile asynchrony ( F ( 2 . 22 , 86 . 95 ) = 22 , P < 0 . 001 , η p 2 = 0 . 339 )\n  statistics:\n  - test: repeated-measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.22, 86.95) = 22, partial eta squared = 0.339\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: F of the asynchrony effect on meta-d'\n    value: 22\n    tolerance: 2.2\n  - quantity: partial eta squared of the asynchrony effect on meta-d'\n    value: 0.339\n    tolerance: 0.0339\n  criterion: The asynchrony effect of the two-way repeated-measures ANOVA on meta-d'. Reproduced\n    when p < 0.001 with F and partial eta squared within tolerance; partially reproduced when p <\n    0.001 only. The printed degrees of freedom do not fit 44 participants (opening comment); the\n    number of participants entering the test is reported.\n- id: exp2-metad-no-interaction\n  statement: In Experiment 2, there is no interaction between number of touches and asynchrony on\n    meta-d' (F(6, 258) = 1.027, p = 0.408).\n  source: Results, A Close Relationship Holds Between Body Ownership and Perceptual Awareness as the\n    RHI Emerges, paragraph 1\n  quote: we did not find an interaction between number of touches and degree of visuotactile\n    asynchrony ( F ( 6 , 258 ) = 1.027 , P = 0 . 408 , η p 2 = 0 . 023 )\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(6, 258) = 1.027, partial eta squared = 0.023\n    p: 0.408\n    n: 44 participants\n  criterion: A claim of absence, judged on the interaction term of the paper's two-way\n    repeated-measures ANOVA on meta-d' at alpha 0.05. Reproduced when p >= 0.05; not reproduced\n    when p < 0.05.\n- id: exp2-above-zero-each-touch\n  statement: In Experiment 2, both d' and meta-d' are above zero with three, six and nine touches.\n  source: Figure 4A and 4D legends\n  quote: Body ownership d′ was significantly above zero with three, six, and nine touches ...\n    Perceptual awareness meta-d′ was significantly above zero with three, six, and nine touches\n  statistics:\n  - test: one-sided one-sample t-test\n    p: 0.05\n    p_relation: \"<\"\n  criterion: Per touch level, one-sided one-sample t-tests of d' and of meta-d' against 0 at alpha\n    0.05. The per-touch values are (a) computed from all trials of a touch level pooled over the\n    four asynchronies, or (b) the mean of the four per-asynchrony values (opening comment).\n    Reproduced when all six tests are significant under a reading; partially reproduced for four\n    or five.\n- id: exp2-mratio-touches-constant\n  statement: In Experiment 2, M-ratio does not differ between three, six and nine touches (all 95%\n    HDIs of pairwise differences include zero; Bayesian ANOVA BF01 = 5.87).\n  source: Results, The Proportion of Body Ownership Information Accessed by Perceptual Awareness Is\n    Constant Across Varying Levels of Evidence Accumulation, paragraph 1; Figure 4G and 4H\n  quote: The posterior distribution of M-ratio did not vary across touch number conditions ( Fig. 4 G\n    ), nor were there significant differences between pairs of touch conditions ( Fig. 4 H ), as all\n    95% HDIs encompassed zero. A Bayesian one-way ANOVA on the single-subject M-ratio indices\n    supported the observed null difference across touch number conditions ( BF 01 = 5.87)\n  expected:\n  - quantity: BF01 of number of touches on single-subject M-ratio\n    value: 5.87\n    tolerance: 0.587\n  criterion: A claim of absence for the HDI part, judged on the paper's test. HMeta-d fit with the\n    touch levels as conditions (trials pooled over asynchronies), reading a or b of the opening\n    comment; reproduced when the 95% HDI of every pairwise difference of group log M-ratio\n    includes zero, not reproduced when any excludes it. The Bayesian repeated-measures ANOVA on\n    single-subject maximum likelihood M-ratio (r scale 0.5 fixed, 1 random) must give BF01 within\n    tolerance for full reproduction; BF01 > 3 out of tolerance gives partial reproduction.\n- id: exp2-mratio-asynchrony-constant\n  statement: In Experiment 2, M-ratio does not differ between asynchronies (18, 36, 72 and 144 ms);\n    no pairwise 95% HDI excludes zero.\n  source: Results, The Proportion of Body Ownership Information Accessed by Perceptual Awareness Is\n    Constant Across Varying Levels of Evidence Accumulation, paragraph 1; SI Appendix, Figure S4L\n    and S4M\n  quote: The posterior distribution of M-ratio did not vary across degrees of visuotactile asynchrony\n    ( SI Appendix , Fig. S4 L ), and no differences were observed between pairs of asynchrony\n    conditions\n  criterion: A claim of absence, judged on the paper's test. HMeta-d fit with the asynchronies as\n    conditions (trials pooled over touch levels), reading a or b of the opening comment. Reproduced\n    when the 95% HDI of the difference of group log M-ratio includes zero for each adjacent pair\n    (18 against 36, 36 against 72, 72 against 144 ms; Fig. S4M); not reproduced when any excludes\n    zero.\n- id: exp3-drift-increases\n  statement: In Experiment 3, the HDDM drift rate of body ownership discrimination increases with\n    asynchrony.\n  source: Results, Multisensory Evidence Accumulates for Body Ownership and Perceptual Awareness at\n    Equivalent Rates, paragraph 2; Figure 5B\n  quote: we found that the rate of multisensory evidence accumulation (drift rate based on Type 1\n    response time) increased with greater degrees of visuotactile asynchrony difference between the\n    two rubber hands\n  criterion: Hierarchical DDM (HDDM; Methods, Drift diffusion modeling) on the 2AFC choices and\n    decision response times (first touch to response) of the 65 participants, drift and boundary\n    depending on asynchrony, starting point and non-decision time estimated, 20,000 samples with\n    1,000 burn-in, Gelman-Rubin R-hat < 1.02. Coding (accuracy or stimulus coding) is open\n    (opening comment) and both are run. Reproduced when the group posterior mean drift rises\n    monotonically from 18 to 144 ms and the posterior of the 144 minus 18 ms difference has more\n    than 95% of its mass above zero; partially reproduced when that difference holds but the rise\n    is not monotonic.\n- id: exp3-boundary-increases\n  statement: In Experiment 3, the HDDM decision boundary increases slightly with asynchrony.\n  source: Results, Multisensory Evidence Accumulates for Body Ownership and Perceptual Awareness at\n    Equivalent Rates, paragraph 2; Figure 5C\n  quote: Additionally, we found a slight increase in the amount of multisensory evidence required to\n    make a discrimination decision (decision boundary) with higher asynchronies\n  criterion: The boundary parameter of the HDDM fit of exp3-drift-increases. The paper reports no\n    test, only that the posteriors increase. Reproduced when the group posterior mean boundary at\n    144 ms exceeds that at 18 ms and the posterior means do not fall from one asynchrony to the\n    next; partially reproduced when only the first holds. Fig. S5D reports that the v-ratio\n    implementation's boundary does not differ (F(3, 156) = 0.02, p = 0.9); that is reported here,\n    not tested as part of this claim.\n  depends_on:\n  - exp3-drift-increases\n- id: exp3-vratio-constant\n  statement: In Experiment 3, the v-ratio (perceptual awareness efficiency from evidence\n    accumulation) does not differ across asynchronies.\n  source: Results, Multisensory Evidence Accumulates for Body Ownership and Perceptual Awareness at\n    Equivalent Rates, paragraph 3; Figure 5D\n  quote: Importantly, no significant differences in v-ratio were found across levels of visuotactile\n    asynchrony ( Fig. 5 D )\n  criterion: A claim of absence. v-ratio per participant and asynchrony for the 41 participants\n    with post-decision times, by the method of Desender et al. (2022) that the paper cites, as\n    post-decision drift over decision drift (main-text definition; the SI's inverse is a variant).\n    The paper's test is an ANOVA over asynchrony (SI Methods, Statistical analyses), whose design\n    is open (opening comment, reading a or b). Reproduced when the ANOVA gives p >= 0.05; not\n    reproduced when p < 0.05. Group means and the effect size are reported either way.\n- id: exp3-vratio-drift-increases\n  statement: In Experiment 3, the drift rate from the v-ratio implementation increases with\n    asynchrony (F(3, 156) = 34.79, p < 0.001), with Tukey HSD differences between all pairs (all p <\n    0.002) except 18 against 36 ms (p = 0.52).\n  source: SI Appendix, Figure S5C\n  quote: A one-way ANOVA found a main effect of degree of asynchrony (F(3, 156) = 34.79, p< .001),\n    and post-hoc comparisons using Tukey HSD for multiple comparisons found differences between all\n    pairs of asynchronies (all p < 0.002), except for the comparison between 18 and 36 ms (p = 0.52)\n  statistics:\n  - about: asynchrony effect on drift rate\n    test: one-way ANOVA\n    statistic: F(3, 156) = 34.79\n    p: 0.001\n    p_relation: \"<\"\n  - about: pairwise asynchronies other than 18 against 36 ms\n    test: Tukey HSD\n    p: 0.002\n    p_relation: \"<\"\n  - about: 18 against 36 ms\n    test: Tukey HSD\n    p: 0.52\n  expected:\n  - quantity: F of the asynchrony effect on drift rate\n    value: 34.79\n    tolerance: 3.48\n  depends_on:\n  - exp3-vratio-constant\n  criterion: Decision drift per participant and asynchrony from the v-ratio fit; one-way ANOVA\n    (reading a or b of the opening comment) then Tukey HSD. Reproduced when the ANOVA gives p <\n    0.001 with F within tolerance (under reading a, whose degrees of freedom match those printed),\n    five of six Tukey pairs have p < 0.05 and 18 against 36 ms has p >= 0.05; partially reproduced\n    when the main effect holds and the pairwise pattern differs.\n- id: exp3-rt-no-asynchrony-effect\n  statement: In Experiment 3, neither decision response times (F(3, 120) = 0.646, p = 0.587) nor\n    post-decision response times (F(3, 176) = 1, p = 0.394) differ across asynchronies.\n  source: SI Appendix, Figure S5A and S5B\n  quote: A one-way ANOVA did not find an effect of degree of asynchrony (F(3, 120) = 0.646, p= .587)\n    ... A one-way ANOVA did not find an effect of degree of asynchrony (F(3, 176) = 1, p= .394)\n  statistics:\n  - about: decision response time\n    test: one-way ANOVA\n    statistic: F(3, 120) = 0.646\n    p: 0.587\n  - about: post-decision response time\n    test: one-way ANOVA\n    statistic: F(3, 176) = 1\n    p: 0.394\n  criterion: A claim of absence, judged on the paper's one-way ANOVAs at alpha 0.05 on the mean\n    response time per participant and asynchrony (SI Methods, Response time analysis; decision time\n    from the first touch to the 2AFC response, post-decision time from the 2AFC response to the\n    PAS). The printed degrees of freedom (120 and 176) match neither 65 nor 41 participants, so the\n    sample entering each test is open; it is run on all 65 (decision) and 41 (post-decision)\n    participants, between-groups (reading a) and repeated measures (reading b). Reproduced when\n    p >= 0.05; not reproduced when p < 0.05. The SI Methods say a Kruskal-Wallis test replaces the\n    ANOVA when the Kolmogorov-Smirnov test rejects normality; it is shown as a variant.\n"
}
```

```
File created successfully at: claims/lanfranco-2025.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Claims file drafted (36 claims). Running the quote checker.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/lanfranco-2025.yaml paper/10.1073-pnas.2503629122.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -E "—|rather" claims/lanfranco-2025.yaml; grep -n -E "^[^#\"]*[^ \"]: [^\"|>].*: " claims/lanfranco-2025.yaml | head; git status --short
```

```
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/lanfranco-2025.yaml
?? scripts
```

**Agent calls Bash**

```bash
python3 -c "
import yaml;c=yaml.safe_load(open('claims/lanfranco-2025.yaml'))['claims']
print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"
```

```
35 33 24 35 17
```

**Agent**

I've written `claims/lanfranco-2025.yaml`, and the quote checker reports 35 claims, 33 quotes, 37 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record (PMC12704745, open-access JATS from Europe PMC), with the Methods, the figure legends and the one supplement, the SI Appendix (SI Methods, Figs. S1 to S5, Tables S1 and S2). I opened SI pages 9 to 11 as images for two things the text leaves out:
- **Asynchrony levels:** Experiments 2 and 3 use 18, 36, 72 and 144 ms; only the figure axes say so.
- **Direction in Fig. S3A:** simultaneity d′ (Control Experiment 2) is higher than body ownership d′ (Experiment 1).

The main-text figures were not available as images, so I worked from their legends.

**Code:** the paper's only code link is OSF:fm96c, which is the dataset itself. I did not open it, because readers may not look at the dataset's files. So no detail is settled from the paper's code. The file names the published tools the analysis adapted (Maniscalco and Lau's type-2 SDT code, HMeta-d, HDDM via dockerHDDM, and the v-ratio of Desender et al. 2022), and tells the author to follow the OSF code where a detail is open.

**Counts:** 35 claims, all findings and all with a criterion. 33 have quotes; the two built from Table S2 are marked `inferred`. 24 carry statistics and 17 have expected values. All use `data: dataset`.

**Details left open, with the readings named:**
- **Edge correction:** (a) only rates of 0 or 1 are moved by half a trial; (b) half a trial is added to every cell.
- **Which d′:** (a) the 2AFC formula with 1/√2, from the Methods; (b) the maximum-likelihood fit's d′, Z(H) − Z(FA), which the Table S2 note and Fig. S3 legend say they used.
- **Padding in the meta-d′ fit:** none, or the toolbox default.
- **Hierarchical M-ratio:** (a) a separate fit per condition; (b) one repeated-measures fit.
- **Experiment 2 post hoc tests:** (a) Tukey HSD; (b) Bonferroni-corrected paired t-tests.
- **Experiment 2 per-touch tests against zero:** (a) trials pooled over asynchronies; (b) the mean of the per-asynchrony values.
- **Experiment 3 HDDM coding:** accuracy coding or stimulus coding.
- **Direction of the v-ratio:** the main text gives post-decision drift over decision drift, the SI the inverse. The main text's version, which is also the cited method's, is the main reading.
- **Design of the Experiment 3 "one-way ANOVAs":** (a) asynchrony as a between-groups factor; (b) repeated measures. Their degrees of freedom fit neither 65 nor 41 participants.
- **"Overwhelming preference" for "unclear" in Control Experiment 1:** (a) rating 1 is the most frequent; (b) rating 1 is more than half of all ratings.
- **Metacognitive bias definition:** the Methods don't define it beyond the fit, so the toolbox's candidates are named.

**Inconsistencies in the paper,** recorded and not resolved:
- Experiment 2 has 44 participants in the main text but 45 in the SI; the degrees of freedom fit 44.
- The Greenhouse–Geisser degrees of freedom for the Experiment 2 meta-d′ asynchrony effect don't fit 44 participants.
- The text says the 31 ms meta-d′ Bayes factor is above 10, but Fig. 2F gives 6.8 to 11.6 across priors.
- In Control Experiment 2, d = 0.183 at 88 ms is printed next to t(31) = 2.206, which would give about 0.39.
- The Fig. S2B and S2D legends are garbled.

**Missing:** nothing a claim needed is absent from the paper. The only gap is the analysis code, left unread under the protocol rule above.

## End of run

23 turns, 5 minutes, $1.96 at API prices, result: success.
