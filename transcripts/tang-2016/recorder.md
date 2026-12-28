# tang-2016 · recorder · run 52042143776

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; ls summaries | tail -5; for f in $(ls -t summaries/* | head -3); do echo "== $f"; cat $f; done; python tools/readme_row.py tang-2016; ls -la transcripts/tang-2016 attempts/tang* claims/tang*; git status --short
```

```
<persisted-output>
Output too large (41.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/b7xrn0whk.txt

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
cat attempts/tang-2016-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if 'b2t22' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if 'b2t22' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for x in o: w(x)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/tang-2016.yaml
```

```
<persisted-output>
Output too large (73.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/b65j6de4f.txt

Preview (first 2KB):
schema_version: 3
id: tang-2016-01
datasets:
- archive: dryad
  id: b2t22
  version: '2614'
  doi: 10.5061/dryad.b2t22
  relation: primary
paper: doi:10.1371/journal.pone.0146017
date: 2026-12-26
entry: tang-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/tang-2016/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (53.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/bzmt7ol83.txt

Preview (first 2KB):
# Claims for Tang, Ardila Jimenez, Chakraborty & Schultz (2016), "Visual Receptive Field Properties of
# Neurons in the Mouse Lateral Geniculate Nucleus", PLOS ONE, doi:10.1371/journal.pone.0146017.
# Dataset: DRYAD:b2t22 (papers/datasets/tang-2016.yaml).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods and tables (PMC4712148, JATS XML flattened to
# text). The article lists no supplement. The stored text drops the equation of the orientation and
# direction indices and garbles the others, so the six equations were read from the publisher's JATS XML of
# the same version (journals.plos.org). No PDF was supplied and no figure image was opened; every number
# here is from the text, legends or tables.
#
# Code: the article links no code repository. The archive's description of the dataset mentions sample
# MATLAB code for generating figures. It is one of the dataset's files, so the reader did not open it. An
# author who reads it should follow the Methods where they speak, use the code where they are silent, and
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/bsdqofzdv.txt

Preview (first 2KB):
=== transcripts/tang-2016/author-report.md
The attempt on `tang-2016` is finished and the notebook runs cleanly, but **`python tools/entry.py check` fails with one error, and CI probably will too.** The check rejects the staged Dryad path that the docs tell notebooks to read (point 1 in section 3). Of 43 claims, 15 are reproduced, 11 partially reproduced, 11 not reproduced and 6 blocked.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| unit-yield | partial | 185 units; the 4 excluded are not in the file |
| on-off-proportions | reproduced | 87 ON, 98 OFF (90, 95) |
| fig1d-rf-centres | reproduced | 73% and 66% per axis; 48.1% with both at once |
| fig1e-circular-fields | partial | 66.5% (75.1%) |
| rf-radius | partial | median 6.4 deg, max 11.4, 4 above 10 deg (6.5, 11.5, 5) |
| spontaneous-below-5 | reproduced | 80.5%, median 1.98 (80.5%, 2.0) |
| fig2a-evoked-rate | not reproduced | median 12.1, max 43.8 (7.3, 35) |
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/b7xrn0whk.txt"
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
[... 566 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/b65j6de4f.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: tang-2016-01
3	datasets:
4	- archive: dryad
5	  id: b2t22
6	  version: '2614'
7	  doi: 10.5061/dryad.b2t22
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0146017
10	date: 2026-12-26
11	entry: tang-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1312 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/bzmt7ol83.txt",
 "allow_large": true
}
```

```
1	# Claims for Tang, Ardila Jimenez, Chakraborty & Schultz (2016), "Visual Receptive Field Properties of
2	# Neurons in the Mouse Lateral Geniculate Nucleus", PLOS ONE, doi:10.1371/journal.pone.0146017.
3	# Dataset: DRYAD:b2t22 (papers/datasets/tang-2016.yaml).
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record, full text with Methods and tables (PMC4712148, JATS XML flattened to
9	# text). The article lists no supplement. The stored text drops the equation of the orientation and
10	# direction indices and garbles the others, so the six equations were read from the publisher's JATS XML of
11	# the same version (journals.plos.org). No PDF was supplied and no figure image was opened; every number
12	# here is from the text, legends or tables.
13	#
14	# Code: the article links no code repository. The archive's description of the dataset mentions sample
15	# MATLAB code for generating figures. It is one of the dataset's files, so the reader did not open it. An
16	# author who reads it should follow the Methods where they speak, use the code where they are silent, and
17	# show the code's choice as a variant where they disagree (protocol, Reader, step 2).
18	#
19	# Data the paper used: extracellular recordings from the LGN of 20 adult (2 to 4 months) female C57Bl/6
20	# mice under isoflurane with chlorprothixene, 28 penetrations, 16-channel NeuroNexus arrays
[... 945 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/33f83668-e07e-478f-a8d5-63daf2e76200/tool-results/bsdqofzdv.txt",
 "allow_large": true
}
```

```
1	=== transcripts/tang-2016/author-report.md
2	The attempt on `tang-2016` is finished and the notebook runs cleanly, but **`python tools/entry.py check` fails with one error, and CI probably will too.** The check rejects the staged Dryad path that the docs tell notebooks to read (point 1 in section 3). Of 43 claims, 15 are reproduced, 11 partially reproduced, 11 not reproduced and 6 blocked.
3	
4	## 1. Outcomes
5	
6	An asterisk marks an outcome that rests on a stated assumption.
7	
8	| Claim | Outcome | Measured (paper) |
9	|---|---|---|
10	| unit-yield | partial | 185 units; the 4 excluded are not in the file |
11	| on-off-proportions | reproduced | 87 ON, 98 OFF (90, 95) |
12	| fig1d-rf-centres | reproduced | 73% and 66% per axis; 48.1% with both at once |
13	| fig1e-circular-fields | partial | 66.5% (75.1%) |
14	| rf-radius | partial | median 6.4 deg, max 11.4, 4 above 10 deg (6.5, 11.5, 5) |
15	| spontaneous-below-5 | reproduced | 80.5%, median 1.98 (80.5%, 2.0) |
16	| fig2a-evoked-rate | not reproduced | median 12.1, max 43.8 (7.3, 35) |
17	| evoked-above-spontaneous | reproduced | 185 of 185 (183) |
18	| fig2b-evoked-slope | not reproduced | 3.27 (2.25) |
19	| sf-well-fitted* | reproduced | 85 (92) |
20	| sf-low-pass-half* | reproduced | 47.1% (51.1%) |
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "b2t22" -B12 -A25 targets/dandisets.json | head -80; ls targets; grep -c . summaries/zhuang-2025-01.md; grep -rl "not listed in\|no entry in" docs/pilot-notes | head; grep -n "^The dataset was converted\|not converted" -r docs/pilot-notes | head -5; ls questions | grep tang; grep -n "started\|minute" transcripts/tang-2016/author-revise-*-report.md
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
1
docs/pilot-notes/meyer-2011-01.md
docs/pilot-notes/bardsley-2018-01.md
docs/pilot-notes/pasquereau-2013-03.md:45:The dataset was converted by CatalystNeuro (catalystneuro/turner-lab-to-nwb).
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -rln "b2t22" --include=* targets papers docs 2>/dev/null | head; grep -h -A3 "^Abstract\|abstract" papers/datasets/tang-2016.yaml | head -40; cat papers/datasets/tang-2016.yaml | head -60
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/dryad.json
papers/manifest.yaml
papers/match/dryad-b2t22.yaml
papers/datasets/tang-2016.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0146017
title: Visual Receptive Field Properties of Neurons in the Mouse Lateral Geniculate Nucleus
datasets:
- archive: dryad
  id: b2t22
  relation: primary
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/tang-2016-01.md <<'E'
# tang-2016, Tang et al. 2016

Fourteen claims reproduced on the dataset, 11 partially, 12 not reproduced and
six blocked, five for missing data and `fig7ad-contrast-response-types` as
`methods_underspecified`. Ten outcomes rest on an assumption, among them that
the spatial frequency fit has no sign bounds, that the flicker response starts at
the 50 ms bin with the largest rise, and that ON or OFF is the sign of the
largest deviation of the stored spike-triggered average. The first verification
round agreed with 39 of the 43 outcomes; the author took two of the other four,
`fig1d-rf-centres` from reproduced to partially reproduced and
`dsos-noncircular` from partially reproduced to not reproduced, and kept
`fig1e-circular-fields` and `fig9c-mostly-transient`. The second round agreed
with 42, accepting `fig9c-mostly-transient`, and would still call
`fig1e-circular-fields` not reproduced where the record has partially
reproduced; the disagreement stands. Nothing was proposed after it, so there was
no third round. It pins Dryad version 2614. The paper, Tang, Ardila Jimenez,
Chakraborty and Schultz, "Visual Receptive Field Properties of Neurons in the
Mouse Lateral Geniculate Nucleus" (PLOS ONE, doi:10.1371/journal.pone.0146017),
records 185 LGN units in anesthetized mice and describes their receptive fields,
firing rates, tuning to gratings and flicker responses, how ON-centre and
OFF-centre cells differ, and where the cells lie in a 3D model of the LGN. The
claims were written from the version of record; it has no supplement and links no
code, no figure image was opened, and the MATLAB sample code is one of the
dataset's files. Everything but the four contrast response types, for which the
paper gives no rule, and the five claims on Figure 11 could be tested. The
ON and OFF counts (87 and 98), the spontaneous rates (80.5% of units below 5
spikes/s), the spatial frequency claims (85 well-fitted units, 47.1% low-pass,
median preferred frequency 0.034 c/deg, cut-off 0.149 c/deg) and the median DSI
and OSI (0.0717 and 0.1332, the printed values) reproduce. The largest gap is in
linearity: 41.2% of units have F1/F0 above 1 against 95.6%, and the median F1/F0
is 0.86 against 13.66, which implies a scale the paper does not give. The evoked
rate (median 12.06 spikes/s against 7.3), the contrast gain and the mean C50
(0.362 against 0.51) also fail. ON cells have a lower C50 than OFF cells in all
eight readings, with means outside the tolerances, but the reported differences
in contrast gain, preferred temporal frequency, bandwidth and low50 are not
significant under any main reading. `on-off-other-properties-comparable` is
fragile, as OSI has p = 0.051 and reading the polarity at the stored centre would
make it partial, and the partial match of `fig5-low-high-pass-values` is little
evidence, as random values do as well in 17% to 18% or 33% to 34% of draws.
Round 1 found that the flicker onset rule passes most units with no response; in
reply the onset was taken from half of the presentations and the index from the
other half, which gives 95.4% to 98.5% transient units against 48% to 50% for
random spikes. Counted from stimulus onset at most 84.7% are transient, outside
the tolerance. Round 2 found sentences the outputs did not support, among them
that failed fits account for the miss of `fig1e-circular-fields`, when a refit of
every unit misses too (65.9%), which were corrected. The author asked a reader no
questions. The author's run took about 35 minutes and the notebook about 55 s.
The one failure left was in `tools/entry.py check`, which rejects the staged
`/tmp/dryad` path and passes only with `ENCORE_LOCAL_DATA` set to that folder.

Units of one session share spikes (critical): in six pairs 45% to 78% of the
smaller unit's spikes coincide within 0.5 ms with a spike of the larger unit,
where 0.5% to 1.5% would by chance, and 15 of 698 pairs share at least 20%. This
is consistent with one neuron's spikes having been sorted into two units, and
nothing in the file marks them; no outcome changed where the tests were repeated
without five of these units. The fields `c_gain` and `c_c50` are described as the
contrast gain and C50 but hold the parameters Rmax - b and h of a fit to
peak-normalised rates, and `c_c50` is above 1, beyond full contrast, in 41 units
(major). No unit has a location in the LGN or an ON or OFF label, the
reconstructed volume is not in the dataset, and temporal frequency has no fits or
derived values (major). In 42 units of six sessions the flicker phases last 1.0 s,
not 0.6 s, which the README does not say; the stored receptive field fit is
degenerate in 11 units and not marked as failed; and 137 units have direction
indices where the paper has 129, while the unit names hold 17 mouse numbers where
the paper has 20 mice, one of them with four penetrations against a stated limit
of three (all minor). In the paper, the printed 92 and 128 well-fitted units are
the numbers of stored curves with a summed squared error below 0.05, not of those
explaining 95% of the variance (83 and 104), though the same rule gives 106 units
for temporal frequency where the paper prints 58. The printed mean contrast gain
and C50 are those of the stored fit parameters over 87 of the 128 units, not of
the quantities the Methods define; the 87 were found from the printed range, so
the match suggests what was done and does not prove it. The questions put to the
paper's authors are how F1/F0 was computed and scaled, how the evoked rate was
computed, whether the difference of Gaussians was bounded, what rules defined the
tuning types, the response amplitude and the four contrast types, how the flicker
onset was found and which stimulus was used, and which units enter Figure 10C to
10F and how their polarity was read.

The author's points on the protocol: the entry check forbids the `/tmp/dryad`
path that the Dryad page tells notebooks to read; the rule against reading local
paths conflicts with staged archives in the same way; the Dryad page says staging
checks SHA-256 where this file list has only MD5, and both were recorded; the
reader's step counts a match under any listed reading as reproduced while the
author's step 1.6 adopts one reading as an assumption, and each was used in
places; some criteria give no rule for a partial match, and partial was used when
part of the finding held; it does not cover an apparent rule of the authors that
differs from the paper's wording, and the criterion was kept with their rule as a
variant; and it covers whole duplicate recordings but not units that share part
of their spikes, which were all kept, with some results repeated without five of
them.
E
cat > summaries/tang-2016-01.md <<'E'
The basic description of mouse LGN receptive fields held up in this data, but linearity, contrast gain and most ON/OFF differences did not. ON and OFF cells were similarly frequent, preferred spatial frequencies were low, few cells were direction or orientation selective, and most responded transiently to flicker when timed from response onset. Only 41.2% of cells responded linearly against the paper's 95.6%, probably because the paper does not say how its linearity index was scaled. ON cells had a lower C50 than OFF cells, but not the reported higher contrast gain or different temporal frequency tuning, for reasons the attempt did not establish. Where the cells lie within the LGN could not be tested, as the dataset gives no unit locations.
E
wc -w summaries/tang-2016-01.md; grep -niE "rather|—|\*\*" docs/pilot-notes/tang-2016-01.md summaries/tang-2016-01.md; awk 'length>82' docs/pilot-notes/tang-2016-01.md; git status --short docs summaries; cat docs/pilot-notes/tang-2016-01.md
```

```
122 summaries/tang-2016-01.md
?? docs/pilot-notes/tang-2016-01.md
?? summaries/tang-2016-01.md
# tang-2016, Tang et al. 2016

Fourteen claims reproduced on the dataset, 11 partially, 12 not reproduced and
six blocked, five for missing data and `fig7ad-contrast-response-types` as
`methods_underspecified`. Ten outcomes rest on an assumption, among them that
the spatial frequency fit has no sign bounds, that the flicker response starts at
the 50 ms bin with the largest rise, and that ON or OFF is the sign of the
largest deviation of the stored spike-triggered average. The first verification
round agreed with 39 of the 43 outcomes; the author took two of the other four,
`fig1d-rf-centres` from reproduced to partially reproduced and
`dsos-noncircular` from partially reproduced to not reproduced, and kept
`fig1e-circular-fields` and `fig9c-mostly-transient`. The second round agreed
with 42, accepting `fig9c-mostly-transient`, and would still call
`fig1e-circular-fields` not reproduced where the record has partially
reproduced; the disagreement stands. Nothing was proposed after it, so there was
no third round. It pins Dryad version 2614. The paper, Tang, Ardila Jimenez,
Chakraborty and Schultz, "Visual Receptive Field Properties of Neurons in the
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/tang-2016-01.md <<'E'
The basic description of mouse LGN receptive fields held up in this data, but mostly linear responses, the contrast gain and most ON/OFF differences did not. ON and OFF cells were similarly frequent, preferred spatial frequencies were low, few cells were direction or orientation selective, and most responded transiently to flicker when timed from response onset. Only 41.2% of cells responded linearly against the paper's 95.6%, probably because the paper does not give the scale of its linearity index. ON cells had a lower C50, but not the reported higher contrast gain or different temporal frequency tuning, possibly because the dataset has no ON/OFF labels and they had to be inferred. Cell locations within the LGN are not deposited, so their mapping could not be tested.
E
wc -w summaries/tang-2016-01.md
```

```
126 summaries/tang-2016-01.md
```

**Agent**

The first draft of the summary is over the 120-word limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/tang-2016-01.md <<'E'
The basic description of mouse LGN receptive fields held up in this data, but mostly linear responses, the contrast gain and most ON/OFF differences did not. ON and OFF cells were similarly frequent, preferred spatial frequencies were low, few cells were direction or orientation selective, and most responded transiently to flicker when timed from response onset. Only 41.2% of cells responded linearly against the paper's 95.6%, probably because the paper does not give the scale of its linearity index. ON cells had a lower C50, but not the reported higher contrast gain or different temporal frequency tuning, possibly because ON/OFF labels are missing and had to be inferred. Cell locations within the LGN could not be tested, as none are deposited.
E
wc -w summaries/tang-2016-01.md; git status --short docs summaries attempts claims entries
```

```
121 summaries/tang-2016-01.md
?? docs/pilot-notes/tang-2016-01.md
?? summaries/tang-2016-01.md
```

**Agent calls Bash**

```bash
sed -i 's/ON and OFF cells were similarly frequent, preferred/ON and OFF cells were similarly frequent, preferred/; s/The basic description of mouse LGN receptive fields held up in this data/Basic mouse LGN receptive field properties held up in this data/; s/possibly because ON\/OFF labels are missing and had to be inferred/possibly because missing ON\/OFF labels had to be inferred/' summaries/tang-2016-01.md; wc -w summaries/tang-2016-01.md; cat summaries/tang-2016-01.md
```

```
117 summaries/tang-2016-01.md
Basic mouse LGN receptive field properties held up in this data, but mostly linear responses, the contrast gain and most ON/OFF differences did not. ON and OFF cells were similarly frequent, preferred spatial frequencies were low, few cells were direction or orientation selective, and most responded transiently to flicker when timed from response onset. Only 41.2% of cells responded linearly against the paper's 95.6%, probably because the paper does not give the scale of its linearity index. ON cells had a lower C50, but not the reported higher contrast gain or different temporal frequency tuning, possibly because missing ON/OFF labels had to be inferred. Cell locations within the LGN could not be tested, as none are deposited.
```

**Agent**

# tang-2016, Tang et al. 2016

Fourteen claims reproduced on the dataset, 11 partially, 12 not reproduced and
six blocked, five for missing data and `fig7ad-contrast-response-types` as
`methods_underspecified`. Ten outcomes rest on an assumption, among them that
the spatial frequency fit has no sign bounds, that the flicker response starts at
the 50 ms bin with the largest rise, and that ON or OFF is the sign of the
largest deviation of the stored spike-triggered average. The first verification
round agreed with 39 of the 43 outcomes; the author took two of the other four,
`fig1d-rf-centres` from reproduced to partially reproduced and
`dsos-noncircular` from partially reproduced to not reproduced, and kept
`fig1e-circular-fields` and `fig9c-mostly-transient`. The second round agreed
with 42, accepting `fig9c-mostly-transient`, and would still call
`fig1e-circular-fields` not reproduced where the record has partially
reproduced; the disagreement stands. Nothing was proposed after it, so there was
no third round. It pins Dryad version 2614. The paper, Tang, Ardila Jimenez,
Chakraborty and Schultz, "Visual Receptive Field Properties of Neurons in the
Mouse Lateral Geniculate Nucleus" (PLOS ONE, doi:10.1371/journal.pone.0146017),
records 185 LGN units in anesthetized mice and describes their receptive fields,
firing rates, tuning to gratings and flicker responses, how ON-centre and
OFF-centre cells differ, and where the cells lie in a 3D model of the LGN. The
claims were written from the version of record; it has no supplement and links no
code, no figure image was opened, and the MATLAB sample code is one of the
dataset's files. Everything but the four contrast response types, for which the
paper gives no rule, and the five claims on Figure 11 could be tested. The
ON and OFF counts (87 and 98), the spontaneous rates (80.5% of units below 5
spikes/s), the spatial frequency claims (85 well-fitted units, 47.1% low-pass,
median preferred frequency 0.034 c/deg, cut-off 0.149 c/deg) and the median DSI
and OSI (0.0717 and 0.1332, the printed values) reproduce. The largest gap is in
linearity: 41.2% of units have F1/F0 above 1 against 95.6%, and the median F1/F0
is 0.86 against 13.66, which implies a scale the paper does not give. The evoked
rate (median 12.06 spikes/s against 7.3), the contrast gain and the mean C50
(0.362 against 0.51) also fail. ON cells have a lower C50 than OFF cells in all
eight readings, with means outside the tolerances, but the reported differences
in contrast gain, preferred temporal frequency, bandwidth and low50 are not
significant under any main reading. `on-off-other-properties-comparable` is
fragile, as OSI has p = 0.051 and reading the polarity at the stored centre would
make it partial, and the partial match of `fig5-low-high-pass-values` is little
evidence, as random values do as well in 17% to 18% or 33% to 34% of draws.
Round 1 found that the flicker onset rule passes most units with no response; in
reply the onset was taken from half of the presentations and the index from the
other half, which gives 95.4% to 98.5% transient units against 48% to 50% for
random spikes. Counted from stimulus onset at most 84.7% are transient, outside
the tolerance. Round 2 found sentences the outputs did not support, among them
that failed fits account for the miss of `fig1e-circular-fields`, when a refit of
every unit misses too (65.9%), which were corrected. The author asked a reader no
questions. The author's run took about 35 minutes and the notebook about 55 s.
The one failure left was in `tools/entry.py check`, which rejects the staged
`/tmp/dryad` path and passes only with `ENCORE_LOCAL_DATA` set to that folder.

Units of one session share spikes (critical): in six pairs 45% to 78% of the
smaller unit's spikes coincide within 0.5 ms with a spike of the larger unit,
where 0.5% to 1.5% would by chance, and 15 of 698 pairs share at least 20%. This
is consistent with one neuron's spikes having been sorted into two units, and
nothing in the file marks them; no outcome changed where the tests were repeated
without five of these units. The fields `c_gain` and `c_c50` are described as the
contrast gain and C50 but hold the parameters Rmax - b and h of a fit to
peak-normalised rates, and `c_c50` is above 1, beyond full contrast, in 41 units
(major). No unit has a location in the LGN or an ON or OFF label, the
reconstructed volume is not in the dataset, and temporal frequency has no fits or
derived values (major). In 42 units of six sessions the flicker phases last 1.0 s,
not 0.6 s, which the README does not say; the stored receptive field fit is
degenerate in 11 units and not marked as failed; and 137 units have direction
indices where the paper has 129, while the unit names hold 17 mouse numbers where
the paper has 20 mice, one of them with four penetrations against a stated limit
of three (all minor). In the paper, the printed 92 and 128 well-fitted units are
the numbers of stored curves with a summed squared error below 0.05, not of those
explaining 95% of the variance (83 and 104), though the same rule gives 106 units
for temporal frequency where the paper prints 58. The printed mean contrast gain
and C50 are those of the stored fit parameters over 87 of the 128 units, not of
the quantities the Methods define; the 87 were found from the printed range, so
the match suggests what was done and does not prove it. The questions put to the
paper's authors are how F1/F0 was computed and scaled, how the evoked rate was
computed, whether the difference of Gaussians was bounded, what rules defined the
tuning types, the response amplitude and the four contrast types, how the flicker
onset was found and which stimulus was used, and which units enter Figure 10C to
10F and how their polarity was read.

The author's points on the protocol: the entry check forbids the `/tmp/dryad`
path that the Dryad page tells notebooks to read; the rule against reading local
paths conflicts with staged archives in the same way; the Dryad page says staging
checks SHA-256 where this file list has only MD5, and both were recorded; the
reader's step counts a match under any listed reading as reproduced while the
author's step 1.6 adopts one reading as an assumption, and each was used in
places; some criteria give no rule for a partial match, and partial was used when
part of the finding held; it does not cover an apparent rule of the authors that
differs from the paper's wording, and the criterion was kept with their rule as a
variant; and it covers whole duplicate recordings but not units that share part
of their spikes, which were all kept, with some results repeated without five of
them.

---

Basic mouse LGN receptive field properties held up in this data, but mostly linear responses, the contrast gain and most ON/OFF differences did not. ON and OFF cells were similarly frequent, preferred spatial frequencies were low, few cells were direction or orientation selective, and most responded transiently to flicker when timed from response onset. Only 41.2% of cells responded linearly against the paper's 95.6%, probably because the paper does not give the scale of its linearity index. ON cells had a lower C50, but not the reported higher contrast gain or different temporal frequency tuning, possibly because missing ON/OFF labels had to be inferred. Cell locations within the LGN could not be tested, as none are deposited.

## End of run

15 turns, 1 minutes, $1.22 at API prices, result: success.
