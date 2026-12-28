# yu-2021 · claims-check · run 51899570813

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/yu-2021.yaml $f; done; cat claims/yu-2021.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/054d0365-c586-45a1-908d-d58c0b8ea74f/tool-results/bc9i2jj3o.txt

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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/yu-2021.yaml $f; done; wc claims/yu-2021.yaml; grep -n -i 'reader' docs/protocol.md | head -60
```

**Agent calls Read**

```json
{
 "file_path": "claims/yu-2021.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
2	# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
3	# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
8	# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
9	# no figure was seen, and values shown only in panels are not recorded.
10	# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
11	# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
12	# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
13	# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
14	# Code: the paper's Code availability places its code for the normalized spike rate in the same
15	# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
16	# data, which a reader may not open, so the code was NOT read. Other code is on request only.
17	# The quote checker does not find p = 9.3e-05 (Figure 6b, PRF 1500 against 3000 Hz), as the paper
18	# prints it "9.30 x 10-5"; confirmed by reading.
19	# The title and description of the record on Figshare (version 2) were read. They describe
20	# sorted units of 10 rats under isoflurane, five PRFs, in three conditions, tFUS at S1, SSHK 100%
[... 881 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22743-7.txt",
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 165
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '130,$p' paper/10.1038-s41467-021-22743-7.txt | grep -n '^## '; sed -n '130,215p' paper/10.1038-s41467-021-22743-7.txt | grep -v '^$' | awk 'length>40' | cut -c1-9000 | awk '!s[substr($0,1,120)]++'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,420p' tools/claims_check.py; ls schema* 2>/dev/null; grep -l 'kind: agent' claims/*.yaml | head -3; f=$(grep -l '^checks:' claims/*.yaml | head -1); echo $f; sed -n '/^checks:/,$p' $f | head -40; head -40 papers/datasets/yu-2021.yaml; ls code* 2>/dev/null | head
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

[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '130,270p' paper/10.1038-s41467-021-22743-7.txt | awk 'length>40' | awk '!s[substr($0,1,60)]++' > $TMPDIR/r.txt; wc -c $TMPDIR/r.txt; head -c 24000 $TMPDIR/r.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '130,415p' paper/10.1038-s41467-021-22743-7.txt | awk 'length>40' | awk '!s[substr($0,1,60)]++' > $TMPDIR/r2.txt; tail -c +24001 $TMPDIR/r2.txt | head -c 28000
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

**Agent**

The paper is mostly read. I still have the end of the Methods to go through (spike analysis, statistics, ARF, data and code availability), then I'll make corrections.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1038-s41467-021-22743-7.txt').read()
i=t.index('Further analyses, including the ISpI computation')
j=t.index('## References')
print(re.sub(r'\n\s*\n+','\n',t[i:j])[:22000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/yu-2021.yaml'
t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70])
    t=t.replace(a,b)
r('''#   totals over the five PRFs. No minimum rate or other unit selection is stated.
''','''#   totals over the five PRFs. Against independence, the paper shows one unit under two PRFs (Figure 3
#   legend, "same unit under tFUS stimulation at 300 Hz and 3000 Hz PRF") and speaks of "each single
#   unit in different ultrasound sessions" (Results, Rat somatosensory cortex, paragraph 4). A unit
#   recorded under several PRFs then gives one value to each of those groups.
#   Selection: "single-unit preselection" was made in Offline Sorter (Methods, MUA and LFP data
#   processing), with no criteria given. The units as deposited are used, with no further selection.
''')
r('''#   units"). OPEN: scaling,''','''#   units"). For Figures 5 and 6 the paper does not say so, and the same is assumed. OPEN: scaling,''')
r('''#   correction. The legends star p < 0.005, which is 0.05/10, so the printed p-values are read as
#   uncorrected and judged at 0.005. The tail''','''#   correction. OPEN: whether the printed p-values are before or after the correction. Readings:
#   (p1) uncorrected and judged at 0.005, the main reading, as the legends' first star is p < 0.005,
#   which is 0.05/10; (p2) already multiplied by 10 and judged at the same star, p < 0.005, as the
#   legends' words "with Bonferroni correction" also allow. The tail''')
r('''    (legend). Which bin carries''','''    (legend). The paper calls the increase significant and names no test; it is judged by the PSTH's 95%
    confidence interval of the stimulus bin lying above that of the bin from -0.05 to 0 s, as an assumption
    (the bin is the one the paper uses for the FSU, paragraph 3). Which bin carries''')
r('''of the five group means with PRF. Reproduced when the coefficient is positive under a reading. Its
    p-value''','''of the five group means with PRF. Reproduced when the coefficient is positive under all three; if they
    differ, (a) decides, as an assumption, since the paper's other tests on these values use ranks. Its
    p-value''')
r('''    n: 31 tFUS and 32 SSKF units
  depends_on:
  - fig4a-unit-classes
''','''    n: 31 tFUS and 32 SSKF units
  depends_on:
  - fig4a-unit-classes
  - fig4de-sflp-no-prf-effect
  - fig4fg-sskf-no-prf-effect
''')
r('''  source: Results, Rat somatosensory cortex, paragraph 8; Figure 5g and 5h
''','''  source: Figure 5e to 5h legend; Results, Rat somatosensory cortex, paragraph 8; Methods, Quantify
    ultrasound-induced shank vibration (the 43% level)
''')
r('''PSTH averaged over all units of a class, over the five PRFs. Reproduced when, under one reading, the
''','''PSTH averaged over all units of a class, over the five PRFs. Reproduced when, under both readings, the
''')
r('''    and does not for SSHK 100% or SSHK 43%. The rule''','''    and does not for SSHK 100% or SSHK 43%. If the readings differ, (b) decides, as it does not pick units by
    their response. The rule''')
r('''    n: 243 FSUs over five PRFs
  criterion: A claim''','''    n: 243 FSUs over five PRFs
  depends_on:
  - fig6b-rsu-prf-effect-constant-dc
  criterion: A claim''')
r('''    n: 174 RSUs and 243 FSUs
  criterion''','''    n: 174 RSUs and 243 FSUs
  depends_on:
  - fig6b-rsu-prf-effect-constant-dc
  - fig6c-fsu-no-prf-effect-constant-dc
  criterion''')
r('''constant duty cycle, paragraph 2; Figure 6e and 6f
''','''constant duty cycle, paragraph 2; Figure 6e and 6f
    legend
''')
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header M5. Said no unit selection is stated. The Methods (MUA and LFP data processing) state a "single-unit preselection" in Offline Sorter, without criteria; now said, with the units used as deposited.
  - Header M5. The independence of the five PRF groups was given without the evidence against it. Added that the Figure 3 legend shows the same unit under two PRFs and that Results paragraph 4 speaks of each unit in different sessions.
  - Header M4. A separate cluster analysis per condition is stated only for Figure 4; its use for Figures 5 and 6 is now marked as assumed.
  - Header M6. The post hoc p-values were read as uncorrected only. The legends say "with Bonferroni correction", so the reading as corrected values is now named too; the uncorrected reading stays the main one, because the first star is 0.05/10.
  - fig3cd-example-rsu. The paper calls the increase significant, and the criterion had no way to judge it. Added the comparison of the PSTH's 95% confidence intervals, marked as an assumption, as in fig3fg-example-fsu.
  - fig4b-rsu-rate-rises-with-prf, supp6ad-firing-only-with-tfus. One positive reading was enough, while the protocol asks for the outcome all readings of an open method give. Now all must agree, and the reading that decides when they differ is named.
  - fig4h-tfus-above-sham. Added the dependence on the SFLP and SSKF claims, whose cluster analyses give the sham RSUs.
  - fig6c-fsu-no-prf-effect-constant-dc, fig6d-interaction-constant-dc. Added the missing dependences on the claims whose units and values they use.
  - fig5gh-sshk43-no-effect. The quote is in the Figure 5 legend and the purpose of the 43% level in the Methods; the source now names both.
  - fig6ef-sskf-no-effect-constant-dc. The quote is in the Figure 6 legend; the source now says so.
  - Confirmed by reading, no change. The checker does not find p = 9.3e-05 (fig6b-rsu-posthoc-constant-dc) because the legend prints it as 9.30 x 10-5.
  - Open. The Supplementary Information was not supplied, so the claims whose id starts with "supp" could be checked only against main-text sentences, and several are underspecified without it.
  - Open. The code for the normalized rate is inside the data deposit and was not read by either reader; the formula and the baseline window (M2) stay open until the author reads it.
  - Open. No PDF was supplied, so the direction of the pairs in Figure 6b could not be read.
  - Open. arf-range. Eq. 6 with the printed parameters gives values ten times below the printed ones (recomputed, 1.12 nN and 0.169 uN); Supplementary Table 1 is needed to settle it.
  - Open. fig7e-camkii-prefer-300hz. The paper prints p < 0.01 in the Results and p = 0.016 in the legend, and 27 + 15 neurons where Figure 7c has 50; the text does not settle either.
  - Not added. The simulated shank deflection ratio of 81% (Methods, shank vibration) has no claim, as the paper uses it to set the 43% level and does not report it as a finding.
'''
open(p,'w').write(t)
E
python $TMPDIR/e.py
python tools/claims_check.py claims/yu-2021.yaml paper/*.txt
python - <<'E'
import math,yaml
for x in (14.45,4.34,6.58,6.32,42.02,6.16,1.99,8.39,70.61,7.84): print(x, math.exp(-x/2)*(1+x/2))
for i in (1.05,158.22): print(2*3*i*10/1515*27e-9)
d=yaml.safe_load(open('claims/yu-2021.yaml')); ids={c['id'] for c in d['claims']}
print([x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids], [type(x).__name__ for x in d['checks'][0]['changes'] if not isinstance(x,str)])
E
grep -n -i -w rather claims/yu-2021.yaml; grep -n '—' claims/yu-2021.yaml; git status --short; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/yu-2021.yaml: 48 claims, 48 quotes, 44 statistical values, 1 problems`. The one problem is a print format. Figure 6b's legend gives p = 9.30 × 10⁻⁵, which matches the recorded 9.3e-05.

**Result:** the file is ready for an attempt (`ready: true`). All expected values and recorded statistics match the paper, and the ten chi-squared values agree with their printed p-values at 4 degrees of freedom. No main finding lacks a claim, and none comes from outside the paper.

**Changes**
- **Shared methods (header)**
  - **M4:** separate clustering per condition is stated only for Figure 4. It is now marked as assumed for Figures 5 and 6.
  - **M5, selection:** the file said no unit selection is stated, but the Methods mention a "single-unit preselection" without criteria. Corrected.
  - **M5, independence:** added the paper's evidence that one unit can appear under several PRFs.
  - **M6:** whether the post hoc p-values are before or after Bonferroni correction is now named as open, with both readings.
- **`fig3cd-example-rsu`:** the paper calls the increase significant, but nothing judged it. I added a confidence-interval comparison, marked as an assumption.
- **`fig4b-rsu-rate-rises-with-prf`, `supp6ad-firing-only-with-tfus`:** one favourable reading was enough to pass. All readings must now agree, with a named tie-breaker.
- **`fig4h-tfus-above-sham`, `fig6c-fsu-no-prf-effect-constant-dc`, `fig6d-interaction-constant-dc`:** added missing dependencies.
- **`fig5gh-sshk43-no-effect`, `fig6ef-sskf-no-effect-constant-dc`:** sources now name the legends their quotes come from.

**Still open**
- **Supplement:** it was not supplied, so the `supp` claims were checked only against main-text sentences. Several are underspecified without it.
- **Normalization code:** it is inside the data deposit and has not been read. The rate formula and baseline window stay open until the author reads it.
- **Figure 6b:** there was no PDF, so the direction of the pairwise differences could not be read.
- **`arf-range`:** the paper's own equation and parameters give values about ten times below the printed ones. Supplementary Table 1 is needed to settle it.
- **`fig7e-camkii-prefer-300hz`:** the paper prints p < 0.01 in the Results and p = 0.016 in the legend. Its groups add up to 42 neurons, not 50.

I did not add a claim for the simulated 81% shank deflection ratio, because the paper uses it only to set the 43% sham level. Nothing was committed or pushed.

## End of run

14 turns, 2 minutes, $1.18 at API prices, result: success.
