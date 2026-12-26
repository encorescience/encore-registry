# lenz-2023 · recorder · run 51831435379

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; ls transcripts/lenz-2023 summaries | head -60; python tools/readme_row.py lenz-2023; wc attempts/lenz-2023-01.yaml claims/lenz-2023.yaml transcripts/lenz-2023/*.md; grep -n -B12 -A25 v15dv420w targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lenz-2023-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/lenz-2023.yaml"
}
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3e17b4d-0d1b-42a5-b151-4712511c8790/tool-results/b7c9sispg.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
1	# Claims for Lenz et al. (2023), "Denervated mouse CA1 pyramidal neurons express homeostatic
2	# synaptic plasticity following entorhinal cortex lesion", doi:10.3389/fnmol.2023.1148219.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md. The reader has not seen the dataset's data or its files.
5	#
6	# Text read: the version of record, full text as flattened from the open access JATS of PMC10130538
7	# (Europe PMC), with the Methods and all figure legends. Of the supplement, Tables S1 to S5 are
8	# stored beside it as spreadsheets (supp-table_1 to supp-table_5). The reader read only the listing of
9	# their sheets, columns and row counts; the checker (see checks) read the first sheet of each, to
10	# settle how Figure 4C counts genes. S1 and S2 are the DESeq2 results of SCL and of ECL against
11	# control (11438 and 11212 genes), S3 the common genes, S4 the SCL-only and S5 the ECL-only genes.
12	# Supplementary Figure S1 was not supplied; one secondary claim
13	# (figs1-synapse-terms-both) rests on the sentence of the Results that cites it. No PDF or figure
14	# image was supplied, so which star belongs to which comparison could not be read.
15	#
16	# Data the paper used. Mouse organotypic entorhino-hippocampal slice cultures (postnatal day 4 to 5,
17	# C57BL/6J and Thy1-eGFP, either sex, at least 18 days in vitro). Three groups, non-lesioned control,
18	# Schaffer collateral lesion (SCL) and entorhinal cortex lesion (ECL), studied 3 days after lesion;
19	# and hM4D(Gi) silencing of CA3 or of the entorhinal cortex (EC) with CNO (100 uM, 2 days) against
20	# vehicle. CA1 layers are str. oriens (sor), str. pyramidale (pcl), str. radiatum (rad) and str.
[... 550 more lines not kept]
```

```
1	schema_version: 3
2	id: lenz-2023-01
3	datasets:
4	- archive: dryad
5	  id: v15dv420w
6	  version: '234802'
7	  doi: 10.5061/dryad.v15dv420w
8	  relation: primary
9	paper: doi:10.3389/fnmol.2023.1148219
10	date: '2026-12-25'
11	entry: lenz-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 957 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3e17b4d-0d1b-42a5-b151-4712511c8790/tool-results/b7c9sispg.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 609 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/lenz-2023; cat transcripts/lenz-2023/author-report.md; for f in $(ls transcripts/lenz-2023/*-report.md | grep -v author-report); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3e17b4d-0d1b-42a5-b151-4712511c8790/tool-results/baxda1135.txt

Preview (first 2KB):
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
The Lenz 2023 attempt is finished: all 26 claims were tested, 25 were reproduced and 1 was not. The entry passes its checks and runs from a clean environment. The handover package is built, and nothing is committed.

[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,(str,list)) and 'v15dv420w' in str(v) for v in o.values()) and not any(isinstance(v,(dict,)) for v in o.values()): print(json.dumps(o,indent=1)[:4000])
        else: [w(v) for v in o.values()]
    elif isinstance(o,list): [w(v) for v in o]
d=json.load(open('targets/dandisets.json')); w(d)
E
ls summaries | tail -5; for f in $(ls -t summaries/* | head -3); do echo "== $f"; cat $f; done; python tools/readme_row.py lenz-2023; ls docs/pilot-notes | grep -i lenz
```

```
zhong-2026-01.md
zhu-2022-01.md
zhu-2023-02.md
zhuang-2025-01.md
zynudheen-2026-01.md
== summaries/zempolich-2026-01.md
Mice correcting their lever presses after errors, and graded planning activity before a press in auditory (A1) and secondary motor cortex (M2), held up in this data. A1 responses to errors were often stronger before a correction, but overshoot and undershoot neurons were not clearly separate populations; the paper does not fully describe their selection. Error feedback shifting M2 planning held only in part, as some of the difference preceded the feedback. A1 and M2 activity aligned less closely than reported (distance 0.334 against 0.18), with key analysis choices left open in the paper. Whether silencing auditory cortex distorts M2 activity, and whether unskilled mice lack the shared structure, could not be tested because those recordings are missing.
== summaries/zynudheen-2026-01.md
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
== summaries/zhuang-2025-01.md
Most of the behavioural findings held up, the firing findings could not be tested, and one correlation did not reproduce. Pramipexole and A77636 shifted parkinsonian mice toward smaller immediate rewards, and the chemogenetic shift held, though the K rise with hM4Di inhibition did not. Pramipexole lowered A and AUC, but the rise in K was not significant. The link bet
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3e17b4d-0d1b-42a5-b151-4712511c8790/tool-results/baxda1135.txt"
}
```

```
1	author-report.md
2	author-revise-1-report.md
3	author-revise-1.md
4	author-revise-2-report.md
5	author-revise-2.md
6	author.md
7	claims-check-report.md
8	claims-check.md
9	claims-report.md
10	claims.md
11	verifier-1-report.md
12	verifier-1.md
13	verifier-2-report.md
14	verifier-2.md
15	The Lenz 2023 attempt is finished: all 26 claims were tested, 25 were reproduced and 1 was not. The entry passes its checks and runs from a clean environment. The handover package is built, and nothing is committed.
16	
17	## 1. Outcomes
18	
19	| Claims | Outcome |
20	|---|---|
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "v15dv420w|lenz" -r targets | cut -c1-1500; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));x=list(d.items())[:2] if isinstance(d,dict) else d[:2];print(str(x)[:1500])"; cat summaries/README.md
```

```
targets/contributors.yaml:5327:  - name: Irene Lenzi
targets/dryad.json:2954:   "id": "v15dv420w",
targets/dryad.json:2956:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.v15dv420w",
targets/dryad.json:2957:   "doi": "10.5061/dryad.v15dv420w",
<class 'dict'> 5
[('schema_version', 1), ('generated', '2026-12-21T00:16:19+00:00')]
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
```

**Agent calls Bash**

```bash
sed -n 2945,2990p targets/dryad.json | cut -c1-3000; grep -c catalystneuro targets/dryad.json; grep -l "g:Profiler\|DRYAD\|Dryad" docs/pilot-notes/* | head -5
```

```
"title": "A resource-rational theory of set size effects in human visual working memory",
     "relation": "primary_article",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "v15dv420w",
   "name": "Denervated mouse CA1 pyramidal neurons express homeostatic synaptic plasticity following entorhinal cortex lesion",
   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.v15dv420w",
   "doi": "10.5061/dryad.v15dv420w",
   "published_version": "234802",
   "version_number": 8,
   "published": "2023-03-27",
   "license": "https://spdx.org/licenses/CC0-1.0.html",
   "asset_count": 8,
   "size_gb": 0.0035,
   "data_standards": [
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,re,textwrap
s=json.dumps
d=json.load(open('targets/dryad.json'))
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='v15dv420w': print(o.get('catalystneuro'), [p for k,p in o.items() if k in('papers','paper')])
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
P=["""Twenty-one claims reproduced on the dataset and one not reproduced; the four enrichment claims, which also use the gene annotations and enrichment test of g:Profiler (`with_inputs`), are counted apart, all four reproduced. No claim is blocked. Eight outcomes rest on an assumption: `fig1b-scl-microglia-increase`, that Dunn's test compares each lesion with control only; `fig3c-rad-scl-stronger-than-ecl` and `fig3c-lcm-only-ecl-below-control`, that the endpoint tests use spine density normalized to day 0; the four enrichment claims, that the background is g:Profiler's default, with `figs1-synapse-terms-both` also read as all significant terms; and `fig6c-ca3-amplitude-frequency-no-change`, that Sidak's test uses the pooled variance, as the criterion sets it. Both verification rounds agreed with all 26 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 234802, whose eight files are identical to those of version 227087. The paper, Lenz et al., "Denervated mouse CA1 pyramidal neurons express homeostatic synaptic plasticity following entorhinal cortex lesion" (doi:10.3389/fnmol.2023.1148219), cuts the Schaffer collaterals (SCL) or lesions the entorhinal cortex (ECL) in mouse entorhino-hippocampal slice cultures, and reports that after 3 days microglia gather and boutons degenerate in the denervated CA1 layers, that spines are lost in all layers after both lesions, that 1988 genes are regulated in common, that excitatory synapses strengthen after ECL or silencing of the entorhinal cortex (EC) but not after SCL or CA3 silencing, and that oxidized RNA rises after both lesions. The claims were written from the version of record without its figure images or Supplementary Figure S1; the paper links no analysis code. The dataset holds the values behind each figure in seven Prism files, with the authors' own test results in a compressed block that the author decoded and used to choose between readings. All 202 stored p-values of the Dunn, Wilcoxon, Mann-Whitney and Sidak tests agree at the digits Prism shows when the tests are run the authors' way. The microglia, degeneration, spine loss, sEPSC, mEPSC and oxRNA claims reproduce, but the share of synapses that degenerate could not be tested, as the files hold no count of all synapses. SCL raises microglia in str. oriens with p = 0.0404 over two pairs and 0.0606 over three, which would make that claim partial. The two endpoint claims of Figure 3C hold for normalized density only (raw p = 0.17 for SCL against ECL in str. radiatum and 0.21 for ECL against control in str. lacunosum-moleculare). The 1988, 870 and 810 genes match exactly, as a recount of the deposited DESeq2 results; the differential expression was not repeated from the reads, which are in GEO. With the genes of the paper's tables as background, no synapse term and no oxidation term of the SCL-only genes is significant, so the record calls the Figure 4F match a repeat of what the authors probably did and not evidence of enrichment beyond genes expressed in this tissue; the oxidation claim of Figure 4F rests on one term, the oxidoreductase complex. `fig6c-ca3-amplitude-frequency-no-change` fails on one of 50 amplitude bins (15 pA, p = 0.031) with the pooled variance; with each bin's own variance, which the authors' stored test used, no bin differs (smallest p 0.74) and the claim would be reproduced. Round 1 found that this outcome turns on the variance, that the enrichment conclusions had to say they depend on the background, and that reading Figure S1 as all significant terms had no stated reason; in reply the caveats and the reason were written in, a shuffle of the treatment labels showed that the pooled test finds a bin in 43% to 46% of shuffles for CA3 silencing against 1.4% to 2.5% with own variances, and whether the criterion should let both variances count went to a reader in `questions/lenz-2023.yaml`. Round 2 found sentences the outputs did not support, among them that the stored results had all been matched when the all-layers tests of Figure 2 had not been rerun; they were corrected and the tests run. The author's run took about 30 minutes, and the notebook about 2.5 minutes, mostly waiting for g:Profiler, and 158 s at the end. The only failures were small errors in the author's scripts and a path check, all fixed.""",
"""No table says which culture a value comes from (major): Figure 5 has 145 cells from 39 cultures, Figure 7 has 150 fields from 30, and Figure 2 has images from three cultures per group, so an analysis that allows for cells or fields of one culture being alike cannot be run without guessing. Taking each run of five fields in Figure 7 as a culture, 3 of the 6 comparisons with control stay significant and SCL against ECL in str. radiatum does not (p = 0.83 against 0.033 over fields), but the order of the fields is a guess and decides nothing. In the Figure 3 file, the stored Kruskal-Wallis sheets titled "absolute" for str. oriens and str. lacunosum-moleculare were run on the normalized tables, so the file holds no endpoint test of raw density for these layers, where raw values give p = 0.173 and 0.212 for ECL against control and normalized ones 0.0013 and 0.041 (minor). In 7 of 116 cells the amplitude bins of Figure 6 add up to over 10% less than the cell's mEPSC frequency in the same file, with the largest gap 0.52 of 1.28 Hz in EC control cell 15; scaling the bins changes no outcome (minor). The statistical evaluations the paper says are on Dryad are only in a binary block of the Prism files, and the README names the tests of Figure 3 only and gives none of the settings that decide some results (minor). In the paper, the legends of Figures 1, 2 and 7 describe a test of three groups, but the stored tests for Figures 1B, 2B, 7B and two layers of 2C rank the values of all layers together; with the authors' pairs no conclusion changes when each layer is tested alone. The pooled variance used for the amplitude/frequency plot after EC silencing marks at least one bin in 32% to 34% of label shuffles, so some of its 18 marked bins may not stand, though the difference holds with either variance (2 bins with each bin's own). Four questions are put to the paper's authors: which pairs Dunn's test compares, whether the endpoint tests of Figure 3C use normalized density, why sphericity was assumed for EC silencing and not for CA3 silencing, and which background the enrichment used, with the terms that make up the clusters of Figures 4E, 4F and S1.""",
"""The author's points on the protocol: `docs/archives/dryad.md` has notebooks read `/tmp/dryad/...`, but `tools/entry.py check` rejects that literal path, and it was built from parts to pass; the protocol does not say what to do when the deposit shows that the authors used a setting the criterion makes only a variant, and `fig6c-ca3-amplitude-frequency-no-change` was judged by the criterion with the conflict recorded; it does not say whether results stored inside data files can settle an open method, and they were used to choose between named readings, never as a result, with those outcomes still marked as assumed; the claims file calls all three pairs the best-supported reading of Dunn's test, and the other was adopted for `fig1b-scl-microglia-increase` because the stored tests show it; the g:Profiler archive serves build `14312d5d` and not the paper's `bf42210`, for the same data release, which was recorded as a deviation; the paper's reads and counts are in GEO (GSE223096), an archive the registry does not read, though the claims did not need them; and the severity scale does not clearly cover missing culture labels, which were rated major because they block any culture-level analysis."""]
w=lambda p:textwrap.fill(p,78,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/lenz-2023-01.md','w').write("# lenz-2023, Lenz et al. 2023\n\n"+"\n\n".join(map(w,P))+"\n")
S="""The paper's main findings hold up in this data. Three days after lesion, microglia and degenerating boutons increased in the denervated CA1 layers, spines were lost in all layers, and oxidized RNA rose after both lesions. Excitatory synapses strengthened after entorhinal cortex lesion or silencing, but not after Schaffer collateral lesion or CA3 silencing, apart from one of 50 amplitude bins after CA3 silencing that differed only under a variance setting the authors did not use. The counts of regulated genes matched, though they were recounted from the authors' deposited results. The synapse enrichment specific to entorhinal lesion appeared only against all annotated genes, not against the genes in the paper's own tables."""
open('summaries/lenz-2023-01.md','w').write(S+"\n")
print(len(S.split()),[len(p.split()) for p in P])
for x in P+[S]: assert not re.search('\u2014|\\brather\\b|\\*\\*',x)
E
git status --short; cat docs/pilot-notes/lenz-2023-01.md
```

```
[] [[{'doi': '10.3389/fnmol.2023.1148219', 'title': 'Denervated mouse CA1 pyramidal neurons express homeostatic synaptic plasticity following entorhinal cortex lesion', 'relation': 'primary_article', 'resource_type': 'JournalArticle', 'preprint': False}]]
113 [693, 397, 188]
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
?? docs/pilot-notes/lenz-2023-01.md
?? scripts
?? summaries/lenz-2023-01.md
# lenz-2023, Lenz et al. 2023

Twenty-one claims reproduced on the dataset and one not reproduced; the four
enrichment claims, which also use the gene annotations and enrichment test of
g:Profiler (`with_inputs`), are counted apart, all four reproduced. No claim
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re,textwrap
p='docs/pilot-notes/lenz-2023-01.md'
b=open(p).read().split("\n\n")
j=" ".join(b[1].split())
o="spine loss, sEPSC, mEPSC and oxRNA claims reproduce, but"
assert o in j
j=j.replace(o,"spine loss, sEPSC and oxRNA claims reproduce, as do all the mEPSC claims but one, but")
b[1]=textwrap.fill(j,78,break_long_words=False,break_on_hyphens=False)
open(p,'w').write("\n\n".join(b))
S="""The paper's main findings hold up in this data. Three days after lesion, microglia and degenerating boutons increased in the denervated CA1 layers, spines were lost in all layers, and oxidized RNA rose after both lesions. Excitatory synapses strengthened after entorhinal cortex lesion or silencing, but not after Schaffer collateral lesion or CA3 silencing. One finer check of CA3 silencing did not reproduce, on one of 50 amplitude bins, because the variance setting used differs from the authors', which the paper does not state. Counts of regulated genes matched in the authors' deposited results, but the synapse enrichment specific to entorhinal lesion appeared only against all annotated genes, not against the genes in the paper's own tables."""
open('summaries/lenz-2023-01.md','w').write(S+"\n");print(len(S.split()))
E
git status --short docs summaries; sed -n 3,40p docs/pilot-notes/lenz-2023-01.md; tail -c 60 docs/pilot-notes/lenz-2023-01.md; ls -la scripts
```

```
117
?? docs/pilot-notes/lenz-2023-01.md
?? summaries/lenz-2023-01.md
Twenty-one claims reproduced on the dataset and one not reproduced; the four
enrichment claims, which also use the gene annotations and enrichment test of
g:Profiler (`with_inputs`), are counted apart, all four reproduced. No claim
is blocked. Eight outcomes rest on an assumption:
`fig1b-scl-microglia-increase`, that Dunn's test compares each lesion with
control only; `fig3c-rad-scl-stronger-than-ecl` and
`fig3c-lcm-only-ecl-below-control`, that the endpoint tests use spine density
normalized to day 0; the four enrichment claims, that the background is
g:Profiler's default, with `figs1-synapse-terms-both` also read as all
significant terms; and `fig6c-ca3-amplitude-frequency-no-change`, that Sidak's
test uses the pooled variance, as the criterion sets it. Both verification
rounds agreed with all 26 outcomes, and nothing was proposed after the second,
so there was no third round. It pins version 234802, whose eight files are
identical to those of version 227087. The paper, Lenz et al., "Denervated
mouse CA1 pyramidal neurons express homeostatic synaptic plasticity following
entorhinal cortex lesion" (doi:10.3389/fnmol.2023.1148219), cuts the Schaffer
collaterals (SCL) or lesions the entorhinal cortex (ECL) in mouse
[... 23 more lines not kept]
```

**Agent**

The dataset's record is in `targets/dryad.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes have no conversion sentence.

# lenz-2023, Lenz et al. 2023

Twenty-one claims reproduced on the dataset and one not reproduced; the four enrichment claims, which also use the gene annotations and enrichment test of g:Profiler (`with_inputs`), are counted apart, all four reproduced. No claim is blocked. Eight outcomes rest on an assumption: `fig1b-scl-microglia-increase`, that Dunn's test compares each lesion with control only; `fig3c-rad-scl-stronger-than-ecl` and `fig3c-lcm-only-ecl-below-control`, that the endpoint tests use spine density normalized to day 0; the four enrichment claims, that the background is g:Profiler's default, with `figs1-synapse-terms-both` also read as all significant terms; and `fig6c-ca3-amplitude-frequency-no-change`, that Sidak's test uses the pooled variance, as the criterion sets it. Both verification rounds agreed with all 26 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 234802, whose eight files are identical to those of version 227087. The paper, Lenz et al., "Denervated mouse CA1 pyramidal neurons express homeostatic synaptic plasticity following entorhinal cortex lesion" (doi:10.3389/fnmol.2023.1148219), cuts the Schaffer collaterals (SCL) or lesions the entorhinal cortex (ECL) in mouse entorhino-hippocampal slice cultures, and reports that after 3 days microglia gather and boutons degenerate in the denervated CA1 layers, that spines are lost in all layers after both lesions, that 1988 genes are regulated in common, that excitatory synapses strengthen after ECL or silencing of the entorhinal cortex (EC) but not after SCL or CA3 silencing, and that oxidized RNA rises after both lesions. The claims were written from the version of record without its figure images or Supplementary Figure S1; the paper links no analysis code. The dataset holds the values behind each figure in seven Prism files, with the authors' own test results in a compressed block that the author decoded and used to choose between readings. All 202 stored p-values of the Dunn, Wilcoxon, Mann-Whitney and Sidak tests agree at the digits Prism shows when the tests are run the authors' way. The microglia, degeneration, spine loss, sEPSC and oxRNA claims reproduce, as do all the mEPSC claims but one, but the share of synapses that degenerate could not be tested, as the files hold no count of all synapses. SCL raises microglia in str. oriens with p = 0.0404 over two pairs and 0.0606 over three, which would make that claim partial. The two endpoint claims of Figure 3C hold for normalized density only (raw p = 0.17 for SCL against ECL in str. radiatum and 0.21 for ECL against control in str. lacunosum-moleculare). The 1988, 870 and 810 genes match exactly, as a recount of the deposited DESeq2 results; the differential expression was not repeated from the reads, which are in GEO. With the genes of the paper's tables as background, no synapse term and no oxidation term of the SCL-only genes is significant, so the record calls the Figure 4F match a repeat of what the authors probably did and not evidence of enrichment beyond genes expressed in this tissue; the oxidation claim of Figure 4F rests on one term, the oxidoreductase complex. `fig6c-ca3-amplitude-frequency-no-change` fails on one of 50 amplitude bins (15 pA, p = 0.031) with the pooled variance; with each bin's own variance, which the authors' stored test used, no bin differs (smallest p 0.74) and the claim would be reproduced. Round 1 found that this outcome turns on the variance, that the enrichment conclusions had to say they depend on the background, and that reading Figure S1 as all significant terms had no stated reason; in reply the caveats and the reason were written in, a shuffle of the treatment labels showed that the pooled test finds a bin in 43% to 46% of shuffles for CA3 silencing against 1.4% to 2.5% with own variances, and whether the criterion should let both variances count went to a reader in `questions/lenz-2023.yaml`. Round 2 found sentences the outputs did not support, among them that the stored results had all been matched when the all-layers tests of Figure 2 had not been rerun; they were corrected and the tests run. The author's run took about 30 minutes, and the notebook about 2.5 minutes, mostly waiting for g:Profiler, and 158 s at the end. The only failures were small errors in the author's scripts and a path check, all fixed.

No table says which culture a value comes from (major): Figure 5 has 145 cells from 39 cultures, Figure 7 has 150 fields from 30, and Figure 2 has images from three cultures per group, so an analysis that allows for cells or fields of one culture being alike cannot be run without guessing. Taking each run of five fields in Figure 7 as a culture, 3 of the 6 comparisons with control stay significant and SCL against ECL in str. radiatum does not (p = 0.83 against 0.033 over fields), but the order of the fields is a guess and decides nothing. In the Figure 3 file, the stored Kruskal-Wallis sheets titled "absolute" for str. oriens and str. lacunosum-moleculare were run on the normalized tables, so the file holds no endpoint test of raw density for these layers, where raw values give p = 0.173 and 0.212 for ECL against control and normalized ones 0.0013 and 0.041 (minor). In 7 of 116 cells the amplitude bins of Figure 6 add up to over 10% less than the cell's mEPSC frequency in the same file, with the largest gap 0.52 of 1.28 Hz in EC control cell 15; scaling the bins changes no outcome (minor). The statistical evaluations the paper says are on Dryad are only in a binary block of the Prism files, and the README names the tests of Figure 3 only and gives none of the settings that decide some results (minor). In the paper, the legends of Figures 1, 2 and 7 describe a test of three groups, but the stored tests for Figures 1B, 2B, 7B and two layers of 2C rank the values of all layers together; with the authors' pairs no conclusion changes when each layer is tested alone. The pooled variance used for the amplitude/frequency plot after EC silencing marks at least one bin in 32% to 34% of label shuffles, so some of its 18 marked bins may not stand, though the difference holds with either variance (2 bins with each bin's own). Four questions are put to the paper's authors: which pairs Dunn's test compares, whether the endpoint tests of Figure 3C use normalized density, why sphericity was assumed for EC silencing and not for CA3 silencing, and which background the enrichment used, with the terms that make up the clusters of Figures 4E, 4F and S1.

The author's points on the protocol: `docs/archives/dryad.md` has notebooks read `/tmp/dryad/...`, but `tools/entry.py check` rejects that literal path, and it was built from parts to pass; the protocol does not say what to do when the deposit shows that the authors used a setting the criterion makes only a variant, and `fig6c-ca3-amplitude-frequency-no-change` was judged by the criterion with the conflict recorded; it does not say whether results stored inside data files can settle an open method, and they were used to choose between named readings, never as a result, with those outcomes still marked as assumed; the claims file calls all three pairs the best-supported reading of Dunn's test, and the other was adopted for `fig1b-scl-microglia-increase` because the stored tests show it; the g:Profiler archive serves build `14312d5d` and not the paper's `bf42210`, for the same data release, which was recorded as a deviation; the paper's reads and counts are in GEO (GSE223096), an archive the registry does not read, though the claims did not need them; and the severity scale does not clearly cover missing culture labels, which were rated major because they block any culture-level analysis.

---

The paper's main findings hold up in this data. Three days after lesion, microglia and degenerating boutons increased in the denervated CA1 layers, spines were lost in all layers, and oxidized RNA rose after both lesions. Excitatory synapses strengthened after entorhinal cortex lesion or silencing, but not after Schaffer collateral lesion or CA3 silencing. One finer check of CA3 silencing did not reproduce, on one of 50 amplitude bins, because the variance setting used differs from the authors', which the paper does not state. Counts of regulated genes matched in the authors' deposited results, but the synapse enrichment specific to entorhinal lesion appeared only against all annotated genes, not against the genes in the paper's own tables.

## End of run

12 turns, 1 minutes, $1.07 at API prices, result: success.
