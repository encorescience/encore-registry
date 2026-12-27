# hjortkjr-2018 · recorder · run 52098333816

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py hjortkjr-2018; ls transcripts/hjortkjr-2018 summaries docs/pilot-notes | head -80; head -c 1500 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (38.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee58115-71ee-42c0-ac9c-57893e29cd30/tool-results/bnlu5ffyd.txt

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

**Agent calls Bash**

```bash
cat attempts/hjortkjr-2018-01.yaml; wc -c claims/hjortkjr-2018.yaml transcripts/hjortkjr-2018/*
```

```
<persisted-output>
Output too large (76.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee58115-71ee-42c0-ac9c-57893e29cd30/tool-results/bn26mur8i.txt

Preview (first 2KB):
schema_version: 3
id: hjortkjr-2018-01
datasets:
  - archive: zenodo
    id: '1158410'
    version: '1158410'
    doi: 10.5281/zenodo.1158410
    relation: primary
paper: doi:10.1111/ejn.13855
date: 2026-12-27
entry: hjortkjr-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/hjortkjr-2018.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if '1158410' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1))
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee58115-71ee-42c0-ac9c-57893e29cd30/tool-results/bosiw1rbq.txt

Preview (first 2KB):
# Claims for Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018), Eur. J. Neurosci.,
# "Cortical oscillations and entrainment in speech processing during working memory load",
# doi:10.1111/ejn.13855.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The full text from Europe PMC (PMC7155003, open access JATS), in
# paper/10.1111-ejn.13855.txt (abstract, Introduction, Methods, Results, legends of Figures 1 to
# 4, Discussion, Limitations, data statement), and its one supplied supplement,
# EJN-51-1279-s001.pdf, which is the journal's peer review file (reviews and the authors'
# responses). The responses describe methods and are cited below as "Response". The text lists
# a second supporting file with no name or description; it was not supplied, and no result or
# method in the text cites it. No PDF of the article was supplied, so the figures were not seen.
# Values shown only in figures (condition means of d', pupil size, power, TRF peaks and
# prediction accuracies, and the noise floor) are not known here.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/hjortkjr-2018/*-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee58115-71ee-42c0-ac9c-57893e29cd30/tool-results/b8ugw6ko9.txt

Preview (first 2KB):
=== transcripts/hjortkjr-2018/author-report.md
The attempt on `hjortkjr-2018` is recorded and the handover is built. Of 28 claims, 19 are reproduced (7 of them on an assumption), 1 partially reproduced, 1 not reproduced and 7 blocked. The entry passes its checks and a clean run. I did not verify, commit or push anything.

## 1. Outcomes

F values are for 19 subjects after automatic cleaning. "Assumed" means another reading of the paper's methods gives a different outcome, or the paper names no test.

| Claim | Outcome | Result |
|---|---|---|
| alpha-oz-decreases-2back | Reproduced | F = 11.11, p = 0.0037 |
| alpha-nback-cluster | Reproduced | 39 electrodes, P = 0.0016 |
| alpha-no-noise-effect | Reproduced | p = 0.42 |
| theta-afz-increases-2back | Reproduced | F = 10.88, p = 0.0040 |
| theta-rises-at-trial-start | Reproduced, assumed | 0.86 and 0.87, rising to 0.98 |
| theta-no-clusters | Reproduced, assumed | smallest P = 0.023 |
| theta-no-noise-effect | Reproduced, assumed | p = 0.96; without cleaning p = 0.0013 |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee58115-71ee-42c0-ac9c-57893e29cd30/tool-results/bnlu5ffyd.txt"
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
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee58115-71ee-42c0-ac9c-57893e29cd30/tool-results/b8ugw6ko9.txt"
}
```

```
1	=== transcripts/hjortkjr-2018/author-report.md
2	The attempt on `hjortkjr-2018` is recorded and the handover is built. Of 28 claims, 19 are reproduced (7 of them on an assumption), 1 partially reproduced, 1 not reproduced and 7 blocked. The entry passes its checks and a clean run. I did not verify, commit or push anything.
3	
4	## 1. Outcomes
5	
6	F values are for 19 subjects after automatic cleaning. "Assumed" means another reading of the paper's methods gives a different outcome, or the paper names no test.
7	
8	| Claim | Outcome | Result |
9	|---|---|---|
10	| alpha-oz-decreases-2back | Reproduced | F = 11.11, p = 0.0037 |
11	| alpha-nback-cluster | Reproduced | 39 electrodes, P = 0.0016 |
12	| alpha-no-noise-effect | Reproduced | p = 0.42 |
13	| theta-afz-increases-2back | Reproduced | F = 10.88, p = 0.0040 |
14	| theta-rises-at-trial-start | Reproduced, assumed | 0.86 and 0.87, rising to 0.98 |
15	| theta-no-clusters | Reproduced, assumed | smallest P = 0.023 |
16	| theta-no-noise-effect | Reproduced, assumed | p = 0.96; without cleaning p = 0.0013 |
17	| no-2back-specific-decline-in-power-or-pupil | Reproduced, assumed | EEG part only; smallest p = 0.137 |
18	| trf-late-positive-peak | Reproduced | 156 or 169 ms, by reading |
19	| trf-peak-latency-noise | Reproduced | +18.3 ms, p = 0.015 |
20	| trf-peak-amplitude-noise | Reproduced | p = 0.0004 |
[... 371 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ee58115-71ee-42c0-ac9c-57893e29cd30/tool-results/bosiw1rbq.txt"
}
```

```
1	# Claims for Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018), Eur. J. Neurosci.,
2	# "Cortical oscillations and entrainment in speech processing during working memory load",
3	# doi:10.1111/ejn.13855.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text from Europe PMC (PMC7155003, open access JATS), in
8	# paper/10.1111-ejn.13855.txt (abstract, Introduction, Methods, Results, legends of Figures 1 to
9	# 4, Discussion, Limitations, data statement), and its one supplied supplement,
10	# EJN-51-1279-s001.pdf, which is the journal's peer review file (reviews and the authors'
11	# responses). The responses describe methods and are cited below as "Response". The text lists
12	# a second supporting file with no name or description; it was not supplied, and no result or
13	# method in the text cites it. No PDF of the article was supplied, so the figures were not seen.
14	# Values shown only in figures (condition means of d', pupil size, power, TRF peaks and
15	# prediction accuracies, and the noise floor) are not known here.
16	#
17	# Code read. The Methods link http://www.ine-web.org/software/decoding for the TRF models. That
18	# address now serves an unrelated site. Its Internet Archive copy of 2018-12-28 is the page of the
19	# Telluride Decoding Toolbox and points to github.com/Neuromorphs/telluride-decoding-toolbox,
20	# read at commit 4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f (2017-03-24, the last before the paper).
[... 562 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/hjortkjr-2018-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: hjortkjr-2018-01
3	datasets:
4	  - archive: zenodo
5	    id: '1158410'
6	    version: '1158410'
7	    doi: 10.5281/zenodo.1158410
8	    relation: primary
9	paper: doi:10.1111/ejn.13855
10	date: 2026-12-27
11	entry: hjortkjr-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1106 more lines not kept]
```

**Agent**

The dataset entry did not print, so I'll look it up directly.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():
            if '1158410' in str(k): print(p,k,json.dumps(v,indent=1)[:3000])
            elif isinstance(v,str) and ('1158410' in v or 'hjortkjr' in v.lower()): print(p,json.dumps(x,indent=1)[:3000])
            w(v,p+'/'+str(k))
    elif isinstance(x,list):
        for v in x: w(v,p+'[]')
w(d)
print(type(d), str(d)[:600])
E
grep -n -i "1158410" -r targets | cut -c1-600 | head
ls summaries | wc -l; for f in adams-2017-01 ali-2023-01 agarwal-2018-01; do cat summaries/$f.md; echo; done; git status --short
```

```
<class 'dict'> {'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral appro
targets/zenodo.json:1283:   "id": "1158410",
targets/zenodo.json:1285:   "url": "https://zenodo.org/records/1158410",
targets/zenodo.json:1286:   "doi": "10.5281/zenodo.1158410",
targets/zenodo.json:1287:   "published_version": "1158410",
targets/zenodo.json:1291:    "1158410"
671
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

The paper's central finding, that the Sympathetic Index rises during rectal distension and changes more than any other heart rate variability parameter, held up in this data for the first visit, though part of the rise comes from comparing recordings of unequal length. The response was also largest in the first visit, but that depends on
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1278,1325p targets/zenodo.json; grep -c catalystneuro targets/zenodo.json
cat > docs/pilot-notes/hjortkjr-2018-01.md <<'E'
# hjortkjr-2018, Hjortkjaer et al. 2018

Nineteen claims reproduced on the dataset, one partially, one not reproduced
and seven blocked for missing data. Nine outcomes rest on an assumption, eight
of the reproduced ones and the partial one: most on the automatic cleaning
that stands in for the paper's cleaning by eye, on which three subjects are
excluded or on how the temporal response functions (TRFs) are fitted, one on
the level of the noise floor, and one because the paper names no test. Both
verification rounds agreed with all 28 outcomes and nothing was proposed, so
there was no third round. It pins Zenodo record 1158410. The paper,
Hjortkjaer, Marcher-Rorsted, Fuglsang and Dau, "Cortical oscillations and
entrainment in speech processing during working memory load" (Eur. J.
Neurosci., doi:10.1111/ejn.13855), records EEG in 22 listeners doing 1-back
and 2-back tasks on spoken numbers in low and high noise, and reports that
higher load lowers posterior alpha power, raises frontal theta power and
enlarges the pupil, and that load and noise both reduce entrainment to the
speech envelope. The claims were written from the full text and the peer
review file, without the figures; the toolbox the Methods link was read, but
it holds none of the paper's own scripts. The EEG claims could be tested; the
three on behaviour, the three on pupil size and the one comparing clean and
noisy envelopes could not. Alpha at Oz is lower in 2-back (F(1, 18) = 11.10,
p = 0.0037, against F = 30.15 in the paper), with a cluster of 39 posterior
and central electrodes (P = 0.0016), and theta at AFz is higher (F = 10.88,
p = 0.0040), each in every reading. The late TRF peak is at 156.2 ms, against
about 170 ms, and is later (by 18.3 ms) and smaller in high noise. Broadband
entrainment falls with load (p = 0.0008) and with noise (p = 0.0026) in all 16
readings, but their interaction, which the paper reports at p = 0.025, is
absent in all 16 (F = 0.23, p = 0.64). Delta and theta entrainment are above
the noise floor, but so is alpha when the floor is that of the group mean,
which makes that claim partial; with the floor of single subjects in each
condition it would reproduce. The effects of load on delta entrainment
(p = 0.039, 4 of 16 readings) and of noise on theta entrainment (p = 0.045, 10
of 16) are not robust, and that of load on theta entrainment (p = 0.016) is
lost with all 22 subjects kept (p = 0.094). Without cleaning, theta power at
AFz is lower in high noise (p = 0.0013), where the paper finds no effect.
Round 1 found that the cleaning and noise-floor choices decide some outcomes,
that two entrainment effects should not be called robust, that a window
labelled as before the noise included its onset, and that speech list and
noise level are confounded; in reply the removed components, a penalty sweep,
a rank test and tables with other subjects left out were added, and
`theta-entrainment-decreases-nback` was marked as assumed. Round 2 found that
much of the prose quoted a different run from the one printed, that the
derivative penalty was wrongly called the toolbox's default, and that the
effect of load on theta entrainment does not depend on excluding subject 6
alone; the processor code used by the ICA was then fixed and all text
rewritten from the new run. The author asked a reader no questions. The
author's session took under an hour, and the notebook ran in 11.4 minutes at
first and about 18 minutes at the end. Nothing failed in the final run; two
script errors on the way were fixed, and `tests/test_build_site.py` was not
run, as `pytest` is not installed.

The button presses and the pupil sizes of 15 subjects are not in the dataset,
which blocks six claims and the paper's rule that removes trials with under
25% of targets detected (major). It has the envelope of the clean speech only,
without the noise, the noisy mixture or the audio, so clean and noisy
envelopes cannot be compared (major). The EEG is raw apart from resampling,
with all 22 subjects and 40 trials each, and nothing says which channels,
components and trials the paper removed, which three subjects it excluded or
which had noisy mastoids; the effects near the threshold depend on this
(major). Each of the 20 speech lists was heard at one noise level only, ten at
each, which the paper does not say, so every effect of noise is also a
difference between two sets of lists. The other findings on the data are
minor. Time 0 is not described: it is the onset of the noise, with the speech
starting at 1.51 s, and the epochs start 3.5 s before the speech where the
paper's start 5 s before it. Bad electrodes are not marked; P2 is flagged as
bad by the attempt's rules in 12 of 22 subjects, and in subject 7 it carries
the same fast noise as four other electrodes. The first sample of a trial is
off in 16 of 22 subjects, which filtering turns into a transient at the start
of the epoch. In the paper, 40 mm is said to give 7.6 neighbours per electrode
on average, where the BioSemi template gives 3.8, with the same outcomes at 60
mm; the analysis code is not public, and the address given for the TRF code no
longer serves it. The questions put to the paper's authors are what was
removed in cleaning and which subjects were excluded, which penalty was used
and how trials were joined and r averaged, how the noise floor was computed,
and what comparison lies behind the statement that power and pupil size show
no decline specific to 2-back.

The author's points on the protocol: opening members of a zip in place gives
no checksum of the whole file, so the zip was streamed in order and hashed;
the claims file calls any outcome on an open detail assumed, while the
protocol takes the outcome all readings give, and `assumed` was set only where
readings differ or the paper names no test; there is no rule for a claim with
one of its measures missing, and the EEG part was tested with the gap recorded
as a deviation; it does not cover setting cleaning thresholds on the paper's
counts, which was done as the claims file allows, with 80 and 100 uV variants
shown; findings cells should load only what they need, but each file is about
147 MB, so they share one streamed subject through a cache; it does not say
whether derived intermediates may be kept on disk during development, and they
were kept in the temporary folder and deleted; and the 40 mm neighbourhood
does not give the paper's number of neighbours, so 40 and 60 mm were both run.
E
cat > summaries/hjortkjr-2018-01.md <<'E'
Most of the paper's main EEG findings held up in this data: a harder working memory task lowered posterior alpha power, raised frontal theta power and weakened the brain's entrainment to the speech envelope, as did louder background noise. The reported interaction, a larger effect of noise on entrainment in the easier task, did not reproduce under any reading of the methods; the paper's cleaning by eye is undocumented and could not be repeated exactly. Entrainment effects within the delta and theta bands mostly reproduced, but several depend on analysis choices or on which subjects are excluded. The effects of memory load on task performance and pupil size could not be tested, because the dataset holds neither button presses nor pupil recordings.
E
wc -w summaries/hjortkjr-2018-01.md; grep -niE 'rather|—|\*\*' docs/pilot-notes/hjortkjr-2018-01.md summaries/hjortkjr-2018-01.md; awk 'length>80' docs/pilot-notes/hjortkjr-2018-01.md; git status --short docs summaries
```

```
}
   ],
   "catalystneuro": []
  },
  {
   "id": "1158410",
   "name": "EEG Data for: \"Cortical oscillations and entrainment in speech processing during working memory load\"",
   "url": "https://zenodo.org/records/1158410",
   "doi": "10.5281/zenodo.1158410",
   "published_version": "1158410",
   "concept_id": "1158409",
   "concept_doi": "10.5281/zenodo.1158409",
   "version_ids": [
    "1158410"
   ],
   "version": "1",
   "resource_type": "dataset",
   "access_right": "open",
   "published": "2018-01-25",
   "license": "cc-by-sa-4.0",
[... 32 more lines not kept]
```

**Agent**

The summary is over the limit, and "mostly reproduced" understates the band results, all of which reproduced. I'll fix both and check this entry's `catalystneuro` field.

**Agent calls Bash**

```bash
cat > summaries/hjortkjr-2018-01.md <<'E'
Most of the paper's main EEG findings held up in this data: a harder working memory task lowered posterior alpha power, raised frontal theta power and weakened entrainment to the speech envelope, as did louder background noise for entrainment. The reported interaction, a larger effect of noise on entrainment in the easier task, did not reproduce under any reading of the methods; the paper's cleaning by eye is undocumented and could not be repeated exactly. Entrainment also fell within the delta and theta bands, but most of these effects depend on analysis choices or on which subjects are excluded. The effects of memory load on task performance and pupil size could not be tested, because the dataset lacks button presses and pupil recordings.
E
sed -i 's/ and weakened entrainment to the speech envelope, as did louder background noise for entrainment\./ and weakened entrainment to the speech envelope. Louder background noise also weakened entrainment./' summaries/hjortkjr-2018-01.md
wc -w summaries/hjortkjr-2018-01.md; cat summaries/hjortkjr-2018-01.md
python -c "
import json
d=json.load(open('targets/zenodo.json'))
print([t.get('catalystneuro') for t in d['targets'] if t.get('id')=='1158410'])"
```

```
122 summaries/hjortkjr-2018-01.md
Most of the paper's main EEG findings held up in this data: a harder working memory task lowered posterior alpha power, raised frontal theta power and weakened entrainment to the speech envelope. Louder background noise also weakened entrainment. The reported interaction, a larger effect of noise on entrainment in the easier task, did not reproduce under any reading of the methods; the paper's cleaning by eye is undocumented and could not be repeated exactly. Entrainment also fell within the delta and theta bands, but most of these effects depend on analysis choices or on which subjects are excluded. The effects of memory load on task performance and pupil size could not be tested, because the dataset lacks button presses and pupil recordings.
[[]]
```

**Agent calls Bash**

```bash
cat > summaries/hjortkjr-2018-01.md <<'E'
Most of the paper's main EEG findings held up in this data: a harder working memory task lowered posterior alpha power, raised frontal theta power and weakened entrainment to the speech envelope. Louder background noise also weakened entrainment. The reported interaction, a larger effect of noise on entrainment in the easier task, did not reproduce under any reading of the methods; the paper's cleaning by eye is undocumented and could not be repeated exactly. Entrainment also fell within the delta and theta bands, but most of these effects depend on analysis choices or on which subjects are excluded. Effects of memory load on task performance and pupil size could not be tested, because the dataset lacks button presses and pupil recordings.
E
sed -i 's/ and could not be repeated exactly/ and could not be repeated/; s/Entrainment also fell within/Entrainment also fell in/; s/most of these effects depend/most of these effects depend/; s/, because the dataset lacks/, as the dataset lacks/; s/Most of the paper.s main EEG findings/The main EEG findings mostly/; s/findings mostly held/findings mostly held/' summaries/hjortkjr-2018-01.md
wc -w summaries/hjortkjr-2018-01.md; cat summaries/hjortkjr-2018-01.md; git status --short docs summaries; cat docs/pilot-notes/hjortkjr-2018-01.md | head -3
```

```
118 summaries/hjortkjr-2018-01.md
The main EEG findings mostly held up in this data: a harder working memory task lowered posterior alpha power, raised frontal theta power and weakened entrainment to the speech envelope. Louder background noise also weakened entrainment. The reported interaction, a larger effect of noise on entrainment in the easier task, did not reproduce under any reading of the methods; the paper's cleaning by eye is undocumented and could not be repeated. Entrainment also fell in the delta and theta bands, but most of these effects depend on analysis choices or on which subjects are excluded. Effects of memory load on task performance and pupil size could not be tested, as the dataset lacks button presses and pupil recordings.
?? docs/pilot-notes/hjortkjr-2018-01.md
?? summaries/hjortkjr-2018-01.md
# hjortkjr-2018, Hjortkjaer et al. 2018

Nineteen claims reproduced on the dataset, one partially, one not reproduced
```

**Agent**

# hjortkjr-2018, Hjortkjaer et al. 2018

Nineteen claims reproduced on the dataset, one partially, one not reproduced and seven blocked for missing data. Nine outcomes rest on an assumption, eight of the reproduced ones and the partial one: most on the automatic cleaning that stands in for the paper's cleaning by eye, on which three subjects are excluded or on how the temporal response functions (TRFs) are fitted, one on the level of the noise floor, and one because the paper names no test. Both verification rounds agreed with all 28 outcomes and nothing was proposed, so there was no third round. It pins Zenodo record 1158410. The paper, Hjortkjaer, Marcher-Rorsted, Fuglsang and Dau, "Cortical oscillations and entrainment in speech processing during working memory load" (Eur. J. Neurosci., doi:10.1111/ejn.13855), records EEG in 22 listeners doing 1-back and 2-back tasks on spoken numbers in low and high noise, and reports that higher load lowers posterior alpha power, raises frontal theta power and enlarges the pupil, and that load and noise both reduce entrainment to the speech envelope. The claims were written from the full text and the peer review file, without the figures; the toolbox the Methods link was read, but it holds none of the paper's own scripts. The EEG claims could be tested; the three on behaviour, the three on pupil size and the one comparing clean and noisy envelopes could not. Alpha at Oz is lower in 2-back (F(1, 18) = 11.10, p = 0.0037, against F = 30.15 in the paper), with a cluster of 39 posterior and central electrodes (P = 0.0016), and theta at AFz is higher (F = 10.88, p = 0.0040), each in every reading. The late TRF peak is at 156.2 ms, against about 170 ms, and is later (by 18.3 ms) and smaller in high noise. Broadband entrainment falls with load (p = 0.0008) and with noise (p = 0.0026) in all 16 readings, but their interaction, which the paper reports at p = 0.025, is absent in all 16 (F = 0.23, p = 0.64). Delta and theta entrainment are above the noise floor, but so is alpha when the floor is that of the group mean, which makes that claim partial; with the floor of single subjects in each condition it would reproduce. The effects of load on delta entrainment (p = 0.039, 4 of 16 readings) and of noise on theta entrainment (p = 0.045, 10 of 16) are not robust, and that of load on theta entrainment (p = 0.016) is lost with all 22 subjects kept (p = 0.094). Without cleaning, theta power at AFz is lower in high noise (p = 0.0013), where the paper finds no effect. Round 1 found that the cleaning and noise-floor choices decide some outcomes, that two entrainment effects should not be called robust, that a window labelled as before the noise included its onset, and that speech list and noise level are confounded; in reply the removed components, a penalty sweep, a rank test and tables with other subjects left out were added, and `theta-entrainment-decreases-nback` was marked as assumed. Round 2 found that much of the prose quoted a different run from the one printed, that the derivative penalty was wrongly called the toolbox's default, and that the effect of load on theta entrainment does not depend on excluding subject 6 alone; the processor code used by the ICA was then fixed and all text rewritten from the new run. The author asked a reader no questions. The author's session took under an hour, and the notebook ran in 11.4 minutes at first and about 18 minutes at the end. Nothing failed in the final run; two script errors on the way were fixed, and `tests/test_build_site.py` was not run, as `pytest` is not installed.

The button presses and the pupil sizes of 15 subjects are not in the dataset, which blocks six claims and the paper's rule that removes trials with under 25% of targets detected (major). It has the envelope of the clean speech only, without the noise, the noisy mixture or the audio, so clean and noisy envelopes cannot be compared (major). The EEG is raw apart from resampling, with all 22 subjects and 40 trials each, and nothing says which channels, components and trials the paper removed, which three subjects it excluded or which had noisy mastoids; the effects near the threshold depend on this (major). Each of the 20 speech lists was heard at one noise level only, ten at each, which the paper does not say, so every effect of noise is also a difference between two sets of lists. The other findings on the data are minor. Time 0 is not described: it is the onset of the noise, with the speech starting at 1.51 s, and the epochs start 3.5 s before the speech where the paper's start 5 s before it. Bad electrodes are not marked; P2 is flagged as bad by the attempt's rules in 12 of 22 subjects, and in subject 7 it carries the same fast noise as four other electrodes. The first sample of a trial is off in 16 of 22 subjects, which filtering turns into a transient at the start of the epoch. In the paper, 40 mm is said to give 7.6 neighbours per electrode on average, where the BioSemi template gives 3.8, with the same outcomes at 60 mm; the analysis code is not public, and the address given for the TRF code no longer serves it. The questions put to the paper's authors are what was removed in cleaning and which subjects were excluded, which penalty was used and how trials were joined and r averaged, how the noise floor was computed, and what comparison lies behind the statement that power and pupil size show no decline specific to 2-back.

The author's points on the protocol: opening members of a zip in place gives no checksum of the whole file, so the zip was streamed in order and hashed; the claims file calls any outcome on an open detail assumed, while the protocol takes the outcome all readings give, and `assumed` was set only where readings differ or the paper names no test; there is no rule for a claim with one of its measures missing, and the EEG part was tested with the gap recorded as a deviation; it does not cover setting cleaning thresholds on the paper's counts, which was done as the claims file allows, with 80 and 100 uV variants shown; findings cells should load only what they need, but each file is about 147 MB, so they share one streamed subject through a cache; it does not say whether derived intermediates may be kept on disk during development, and they were kept in the temporary folder and deleted; and the 40 mm neighbourhood does not give the paper's number of neighbours, so 40 and 60 mm were both run.

**Summary**

The main EEG findings mostly held up in this data: a harder working memory task lowered posterior alpha power, raised frontal theta power and weakened entrainment to the speech envelope. Louder background noise also weakened entrainment. The reported interaction, a larger effect of noise on entrainment in the easier task, did not reproduce under any reading of the methods; the paper's cleaning by eye is undocumented and could not be repeated. Entrainment also fell in the delta and theta bands, but most of these effects depend on analysis choices or on which subjects are excluded. Effects of memory load on task performance and pupil size could not be tested, as the dataset lacks button presses and pupil recordings.

(This dataset has no entry in `targets/dandisets.json`. I read its `catalystneuro` field in `targets/zenodo.json`, where it is empty, so the notes do not mention a conversion.)

## End of run

13 turns, 1 minutes, $1.09 at API prices, result: success.
