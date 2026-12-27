# hubner-2017 · recorder · run 52164249048

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py hubner-2017; ls transcripts/hubner-2017 summaries entries/hubner-2017; wc attempts/hubner-2017-01.yaml claims/hubner-2017.yaml transcripts/hubner-2017/*
```

```
<persisted-output>
Output too large (49.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/bdgtzmixn.txt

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
cat attempts/hubner-2017-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,(str,list)) and ('5831826' in str(v) or 'hubner-2017' in str(v)) for v in x.values()) and not any(isinstance(v,list) and v and isinstance(v[0],dict) for v in x.values()): print(json.dumps(x,indent=1))
        else: [w(v) for v in x.values()]
    elif isinstance(x,list): [w(v) for v in x]
w(d)
E
```

```
<persisted-output>
Output too large (64.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/b0a3r2h5h.txt

Preview (first 2KB):
schema_version: 3
id: hubner-2017-01
datasets:
- archive: zenodo
  id: '5831826'
  version: '5831826'
  doi: 10.5281/zenodo.5831826
  relation: primary
paper: doi:10.1371/journal.pone.0175856
date: 2026-12-27
entry: hubner-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/hubner-2017.yaml
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/b0cip33pv.txt

Preview (first 2KB):
# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
# Brain-Computer Interfaces", version 1.0.0).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
# text with Methods, Results, legends, Table 1 and Discussion
# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
# the equations and the figures (among them the mixing matrices and noise amplification factors
# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
# coloured squares were counted from the image by a script. Figure 6 draws 62 columns, not 63, in
# both panels, so one of the 63 characters is not shown; counts from it are over 2418 characters
# (62 for each of 39 sentences) and the figure does not say which character is missing.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/hubner-2017/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/b4cw9nv0o.txt

Preview (first 2KB):
=== transcripts/hubner-2017/author-report.md
All 25 claims were tested and none is blocked: 21 reproduced, 3 partially reproduced and 1 not reproduced. (I said 26 in an earlier message; 25 is the correct count.) The entry, attempt record and handover package are written, `entry.py all` passes, and nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on a stated assumption.

| Claim | Outcome | Main numbers (paper) |
|---|---|---|
| fig2-llp-above-chance | reproduced | lowest AUC about 52% |
| fig2-visual-better-than-auditory | **not reproduced** | auditory P2 65–66% (above 70%); visual P2 94%, P3 85–92% (limit 95%) |
| fig2-naf-ranking | reproduced | 21.8, 38.3, 55.9, 375.3 (22, 38, 56, 375) |
| fig2-llp-needs-more-data | reproduced | supervised above LLP at every point |
| fig2-two-sequences-beat-three | reproduced | P2 above P3 in both tasks |
| fig3-n150 | reproduced, assumed | −7.31 µV, 155 ms (−7.98, 158) |
| fig3-p300 | reproduced, assumed | 1.87 µV, 396 ms (1.91, 402) |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/b4cw9nv0o.txt",
 "allow_large": true
}
```

```
1	=== transcripts/hubner-2017/author-report.md
2	All 25 claims were tested and none is blocked: 21 reproduced, 3 partially reproduced and 1 not reproduced. (I said 26 in an earlier message; 25 is the correct count.) The entry, attempt record and handover package are written, `entry.py all` passes, and nothing is committed.
3	
4	## 1. Outcomes
5	
6	"Assumed" means the outcome rests on a stated assumption.
7	
8	| Claim | Outcome | Main numbers (paper) |
9	|---|---|---|
10	| fig2-llp-above-chance | reproduced | lowest AUC about 52% |
11	| fig2-visual-better-than-auditory | **not reproduced** | auditory P2 65–66% (above 70%); visual P2 94%, P3 85–92% (limit 95%) |
12	| fig2-naf-ranking | reproduced | 21.8, 38.3, 55.9, 375.3 (22, 38, 56, 375) |
13	| fig2-llp-needs-more-data | reproduced | supervised above LLP at every point |
14	| fig2-two-sequences-beat-three | reproduced | P2 above P3 in both tasks |
15	| fig3-n150 | reproduced, assumed | −7.31 µV, 155 ms (−7.98, 158) |
16	| fig3-p300 | reproduced, assumed | 1.87 µV, 396 ms (1.91, 402) |
17	| table1-supervised-auc | reproduced | 97.75% (97.5) |
18	| optical-markers-improve-auc | **partially** | gain 0.22 points (0.5) |
19	| homogeneity-bootstrap | **partially**, assumed | S4 and S8 significant (S4 only) |
20	| fig4-s11-sequences-similar | reproduced, assumed | correlations 0.93–0.98 |
[... 351 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/b0a3r2h5h.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: hubner-2017-01
3	datasets:
4	- archive: zenodo
5	  id: '5831826'
6	  version: '5831826'
7	  doi: 10.5281/zenodo.5831826
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0175856
10	date: 2026-12-27
11	entry: hubner-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 997 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/bdgtzmixn.txt",
 "allow_large": true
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
[... 1216 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55893947-7016-4abc-88ae-2b4f040a8351/tool-results/b0cip33pv.txt",
 "allow_large": true
}
```

```
1	# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
2	# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
3	# Brain-Computer Interfaces", version 1.0.0).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
8	# text with Methods, Results, legends, Table 1 and Discussion
9	# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
10	# the equations and the figures (among them the mixing matrices and noise amplification factors
11	# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
12	# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
13	# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
14	# coloured squares were counted from the image by a script. Figure 6 draws 62 columns, not 63, in
15	# both panels, so one of the 63 characters is not shown; counts from it are over 2418 characters
16	# (62 for each of 39 sentences) and the figure does not say which character is missing.
17	#
18	# Data: the paper cites Zenodo 10.5281/zenodo.192684, which its description says holds the
19	# preprocessed, epoched data of the online study (N = 13), the auditory and visual offline data
20	# used for the simulations (N = 5), and sequence.mat, "Sequence data necessary for applying LLP to
[... 557 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B8 -A25 '5831826' targets/dandisets.json | head -80; grep -rln '5831826' targets papers questions 2>/dev/null; cat summaries/README.md summaries/a[bdglm]*-01.md; cat entries/hubner-2017/entry.yaml | head -60; cat papers/datasets/hubner-2017.yaml; grep -n -i 'minutes\|abstract' entries/hubner-2017/README.md | head; head -c 2500 paper/10.1371-journal.pone.0175856.txt; python tools/readme_row.py --help | head -20; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def w(x):
    if isinstance(x,dict):
        if '5831826' in [str(v) for v in x.values()]: print(json.dumps(x,indent=1)[:2500])
        for v in x.values(): w(v)
    elif isinstance(x,list): [w(v) for v in x]
w(d)
E
grep -c catalystneuro targets/zenodo.json; ls questions/hubner* 2>&1; grep -n '5831826' -r docs/pilot-notes | head; grep -il 'elsewhere' docs/pilot-notes/*.md | head -5; grep -n -i 'fig6b\|figure 6b\|abstract' transcripts/hubner-2017/claims.md | head
```

```
{
 "id": "5831826",
 "name": "Raw EEG Data for: Learning from Label Proportions in Brain-Computer Interfaces",
 "url": "https://zenodo.org/records/5831826",
 "doi": "10.5281/zenodo.5831826",
 "published_version": "5831826",
 "concept_id": "5831825",
 "concept_doi": "10.5281/zenodo.5831825",
 "version_ids": [
  "5831826"
 ],
 "version": "1.0.0",
 "resource_type": "dataset",
 "access_right": "open",
 "published": "2022-01-09",
 "license": "cc-by-4.0",
 "description": "If you prefer to use the preprocessed and epoched data, please refer to: https://zenodo.org/record/192684\n\nNote that this repository ontains only the visual paradigm with the N=13 subjects recorded at 31 EEG channels, as described in the above link. We copied the relevant section of the description below:\n\n\nThis data repository contains raw EEG of an EEG experiment utilizing visual event-related potentials (ERPs) with N=13 healthy subjects.\n\nThe dataset is used and described in the following journal article:\n\nH&uuml;bner, D., Verhoeven, T., Schmid, K., M&uuml;ller, K. R., Tangermann, M., &amp; Kindermans, P. J. (2017). Learning from label proportions in brain-computer interfaces: online unsupervised learning with guarantees. PloS one, 12(4), e0175856.\n\nPlease cite the above article when using the data.\n\nThe data set with N=13 subjects is different to ordinary ERP datasets in the sense that the train of stimuli to spell one character (68) is divided into repetitions of two interleaved sequences with length 8 and 18, respectively. We added &#39;#&#39; symbols to the spelling matrix which should never be attended by the subject and hence, are non-targets by definition. The first, shorter sequence, now highlights only ordinary characters, while the second sequence also highlights &#39;#&#39; -- visual blank symbols. By construction, sequence 1 has a higher target ratio than sequence 2. These known, but different target and non-target proportions are then used to reconstruct the target and non-ta
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def w(x):
    if isinstance(x,dict):
        if x.get('id')=='5831826': print({k:v for k,v in x.items() if k!='description'})
        for v in x.values(): w(v)
    elif isinstance(x,list): [w(v) for v in x]
w(d)
E
```

```
{'id': '5831826', 'name': 'Raw EEG Data for: Learning from Label Proportions in Brain-Computer Interfaces', 'url': 'https://zenodo.org/records/5831826', 'doi': '10.5281/zenodo.5831826', 'published_version': '5831826', 'concept_id': '5831825', 'concept_doi': '10.5281/zenodo.5831825', 'version_ids': ['5831826'], 'version': '1.0.0', 'resource_type': 'dataset', 'access_right': 'open', 'published': '2022-01-09', 'license': 'cc-by-4.0', 'asset_count': 13, 'size_gb': 3.9279, 'data_standards': ['zip'], 'files': [{'path': 'subject11.zip', 'size': 302543514, 'file_id': '217d09fd-9743-40a9-9e85-3b2de08f9c23', 'md5': '2a41c67fe3ef1c03fdae730f8ffdfb36'}, {'path': 'subject09.zip', 'size': 309074411, 'file_id': 'fe607094-f201-4d8f-8e57-4dec80dbe4c8', 'md5': '9ffdaf1bea680fd3d1009d6c0c7cc016'}, {'path': 'subject12.zip', 'size': 302654908, 'file_id': '3ecd7408-e676-47fe-bc01-8f6159e7b764', 'md5': '73edf0c6d76e067a4cd9b0a661e6a7db'}, {'path': 'subject10.zip', 'size': 302086098, 'file_id': 'b52d128b-5c86-4d49-8e81-aeb986140de6', 'md5': '390425c8bf4fecb001efcecd67e8bab5'}, {'path': 'subject13.zip', 'size': 304306790, 'file_id': '7359b805-20db-4d1a-8b74-4b04776e535c', 'md5': '6905007c2d4f3fd47b090e2bf4d67e17'}, {'path': 'subject04.zip', 'size': 301643467, 'file_id': 'f2d05a71-709f-4880-8505-58089d0c3b20', 'md5': '6490cb0441a7cc272912940828ec306f'}, {'path': 'subject08.zip', 'size': 302762641, 'file_id': '75ce54bb-6725-47ff-abb5-661c94de274e', 'md5': '33b237dc964c7785a3c9cfabe5fcb6b7'}, {'path': 'subject01.zip', 'size': 306895756, 'file_id': '51a123b3-a5bd-444b-bda8-bc69ed63d471', 'md5': '24ab766073e777484dc74592e83b7396'}, {'path': 'subject05.zip', 'size': 298989611, 'file_id': '7c735c04-2176-45f2-a3e4-981d9eb472ac', 'md5': '4ab9046c13afe8f721361ec8ccef073a'}, {'path': 'subject02.zip', 'size': 302975226, 'file_id': 'cd9e8a27-dae6-4974-be95-a9fd2ad8fdcf', 'md5': '2d7ba94cfb8ffb81d499a15fe3c12afd'}, {'path': 'subject03.zip', 'size': 300560401, 'file_id': '1f04a9b7-0ab2-47f4-a58b-cd43ffa59
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/hubner-2017-01.md <<'E'
# hubner-2017, Hübner et al. 2017

Seventeen claims reproduced on the dataset, two partially and one not
reproduced; none is blocked. The five claims on the simulations of Figure 2,
which use the paper's other deposit, Zenodo 192684 (`data: elsewhere`), are
counted apart, with four reproduced and `fig2-visual-better-than-auditory` not
reproduced. Nine outcomes rest on an assumption, seven of them on the reading of
the band-pass filter, whose attenuation, direction and kind of edges the paper
does not give. The first verification round agreed with 23 of the 25 outcomes:
it gave `fig6b-post-hoc` as not reproduced where the record had partially, which
the author took, and `fig7a-em-dichotomous` as partially reproduced, which the
author kept as reproduced on a new basis. The second round agreed with all 25,
and nothing was proposed after it, so there was no third round. It pins version
5831826. The paper, Hübner, Verhoeven, Schmid, Müller, Tangermann and
Kindermans, "Learning from label proportions in brain-computer interfaces:
Online unsupervised learning with guarantees" (PLoS ONE 12(4):e0175856), has 13
subjects spell a sentence three times with a visual ERP speller whose decoder
learns without labels from two stimulus sequences of known target proportions
(LLP), and reports 84.5% of characters correct online without calibration,
against a chance level of 3%. The claims were written from the version of
record, with the equations and figures read from the publisher's copy; the paper
has no supplement and links no analysis code. A check of the claims file added
two claims to the first 23. Every claim could be tested. Online accuracy is
83.9%, and 90.2% from character 8 on, as in the paper, but only 1447 of the 2457
characters have a recorded outcome and the others are recomputed. S11 is at
29.6% and every other subject at 73.0% or more. The mean supervised AUC is
97.75% against 97.5%. The N150 (-7.31 uV at 155.4 ms) and P300 (1.87 uV at 396.2
ms) match Table 1 only with a pass band of 0.5 to 8 Hz applied forward and
backward, a reading the author added; under the reading the claims file ranks
first both would be not reproduced, though the authors' own epochs also fall
within tolerance. Post hoc, 96.8% of characters are correct, but 8 subjects have
at most one error where the paper has 10, and the authors' own epochs give 8 as
well. Optical markers raise the AUC by 0.22 points against about 0.5, and the
homogeneity test is significant for the targets of S4 and S8, where the paper
has S4 alone. In the simulations the auditory AUC for matrix P2 is 65.2 to
65.7%, where the paper has it above 70%, and the visual AUC for P2 and P3 is
below the registry's limit of 95%; the cause was not found. LLP leads the
expectation-maximization (EM) decoder over the first three characters and EM
leads at the end, in 39 of 39 sentences. The two groups of EM sentences appear
in 5 of 5 seeds with the channel normalisation of the paper's reference 22, but
in 1 of 5 with a bias term alone, the reading the claims file ranks first.
Round 1 found that the filter choice decides the N150 and P300 outcomes, that
the claims file omits this normalisation, that unequal epoch counts bias the
homogeneity test and that the simulation inputs were not fully checked. In
reply the author compared the authors' epochs of all 13 subjects with Table 1,
reran EM and tested the bias, and found that the record had said 4 of 5 seeds
for the EM claim where the executed notebook showed 1 of 5, because rounding
error chose between tied starts; ties are now broken by draw order. Round 2
questioned 14 statements that the outputs did not support or that were
incomplete, among them that the homogeneity outcome depends on the test alone
when it also depends on the filter; all were corrected or given the missing
output. The author asked a reader no questions. The notebook ran in 26 minutes
at first, 49 after round 1 and 37 at the end. Early runs hit Zenodo's rate limit
and a parser crash on a stray marker, both fixed.

The marker codes are described neither in the record nor in the files, and
without them the labels, the sequences and the online results cannot be read
(major); they were worked out as S 21 and S 22 for a highlight of sequence 1 or
2, S201 to S242 for the symbols highlighted, S101 to S142 for the symbol to be
copied, and S 50 and S 51 for a character right or wrong online. The online
outcome is marked for only 23 of 39 sentences, those of S7 to S13 and sentences
2 and 3 of S6, and the symbol selected is recorded for no one, so the paper's
84.5% cannot be read from the files alone (major). Runs 5 to 8 of Block 2 of S6
(1904 highlights) have no optical markers, and all nine runs of that block are
in a subfolder, `block_without_optical`, that the record does not mention
(major); their epochs were cut at the software marker plus the median delay of
59 ms. The other findings on the data are minor. Several recordings reach the
amplifier's limit of 3276.7 uV, among them O1 of S3 for 133.5 s, which leaves
340 epochs without signal at the channel the N150 is measured on. Highlights are
14 or 16 frames apart in 96% of cases, 253.6 ms on average, where the paper
states 250 ms or 15 frames, and the zips of S8 to S13 hold eyes-open and
eyes-closed recordings that neither the record nor the paper mentions. In the
paper's other deposit, Zenodo 192684, the four S6 runs without optical markers
are cut 60 ms early; the AUC of those epochs is 96.90 to 97.06%, close to the
97.12% of Table 1, against 99.54% with aligned epochs, so that value appears to
rest on misaligned epochs. The epochs there match a band-pass of about 0.5 to 13
Hz, not the 0.5 to 8 Hz of the Methods, and the simulation files hold 63 EEG
channels where the paper states 64, without saying which is missing or whether
the EOG was regressed out. The paper's homogeneity test compares distances to
means of unequal numbers of epochs, and in its paired form it rejects 1.7% of
target and 11.1% of non-target data sets with permuted sequence labels, against
a nominal 0.38%. The questions put to the paper's authors are what the filter's
edges, attenuation and direction were and which filter is behind Table 1 and
Figures 3 to 5, whether the t-test was paired and included Fp1 and Fp2, whether
each character was decoded by the classifier trained before it, which training
set was scored in Figure 7, and whether the EM features were normalised, over
which data, and how ties between starts were broken.

The author's points on the protocol: it says to use the paper's second deposit,
but `papers/datasets` lists only one, and the other was put under `inputs`;
there is no clear place or severity for problems in that deposit, which were
recorded as findings about the paper; it is unclear whether an author may adopt
a reading the claims file does not list, which was done on evidence from the
authors' data, with the outcomes under the listed readings given where they
differ; `fig6b-post-hoc` has only a tolerance and no rule for a partial outcome;
claims judged over most seeds do not fit the five-seed rule neatly, and the five
seeds were used with `seed_sensitive` set where single seeds differ; claims that
use one simulation or EM run share the seed of the first claim; and `zenodo.md`
does not mention Zenodo's limit of 133 requests a minute, so each dataset file
was read with one request.
E
cat > summaries/hubner-2017-01.md <<'E'
The paper's main finding held up in this data: a visual speller that learns from label proportions, without calibration, spelled 83.9% of characters correctly online, though many online outcomes were not recorded and had to be recomputed. It worked for every subject but one, and its early lead over expectation-maximization, which wins by the end of a sentence, also reproduced. Re-decoding each sentence afterwards corrected most errors, but fewer subjects than reported were nearly error-free, also in the authors' own processed data. In simulations on a separate deposit, performance was above chance but lower than reported for some sequence designs, for reasons not found. The brain responses to targets matched only under one reading of the filter, which the paper does not fully describe.
E
wc -w summaries/hubner-2017-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/hubner-2017-01.md summaries/hubner-2017-01.md; awk 'length>82' docs/pilot-notes/hubner-2017-01.md; git status --short docs summaries attempts claims entries
```

```
124 summaries/hubner-2017-01.md
?? docs/pilot-notes/hubner-2017-01.md
?? summaries/hubner-2017-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/hubner-2017-01.md'
s=open(p).read()
a="""incomplete, among them that the homogeneity outcome depends on the test alone
when it also depends on the filter; all were corrected or given the missing
output."""
b="""incomplete, among them a p-value of the homogeneity test that no cell printed,
and that the outcome of that test was labelled as resting on the test alone when
it also depends on the filter; all were corrected or given the missing output."""
assert a in s
open(p,'w').write(s.replace(a,b))
E
cat > summaries/hubner-2017-01.md <<'E'
The paper's main finding held up in this data: a visual speller that learns from label proportions, without calibration, spelled 83.9% of characters correctly online, though many online outcomes were not recorded and had to be recomputed. It worked for all but one subject, and its early lead over expectation-maximization, which wins by the end of a sentence, also reproduced. Re-decoding each sentence afterwards corrected most errors, but fewer subjects than reported were nearly error-free, also in the authors' own processed data. In simulations on a separate deposit, performance was above chance but lower than reported for some sequence designs, for reasons not found. Brain responses to targets matched only under one reading of the incompletely described filter.
E
wc -w summaries/hubner-2017-01.md; cat docs/pilot-notes/hubner-2017-01.md summaries/hubner-2017-01.md
```

```
118 summaries/hubner-2017-01.md
# hubner-2017, Hübner et al. 2017

Seventeen claims reproduced on the dataset, two partially and one not
reproduced; none is blocked. The five claims on the simulations of Figure 2,
which use the paper's other deposit, Zenodo 192684 (`data: elsewhere`), are
counted apart, with four reproduced and `fig2-visual-better-than-auditory` not
reproduced. Nine outcomes rest on an assumption, seven of them on the reading of
the band-pass filter, whose attenuation, direction and kind of edges the paper
does not give. The first verification round agreed with 23 of the 25 outcomes:
it gave `fig6b-post-hoc` as not reproduced where the record had partially, which
the author took, and `fig7a-em-dichotomous` as partially reproduced, which the
author kept as reproduced on a new basis. The second round agreed with all 25,
and nothing was proposed after it, so there was no third round. It pins version
5831826. The paper, Hübner, Verhoeven, Schmid, Müller, Tangermann and
Kindermans, "Learning from label proportions in brain-computer interfaces:
Online unsupervised learning with guarantees" (PLoS ONE 12(4):e0175856), has 13
subjects spell a sentence three times with a visual ERP speller whose decoder
learns without labels from two stimulus sequences of known target proportions
(LLP), and reports 84.5% of characters correct online without calibration,
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/hubner-2017-01.md'
h,*ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([h]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps])+'\n')
E
awk 'length>81' docs/pilot-notes/hubner-2017-01.md; git status --short docs summaries attempts claims entries
```

```
?? docs/pilot-notes/hubner-2017-01.md
?? summaries/hubner-2017-01.md
```

**Agent**

I wrote both files, and nothing is committed. The dataset is listed in `targets/zenodo.json`, not in `targets/dandisets.json` as your instructions say. Its `catalystneuro` field there is empty, so the notes have no conversion sentence.

`docs/pilot-notes/hubner-2017-01.md`:

# hubner-2017, Hübner et al. 2017

Seventeen claims reproduced on the dataset, two partially and one not reproduced; none is blocked. The five claims on the simulations of Figure 2, which use the paper's other deposit, Zenodo 192684 (`data: elsewhere`), are counted apart, with four reproduced and `fig2-visual-better-than-auditory` not reproduced. Nine outcomes rest on an assumption, seven of them on the reading of the band-pass filter, whose attenuation, direction and kind of edges the paper does not give. The first verification round agreed with 23 of the 25 outcomes: it gave `fig6b-post-hoc` as not reproduced where the record had partially, which the author took, and `fig7a-em-dichotomous` as partially reproduced, which the author kept as reproduced on a new basis. The second round agreed with all 25, and nothing was proposed after it, so there was no third round. It pins version 5831826. The paper, Hübner, Verhoeven, Schmid, Müller, Tangermann and Kindermans, "Learning from label proportions in brain-computer interfaces: Online unsupervised learning with guarantees" (PLoS ONE 12(4):e0175856), has 13 subjects spell a sentence three times with a visual ERP speller whose decoder learns without labels from two stimulus sequences of known target proportions (LLP), and reports 84.5% of characters correct online without calibration, against a chance level of 3%. The claims were written from the version of record, with the equations and figures read from the publisher's copy; the paper has no supplement and links no analysis code. A check of the claims file added two claims to the first 23. Every claim could be tested. Online accuracy is 83.9%, and 90.2% from character 8 on, as in the paper, but only 1447 of the 2457 characters have a recorded outcome and the others are recomputed. S11 is at 29.6% and every other subject at 73.0% or more. The mean supervised AUC is 97.75% against 97.5%. The N150 (-7.31 uV at 155.4 ms) and P300 (1.87 uV at 396.2 ms) match Table 1 only with a pass band of 0.5 to 8 Hz applied forward and backward, a reading the author added; under the reading the claims file ranks first both would be not reproduced, though the authors' own epochs also fall within tolerance. Post hoc, 96.8% of characters are correct, but 8 subjects have at most one error where the paper has 10, and the authors' own epochs give 8 as well. Optical markers raise the AUC by 0.22 points against about 0.5, and the homogeneity test is significant for the targets of S4 and S8, where the paper has S4 alone. In the simulations the auditory AUC for matrix P2 is 65.2 to 65.7%, where the paper has it above 70%, and the visual AUC for P2 and P3 is below the registry's limit of 95%; the cause was not found. LLP leads the expectation-maximization (EM) decoder over the first three characters and EM leads at the end, in 39 of 39 sentences. The two groups of EM sentences appear in 5 of 5 seeds with the channel normalisation of the paper's reference 22, but in 1 of 5 with a bias term alone, the reading the claims file ranks first. Round 1 found that the filter choice decides the N150 and P300 outcomes, that the claims file omits this normalisation, that unequal epoch counts bias the homogeneity test and that the simulation inputs were not fully checked. In reply the author compared the authors' epochs of all 13 subjects with Table 1, reran EM and tested the bias, and found that the record had said 4 of 5 seeds for the EM claim where the executed notebook showed 1 of 5, because rounding error chose between tied starts; ties are now broken by draw order. Round 2 questioned 14 statements that the outputs did not support or that were incomplete, among them a p-value of the homogeneity test that no cell printed, and that the outcome of that test was labelled as resting on the test alone when it also depends on the filter; all were corrected or given the missing output. The author asked a reader no questions. The notebook ran in 26 minutes at first, 49 after round 1 and 37 at the end. Early runs hit Zenodo's rate limit and a parser crash on a stray marker, both fixed.

The marker codes are described neither in the record nor in the files, and without them the labels, the sequences and the online results cannot be read (major); they were worked out as S 21 and S 22 for a highlight of sequence 1 or 2, S201 to S242 for the symbols highlighted, S101 to S142 for the symbol to be copied, and S 50 and S 51 for a character right or wrong online. The online outcome is marked for only 23 of 39 sentences, those of S7 to S13 and sentences 2 and 3 of S6, and the symbol selected is recorded for no one, so the paper's 84.5% cannot be read from the files alone (major). Runs 5 to 8 of Block 2 of S6 (1904 highlights) have no optical markers, and all nine runs of that block are in a subfolder, `block_without_optical`, that the record does not mention (major); their epochs were cut at the software marker plus the median delay of 59 ms. The other findings on the data are minor. Several recordings reach the amplifier's limit of 3276.7 uV, among them O1 of S3 for 133.5 s, which leaves 340 epochs without signal at the channel the N150 is measured on. Highlights are 14 or 16 frames apart in 96% of cases, 253.6 ms on average, where the paper states 250 ms or 15 frames, and the zips of S8 to S13 hold eyes-open and eyes-closed recordings that neither the record nor the paper mentions. In the paper's other deposit, Zenodo 192684, the four S6 runs without optical markers are cut 60 ms early; the AUC of those epochs is 96.90 to 97.06%, close to the 97.12% of Table 1, against 99.54% with aligned epochs, so that value appears to rest on misaligned epochs. The epochs there match a band-pass of about 0.5 to 13 Hz, not the 0.5 to 8 Hz of the Methods, and the simulation files hold 63 EEG channels where the paper states 64, without saying which is missing or whether the EOG was regressed out. The paper's homogeneity test compares distances to means of unequal numbers of epochs, and in its paired form it rejects 1.7% of target and 11.1% of non-target data sets with permuted sequence labels, against a nominal 0.38%. The questions put to the paper's authors are what the filter's edges, attenuation and direction were and which filter is behind Table 1 and Figures 3 to 5, whether the t-test was paired and included Fp1 and Fp2, whether each character was decoded by the classifier trained before it, which training set was scored in Figure 7, and whether the EM features were normalised, over which data, and how ties between starts were broken.

The author's points on the protocol: it says to use the paper's second deposit, but `papers/datasets` lists only one, and the other was put under `inputs`; there is no clear place or severity for problems in that deposit, which were recorded as findings about the paper; it is unclear whether an author may adopt a reading the claims file does not list, which was done on evidence from the authors' data, with the outcomes under the listed readings given where they differ; `fig6b-post-hoc` has only a tolerance and no rule for a partial outcome; claims judged over most seeds do not fit the five-seed rule neatly, and the five seeds were used with `seed_sensitive` set where single seeds differ; claims that use one simulation or EM run share the seed of the first claim; and `zenodo.md` does not mention Zenodo's limit of 133 requests a minute, so each dataset file was read with one request.

`summaries/hubner-2017-01.md`:

The paper's main finding held up in this data: a visual speller that learns from label proportions, without calibration, spelled 83.9% of characters correctly online, though many online outcomes were not recorded and had to be recomputed. It worked for all but one subject, and its early lead over expectation-maximization, which wins by the end of a sentence, also reproduced. Re-decoding each sentence afterwards corrected most errors, but fewer subjects than reported were nearly error-free, also in the authors' own processed data. In simulations on a separate deposit, performance was above chance but lower than reported for some sequence designs, for reasons not found. Brain responses to targets matched only under one reading of the incompletely described filter.

## End of run

15 turns, 1 minutes, $1.25 at API prices, result: success.
