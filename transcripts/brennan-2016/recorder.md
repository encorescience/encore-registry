# brennan-2016 · recorder · run 53012163576

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; ls summaries | tail -n 5; ls -la transcripts/brennan-2016; python tools/readme_row.py brennan-2016
```

**Agent calls Bash**

```bash
cat attempts/brennan-2016-01.yaml
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3916f68-3c21-46c0-94b2-d20025b4cd52/tool-results/blu881t3a.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (124.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3916f68-3c21-46c0-94b2-d20025b4cd52/tool-results/bxgs15gef.txt

Preview (first 2KB):
schema_version: 3
id: brennan-2016-01
datasets:
- archive: openneuro
  id: ds002322
  version: 1.0.4
  doi: 10.18112/openneuro.ds002322.v1.0.4
  relation: primary
paper: doi:10.1016/j.bandl.2016.04.008
date: '2026-12-31'
entry: brennan-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/brennan-2016.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds002322' in v for v in o.values()): print(json.dumps(o,indent=1)); return
        for k,v in o.items():
            if 'ds002322' in k: print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3916f68-3c21-46c0-94b2-d20025b4cd52/tool-results/b7ubskhjb.txt

Preview (first 2KB):
# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
# correlates with temporal activity during naturalistic comprehension", Brain and Language.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
#
# TEXT READ. The accepted author manuscript in PubMed Central (PMC4893969, flattened from JATS),
# in full: main text, Methods, figure and table legends, Table 1, footnotes. It is not the
# version of record. No PDF was supplied, so no figure was seen. No dataset file was opened.
#
# NOT READ. The supplement (Section S.3, Figures S1 to S4, Tables S1 to S8, the audio) is cited
# but not supplied. The main text states every finding claimed here and its corrected p-value
# bound. The supplement would add the raw p-values and test statistics of each comparison (Table
# S2), the coordinates of each participant's regions (Table S1), the comparison with the
# complexity metrics in reverse order (Table S3), the sensitivity of the results to region size
# and inclusion (Section S.3) and the whole brain cluster tables (Table S8). The main text does not
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/brennan-2016; for f in *-report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3916f68-3c21-46c0-94b2-d20025b4cd52/tool-results/by0xn3jlm.txt

Preview (first 2KB):
=== answer-report.md
All three questions on `brennan-2016` are answered, and the claims file changed for each. `tools/claims_check.py` finds 0 problems (25 claims, 25 quotes, 24 statistical values).

All three ask the same thing. The criterion of `fig4-cfg-surprisal-all-rois` said "Only the syntactic predictors are orthogonalised". The paper says "We orthogonalize all syntactic predictors against this baseline" and never says how word frequency and prosodic breaks were treated. I removed "Only" and added two readings to its point (4):
- **(a)** Word frequency and prosodic breaks were not made orthogonal to Word Rate. The paper's wording favours this one.
- **(b)** Both were made orthogonal to Word Rate. The paper's r of -0.54 bears on this but does not settle it, because the paper does not say how word frequency was built or centred.

| Question | Claims file changed | Answer |
|---|---|---|
| `predictor-correlations` | Yes, criterion | The two readings now apply to the correlation with word frequency, and all six values must agree under one combination of readings. |
| `table1-roi-timecourse-counts` | Yes, criterion | The two readings now apply to the localizer that includes the other non-syntactic predictors; the localizer with Word Rate alone is unaffected. |
| `fig5-word-rate-localizer` | Yes, criterion | The choice is now listed as open point (4), because it changes what the Word Rate effect measures. |

No statement, source, quote, expected value or statistic changed.

**For the author run:** the `why` of the `fig5-word-rate-localizer` question says its outcome goes from not reproduced to reproduced under (b). A match under (b) alone does not settle that claim. Where the readings disagree, the author adopts the better supported on
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3916f68-3c21-46c0-94b2-d20025b4cd52/tool-results/blu881t3a.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 522 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3916f68-3c21-46c0-94b2-d20025b4cd52/tool-results/b7ubskhjb.txt"
}
```

```
1	# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
2	# correlates with temporal activity during naturalistic comprehension", Brain and Language.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# TEXT READ. The accepted author manuscript in PubMed Central (PMC4893969, flattened from JATS),
8	# in full: main text, Methods, figure and table legends, Table 1, footnotes. It is not the
9	# version of record. No PDF was supplied, so no figure was seen. No dataset file was opened.
10	#
11	# NOT READ. The supplement (Section S.3, Figures S1 to S4, Tables S1 to S8, the audio) is cited
12	# but not supplied. The main text states every finding claimed here and its corrected p-value
13	# bound. The supplement would add the raw p-values and test statistics of each comparison (Table
14	# S2), the coordinates of each participant's regions (Table S1), the comparison with the
15	# complexity metrics in reverse order (Table S3), the sensitivity of the results to region size
16	# and inclusion (Section S.3) and the whole brain cluster tables (Table S8). The main text does not
17	# say how the reversed order or the sensitivity analysis came out, so there is no claim on either.
18	#
19	# CODE. The paper links no analysis code and names no deposit of its data or predictors.
20	#
[... 676 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a3916f68-3c21-46c0-94b2-d20025b4cd52/tool-results/by0xn3jlm.txt"
}
```

```
1	=== answer-report.md
2	All three questions on `brennan-2016` are answered, and the claims file changed for each. `tools/claims_check.py` finds 0 problems (25 claims, 25 quotes, 24 statistical values).
3	
4	All three ask the same thing. The criterion of `fig4-cfg-surprisal-all-rois` said "Only the syntactic predictors are orthogonalised". The paper says "We orthogonalize all syntactic predictors against this baseline" and never says how word frequency and prosodic breaks were treated. I removed "Only" and added two readings to its point (4):
5	- **(a)** Word frequency and prosodic breaks were not made orthogonal to Word Rate. The paper's wording favours this one.
6	- **(b)** Both were made orthogonal to Word Rate. The paper's r of -0.54 bears on this but does not settle it, because the paper does not say how word frequency was built or centred.
7	
8	| Question | Claims file changed | Answer |
9	|---|---|---|
10	| `predictor-correlations` | Yes, criterion | The two readings now apply to the correlation with word frequency, and all six values must agree under one combination of readings. |
11	| `table1-roi-timecourse-counts` | Yes, criterion | The two readings now apply to the localizer that includes the other non-syntactic predictors; the localizer with Word Rate alone is unaffected. |
12	| `fig5-word-rate-localizer` | Yes, criterion | The choice is now listed as open point (4), because it changes what the Word Rate effect measures. |
13	
14	No statement, source, quote, expected value or statistic changed.
15	
16	**For the author run:** the `why` of the `fig5-word-rate-localizer` question says its outcome goes from not reproduced to reproduced under (b). A match under (b) alone does not settle that claim. Where the readings disagree, the author adopts the better supported one as an assumption and shows both (Author, step 1.6). The questions quoted results from the data, but I decided from the paper's text only. The paper's authors could settle which reading is right
[... 457 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/brennan-2016-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: brennan-2016-01
3	datasets:
4	- archive: openneuro
5	  id: ds002322
6	  version: 1.0.4
7	  doi: 10.18112/openneuro.ds002322.v1.0.4
8	  relation: primary
9	paper: doi:10.1016/j.bandl.2016.04.008
10	date: '2026-12-31'
11	entry: brennan-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1597 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -A25 'ds002322\|brennan' targets/dandisets.json | head -60; ls targets; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d),str(d)[:600])"; grep -rl ds002322 targets | head; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 4); do echo "== $f"; cat $f; done; grep -c 'assumed: true' attempts/brennan-2016-01.yaml; ls docs/pilot-notes summaries | grep -i brennan; git status --short
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
<class 'dict'> 5 {'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral appro
targets/openneuro.json
== summaries/README.md
# Attempt summaries
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.md <<'E'
# brennan-2016, Brennan et al. 2016

Seven claims reproduced on the dataset, eight partially and ten not reproduced; none is blocked. Eighteen outcomes rest on an assumption, for most of them that word frequency and prosodic breaks were made orthogonal to the Word Rate predictor (reading b), which the paper does not say. The first verification round agreed with all 25 outcomes of the first version, which left the two as they were (reading a), but argued that (b) is better supported, as it gives a correlation of -0.52 between CFG surprisal and word frequency where the paper has -0.54 and (a) gives -0.08. The author adopted (b) knowing the outcomes under both, and seven outcomes changed. The second round agreed with all 25, conditionally for `fig5-word-rate-localizer`, and nothing was proposed after it, so there was no third round. It pins version 1.0.4. The paper, Brennan, Stabler, Van Wagenen, Luh and Hale, "Abstract linguistic structure correlates with temporal activity during naturalistic comprehension" (Brain and Language, doi:10.1016/j.bandl.2016.04.008), records fMRI from 26 analysed participants listening to a chapter of Alice in Wonderland, and reports that syntactic predictors from n-gram models, a context-free grammar (CFG) and a Minimalist Grammar (MG) each improve the fit to activity in the left anterior (LATL) and posterior (LPTL) temporal lobe. The claims were written from the accepted manuscript in PubMed Central, without the figures or the supplement; the paper links no code. Every claim could be tested, with images of 23 participants and quiz scores of 24. The whole brain effects of part-of-speech bigram surprisal reproduce in the posterior temporal lobe (747 voxels on the left, 232 and 81 on the right) under every reading and in the fusiform gyrus, and the Word Rate map has five positive clusters, all on the left. In LATL word trigrams and part-of-speech bigrams improve the fit (p = 0.0029 and 0.0006). The MG node counts, which carry the paper's main conclusion, do not in LATL (p = 0.073, against 0.0057 under (a)), and in LPTL they do in no reading and no variant. Taken alone, at least one of them is significant in each of LATL, RATL, LIFG and LPTL, which is fragile. The CFG claims in LATL and LPTL are partial, with one of two predictors passing in each. Three claims of absence fail: top-down CFG node counts improve the fit in LIFG (p = 0.0003), bottom-up MG node counts do in LPreM (p = 0.0002), and CFG surprisal and MG node counts have significant whole brain clusters at 2 mm, though none at 3 mm. The region counts are 21, 17, 12, 19, 19 and 20 against 23, 22, 21, 24, 24 and 24, and no set of rules puts more than two of six in tolerance. With serial correlation modelled eight region outcomes would change, so they are not firm. Before the first round a reader answered a question filed on three claims, whether only the syntactic predictors were made orthogonal, and amended the criteria to list both readings. Round 1 also asked for sub-38, which had been left out, and for the variants with clitics and serial correlation under (b); in reply sub-38 was preprocessed here and added as a variant, which changes only `table1-lifg-markov`, and its reversed image became a finding. Round 2 found that the match to -0.54 also needs the 31 clitics without a time left out (-0.03 with them added), that the region outcomes differ between (a) and (b) only because the localizer puts the regions elsewhere, and that a sentence of Results 3.3 may say Word Rate itself was residualised, which would amount to (a); these are now stated, and the last went to a reader in `questions/brennan-2016.yaml`. The notebook ran in 367 s at first, and the full run took 807 s after round 1 and 675 s at the end. One early full run failed on a syntax error in a figure cell, which was fixed.

The preprocessed image of sub-53 is damaged in all five versions (critical): it matches its registered MD5 but fails its own gzip check and decompresses to 600 bytes too many, and nibabel opens it without an error and returns volumes 11 to 14 scrambled and volumes 15 to 371 displaced. Counted from the end of the file, volumes 15 to 371 are intact and were used; without sub-53 the fusiform claim would be partial and `whole-brain-frequency-lifg` not reproduced. The raw functional image of sub-38 is stored with front and back reversed against its header, also in all five versions (critical): its mutual information with the participant's T1 is 0.03 as deposited and 0.22 with that axis turned round, and alignment that trusts the header goes wrong. The README says the preprocessed images are high-pass filtered and lack the first 10 volumes, but they have all 372 volumes and keep slow drift, so taking it at its word places every event 20 s too early (major). Three of 26 participants, sub-38, sub-46 and sub-52, have no preprocessed image, and the batch file of sub-38 smooths by 6 mm, not 3 mm (major). The 26 participants are not the 26 of the paper, though the README says the exclusions were applied: sub-46 and sub-52 scored 6 and 5 of 12, below the cut of 7, and two women the paper analysed are missing (major). The six movement parameters, the sound power predictor and the region centres are not deposited (minor), and `code/annotations.tsv` has no data dictionary and some irregular rows, among them 31 clitics with no time, three cells of each n-gram column with two values and 15 words with a surprisal of exactly 0 (minor). Four questions are put to the paper's authors: whether word frequency and breaks were made orthogonal to Word Rate and whether Word Rate was itself residualised, where in each volume the predictors were sampled, how the regions were chosen and the regression models set up, and how head movement was measured for the 1 mm limit, which 14 of the 23 participants exceed by the estimate here.

The author's points on the protocol: it does not say how to combine many open details, and each setting was applied to all regions at once with the share of readings per outcome reported; an open detail that the criterion does not list, the sampling phase, was treated as an assumption with the alternative as a variant; the dataset can settle a reading, as the deposited SPM files show 2 mm voxels, and those outcomes were not marked as assumed; a criterion's wording conflicted with the paper's own number, and it was tested as written, with the variant shown and a reader asked; damaged files that can be partly recovered are not covered, and the intact part was used with results also given without that participant; the atlas and brain mask are outside inputs while the claims are marked `data: dataset`, which was kept with both listed under `inputs`; and the severity of a file that fails its checksum but opens silently is unclear, and it was rated critical for the verifier to review.
E
fold -s -w 79 $TMPDIR/n.md | sed 's/ *$//' > docs/pilot-notes/brennan-2016-01.md
cat > summaries/brennan-2016-01.md <<'E'
The paper's central finding, that abstract Minimalist Grammar structure explains left temporal lobe activity beyond simpler language models, did not hold up in this data. In the anterior temporal lobe the result depends on where the regions are placed, which the paper does not fully describe; in the posterior temporal lobe no analysis choice produced it. Simpler predictors did better: word-sequence surprisal improved the fit in the left anterior temporal lobe, and part-of-speech surprisal activated the posterior temporal lobe on both sides. Phrase-structure grammar effects in the left temporal lobe held only in part. Images of 23 participants were usable, against 26 in the paper, and several region results change with modelling details.
E
cat docs/pilot-notes/brennan-2016-01.md; wc -w summaries/brennan-2016-01.md docs/pilot-notes/brennan-2016-01.md; grep -n -i '—\|rather' summaries/brennan-2016-01.md docs/pilot-notes/brennan-2016-01.md; git status --short docs summaries
```

```
# brennan-2016, Brennan et al. 2016

Seven claims reproduced on the dataset, eight partially and ten not
reproduced; none is blocked. Eighteen outcomes rest on an assumption, for most
of them that word frequency and prosodic breaks were made orthogonal to the
Word Rate predictor (reading b), which the paper does not say. The first
verification round agreed with all 25 outcomes of the first version, which
left the two as they were (reading a), but argued that (b) is better
supported, as it gives a correlation of -0.52 between CFG surprisal and word
frequency where the paper has -0.54 and (a) gives -0.08. The author adopted
(b) knowing the outcomes under both, and seven outcomes changed. The second
round agreed with all 25, conditionally for `fig5-word-rate-localizer`, and
nothing was proposed after it, so there was no third round. It pins version
1.0.4. The paper, Brennan, Stabler, Van Wagenen, Luh and Hale, "Abstract
linguistic structure correlates with temporal activity during naturalistic
comprehension" (Brain and Language, doi:10.1016/j.bandl.2016.04.008), records
fMRI from 26 analysed participants listening to a chapter of Alice in
Wonderland, and reports that syntactic predictors from n-gram models, a
context-free grammar (CFG) and a Minimalist Grammar (MG) each improve the fit
to activity in the left anterior (LATL) and posterior (LPTL) temporal lobe.
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os,textwrap
p=os.environ['TMPDIR']+'/n.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("The MG node counts, which carry the paper's main conclusion, do not in LATL (p = 0.073, against 0.0057 under (a)), and in LPTL they do in no reading and no variant. Taken alone, at least one of them is significant in each of LATL, RATL, LIFG and LPTL, which is fragile.",
"Top-down MG node counts, the region result that bears most on the paper's main conclusion, do not in LATL (p = 0.073, against 0.0057 under (a)), and in LPTL MG node counts do in no reading and no variant. Taken alone, at least one MG node count is significant in each of LATL, LPTL, the right anterior temporal lobe and the left inferior frontal gyrus (LIFG), which is fragile.")
r("Three claims of absence fail","Four claims of absence fail")
r("do in LPreM (p = 0.0002), and CFG surprisal and MG node counts have significant whole brain clusters at 2 mm, though none at 3 mm.",
"do in the left premotor region (p = 0.0002), CFG surprisal and top-down MG node counts have significant whole brain clusters at 2 mm, though none at 3 mm, and at the liberal threshold the latter have 18 clusters of 50 voxels or more.")
paras=s.strip().split("\n\n")
open('docs/pilot-notes/brennan-2016-01.md','w').write("\n\n".join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in paras)+"\n")
t="""The paper's central finding, that abstract Minimalist Grammar structure explains left temporal lobe activity beyond simpler language models, did not hold up in this data. In the anterior temporal lobe the result depends on where the regions are placed, which the paper does not fully describe; in the posterior temporal lobe no variant tested produced it. Phrase-structure grammar effects there held only in part, and Minimalist Grammar effects were not confined to the left temporal lobe as reported. Simpler predictors did better: n-gram surprisal improved the fit in the left anterior temporal lobe, and part-of-speech surprisal had effects in both posterior temporal lobes. Only 23 of the paper's 26 participants could be used, and several region results change with modelling details.
"""
t=t.replace("Only 23 of the paper's 26 participants could be used","Images of 23 participants were usable, against 26 in the paper")
open('summaries/brennan-2016-01.md','w').write(t); print(len(t.split()))
E
cat docs/pilot-notes/brennan-2016-01.md summaries/brennan-2016-01.md; grep -ci '—\|rather' docs/pilot-notes/brennan-2016-01.md summaries/brennan-2016-01.md
```

```
122
# brennan-2016, Brennan et al. 2016

