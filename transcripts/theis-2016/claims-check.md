# theis-2016 · claims-check · run 49122022568

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i theis; cat claims/theis-2016.yaml; grep -n "Reader" -A40 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/theis-2016.yaml; python tools/claims_check.py claims/theis-2016.yaml paper/theis-2016.txt 2>&1 | tail -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/theis-2016.yaml paper/10.1016-j.neuron.2016.04.014.txt 2>&1 | tail -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/theis-2016.yaml"
}
```

```
1	# Claims for Theis, Berens, Froudarakis, Reimer, Roman Roson, Baden, Euler, Tolias & Bethge (2016),
2	# Neuron 90(3), 471-482, "Benchmarking Spike Rate Inference in Population Calcium Imaging",
3	# doi:10.1016/j.neuron.2016.04.014, on CRCNS data set cai-3 (doi:10.6080/K05D8PS8).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the accepted author manuscript in PubMed Central (PMC4888799, JATS XML flattened to
8	# text under paper/), with Summary, Introduction, Results, Discussion, Methods, the legends of
9	# Figures 1 to 8 and Tables 1 and 2; and the publisher's Supplemental Information (mmc1.pdf, read
10	# from its text): the legends of Figures S1 to S6 and the Supplementary Experimental Procedures.
11	# The PDF of the main paper was not supplied, so the bar heights and the significance markers of
12	# Figures 2 to 8 could not be read; no claim rests on a value read from a figure. The supplement
13	# PDF could not be rendered here, so the algorithm subsets named only in the legends of Figures
14	# 6, 7 and S5 ("see legend for color code") are not known (open detail 4 below).
15	# Figure numbering in the manuscript text is off by one for the artificial data: the Results
16	# cite "Fig. 7" for them, the Discussion and the legends make them Figure 8; the claims use
17	# Figure 8.
18	#
19	# Code: the paper links https://github.com/lucastheis/c2s (read at commit 9f12398a33a1, 2016-12-23).
20	# It holds the STM method: c2s/c2s.py with preprocess (robust linear detrending with a three-scale
[... 608 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -lc paper/*.txt; sed -n '/Reader/,/^## /p' docs/protocol.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk '/^## Reader/,/^## Author/' docs/protocol.md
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
[... 137 more lines not kept]
```

**Agent**

Now the paper text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2016.04.014.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2016.04.014.txt",
 "offset": 607
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat tools/claims_check.py | head -80; grep -rn "simulat" claims/*.yaml | grep -i "data:" | head; grep -rhn "^  data:" claims/ | sort | uniq -c; ls schemas 2>/dev/null; grep -rn "checks:" -A12 claims/*.yaml | head -40
```

```
<persisted-output>
Output too large (67KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d22cf39f-8577-443a-b1dd-f868b31b6734/tool-results/bhasla57v.txt

Preview (first 2KB):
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
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json;s=json.load(open('schemas/claims.schema.json'))
c=s['$defs'] if '$defs' in s else s.get('definitions')
print(json.dumps(s,indent=0)[:200])
def find(o,k,path=''):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(path+'/'+a, json.dumps(b)[:600])
            find(b,k,path+'/'+a)
    elif isinstance(o,list):
        for i,b in enumerate(o): find(b,k,path+f'[{i}]')
find(s,'data'); find(s,'checks')
E
grep -ln "^checks:" claims/*.yaml | head -3
```

```
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "Claims proposed for one target (a dataset and one of its papers)",
"description": "Draft. To be revised after the pilot.",
"type"
/properties/claims/items/properties/data {"description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.", "enum": ["dataset", "with_labels", "with_inputs", "elsewhere"]}
/properties/claims/items/allOf[2]/if/properties/data {"const": "elsewhere"}
/properties/checks {"description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "ready"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person"]}, "model": {"type": "string"}, "by": {"type": "string"}, "ready": {"type": "boolean"}, "changes": {"type": "array", "items": {"type": "string", "minLength": 1}}}}}
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2016.04.014.supp-mmc1.pdf",
 "pages": "1-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 60 git clone -q https://github.com/lucastheis/c2s 2>&1 | tail -2; cd c2s 2>/dev/null && git log -1 --format='%h %ad' && ls scripts c2s
```

```
9f12398 Fri Dec 23 11:17:15 2016 +0000
c2s:
__init__.py
c2s.py
experiment.py
roc.pyx
utils.py

scripts:
c2s
c2s-evaluate.py
c2s-info.py
c2s-leave-one-out.py
c2s-predict.py
c2s-preprocess.py
c2s-train.py
c2s-visualize.py
Shell cwd was reset to
```

**Agent**

The paper's code is reachable; checking the header's statements about it.

**Agent calls Bash**

```bash
cd $TMPDIR/c2s; grep -n "def evaluate" -A80 c2s/c2s.py | grep -nE "downsample|auc|roc|baseline|mean|percentile|num_support|regulariz|SLSQP|reduce|sum" | head -40; grep -nE "add_argument|downsampl|weight" scripts/c2s-evaluate.py | head -30; grep -nE "cell_num|add_argument" scripts/c2s-leave-one-out.py | head -30
```

```
10:566-	@param method: either 'loglik', 'info', 'corr', or 'auc' (default: 'corr')
13:569-	@param downsampling: downsample spike trains and predictions by this factor before evaluation (default: 1)
18:574-	@type  regularize: int
19:575-	@param regularize: regularize point-wise monotonic nonlinearity to be smooth (default: 5e-3)
32:588-	kwargs.setdefault('num_support', 10)
33:589-	kwargs.setdefault('regularize', 5e-8)
38:594-	if 'downsample' in kwargs:
39:595-		print('Did you mean `downsampling`?')
42:598-	if 'regularization' in kwargs:
43:599-		print('Did you mean `regularize`?')
53:609-					downsample(entry['predictions'], kwargs['downsampling']).ravel(),
54:610-					downsample(entry['spikes'], kwargs['downsampling']).ravel())[0, 1])
59:615-		auc = []
63:619-			# downsample firing rates
64:620-			predictions = downsample(entry['predictions'], kwargs['downsampling']).ravel()
65:621-			spikes = array(downsample(entry['spikes'], kwargs['downsampling']).ravel() + .5, dtype=int)
81:637-			# roc(pos, neg) only works with floats
33:def print_weighted_average(result, data, downsampling):
35:	Prints the result for each cell by calculating a weighted average of all traces of a cell.
36:	The overall average of cells is also weighted by the recording time of the cell.
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c2s; sed -n 612,700p c2s/c2s.py; grep -n "def downsample" -A12 c2s/utils.py c2s/c2s.py
```

```
return array(corr)

	elif method.lower().startswith('a'):
		auc = []

		# compute area under ROC curve
		for entry in data:
			# downsample firing rates
			predictions = downsample(entry['predictions'], kwargs['downsampling']).ravel()
			spikes = array(downsample(entry['spikes'], kwargs['downsampling']).ravel() + .5, dtype=int)

			# marks bins containing spikes
			mask = spikes > .5

			# collect positive and negative examples
			neg = predictions[-mask]
			pos = []

			# this loop is necessary because any bin can contain more than one spike
			while any(mask):
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c2s; sed -n 879,900p c2s/c2s.py
```

```
"""

	if factor < 2:
		return asarray(signal)
	return convolve(asarray(signal).ravel(), ones(factor), 'valid')[::factor]


def responses(data, results, verbosity=0):
	"""
	Compute nonlinear component responses of STM to calcium.

	@type  data: list
	@param data: list of dictionaries containing calcium/fluorescence traces

	@type  results: dict
	@param results: dictionary containing results of training procedure

	@type  verbosity: int
	@param verbosity: if positive, print messages indicating progress

[... 4 more lines not kept]
```

**Agent**

Header statements about the code check out against c2s at 9f12398. Now making the edits.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "  statement: Across all 75 recordings, the median improvement in correlation of the STM is 0.12\n    (95% CI 0.07 to 0.14) over SI08 and 0.1 (0.08 to 0.13) over PP13, a median improvement of 33%\n    and 32%.",
 "new_string": "  statement: Across all 75 recordings, the median improvement in correlation of the STM over its\n    two closest competitors is 0.12 (95% CI 0.07 to 0.14) over SI08 and 0.1 (0.08 to 0.13) over\n    PP13, a median improvement of 33% and 32%."
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "    in the paper; readings (a) linear interpolation in bin width between the evaluated\n    widths; (b) interpolation in log bin width (Figure 3 axes not readable here). Bins of 17 and\n    29 ms are not whole multiples of 10 ms, so the crossing is necessarily interpolated. The\n    \"in particular for small bin widths\" part is judged on all four datasets; it holds when the\n    STM's lead over the best competitor at 10 ms is larger than at 500 ms on at least three.\n    Reproduced when the three widths match under a reading and the lead part holds. Depends on\n    open detail 1 for PP13 and SI08.",
 "new_string": "    in the paper; readings (a) linear interpolation in bin width between the evaluated\n    widths; (b) interpolation in log bin width (Figure 3 axes not readable here). Bins of 17 and\n    29 ms are not whole multiples of 10 ms, so the crossing is necessarily interpolated. The\n    \"in particular for small bin widths\" part cites Figure 3, all four datasets; on a dataset it\n    holds when the STM's lead over the best competitor at 10 ms is larger than at 500 ms.\n    Reproduced when the three widths match under a reading and the lead part holds on all four\n    datasets; partially when the widths match and the lead part holds on two or three. Depends on\n    open detail 1 for PP13 and SI08."
}
```

```
<tool_use_error>String to replace not found in file.
String:     in the paper; readings (a) linear interpolation in bin width between the evaluated
    widths; (b) interpolation in log bin width (Figure 3 axes not readable here). Bins of 17 and
    29 ms are not whole multiples of 10 ms, so the crossing is necessarily interpolated. The
    "in particular for small bin widths" part is judged on all four datasets; it holds when the
    STM's lead over the best competitor at 10 ms is larger than at 500 ms on at least three.
    Reproduced when the three widths match under a reading and the lead part holds. Depends on
    open detail 1 for PP13 and SI08.</tool_use_error>
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "(the inverse bin width), since inference always runs at 100 Hz (same paragraph 4).",
 "new_string": "(the inverse bin width), since inference always runs at 100 Hz (same section, paragraph 4)."
}
```

```
<tool_use_error>String to replace not found in file.
String: (the inverse bin width), since inference always runs at 100 Hz (same paragraph 4).</tool_use_error>
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "    mean by less than the STM's 2 SEM error bar on every dataset. Reproduced when both measures\n    meet a reading for both hidden-layer sizes, or for one size if the paper's choice is read as\n    either; the mean differences are reported.",
 "new_string": "    mean by less than the STM's 2 SEM error bar on every dataset. Figure 4 shows one network and\n    its size is not given; the Methods test both sizes and find them alike, so both are run.\n    Reproduced when, for both measures, a reading holds for at least one size; the mean\n    differences for both sizes are reported."
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "  source: Methods, Supervised learning in flexible probabilistic models for spike inference,\n    paragraph 4",
 "new_string": "  source: Methods, Supervised learning in flexible probabilistic models for spike inference,\n    paragraph following the STM equation"
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Line breaks differ; fixing those two edits with shorter anchors.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "    \"in particular for small bin widths\" part is judged on all four datasets; it holds when the\n    STM's lead over the best competitor at 10 ms is larger than at 500 ms on at least three.\n    Reproduced when the three widths match under a reading and the lead part holds.",
 "new_string": "    \"in particular for small bin widths\" part cites Figure 3, all four datasets; on a dataset it\n    holds when the STM's lead over the best competitor at 10 ms is larger than at 500 ms.\n    Reproduced when the three widths match under a reading and the lead part holds on all four\n    datasets; partially when the widths match and the lead part holds on two or three."
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "100 Hz (same paragraph 4)",
 "new_string": "100 Hz (same section, paragraph 4)"
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "    PP13, VP10, YF06, OD13 and VP09 all rank above SI08. Depends on open detail 1.",
 "new_string": "    PP13, VP10, YF06, OD13 and VP09 all rank above SI08. The top-three bound is this file's\n    reading of \"among the top-performing\", none being given. The statement's \"the weakest on\n    real data\" is checked on the datasets 1 to 4 means of fig2a-stm-best-correlation (OD13 and\n    VP09 the two lowest of the seven) and reported with the outcome. Depends on open detail 1."
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "overlapping) unless stated; correlation is Pearson's r per trace between binned true and\n# inferred spike trains; information gain per trace in bits after",
 "new_string": "overlapping) unless stated; correlation is Pearson's r per trace between binned true and\n# inferred spike trains; information gain per trace (bits per bin in the Methods, bits per second\n# in the code, a fixed factor at 100 Hz) after"
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/theis-2016.yaml",
 "old_string": "    VP09 the two lowest of the seven) and reported with the outcome. Depends on open detail 1.",
 "new_string": "    VP09 the two lowest of the seven) and reported with the outcome. Depends on open detail 1.\n  depends_on:\n  - fig2a-stm-best-correlation"
}
```

```
The file claims/theis-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> claims/theis-2016.yaml <<'E'
- id: supervised-among-best
  statement: The STM's two closest competitors on the anesthetized and ex vivo data are SI08 and
    PP13, so two of the three best algorithms (STM and SI08) rely on supervised learning.
  source: Discussion, paragraph 1; Results, Supervised learning sets benchmark, paragraph 2
  quote: Interestingly, two of the three best algorithms rely on supervised learning to infer the
    relationship between calcium signal and spikes
  criterion: Per-trace values of fig2a-stm-best-correlation and fig2b-stm-best-information-gain
    (40 ms, leave-one-cell-out, datasets 1 to 4). The paper does not say how "best" is ranked
    across datasets or by which measure; readings for the pooling, (a) the mean over the 75
    traces pooled (open detail 3), (b) the mean of the four per-dataset means; for the measure,
    (i) correlation, the measure of "its two closest competitors" in Results paragraph 2, (ii)
    information gain. Reproduced when, under a reading, the STM ranks first and SI08 and PP13
    second and third among the seven algorithms; partially when SI08 is among the three best but
    PP13 is not. Depends on open detail 1.
  depends_on:
  - fig2a-stm-best-correlation
  - fig2b-stm-best-information-gain
checks:
- date: '2026-12-13'
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - stm-correlation-improvement, statement now says SI08 and PP13 are the STM's two closest competitors, as the quoted sentence says.
  - fig3-stm-best-fine-bins, the "in particular for small bin widths" part is now judged on all four datasets (partial on two or three), since the paper cites all of Figure 3 without restriction; the earlier "at least three" had no source.
  - fig3-vp10-fine-bins, cross-reference "same paragraph 4" corrected to "same section, paragraph 4".
  - fig4-nn-marginal-gain, the rule on the two hidden-layer sizes rewritten plainly (Figure 4 shows one network of unstated size; both sizes run, a reading must hold for at least one); same outcome as intended.
  - stm-insensitive-k-m, source changed from "paragraph 4" to the paragraph following the STM equation, since paragraph counts around the equations are ambiguous in the flattened text.
  - fig8b-simulated-performance, the statement's "the weakest on real data" (OD13, VP09) had no check; now reported from the fig2a values, with depends_on fig2a-stm-best-correlation added; the top-three bound marked as this file's reading.
  - Header, information gain units noted (bits per bin in the Methods, bits per second in c2s evaluate); the other statements on c2s were checked at commit 9f12398 and hold (summed 10 ms bins, AUC counting a bin n times, f with 10 support points and penalty 5e-8, baseline rate over all traces, cell_num leave-one-out, default bin factors).
  - New claim supervised-among-best, for the Discussion's finding that two of the three best algorithms are supervised, which had no claim.
  - Open, figs1-auc-similar, the sign of the AUC difference is not stated in the paper; the file reads it as STM minus competitor, and the judgement (both intervals include 0) does not depend on it.
  - Open, the algorithm subsets of Figures 6, 7, S5 and S6 (open detail 4) and the Figure 2 to 8 markers stay unknown; the supplement PDF could not be rendered here either.
  - Open, fig8b-simulated-performance and fig8c-simulation-not-predictive rest on simulated data from the paper's generative model, which no `data` value names; they keep the default and their criteria say so.
  - Open, Figure 1 example-cell observations (YF06 noisy, VP10 and PP13 missing single spikes and failing on GCaMP6 dynamics) have no claim; they are shown on single example cells, and the GCaMP6 failure is covered by the per-dataset rankings of fig2a and fig2b.
E
python tools/claims_check.py claims/theis-2016.yaml paper/10.1016-j.neuron.2016.04.014.txt; grep -n ": " claims/theis-2016.yaml | grep -vE "^\s*[0-9]+:\s*#|^[0-9]+:\s*(- )?[a-z_]+: " | head; sed -n 62,70p claims/theis-2016.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked `claims/theis-2016.yaml` against the paper. It is ready for an attempt, with the open points below.

**Checker:** after my changes it reports `claims/theis-2016.yaml: 24 claims, 24 quotes, 12 statistical values, 0 problems`. Before them it found 23 claims and 0 problems.

**Changes, by claim**
- **stm-correlation-improvement:** the statement now says SI08 and PP13 are the STM's "two closest competitors", as the quoted sentence does.
- **fig3-stm-best-fine-bins:** the "in particular for small bin widths" part must now hold on all four datasets to count as reproduced, and on two or three for partial. The paper cites all of Figure 3, and the earlier "at least three" came from nowhere.
- **fig3-vp10-fine-bins:** a wrong cross-reference now reads "same section, paragraph 4".
- **fig4-nn-marginal-gain:** I rewrote the rule for the two hidden-layer sizes in plain terms. Figure 4 shows one network and doesn't give its size, so both sizes are run and a reading must hold for at least one. The intended outcome is unchanged.
- **stm-insensitive-k-m:** the source now points to the paragraph after the STM equation, since paragraph counts around the equations are unclear in the text.
- **fig8b-simulated-performance:** the statement says OD13 and VP09 were "the weakest on real data", but nothing checked it. It is now reported from the fig2a values, and the claim depends on fig2a-stm-best-correlation. I also marked "top three" as this file's own reading of "among the top-performing".
- **Header:** I added that information gain is in bits per bin in the Methods and bits per second in the code. I cloned the paper's code (c2s, commit 9f12398) and its other statements about the code hold.
- **New claim `supervised-among-best`:** covers the Discussion's finding that two of the three best algorithms are supervised, which had no claim. Its criterion names the readings for how results are pooled across datasets and which measure ranks the algorithms.

**Still open**
- **Sign of the AUC difference (figs1-auc-similar):** the paper doesn't say which way it is taken. The verdict doesn't depend on it, because it only asks whether both intervals include 0.
- **Figures I couldn't read:** which algorithms appear in Figures 6, 7, S5 and S6, and the significance markers in Figures 2 to 8, remain unknown. The supplement PDF could not be opened as images here either.
- **Simulated data (fig8b, fig8c):** these claims use data simulated from the paper's model, which no `data` value describes. They keep the default, and their criteria say so.
- **Figure 1 observations:** remarks on single example cells (YF06 noisy, VP10 and PP13 missing single spikes) have no claim.

**Ready:** yes. A `checks` entry with `ready: true` lists these changes and open points. Nothing was committed.

## End of run

27 turns, 3 minutes, $1.24 at API prices, result: success.
