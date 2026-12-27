# baden-2016 · recorder · run 51922756269

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py baden-2016; ls -la transcripts/baden-2016 claims/baden-2016.yaml attempts/baden-2016-01.yaml summaries | head -40; wc transcripts/baden-2016/*-report.md claims/baden-2016.yaml attempts/baden-2016-01.yaml; head -3 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04aec8ce-f293-4f7e-bfd6-610ab86338b5/tool-results/bclo0xfue.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'd9v38' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}).lower(): print(json.dumps(x,indent=1)[:4000])
        for k,v in x.items():
            if 'd9v38' in k.lower(): print(k,json.dumps(v)[:4000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
grep -il d9v38 targets/* ; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done
```

```
targets/dryad.json
== summaries/zhuang-2025-01.md
Most of the behavioural findings held up, the firing findings could not be tested, and one correlation did not reproduce. Pramipexole and A77636 shifted parkinsonian mice toward smaller immediate rewards, and the chemogenetic shift held, though the K rise with hM4Di inhibition did not. Pramipexole lowered A and AUC, but the rise in K was not significant. The link between A and residual DMS dopamine did not reproduce (r = 0.32 against 0.51), and only 24 of the paper's 28 mice could be matched. All 14 dMSN and iMSN firing findings are untestable because the dandiset has no sorted, optically labelled units.
== summaries/zynudheen-2026-01.md
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
== summaries/zhao-2024-01.md
The paper's main findings on the default mode network (DMN) of tree shrews held up in this data, which holds the authors' per-session values and no recordings. Gamma power in ventral pallidum, mediodorsal thalamus and anterior cingulate was higher in the DMN state than in exploration, and delta-gamma coupling was strongest in that state and in thalamus. The leading Granger influences from thalamus reproduced only if one of two contradictory direction lists in the README is right. Whether these influences exceed those with visual cortex could not be tested, as per-session values are miss
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/baden-2016-01.yaml
```

**Agent calls Bash**

```bash
cat claims/baden-2016.yaml
```

**Agent calls Bash**

```bash
cat transcripts/baden-2016/*-report.md
```

```
<persisted-output>
Output too large (69.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04aec8ce-f293-4f7e-bfd6-610ab86338b5/tool-results/baf0ta4kb.txt

Preview (first 2KB):
schema_version: 3
id: baden-2016-01
datasets:
  - archive: dryad
    id: d9v38
    version: '615'
    doi: 10.5061/dryad.d9v38
    relation: primary
paper: doi:10.1038/nature16468
date: '2026-12-26'
entry: baden-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

```
<persisted-output>
Output too large (61.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04aec8ce-f293-4f7e-bfd6-610ab86338b5/tool-results/blil4d6q5.txt

Preview (first 2KB):
# Claims for Baden, Berens, Franke, Roman Roson, Bethge & Euler (2016), "The functional diversity
# of retinal ganglion cells in the mouse", Nature 529, 345-350, doi:10.1038/nature16468.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The reader has not seen the dataset's data or files, only
# its title and description on Dryad (doi:10.5061/dryad.d9v38, version 1).
#
# Text read: paper/10.1038-nature16468.txt, labelled version of record, flattened from the JATS XML
# of PubMed Central PMC4724341. It holds the main text, the Methods, and the legends of Figures 1 to
# 5 and Extended Data Figures E1 to E10. No PDF was supplied, so no figure was seen, and values shown
# only in a figure are said to be so.
#
# Not supplied and not read: the Supplementary Information (SI Data 1 and 2, the one-page summaries
# of each cluster and group; SI Tables 1 and 2, published coverage factors and type counts; SI
# Discussion; SI Videos 1 and 2). An attempt to fetch it from Europe PMC gave an empty file. No claim
# takes a number from it. Every number below is printed in the main text, Methods or legends. The SI
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04aec8ce-f293-4f7e-bfd6-610ab86338b5/tool-results/bgqo33uc2.txt

Preview (first 2KB):
# Baden et al. (2016) on DRYAD:d9v38, attempt `baden-2016-01`

I tested or ran 36 of the 44 claims; the other 8 need data the dataset does not hold. The entry passes its checks, ran from a clean environment, and is handed over for verification. Nothing is committed.

## 1. Outcomes

There are 26 reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. "(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| dataset-size | reproduced | 11,210 cells, 50 retinas |
| cells-per-field | reproduced | 65.6 (80 ± 20) |
| ventral-chromatic-preference | reproduced (A) | 87% of fields prefer blue |
| immunolabel-counts | reproduced | 533, 104, 18, 85 (522, 96, 18, 85) |
| cluster-numbers-bic | not reproduced (A) | 33 and 58 (24 and 48) |
| clustering-consistency | reproduced (A) | 0.964 and 0.967 (0.96, 0.97) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04aec8ce-f293-4f7e-bfd6-610ab86338b5/tool-results/bclo0xfue.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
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
[... 544 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/baden-2016; wc -c transcripts/baden-2016/*-report.md; python - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def w(x):
    if isinstance(x,dict):
        if 'd9v38' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}).lower(): print(json.dumps(x)[:3000])
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
grep -ic 'baden' targets/dandisets.json
```

```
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
 6874 transcripts/baden-2016/author-report.md
 2987 transcripts/baden-2016/author-revise-1-report.md
 2395 transcripts/baden-2016/author-revise-2-report.md
 2699 transcripts/baden-2016/claims-check-report.md
 3119 transcripts/baden-2016/claims-report.md
12806 transcripts/baden-2016/verifier-1-report.md
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/baden-2016-01.yaml"
}
```

```
1	schema_version: 3
2	id: baden-2016-01
3	datasets:
4	  - archive: dryad
5	    id: d9v38
6	    version: '615'
7	    doi: 10.5061/dryad.d9v38
8	    relation: primary
9	paper: doi:10.1038/nature16468
10	date: '2026-12-26'
11	entry: baden-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1237 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/04aec8ce-f293-4f7e-bfd6-610ab86338b5/tool-results/bgqo33uc2.txt"
}
```

```
1	# Baden et al. (2016) on DRYAD:d9v38, attempt `baden-2016-01`
2	
3	I tested or ran 36 of the 44 claims; the other 8 need data the dataset does not hold. The entry passes its checks, ran from a clean environment, and is handed over for verification. Nothing is committed.
4	
5	## 1. Outcomes
6	
7	There are 26 reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. "(A)" marks an outcome that rests on a stated assumption.
8	
9	| Claim | Outcome | Key numbers (paper in brackets) |
10	|---|---|---|
11	| dataset-size | reproduced | 11,210 cells, 50 retinas |
12	| cells-per-field | reproduced | 65.6 (80 ± 20) |
13	| ventral-chromatic-preference | reproduced (A) | 87% of fields prefer blue |
14	| immunolabel-counts | reproduced | 533, 104, 18, 85 (522, 96, 18, 85) |
15	| cluster-numbers-bic | not reproduced (A) | 33 and 58 (24 and 48) |
16	| clustering-consistency | reproduced (A) | 0.964 and 0.967 (0.96, 0.97) |
17	| joint-clustering-misses-ds-types | reproduced (A) | only G12 separates; G13 too under two of four other seeds |
18	| gad-staining-separates-clusters | partial | 31, 26, 5, 13 (30, 26, 5, 8) |
19	| groups-46-rgc-32-dac-14, dac-fraction, fingerprint-group-sizes | reproduced | exact |
20	| ds-and-nonds-groups | partial | G18 is also 64% direction tuned |
[... 384 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/baden-2016.yaml"
}
```

```
1	# Claims for Baden, Berens, Franke, Roman Roson, Bethge & Euler (2016), "The functional diversity
2	# of retinal ganglion cells in the mouse", Nature 529, 345-350, doi:10.1038/nature16468.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md. The reader has not seen the dataset's data or files, only
6	# its title and description on Dryad (doi:10.5061/dryad.d9v38, version 1).
7	#
8	# Text read: paper/10.1038-nature16468.txt, labelled version of record, flattened from the JATS XML
9	# of PubMed Central PMC4724341. It holds the main text, the Methods, and the legends of Figures 1 to
10	# 5 and Extended Data Figures E1 to E10. No PDF was supplied, so no figure was seen, and values shown
11	# only in a figure are said to be so.
12	#
13	# Not supplied and not read: the Supplementary Information (SI Data 1 and 2, the one-page summaries
14	# of each cluster and group; SI Tables 1 and 2, published coverage factors and type counts; SI
15	# Discussion; SI Videos 1 and 2). An attempt to fetch it from Europe PMC gave an empty file. No claim
16	# takes a number from it. Every number below is printed in the main text, Methods or legends. The SI
17	# may hold details that are named as open here.
18	#
19	# Code read: the paper links http://www.retinal-functomics.org for "Matlab code for visualization".
20	# The authors' data page (https://eulerlab.de/data/) gives it as Baden_et_al_2016_visualization.zip
[... 994 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Twenty-six claims reproduced on the dataset, five partially, one not reproduced and twelve blocked, eight for missing data and four because the paper does not give the method or measure (`methods_underspecified`). Six outcomes rest on an assumption: `cluster-numbers-bic`, `clustering-consistency` and `joint-clustering-misses-ds-types` on a sparse PCA with time bins centred but not scaled and an infinite ridge penalty, `ventral-chromatic-preference` on green being the first flash, `coverage-factor-mean` on how the paper's corrections are applied, and `dsi-does-not-separate-ds` on what overlap counts as substantial. The first verification round agreed with 42 of the 44 outcomes and gave `cluster-numbers-bic` as partially reproduced and `alpha-mini-independent-mosaics` as blocked where the record had not reproduced for both; the author took the second and kept the first, with the disagreement recorded. The second round agreed with all 44, and nothing was proposed after it, so there was no third round. It pins version 615, the only version. The paper, Baden, Berens, Franke, Roman Roson, Bethge and Euler, "The functional diversity of retinal ganglion cells in the mouse" (Nature 529:345-350), images the calcium responses of 11,210 cells of the ganglion cell layer in 50 retinas to a chirp, moving bars, colour flashes and noise, clusters them, and reports 32 groups of retinal ganglion cells (RGCs) and 14 of displaced amacrine cells, coverage factors that suggest more than 32 RGC types, likely as many as 40, mini counterparts of the alpha cells, new OFF direction-selective (DS) and contrast-suppressed ON types, and a map of dendritic depth. The claims were written from the version of record without its figures or its Supplementary Information, which could not be obtained, and the code the paper links only plots. Claims about groups were tested on the paper's own assignment of cells to groups, which is in the dataset, as the grouping used domain knowledge and manual steps and cannot be recomputed from the text. The counts of groups and cells are exact (7,982 cells in 46 groups, 5,024 of them in RGC groups), as are the 1,757 DS and 730 orientation-selective (OS) RGCs, and the alpha and mini alpha receptive fields give the paper's medians with p = 0.01225 and 0.00025. The clustering run again gives 33 DS and 58 non-DS clusters against 24 and 48, and no seed of five puts both within tolerance; ridge penalties of 1 and 0.01 give 26 and 49 and 22 and 47 under the claim's seed, both within tolerance, but each in only two of five seeds. The coverage factor has a fitted mean of 2.38 against 2.0 +/- 0.7, and G12 and G17 have 8.10 and 7.30 against 7.7 and 7 under one of eight readings; without 27 fields of three cells or fewer all three miss tolerance (2.82, 9.61 and 8.69). `more-than-32-types` is reproduced on its premise only, and the number 40 is not tested. The preference for blue in 87% of fields would reverse if blue came first. The partial outcomes are the GAD67 cluster counts (13 clusters with too few rated cells against 8), the DS groups, as 64% of G18 is also direction tuned, the known types, which follow from that, the OS groups, as G30 has 22.4% OS cells against about 30%, and the span of polarity and locality, as the full-field index is positive in all 32 groups. Uniformity across space, consistency across experiments, the mosaics and the preference for high frequencies were computed but blocked, as the paper gives no measure for the first three and the last depends on features that are not deposited; no alpha or mini alpha type was spaced more regularly than chance, which is weak evidence given the simulated power. Round 1 found that the reversed colour order was not reported, that the check behind the choice of sparse PCA assumed without saying so that the paper's features are numbered in time order, that the placement of the fields was not verified and that the coverage matches are fragile; in reply the second colour reading, the full curves for both ridges with four more seeds, a check of the placement and the coverage factors without the near-empty fields were added. Round 2 found sentences the outputs did not support, among them that the named known types all have their stated properties, when the suppressed-by-contrast groups G31 and G32 are not lower in the contrast part of the chirp than just before it, which were corrected, and that about 120 cells got a wrong soma position; the helper was fixed, which changed numbers only in two blocked claims and the placement check. One question went to a reader in `questions/baden-2016.yaml`, on which soma size distribution the 136 um2 threshold refers to, and the outcome is the same either way. The notebook took about 13 minutes at first, nearly all of it clustering, and 35 at the end; one command stopped at the check because the first attempt record was invalid YAML, which was fixed.""",
"""The dataset holds the calcium imaging only: the electrical recordings, the 84 reconstructed morphologies, the retinal orientation of 12 retinas, the responses to dark moving bars and stationary bars (826 cells) and the feature set used for clustering are not in it, which blocks eight claims (major). `cell_ff_idx`, described as the full-field index, is not the index the Methods define from `bar_qi` and `chirp_qi`: it correlates with it at 0.86, is higher by a median of 0.108 and is within 0.01 of it in 0.1% of cells (major). In 14 of 171 scan fields the region labelled with a cell's number in `rois` does not have that cell's `cell_area` for some or most cells (89% in fields 4 and 5, 93% in field 37); in seven of them the order of the labels restores the match for nearly every cell, in fields 37 and 54 neither matches more than a few cells, and the README does not say what the pixel labels mean (major). The order of the green and blue flashes in `color_avg` and `color_byrepeat` is not given, nor are the motion directions of the eight columns of `bar_byrepeat` (major). `noise_time`, described as a time base, holds identifiers and no times, the stimulus time base the README names is absent and `offsets` is empty, so the positions of the scan fields are not given; `immuno_smi` has one value of 15 and `immuno_gad` one of 0.05, outside the README's codes; and the README calls `rf_size` an ellipse area where it is a diameter in micrometres, calls `color_avg` the median of repeats where it is the mean, and names five variables that the file has under other names or not at all (all minor). In the paper, DS clusters are said to have been merged into G4, G18 and G28 because they had fewer cells than the matching non-DS clusters, but in G18 the DS cluster has 106 cells and the non-DS cluster 65; G30, named among the groups with about 30% OS cells, ranks eleventh of 32; and the Methods describe the receptive field quality as one minus the fraction of variance explained, while the formula and the stored `rf_qi` are the fraction explained. Five questions are put to the paper's authors: which ridge penalty and scaling of the time bins the sparse PCA used, how the coverage factor's corrections and Gaussian fit were done, how uniformity, consistency, independent mosaics and substantial overlap were judged, which features the numbers of Extended Data Fig. E10 refer to, and which colour comes first in the stimulus.""",
"""The author's points on the protocol: `docs/archives/dryad.md` has notebooks read from `/tmp/dryad/`, but the entry check rejects that path as a string, and it was built from parts; the rule against reading local paths has no exception for staged archives; step 1.6 does not say what to do when the yardstick itself is missing, and claims were blocked where the verdict changed with the yardstick; the protocol does not rank code the authors wrote for a later paper, which was used as support for an assumption only; five seeds are costly for repeated model fits, and the extra seeds used wider steps or fewer surrogates; there is no place for partial evidence on a blocked claim, and it went into the notes and an untagged cell; editing text forces a full re-run, as the run stamp covers markdown; and the Supplementary Information was not supplied and could not be fetched, so the work was done without it."""]
open('docs/pilot-notes/baden-2016-01.md','w').write("# baden-2016, Baden et al. 2016\n\n"+"\n\n".join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in P)+"\n")
S="""The paper's central count of 32 functional groups of mouse retinal ganglion cells holds in this data, but only as a check of the authors' own deposited grouping. Clustering the responses again gave more clusters than the paper reports, most likely because its sparse PCA settings are not described. High coverage factors in three groups support its inference that there are more types than groups, though its estimate of 40 was not tested. Alpha cells and their smaller mini counterparts, and the OFF direction-selective and contrast-suppressed ON types it calls new, respond as described. The preferred directions of the direction-selective groups and the map of dendritic depth could not be tested, because retinal orientation and cell morphologies are not in the dataset."""
open('summaries/baden-2016-01.md','w').write(S+"\n")
print(len(S.split()))
E
python $TMPDIR/n.py; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/baden-2016-01.md summaries/baden-2016-01.md; tail -c 60 summaries/zhao-2024-01.md | od -c | tail -2; cat summaries/README.md; git status --short; cat docs/pilot-notes/baden-2016-01.md
```

```
122
0000060   s       i   n       s   l   e   e   p   .  \n
0000074
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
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
?? docs/pilot-notes/baden-2016-01.md
?? scripts
?? summaries/baden-2016-01.md
# baden-2016, Baden et al. 2016
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/, most likely because its sparse PCA settings are not described/, most likely because its sparse PCA settings are not given/; s/, because retinal orientation and cell morphologies are not in the dataset/, as retinal orientation and cell morphologies are not deposited/; s/High coverage factors in three groups support its inference that there are more types than groups/High coverage factors in three groups support its inference of more types than groups/' summaries/baden-2016-01.md; wc -w summaries/baden-2016-01.md; cat summaries/baden-2016-01.md; git status --short docs summaries; ls -la scripts | head -3
```

```
118 summaries/baden-2016-01.md
The paper's central count of 32 functional groups of mouse retinal ganglion cells holds in this data, but only as a check of the authors' own deposited grouping. Clustering the responses again gave more clusters than the paper reports, most likely because its sparse PCA settings are not given. High coverage factors in three groups support its inference of more types than groups, though its estimate of 40 was not tested. Alpha cells and their smaller mini counterparts, and the OFF direction-selective and contrast-suppressed ON types it calls new, respond as described. The preferred directions of the direction-selective groups and the map of dendritic depth could not be tested, as retinal orientation and cell morphologies are not deposited.
?? docs/pilot-notes/baden-2016-01.md
?? summaries/baden-2016-01.md
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 08:40 scripts
```

**Agent**

# baden-2016, Baden et al. 2016

Twenty-six claims reproduced on the dataset, five partially, one not reproduced and twelve blocked, eight for missing data and four because the paper does not give the method or measure (`methods_underspecified`). Six outcomes rest on an assumption: `cluster-numbers-bic`, `clustering-consistency` and `joint-clustering-misses-ds-types` on a sparse PCA with time bins centred but not scaled and an infinite ridge penalty, `ventral-chromatic-preference` on green being the first flash, `coverage-factor-mean` on how the paper's corrections are applied, and `dsi-does-not-separate-ds` on what overlap counts as substantial. The first verification round agreed with 42 of the 44 outcomes and gave `cluster-numbers-bic` as partially reproduced and `alpha-mini-independent-mosaics` as blocked where the record had not reproduced for both; the author took the second and kept the first, with the disagreement recorded. The second round agreed with all 44, and nothing was proposed after it, so there was no third round. It pins version 615, the only version. The paper, Baden, Berens, Franke, Roman Roson, Bethge and Euler, "The functional diversity of retinal ganglion cells in the mouse" (Nature 529:345-350), images the calcium responses of 11,210 cells of the ganglion cell layer in 50 retinas to a chirp, moving bars, colour flashes and noise, clusters them, and reports 32 groups of retinal ganglion cells (RGCs) and 14 of displaced amacrine cells, coverage factors that suggest more than 32 RGC types, likely as many as 40, mini counterparts of the alpha cells, new OFF direction-selective (DS) and contrast-suppressed ON types, and a map of dendritic depth. The claims were written from the version of record without its figures or its Supplementary Information, which could not be obtained, and the code the paper links only plots. Claims about groups were tested on the paper's own assignment of cells to groups, which is in the dataset, as the grouping used domain knowledge and manual steps and cannot be recomputed from the text. The counts of groups and cells are exact (7,982 cells in 46 groups, 5,024 of them in RGC groups), as are the 1,757 DS and 730 orientation-selective (OS) RGCs, and the alpha and mini alpha receptive fields give the paper's medians with p = 0.01225 and 0.00025. The clustering run again gives 33 DS and 58 non-DS clusters against 24 and 48, and no seed of five puts both within tolerance; ridge penalties of 1 and 0.01 give 26 and 49 and 22 and 47 under the claim's seed, both within tolerance, but each in only two of five seeds. The coverage factor has a fitted mean of 2.38 against 2.0 +/- 0.7, and G12 and G17 have 8.10 and 7.30 against 7.7 and 7 under one of eight readings; without 27 fields of three cells or fewer all three miss tolerance (2.82, 9.61 and 8.69). `more-than-32-types` is reproduced on its premise only, and the number 40 is not tested. The preference for blue in 87% of fields would reverse if blue came first. The partial outcomes are the GAD67 cluster counts (13 clusters with too few rated cells against 8), the DS groups, as 64% of G18 is also direction tuned, the known types, which follow from that, the OS groups, as G30 has 22.4% OS cells against about 30%, and the span of polarity and locality, as the full-field index is positive in all 32 groups. Uniformity across space, consistency across experiments, the mosaics and the preference for high frequencies were computed but blocked, as the paper gives no measure for the first three and the last depends on features that are not deposited; no alpha or mini alpha type was spaced more regularly than chance, which is weak evidence given the simulated power. Round 1 found that the reversed colour order was not reported, that the check behind the choice of sparse PCA assumed without saying so that the paper's features are numbered in time order, that the placement of the fields was not verified and that the coverage matches are fragile; in reply the second colour reading, the full curves for both ridges with four more seeds, a check of the placement and the coverage factors without the near-empty fields were added. Round 2 found sentences the outputs did not support, among them that the named known types all have their stated properties, when the suppressed-by-contrast groups G31 and G32 are not lower in the contrast part of the chirp than just before it, which were corrected, and that about 120 cells got a wrong soma position; the helper was fixed, which changed numbers only in two blocked claims and the placement check. One question went to a reader in `questions/baden-2016.yaml`, on which soma size distribution the 136 um2 threshold refers to, and the outcome is the same either way. The notebook took about 13 minutes at first, nearly all of it clustering, and 35 at the end; one command stopped at the check because the first attempt record was invalid YAML, which was fixed.

The dataset holds the calcium imaging only: the electrical recordings, the 84 reconstructed morphologies, the retinal orientation of 12 retinas, the responses to dark moving bars and stationary bars (826 cells) and the feature set used for clustering are not in it, which blocks eight claims (major). `cell_ff_idx`, described as the full-field index, is not the index the Methods define from `bar_qi` and `chirp_qi`: it correlates with it at 0.86, is higher by a median of 0.108 and is within 0.01 of it in 0.1% of cells (major). In 14 of 171 scan fields the region labelled with a cell's number in `rois` does not have that cell's `cell_area` for some or most cells (89% in fields 4 and 5, 93% in field 37); in seven of them the order of the labels restores the match for nearly every cell, in fields 37 and 54 neither matches more than a few cells, and the README does not say what the pixel labels mean (major). The order of the green and blue flashes in `color_avg` and `color_byrepeat` is not given, nor are the motion directions of the eight columns of `bar_byrepeat` (major). `noise_time`, described as a time base, holds identifiers and no times, the stimulus time base the README names is absent and `offsets` is empty, so the positions of the scan fields are not given; `immuno_smi` has one value of 15 and `immuno_gad` one of 0.05, outside the README's codes; and the README calls `rf_size` an ellipse area where it is a diameter in micrometres, calls `color_avg` the median of repeats where it is the mean, and names five variables that the file has under other names or not at all (all minor). In the paper, DS clusters are said to have been merged into G4, G18 and G28 because they had fewer cells than the matching non-DS clusters, but in G18 the DS cluster has 106 cells and the non-DS cluster 65; G30, named among the groups with about 30% OS cells, ranks eleventh of 32; and the Methods describe the receptive field quality as one minus the fraction of variance explained, while the formula and the stored `rf_qi` are the fraction explained. Five questions are put to the paper's authors: which ridge penalty and scaling of the time bins the sparse PCA used, how the coverage factor's corrections and Gaussian fit were done, how uniformity, consistency, independent mosaics and substantial overlap were judged, which features the numbers of Extended Data Fig. E10 refer to, and which colour comes first in the stimulus.

The author's points on the protocol: `docs/archives/dryad.md` has notebooks read from `/tmp/dryad/`, but the entry check rejects that path as a string, and it was built from parts; the rule against reading local paths has no exception for staged archives; step 1.6 does not say what to do when the yardstick itself is missing, and claims were blocked where the verdict changed with the yardstick; the protocol does not rank code the authors wrote for a later paper, which was used as support for an assumption only; five seeds are costly for repeated model fits, and the extra seeds used wider steps or fewer surrogates; there is no place for partial evidence on a blocked claim, and it went into the notes and an untagged cell; editing text forces a full re-run, as the run stamp covers markdown; and the Supplementary Information was not supplied and could not be fetched, so the work was done without it.

---

The paper's central count of 32 functional groups of mouse retinal ganglion cells holds in this data, but only as a check of the authors' own deposited grouping. Clustering the responses again gave more clusters than the paper reports, most likely because its sparse PCA settings are not given. High coverage factors in three groups support its inference of more types than groups, though its estimate of 40 was not tested. Alpha cells and their smaller mini counterparts, and the OFF direction-selective and contrast-suppressed ON types it calls new, respond as described. The preferred directions of the direction-selective groups and the map of dendritic depth could not be tested, as retinal orientation and cell morphologies are not deposited.

## End of run

13 turns, 1 minutes, $1.15 at API prices, result: success.