Seven claims reproduced on the dataset, eight partially and ten not reproduced;
none is blocked. Eighteen outcomes rest on an assumption, for most of them that
word frequency and prosodic breaks were made orthogonal to the Word Rate
predictor (reading b), which the paper does not say. The first verification
round agreed with all 25 outcomes of the first version, which left the two as
they were (reading a), but argued that (b) is better supported, as it gives a
correlation of -0.52 between CFG surprisal and word frequency where the paper
has -0.54 and (a) gives -0.08. The author adopted (b) knowing the outcomes
under both, and seven outcomes changed. The second round agreed with all 25,
conditionally for `fig5-word-rate-localizer`, and nothing was proposed after
it, so there was no third round. It pins version 1.0.4. The paper, Brennan,
Stabler, Van Wagenen, Luh and Hale, "Abstract linguistic structure correlates
with temporal activity during naturalistic comprehension" (Brain and Language,
doi:10.1016/j.bandl.2016.04.008), records fMRI from 26 analysed participants
listening to a chapter of Alice in Wonderland, and reports that syntactic
predictors from n-gram models, a context-free grammar (CFG) and a Minimalist
Grammar (MG) each improve the fit to activity in the left anterior (LATL) and
[... 80 more lines not kept]
```

**Agent**

The notes are finished. The summary is at 122 words, over the 120 limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/brennan-2016-01.md <<'E'
The paper's central finding, that abstract Minimalist Grammar structure explains left temporal lobe activity beyond simpler language models, did not hold up in this data. In the anterior temporal lobe the result depends on where the regions are placed, which the paper does not fully describe; in the posterior temporal lobe no variant tested produced it. Phrase-structure grammar effects in both regions held only in part, and Minimalist Grammar effects were not confined to them as reported. Simpler predictors did better: n-gram surprisal improved the fit in the left anterior temporal lobe, and part-of-speech surprisal had effects in both posterior temporal lobes. Images of 23 participants were usable, against 26 in the paper, and several region results change with modelling details.
E
wc -w summaries/brennan-2016-01.md; git status --short docs summaries attempts claims entries
```

