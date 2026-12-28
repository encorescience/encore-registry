# dominguez-alvaro-2020 · recorder · run 52189752435

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; ls summaries | tail -5; ls transcripts/dominguez-alvaro-2020; python tools/readme_row.py dominguez-alvaro-2020; wc attempts/dominguez-alvaro-2020-01.yaml claims/dominguez-alvaro-2020.yaml transcripts/dominguez-alvaro-2020/*report.md
```

```
<persisted-output>
Output too large (37.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/562ef360-9fcb-466b-83af-0694a7577aa8/tool-results/b0w7tjfup.txt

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

**Agent calls Bash**

```bash
cat claims/dominguez-alvaro-2020.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if '3GMJ-FEZ' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}) : print(json.dumps(x,indent=1))
        else:
            for k,v in x.items():
                if '3GMJ-FEZ' in k: print(k,json.dumps(v,indent=1))
                else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/562ef360-9fcb-466b-83af-0694a7577aa8/tool-results/brewr02aj.txt

Preview (first 2KB):
# Claims for Dominguez-Alvaro et al. (2020), "3D Ultrastructural Study of Synapses in the Human
# Entorhinal Cortex", Cerebral Cortex, doi:10.1093/cercor/bhaa233, on EBRAINS dataset 3GMJ-FEZ.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text served by PubMed Central (PMC7727377, open access JATS, flattened to
# paper/10.1093-cercor-bhaa233.txt): main text, Methods, legends and Tables 1 to 5. Supplement read
# from the .docx beside it: Supplementary Tables 1 to 4 and Supplementary Figures 1 to 4 with their
# legends. Main figures were read from their legends only (no PDF was supplied).
#
# Code: the paper links no analysis code. It names its software: EspINA 2.1.9 (segmentation, counting
# frame, SAS), R with the spatstat package (spatial analysis) and GraphPad Prism 7.00 (statistics).
# No repository was read.
#
# Data the paper used. Neuropil of the medial entorhinal cortex (EC), layers II and III, from
# autopsies of 4 men: AB1 (45 y), AB3 (53 y), IF10 (66 y; the Discussion says 65) and M16 (40 y).
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/dominguez-alvaro-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: dominguez-alvaro-2020-01
3	datasets:
4	- archive: ebrains
5	  id: 3gmj-fez
6	  version: v1
7	  doi: 10.25493/3GMJ-FEZ
8	  relation: primary
9	paper: doi:10.1093/cercor/bhaa233
10	date: '2026-12-27'
11	entry: dominguez-alvaro-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1048 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/dominguez-alvaro-2020/*report.md; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/562ef360-9fcb-466b-83af-0694a7577aa8/tool-results/bi4qoi7y2.txt

Preview (first 2KB):
The attempt is finished through step 6: all 32 claims were tested, with 29 reproduced, 2 partially reproduced and 1 not reproduced. The final run passed with 0 check errors, and the handover folder was written to `executed/dominguez-alvaro-2020/handover`. I have not verified my own work.

## 1. Outcomes

A star marks an outcome that rests on an assumption.

| Claim | Outcome |
|---|---|
| synapse-counts, density-values, density-layers-similar | reproduced |
| as-ss-proportion, as-ss-ratio-layers-similar | reproduced |
| **spatial-random** | **partially reproduced\*** (16 of 24 stacks fit; the claim needs 22) |
| as-area-larger-than-ss-layer2, as-larger-than-ss-layer3, perimeter-layer2-values | reproduced |
| as-larger-in-layer3, ss-size-layers-similar | reproduced |
| shape-proportions-layer2, shape-proportions-layer3 | reproduced |
| horseshoe-more-ss-layer2, horseshoe-more-ss-layer3, as-shape-layers-differ | reproduced |
| macular-as-smaller, as-size-by-shape-layers-similar | reproduced |
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/562ef360-9fcb-466b-83af-0694a7577aa8/tool-results/b0w7tjfup.txt"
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
[... 525 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/562ef360-9fcb-466b-83af-0694a7577aa8/tool-results/bi4qoi7y2.txt"
}
```

```
1	The attempt is finished through step 6: all 32 claims were tested, with 29 reproduced, 2 partially reproduced and 1 not reproduced. The final run passed with 0 check errors, and the handover folder was written to `executed/dominguez-alvaro-2020/handover`. I have not verified my own work.
2	
3	## 1. Outcomes
4	
5	A star marks an outcome that rests on an assumption.
6	
7	| Claim | Outcome |
8	|---|---|
9	| synapse-counts, density-values, density-layers-similar | reproduced |
10	| as-ss-proportion, as-ss-ratio-layers-similar | reproduced |
11	| **spatial-random** | **partially reproduced\*** (16 of 24 stacks fit; the claim needs 22) |
12	| as-area-larger-than-ss-layer2, as-larger-than-ss-layer3, perimeter-layer2-values | reproduced |
13	| as-larger-in-layer3, ss-size-layers-similar | reproduced |
14	| shape-proportions-layer2, shape-proportions-layer3 | reproduced |
15	| horseshoe-more-ss-layer2, horseshoe-more-ss-layer3, as-shape-layers-differ | reproduced |
16	| macular-as-smaller, as-size-by-shape-layers-similar | reproduced |
17	| **ss-shape-size-not-significant** | **not reproduced** |
18	| targets-layer2, joint-type-target-layer2 | reproduced\* |
19	| targets-layer3, joint-type-target-layer3, targets-layers-similar | reproduced |
20	| target-preference-layer2, target-preference-layer3 | reproduced |
[... 350 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/562ef360-9fcb-466b-83af-0694a7577aa8/tool-results/brewr02aj.txt"
}
```

```
1	# Claims for Dominguez-Alvaro et al. (2020), "3D Ultrastructural Study of Synapses in the Human
2	# Entorhinal Cortex", Cerebral Cortex, doi:10.1093/cercor/bhaa233, on EBRAINS dataset 3GMJ-FEZ.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text served by PubMed Central (PMC7727377, open access JATS, flattened to
7	# paper/10.1093-cercor-bhaa233.txt): main text, Methods, legends and Tables 1 to 5. Supplement read
8	# from the .docx beside it: Supplementary Tables 1 to 4 and Supplementary Figures 1 to 4 with their
9	# legends. Main figures were read from their legends only (no PDF was supplied).
10	#
11	# Code: the paper links no analysis code. It names its software: EspINA 2.1.9 (segmentation, counting
12	# frame, SAS), R with the spatstat package (spatial analysis) and GraphPad Prism 7.00 (statistics).
13	# No repository was read.
14	#
15	# Data the paper used. Neuropil of the medial entorhinal cortex (EC), layers II and III, from
16	# autopsies of 4 men: AB1 (45 y), AB3 (53 y), IF10 (66 y; the Discussion says 65) and M16 (40 y).
17	# FIB/SEM image stacks, 5 nm/pixel in xy, 20 nm sections, 2048 x 1536 pixels; 3 stacks per case and
18	# layer, 12 per layer, 24 in all. Each synapse was segmented in 3D with EspINA. Variables per synapse:
19	# type (AS, asymmetric, excitatory; SS, symmetric, inhibitory), centroid, area and perimeter of the
20	# synaptic apposition surface (SAS), shape (macular, perforated, horseshoe, fragmented), and
[... 681 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A25 -B12 "3gmj" targets/dandisets.json | head -80; grep -rli 3gmj targets | head; grep -ho "converted by CatalystNeuro[^.]*\." docs/pilot-notes/*.md | head -3; grep -l "ebrains" -i docs/pilot-notes/*.md | head -4; ls attempts | grep dominguez; git status --short | head
```

```
targets/ebrains_choices.yaml
targets/ebrains.json
converted by CatalystNeuro (catalystneuro/schwerdt-lab-to-nwb).
converted by CatalystNeuro (catalystneuro/dombeck-lab-to-nwb).
converted by CatalystNeuro (catalystneuro/howe-lab-to-nwb).
docs/pilot-notes/beest-2019-01.md
docs/pilot-notes/bellet-2021-01.md
docs/pilot-notes/cecchini-2023-01.md
docs/pilot-notes/celotto-2020-01.md
dominguez-alvaro-2020-01.yaml
garcia-dominguez-2024-01.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/dominguez-alvaro-2020-01.md <<'E'
# dominguez-alvaro-2020, Dominguez-Alvaro et al. 2020

Twenty-nine claims reproduced on the dataset, two partially and one not
reproduced; none is blocked. Five outcomes rest on an assumption:
`spatial-random`, that the points and window are those of the orthogonal
counting frame; `targets-layer2` and `joint-type-target-layer2`, that a synapse
without a target tag is on a spine head when its note, or its partner's, says it
shares a spine with a head synapse; and `neck-as-smaller-layer2` and
`target-as-size-similar-layer3`, that the ANOVA is on one mean per case and
target. Both verification rounds agreed with all 32 outcomes and nothing was
proposed after the second, so there was no third round. It pins version v1. The
paper, Dominguez-Alvaro et al., "3D Ultrastructural Study of Synapses in the
Human Entorhinal Cortex" (Cerebral Cortex, doi:10.1093/cercor/bhaa233),
reconstructs synapses in 3D from 24 FIB/SEM image stacks of layers II and III of
the medial entorhinal cortex, from autopsies of four men, and reports their
density, spatial distribution, size, shape and postsynaptic target for
asymmetric (AS, excitatory) and symmetric (SS, inhibitory) synapses. The claims
were written from the full text and the supplement, with the main figures read
from their legends only; the paper links no code. Every claim could be tested
from the deposited segmentation tables. The files hold the paper's 2310 and 2580
reconstructed synapses, with 1690 and 1876 in the counting frame against 1690
and 1877. Density is 0.412 and 0.447 synapses/um3 with the deposited volumes,
SS are 8.00% and 6.90% of synapses, and mean AS area is 110,659 nm2 in layer II
and 124,518 nm2 in layer III (P = 0.029), all as the paper reports within
tolerance. `spatial-random` is partial: the F, G and K functions all fit a random
pattern in 16 of 24 stacks, where the criterion asks for 22, and in 13 to 17 with
the other readings of the counting frame. With all synapses of a stack in the
imaged volume, the reading the claims file finds better supported, 11 fit, which
would be not reproduced. Random patterns would reach 22 stacks with a probability
of only 0.39, but 16 or fewer has a probability of 0.008, so strictness does not
explain the shortfall. `spine-head-multiplicity` is partial because the order of
the combinations holds but at best seven of nine percentages are within
tolerance, when synapses and not heads are counted.
`ss-shape-size-not-significant` is not reproduced: with individual synapses all
four ANOVAs are significant (P of 2.1e-05 or less), and with case means only the
area in layer II is (P = 0.042), which hangs on a single fragmented synapse
(P = 0.086 without it). Some reproduced claims of absence are fragile.
`target-as-size-similar-layer3` has P = 0.895 for area on case means and 4.7e-06
on individual synapses, and rests on one large neck synapse of case AB3;
`as-size-by-shape-layers-similar` would fail with a t-test on fragmented AS
(P = 0.043 for area). With explicit tags only, the two layer II target claims
would be partial. Round 1 found that the spatial outcome depends on the reading,
that the results on SS size and on the unit of the ANOVA are fragile, that the
match with Table 5 is not independent support for the note-based targets and that
the "dos cabezas" (two heads) notes were ignored without saying so; in reply the
readings, variants and counts were added. Round 2 found a density printed as
0.411 for 0.412, statements on spatstat that no output showed, which were
removed, and code that hid any `.seg` archive lacking a single synapse;
correcting it showed a fourth stack that differs from the tables. No outcome
changed in either round. The F, G and K functions are written in Python, as the
locked environment has no R, and no output compares them with spatstat. The
author asked a reader no questions. The notebook ran in 382 s at first and 487 s
at the end, mostly spatial simulations. The data proxy returned HTTP 500 once,
so the loader now retries.

The areas and perimeters of the synaptic apposition surfaces (SAS) and the
counting frame volumes are deposited before the correction for shrinkage, and no
file says so, while the paper states that all measurements were corrected
(major). The deposited case means of AS are 0.93 times the paper's areas and
0.965 to 0.967 times its perimeters, and neither the correction factors (0.90,
0.93 and 0.97) nor the fixation artifact of each stack is in the dataset. The
adaptive-frame `.seg` archives of three stacks hold another version of the
segmentation than the tables and the orthogonal-frame archives (major): 142
synapses against 148 in IF10 layer III stack 1, 6 of them with the other type,
163 against 179 in IF10 layer III stack 2 and 194 against 180 in AB1 layer II
stack 2. In AB1 layer II stack 3 both archives have a synapse 7 where the tables
have a synapse 6. Nothing says which version is final; the tables give the
paper's counts. The other findings on the data are minor. The two tables in the
folder of layer II, case M16, stack 3 are named as layer III and have the same
file names as the real layer III tables, so files gathered by name would be mixed
up or overwritten. Six synapses outside the counting frame have an SAS area
between -2e30 and -1.05e32 and no perimeter, and three others, one of them in the
counting frame, hold the sentence "No SAS has been created". Shape, target and
spine sharing are in one free-text column in Spanish with several spellings and
no definitions. The FIB/SEM images are not in the dataset, so the segmentation,
types and targets cannot be checked against them. In the paper, Supplementary
Table 4 gives 23 SS with a known target for case M16 in layer II where the files
hold 47, which agrees with the 124 of Table 5, and Table 2 gives 130 SS in layer
III where Table 4 and the files give 129. The questions put to the paper's
authors are which synapses, volume, edge correction and rule for a fit were used
for the F, G and K functions, which unit and post hoc test the ANOVAs used, which
test, unit and shapes were used for SS size, how normality and homoscedasticity
were tested, whether the percentages of Figure 7 are of synapses or of heads, and
whether synapses noted as sharing a spine but without a recorded target were
counted on heads.

The author's points on the protocol: it does not say how to weigh the dataset's
documentation against the paper, and the descriptor, which names the orthogonal
counting frame for the spatial analysis, was followed where the claims file
prefers all synapses; "the stack's box" is unclear for an aligned stack, as up to
38% of the enclosing box is blank, and both that box and the imaged volume were
run; the threshold of 22 of 24 stacks is hard to meet, as random patterns would
pass in only 20.9 on average, and it was kept and this reported; it does not say
what to enter under `measured` when no reading matches fully, and the closest
reading was used; it is unclear whether inferring a missing tag counts as a
method assumption, and it was marked as one where it changes the outcome; and
with four cases per layer the exact Mann-Whitney P cannot go below 0.029, so
claims of no difference judged on it are weak tests.
E
cat > summaries/dominguez-alvaro-2020-01.md <<'E'
Most of the paper's main findings on synapses in layers II and III of the human entorhinal cortex held up in this data. Synaptic density, the dominance of excitatory synapses, their larger size in layer III, the mostly macular shapes, and the preference of excitatory synapses for spine heads and inhibitory ones for dendritic shafts all reproduced. The random spatial distribution held only in part, in 16 of 24 image stacks, and the paper does not say which synapses and volume it analysed. Most occupied spine heads carry a single excitatory synapse, as reported, but the rare single inhibitory synapses were fewer than stated. A minor claim, that inhibitory synapse size does not differ significantly between shapes, did not reproduce; the paper names no test for it.
E
wc -w summaries/dominguez-alvaro-2020-01.md; grep -nE "—|–|\brather\b|\*\*" summaries/dominguez-alvaro-2020-01.md docs/pilot-notes/dominguez-alvaro-2020-01.md; awk 'length>81' docs/pilot-notes/dominguez-alvaro-2020-01.md; git status --short docs summaries
```

```
127 summaries/dominguez-alvaro-2020-01.md
?? docs/pilot-notes/dominguez-alvaro-2020-01.md
?? summaries/dominguez-alvaro-2020-01.md
```

**Agent calls Bash**

```bash
cat > summaries/dominguez-alvaro-2020-01.md <<'E'
Most of the paper's main findings on synapses in layers II and III of the human entorhinal cortex held up in this data. Synaptic density, the dominance of excitatory synapses, their larger size in layer III, the mostly macular shapes, and the preference of excitatory synapses for spine heads and inhibitory ones for dendritic shafts all reproduced. The random spatial distribution held only in part, in 16 of 24 image stacks; the paper does not say which synapses and volume it analysed. Single excitatory synapses on spine heads were the most common arrangement, as reported, but not all percentages matched, and the paper leaves its counting method unclear. A minor claim, that inhibitory synapse size does not differ significantly between shapes, did not reproduce.
E
wc -w summaries/dominguez-alvaro-2020-01.md; cat docs/pilot-notes/dominguez-alvaro-2020-01.md | wc
```

```
124 summaries/dominguez-alvaro-2020-01.md
     98    1244    7231
```

**Agent**

The summary is still over 120 words, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/dominguez-alvaro-2020-01.md <<'E'
Most of the paper's main findings on synapses in layers II and III of the human entorhinal cortex held up in this data. Synaptic density, the dominance of excitatory synapses, their larger size in layer III, the mostly macular shapes, and the preference of excitatory synapses for spine heads and inhibitory ones for dendritic shafts all reproduced. The random spatial distribution held only in part, in 16 of 24 image stacks; the paper does not say which synapses and volume it analysed. Single excitatory synapses were the commonest arrangement on spine heads, as reported, but some percentages differed, and the paper's counting method is unclear. A minor claim, that inhibitory synapse size does not differ significantly between shapes, did not reproduce.
E
wc -w summaries/dominguez-alvaro-2020-01.md
```

```
121 summaries/dominguez-alvaro-2020-01.md
```

**Agent calls Bash**

```bash
sed -i 's/Most of the paper.s main findings on synapses/Most main findings on synapses/; s/, and the paper.s counting method is unclear/; how they were counted is unclear/' summaries/dominguez-alvaro-2020-01.md
wc -w summaries/dominguez-alvaro-2020-01.md; cat summaries/dominguez-alvaro-2020-01.md; git status --short docs summaries; git diff --stat; cat docs/pilot-notes/dominguez-alvaro-2020-01.md
```

```
117 summaries/dominguez-alvaro-2020-01.md
Most main findings on synapses in layers II and III of the human entorhinal cortex held up in this data. Synaptic density, the dominance of excitatory synapses, their larger size in layer III, the mostly macular shapes, and the preference of excitatory synapses for spine heads and inhibitory ones for dendritic shafts all reproduced. The random spatial distribution held only in part, in 16 of 24 image stacks; the paper does not say which synapses and volume it analysed. Single excitatory synapses were the commonest arrangement on spine heads, as reported, but some percentages differed; how they were counted is unclear. A minor claim, that inhibitory synapse size does not differ significantly between shapes, did not reproduce.
?? docs/pilot-notes/dominguez-alvaro-2020-01.md
?? summaries/dominguez-alvaro-2020-01.md
# dominguez-alvaro-2020, Dominguez-Alvaro et al. 2020

Twenty-nine claims reproduced on the dataset, two partially and one not
reproduced; none is blocked. Five outcomes rest on an assumption:
`spatial-random`, that the points and window are those of the orthogonal
counting frame; `targets-layer2` and `joint-type-target-layer2`, that a synapse
without a target tag is on a spine head when its note, or its partner's, says it
shares a spine with a head synapse; and `neck-as-smaller-layer2` and
`target-as-size-similar-layer3`, that the ANOVA is on one mean per case and
target. Both verification rounds agreed with all 32 outcomes and nothing was
proposed after the second, so there was no third round. It pins version v1. The
paper, Dominguez-Alvaro et al., "3D Ultrastructural Study of Synapses in the
Human Entorhinal Cortex" (Cerebral Cortex, doi:10.1093/cercor/bhaa233),
reconstructs synapses in 3D from 24 FIB/SEM image stacks of layers II and III of
the medial entorhinal cortex, from autopsies of four men, and reports their
density, spatial distribution, size, shape and postsynaptic target for
[... 82 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for this dataset, so there was no `catalystneuro` field to read and the notes don't mention a conversion. Both files are written, and I changed no other file.

# dominguez-alvaro-2020, Dominguez-Alvaro et al. 2020

Twenty-nine claims reproduced on the dataset, two partially and one not reproduced; none is blocked. Five outcomes rest on an assumption: `spatial-random`, that the points and window are those of the orthogonal counting frame; `targets-layer2` and `joint-type-target-layer2`, that a synapse without a target tag is on a spine head when its note, or its partner's, says it shares a spine with a head synapse; and `neck-as-smaller-layer2` and `target-as-size-similar-layer3`, that the ANOVA is on one mean per case and target. Both verification rounds agreed with all 32 outcomes and nothing was proposed after the second, so there was no third round. It pins version v1. The paper, Dominguez-Alvaro et al., "3D Ultrastructural Study of Synapses in the Human Entorhinal Cortex" (Cerebral Cortex, doi:10.1093/cercor/bhaa233), reconstructs synapses in 3D from 24 FIB/SEM image stacks of layers II and III of the medial entorhinal cortex, from autopsies of four men, and reports their density, spatial distribution, size, shape and postsynaptic target for asymmetric (AS, excitatory) and symmetric (SS, inhibitory) synapses. The claims were written from the full text and the supplement, with the main figures read from their legends only; the paper links no code. Every claim could be tested from the deposited segmentation tables. The files hold the paper's 2310 and 2580 reconstructed synapses, with 1690 and 1876 in the counting frame against 1690 and 1877. Density is 0.412 and 0.447 synapses/um3 with the deposited volumes, SS are 8.00% and 6.90% of synapses, and mean AS area is 110,659 nm2 in layer II and 124,518 nm2 in layer III (P = 0.029), all as the paper reports within tolerance. `spatial-random` is partial: the F, G and K functions all fit a random pattern in 16 of 24 stacks, where the criterion asks for 22, and in 13 to 17 with the other readings of the counting frame. With all synapses of a stack in the imaged volume, the reading the claims file finds better supported, 11 fit, which would be not reproduced. Random patterns would reach 22 stacks with a probability of only 0.39, but 16 or fewer has a probability of 0.008, so strictness does not explain the shortfall. `spine-head-multiplicity` is partial because the order of the combinations holds but at best seven of nine percentages are within tolerance, when synapses and not heads are counted. `ss-shape-size-not-significant` is not reproduced: with individual synapses all four ANOVAs are significant (P of 2.1e-05 or less), and with case means only the area in layer II is (P = 0.042), which hangs on a single fragmented synapse (P = 0.086 without it). Some reproduced claims of absence are fragile. `target-as-size-similar-layer3` has P = 0.895 for area on case means and 4.7e-06 on individual synapses, and rests on one large neck synapse of case AB3; `as-size-by-shape-layers-similar` would fail with a t-test on fragmented AS (P = 0.043 for area). With explicit tags only, the two layer II target claims would be partial. Round 1 found that the spatial outcome depends on the reading, that the results on SS size and on the unit of the ANOVA are fragile, that the match with Table 5 is not independent support for the note-based targets and that the "dos cabezas" (two heads) notes were ignored without saying so; in reply the readings, variants and counts were added. Round 2 found a density printed as 0.411 for 0.412, statements on spatstat that no output showed, which were removed, and code that hid any `.seg` archive lacking a single synapse; correcting it showed a fourth stack that differs from the tables. No outcome changed in either round. The F, G and K functions are written in Python, as the locked environment has no R, and no output compares them with spatstat. The author asked a reader no questions. The notebook ran in 382 s at first and 487 s at the end, mostly spatial simulations. The data proxy returned HTTP 500 once, so the loader now retries.

The areas and perimeters of the synaptic apposition surfaces (SAS) and the counting frame volumes are deposited before the correction for shrinkage, and no file says so, while the paper states that all measurements were corrected (major). The deposited case means of AS are 0.93 times the paper's areas and 0.965 to 0.967 times its perimeters, and neither the correction factors (0.90, 0.93 and 0.97) nor the fixation artifact of each stack is in the dataset. The adaptive-frame `.seg` archives of three stacks hold another version of the segmentation than the tables and the orthogonal-frame archives (major): 142 synapses against 148 in IF10 layer III stack 1, 6 of them with the other type, 163 against 179 in IF10 layer III stack 2 and 194 against 180 in AB1 layer II stack 2. In AB1 layer II stack 3 both archives have a synapse 7 where the tables have a synapse 6. Nothing says which version is final; the tables give the paper's counts. The other findings on the data are minor. The two tables in the folder of layer II, case M16, stack 3 are named as layer III and have the same file names as the real layer III tables, so files gathered by name would be mixed up or overwritten. Six synapses outside the counting frame have an SAS area between -2e30 and -1.05e32 and no perimeter, and three others, one of them in the counting frame, hold the sentence "No SAS has been created". Shape, target and spine sharing are in one free-text column in Spanish with several spellings and no definitions. The FIB/SEM images are not in the dataset, so the segmentation, types and targets cannot be checked against them. In the paper, Supplementary Table 4 gives 23 SS with a known target for case M16 in layer II where the files hold 47, which agrees with the 124 of Table 5, and Table 2 gives 130 SS in layer III where Table 4 and the files give 129. The questions put to the paper's authors are which synapses, volume, edge correction and rule for a fit were used for the F, G and K functions, which unit and post hoc test the ANOVAs used, which test, unit and shapes were used for SS size, how normality and homoscedasticity were tested, whether the percentages of Figure 7 are of synapses or of heads, and whether synapses noted as sharing a spine but without a recorded target were counted on heads.

The author's points on the protocol: it does not say how to weigh the dataset's documentation against the paper, and the descriptor, which names the orthogonal counting frame for the spatial analysis, was followed where the claims file prefers all synapses; "the stack's box" is unclear for an aligned stack, as up to 38% of the enclosing box is blank, and both that box and the imaged volume were run; the threshold of 22 of 24 stacks is hard to meet, as random patterns would pass in only 20.9 on average, and it was kept and this reported; it does not say what to enter under `measured` when no reading matches fully, and the closest reading was used; it is unclear whether inferring a missing tag counts as a method assumption, and it was marked as one where it changes the outcome; and with four cases per layer the exact Mann-Whitney P cannot go below 0.029, so claims of no difference judged on it are weak tests.

---

Most main findings on synapses in layers II and III of the human entorhinal cortex held up in this data. Synaptic density, the dominance of excitatory synapses, their larger size in layer III, the mostly macular shapes, and the preference of excitatory synapses for spine heads and inhibitory ones for dendritic shafts all reproduced. The random spatial distribution held only in part, in 16 of 24 image stacks; the paper does not say which synapses and volume it analysed. Single excitatory synapses were the commonest arrangement on spine heads, as reported, but some percentages differed; how they were counted is unclear. A minor claim, that inhibitory synapse size does not differ significantly between shapes, did not reproduce.

## End of run

13 turns, 1 minutes, $1.08 at API prices, result: success.