```
121 summaries/brennan-2016-01.md
?? docs/pilot-notes/brennan-2016-01.md
?? summaries/brennan-2016-01.md
```

**Agent calls Bash**

```bash
sed -i 's/ Images of 23 participants were usable, against 26 in the paper, and several region results change with modelling details\./ Images of 23 participants were usable, against 26 in the paper, and several region results are not firm./; s/, which the paper does not fully describe;/, which the paper does not fully specify;/; s/Simpler predictors did better: n-gram/Simpler predictors did better: word-sequence/; s/ in this data\. In the anterior temporal lobe the result/ in this data. In the anterior temporal lobe it/' summaries/brennan-2016-01.md; wc -w summaries/brennan-2016-01.md; cat summaries/brennan-2016-01.md
```

```
119 summaries/brennan-2016-01.md
The paper's central finding, that abstract Minimalist Grammar structure explains left temporal lobe activity beyond simpler language models, did not hold up in this data. In the anterior temporal lobe it depends on where the regions are placed, which the paper does not fully specify; in the posterior temporal lobe no variant tested produced it. Phrase-structure grammar effects in both regions held only in part, and Minimalist Grammar effects were not confined to them as reported. Simpler predictors did better: word-sequence surprisal improved the fit in the left anterior temporal lobe, and part-of-speech surprisal had effects in both posterior temporal lobes. Images of 23 participants were usable, against 26 in the paper, and several region results are not firm.
```

**Agent**

I wrote both files, `docs/pilot-notes/brennan-2016-01.md` and `summaries/brennan-2016-01.md` (119 words). I changed nothing else, and nothing is committed.

- **CatalystNeuro sentence:** `targets/dandisets.json` has no entry for ds002322, because it lists only DANDI datasets. The notes therefore leave out the sentence on a CatalystNeuro conversion.
- **Count mismatch in the sources:** the author's first report gives 7 reproduced and 8 partial. The verifier and the round 1 reply count 6 and 9 for that same version. The notes give only the final counts, which `tools/readme_row.py` prints as 7, 8, 10 and 0.

## Notes

# brennan-2016, Brennan et al. 2016

Seven claims reproduced on the dataset, eight partially and ten not reproduced; none is blocked. Eighteen outcomes rest on an assumption, for most of them that word frequency and prosodic breaks were made orthogonal to the Word Rate predictor (reading b), which the paper does not say. The first verification round agreed with all 25 outcomes of the first version, which left the two as they were (reading a), but argued that (b) is better supported, as it gives a correlation of -0.52 between CFG surprisal and word frequency where the paper has -0.54 and (a) gives -0.08. The author adopted (b) knowing the outcomes under both, and seven outcomes changed. The second round agreed with all 25, conditionally for `fig5-word-rate-localizer`, and nothing was proposed after it, so there was no third round. It pins version 1.0.4. The paper, Brennan, Stabler, Van Wagenen, Luh and Hale, "Abstract linguistic structure correlates with temporal activity during naturalistic comprehension" (Brain and Language, doi:10.1016/j.bandl.2016.04.008), records fMRI from 26 analysed participants listening to a chapter of Alice in Wonderland, and reports that syntactic predictors from n-gram models, a context-free grammar (CFG) and a Minimalist Grammar (MG) each improve the fit to activity in the left anterior (LATL) and posterior (LPTL) temporal lobe. The claims were written from the accepted manuscript in PubMed Central, without the figures or the supplement; the paper links no code. Every claim could be tested, with images of 23 participants and quiz scores of 24. The whole brain effects of part-of-speech bigram surprisal reproduce in the posterior temporal lobe (747 voxels on the left, 232 and 81 on the right) under every reading and in the fusiform gyrus, and the Word Rate map has five positive clusters, all on the left. In LATL word trigrams and part-of-speech bigrams improve the fit (p = 0.0029 and 0.0006). Top-down MG node counts, the region result that bears most on the paper's main conclusion, do not in LATL (p = 0.073, against 0.0057 under (a)), and in LPTL MG node counts do in no reading and no variant. Taken alone, at least one MG node count is significant in each of LATL, LPTL, the right anterior temporal lobe and the left inferior frontal gyrus (LIFG), which is fragile. The CFG claims in LATL and LPTL are partial, with one of two predictors passing in each. Four claims of absence fail: top-down CFG node counts improve the fit in LIFG (p = 0.0003), bottom-up MG node counts do in the left premotor region (p = 0.0002), CFG surprisal and top-down MG node counts have significant whole brain clusters at 2 mm, though none at 3 mm, and at the liberal threshold the latter have 18 clusters of 50 voxels or more. The region counts are 21, 17, 12, 19, 19 and 20 against 23, 22, 21, 24, 24 and 24, and no set of rules puts more than two of six in tolerance. With serial correlation modelled eight region outcomes would change, so they are not firm. Before the first round a reader answered a question filed on three claims, whether only the syntactic predictors were made orthogonal, and amended the criteria to list both readings. Round 1 also asked for sub-38, which had been left out, and for the variants with clitics and serial correlation under (b); in reply sub-38 was preprocessed here and added as a variant, which changes only `table1-lifg-markov`, and its reversed image became a finding. Round 2 found that the match to -0.54 also needs the 31 clitics without a time left out (-0.03 with them added), that the region outcomes differ between (a) and (b) only because the localizer puts the regions elsewhere, and that a sentence of Results 3.3 may say Word Rate itself was residualised, which would amount to (a); these are now stated, and the last went to a reader in `questions/brennan-2016.yaml`. The notebook ran in 367 s at first, and the full run took 807 s after round 1 and 675 s at the end. One early full run failed on a syntax error in a figure cell, which was fixed.

The preprocessed image of sub-53 is damaged in all five versions (critical): it matches its registered MD5 but fails its own gzip check and decompresses to 600 bytes too many, and nibabel opens it without an error and returns volumes 11 to 14 scrambled and volumes 15 to 371 displaced. Counted from the end of the file, volumes 15 to 371 are intact and were used; without sub-53 the fusiform claim would be partial and `whole-brain-frequency-lifg` not reproduced. The raw functional image of sub-38 is stored with front and back reversed against its header, also in all five versions (critical): its mutual information with the participant's T1 is 0.03 as deposited and 0.22 with that axis turned round, and alignment that trusts the header goes wrong. The README says the preprocessed images are high-pass filtered and lack the first 10 volumes, but they have all 372 volumes and keep slow drift, so taking it at its word places every event 20 s too early (major). Three of 26 participants, sub-38, sub-46 and sub-52, have no preprocessed image, and the batch file of sub-38 smooths by 6 mm, not 3 mm (major). The 26 participants are not the 26 of the paper, though the README says the exclusions were applied: sub-46 and sub-52 scored 6 and 5 of 12, below the cut of 7, and two women the paper analysed are missing (major). The six movement parameters, the sound power predictor and the region centres are not deposited (minor), and `code/annotations.tsv` has no data dictionary and some irregular rows, among them 31 clitics with no time, three cells of each n-gram column with two values and 15 words with a surprisal of exactly 0 (minor). Four questions are put to the paper's authors: whether word frequency and breaks were made orthogonal to Word Rate and whether Word Rate was itself residualised, where in each volume the predictors were sampled, how the regions were chosen and the regression models set up, and how head movement was measured for the 1 mm limit, which 14 of the 23 participants exceed by the estimate here.

The author's points on the protocol: it does not say how to combine many open details, and each setting was applied to all regions at once with the share of readings per outcome reported; an open detail that the criterion does not list, the sampling phase, was treated as an assumption with the alternative as a variant; the dataset can settle a reading, as the deposited SPM files show 2 mm voxels, and those outcomes were not marked as assumed; a criterion's wording conflicted with the paper's own number, and it was tested as written, with the variant shown and a reader asked; damaged files that can be partly recovered are not covered, and the intact part was used with results also given without that participant; the atlas and brain mask are outside inputs while the claims are marked `data: dataset`, which was kept with both listed under `inputs`; and the severity of a file that fails its checksum but opens silently is unclear, and it was rated critical for the verifier to review.

## Summary

The paper's central finding, that abstract Minimalist Grammar structure explains left temporal lobe activity beyond simpler language models, did not hold up in this data. In the anterior temporal lobe it depends on where the regions are placed, which the paper does not fully specify; in the posterior temporal lobe no variant tested produced it. Phrase-structure grammar effects in both regions held only in part, and Minimalist Grammar effects were not confined to them as reported. Simpler predictors did better: word-sequence surprisal improved the fit in the left anterior temporal lobe, and part-of-speech surprisal had effects in both posterior temporal lobes. Images of 23 participants were usable, against 26 in the paper, and several region results are not firm.

## End of run

14 turns, 1 minutes, $1.39 at API prices, result: success.
