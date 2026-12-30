# kidder-2025 · recorder · run 52724179454

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; python tools/readme_row.py kidder-2025; ls -la transcripts/kidder-2025 summaries | head -60; wc attempts/kidder-2025-01.yaml claims/kidder-2025.yaml transcripts/kidder-2025/*.md; head -3 docs/pilot-notes/knierim-2000-02.md; grep -n -B3 -A25 'ds005648' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/kidder-2025-01.yaml
```

**Agent calls Bash**

```bash
cat claims/kidder-2025.yaml
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b22c056-b22f-4d60-8316-ece396d39c17/tool-results/ba92temit.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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
Output too large (89.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b22c056-b22f-4d60-8316-ece396d39c17/tool-results/b2zl0jwtw.txt

Preview (first 2KB):
schema_version: 3
id: kidder-2025-01
datasets:
- archive: openneuro
  id: ds005648
  version: 1.0.3
  doi: 10.18112/openneuro.ds005648.v1.0.3
  relation: primary
paper: doi:10.1162/imag.a.1051
date: '2026-12-30'
entry: kidder-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

```
<persisted-output>
Output too large (57.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b22c056-b22f-4d60-8316-ece396d39c17/tool-results/bm2cr06j2.txt

Preview (first 2KB):
# Claims for Kidder, Quek & Grootswagers (2025), Imaging Neuroscience, tested on OpenNeuro ds005648.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC12713111, open access JATS), main text, Methods
# and figure legends. The text cites no supplement and none was supplied. No PDF or figure image was
# supplied, so nothing here is read off a plot.
#
# Code read: github.com/alexiskidder/ObjectProcessing_RSVP at commit
# 604c30b8249a13bddffae14139707b0e05aa3057. It holds MATLAB scripts for preprocessing (step01), decoding
# (step02, step03), temporal generalization (step04, step05), Spearman correlation of neural and model
# RDMs (step06, step07) and the Bayes factors of the intact minus silhouette differences (step08 to
# step10), with the R wrapper. It does not hold the sensor searchlight, the cross-decoding, the pairwise
# decoding that makes the neural RDMs, the linear model of Figure 5 (step10 names it, new_linearmodel.m),
# the pixel model, the Bayes factors against chance, or the stimulus list that gives each image its
# category, aspect ratio and animacy (masterlist_YodB.csv). Toolbox defaults were read in CoSMoMVPA
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/kidder-2025/author-report.md; for f in transcripts/kidder-2025/*-report.md; do case $f in *author-report.md) ;; *) echo "== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b22c056-b22f-4d60-8316-ece396d39c17/tool-results/bg6j697r7.txt

Preview (first 2KB):
# Reproduction attempt for Kidder et al. (2025) on ds005648

All 39 claims were tested on snapshot 1.0.3: **29 reproduced, 6 partially reproduced, 4 not reproduced, none blocked**. The entry passes its checks and a clean run, and the handover package is built. Nothing was committed.

The numbers come from the raw EEG. My decoding time courses correlate with the authors' deposited ones at 0.87 to 1.00 per participant.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig2-all-dimensions-decodable | reproduced |
| fig2-onset-similar | reproduced* |
| fig2-peak-latency | reproduced* (95, 122.5 and 112.5 ms) |
| fig2-second-peak | reproduced |
| fig2-decoding-offset | partial (at most 3 of 6 offsets within tolerance) |
| fig2a-aspect-stronger-in-silhouettes | reproduced (62.3% against 57.1%) |
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b22c056-b22f-4d60-8316-ece396d39c17/tool-results/ba92temit.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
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
[... 577 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b22c056-b22f-4d60-8316-ece396d39c17/tool-results/bg6j697r7.txt"
}
```

```
1	# Reproduction attempt for Kidder et al. (2025) on ds005648
2	
3	All 39 claims were tested on snapshot 1.0.3: **29 reproduced, 6 partially reproduced, 4 not reproduced, none blocked**. The entry passes its checks and a clean run, and the handover package is built. Nothing was committed.
4	
5	The numbers come from the raw EEG. My decoding time courses correlate with the authors' deposited ones at 0.87 to 1.00 per participant.
6	
7	## 1. Outcomes
8	
9	| Claim | Outcome |
10	|---|---|
11	| fig2-all-dimensions-decodable | reproduced |
12	| fig2-onset-similar | reproduced* |
13	| fig2-peak-latency | reproduced* (95, 122.5 and 112.5 ms) |
14	| fig2-second-peak | reproduced |
15	| fig2-decoding-offset | partial (at most 3 of 6 offsets within tolerance) |
16	| fig2a-aspect-stronger-in-silhouettes | reproduced (62.3% against 57.1%) |
17	| fig2a-aspect-difference-period | reproduced* (65 to 140 ms) |
18	| fig2bc-intact-stronger | reproduced* |
19	| fig2bc-difference-later-longer | reproduced* |
20	| fig2-searchlight-posterior | partial* |
[... 415 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/kidder-2025-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: kidder-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005648
6	  version: 1.0.3
7	  doi: 10.18112/openneuro.ds005648.v1.0.3
8	  relation: primary
9	paper: doi:10.1162/imag.a.1051
10	date: '2026-12-30'
11	entry: kidder-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1415 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/kidder-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Kidder, Quek & Grootswagers (2025), Imaging Neuroscience, tested on OpenNeuro ds005648.
2	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
3	# 2026-12-29, protocol as stated in docs/protocol.md.
4	#
5	# Text read: the article as served by PubMed Central (PMC12713111, open access JATS), main text, Methods
6	# and figure legends. The text cites no supplement and none was supplied. No PDF or figure image was
7	# supplied, so nothing here is read off a plot.
8	#
9	# Code read: github.com/alexiskidder/ObjectProcessing_RSVP at commit
10	# 604c30b8249a13bddffae14139707b0e05aa3057. It holds MATLAB scripts for preprocessing (step01), decoding
11	# (step02, step03), temporal generalization (step04, step05), Spearman correlation of neural and model
12	# RDMs (step06, step07) and the Bayes factors of the intact minus silhouette differences (step08 to
13	# step10), with the R wrapper. It does not hold the sensor searchlight, the cross-decoding, the pairwise
14	# decoding that makes the neural RDMs, the linear model of Figure 5 (step10 names it, new_linearmodel.m),
15	# the pixel model, the Bayes factors against chance, or the stimulus list that gives each image its
16	# category, aspect ratio and animacy (masterlist_YodB.csv). Toolbox defaults were read in CoSMoMVPA
17	# (master branch, 2026-12-29).
18	#
19	# The dataset's data were not opened. Its archive title was read in the registry's target list, whose
20	# record also shows folder names, among them derivatives folders; nothing here rests on them.
[... 813 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c '^  assumed: true' attempts/kidder-2025-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and '005648' in v for v in o.values()) or any('005648' in k for k in o):
            print(p, json.dumps(o if len(json.dumps(o))<6000 else {k:(v if '005648' in k or len(json.dumps(v))<1500 else '...') for k,v in list(o.items()) if '005648' in k or len(o)<60},indent=1)[:6000]); return
        for k,v in o.items(): w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
grep -rl 005648 targets | head; cat summaries/README.md; for f in abramson-2023-01 adams-2017-01 aksenov-2026-01 alasfour-2024-01 allen-2026-01; do cat summaries/$f.md; echo; done; ls transcripts/kidder-2025; git status --short | head
```

```
28
targets/openneuro.json
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delt
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/kidder-2025; cat questions/kidder-2025.yaml; git log -5 --format='%h %s'; awk 'length>80' docs/pilot-notes/abramson-2023-01.md | wc -l
```

```
README.md
entry.yaml
objspace.py
reproduce_kidder_2025.ipynb
requirements.in
requirements.lock.txt
# Questions from attempt kidder-2025-01 (author revision after verifier round 2, 2026-12-30) about the
# claims file claims/kidder-2025.yaml. Asked under docs/protocol.md, "Hand over for verification", on a
# point the verifier reported. The attempt applied the criteria as written.
dataset: openneuro:ds005648
paper: doi:10.1162/imag.a.1051
questions:
- claim: fig4-below-chance-at-offset
  asked: 2026-12-30
  question: The opening comment of the claims file describes the stimuli as "200 ms per image without a
    gap (5 Hz)". The paper gives a rate of 5 Hz (200 ms/image) in a continuous stream and does not say
    that there was no gap. Should "without a gap" be taken out, and should the comment and the criteria
    that turn times after stimulus offset into times after onset by adding 200 ms say that this rests on
    the paper's dating of the offset?
  passage: Methods, paragraph on the stimulus stream, "Stimuli were presented at a rate of 5 Hz (200
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v.endswith('ds005648') for v in o.values()):
            print(p, json.dumps(o,indent=1)[:5000]); return
        for k,v in o.items():
            if 'ds005648' in k: print(p,k,json.dumps(v,indent=1)[:5000])
            else: w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
grep -c catalystneuro targets/openneuro.json; grep -c ds005648 targets/dandisets.json
```

```
/targets/42 {
 "id": "ds005648",
 "name": "Mapping object space dimensions: new insights from temporal dynamics",
 "url": "https://openneuro.org/datasets/ds005648/versions/1.0.3",
 "doi": "10.18112/openneuro.ds005648.v1.0.3",
 "published_version": "1.0.3",
 "git_commit": "67f01a648e2fca320416514e1454134a4096e8e2",
 "versions": 4,
 "latest": true,
 "published": "2026-03-30",
 "license": "CC0",
 "bids_version": "1.10.0",
 "modalities": [
  "eeg"
 ],
 "subjects": 21,
 "sessions": [],
 "tasks": [
  "task-targets"
 ],
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import textwrap,re
P=["""Twenty-one claims reproduced on the dataset, four partially and two not reproduced; the 12 claims on Figure 5, which also need the stimulus images from OSF (`with_inputs`), are counted apart, with six reproduced, four partially and two not reproduced, and none is blocked. 28 of the 39 outcomes rest on an assumption, mostly on which Bayes factor counts as evidence, how onsets, ends and peaks are read, cut-offs set by the registry and, for Figure 5, the set-up of the linear model. The first verification round agreed with 37 of the 39 outcomes and gave `fig5-aspect-first` and `fig5a-category-best-intact` as partially reproduced where the record had reproduced; the author took both. The second round agreed with all 39, the first of these two weakly, and nothing was proposed after it, so there was no third round. It pins version 1.0.3. The paper, Kidder, Quek and Grootswagers, "Mapping object space dimensions: New insights from temporal dynamics" (Imaging Neuroscience, doi:10.1162/imag.a.1051), records 64-channel EEG from 20 participants who see 52 images of bodies, faces, manmade and natural objects, intact and as silhouettes, at 5 Hz, and reports that aspect ratio, category and animacy can all be decoded, that aspect ratio peaks first and is stronger and more stable in silhouettes, and that category and animacy are stronger and more stable in intact images. The claims were written from the full text and the authors' code (commit 604c30b), without the figure images; the code lacks the searchlight, the cross-decoding, the pixel model and the linear model of Figure 5. Every claim could be tested, those on Figure 5 on the assumption that the OSF images are the ones shown and that the silhouettes are their masks. The numbers come from the raw EEG, and the decoding time courses correlate with the authors' deposited ones at 0.87 to 1.00 per participant. Aspect ratio peaks at 95 ms, with 62.3% accuracy for silhouettes and 57.1% for intact images, animacy reaches 60.8% and 55.8% and category 35.1% and 31.4% (intact, silhouettes), and both cross-decoding directions reproduce. `fig2-decoding-offset` is partial, with at most three of six offsets within tolerance under any reading, and `fig2-searchlight-posterior` partly because its measure is at its ceiling in three of six maps. The two Figure 4 claims that are not reproduced miss the registry's 10% cut-off for almost no generalization, with 13.5% of cells for intact aspect ratio and 15.3% and 20.0% for animacy and category in silhouettes; the authors' deposited accuracies miss it too (12.8%, and 16.4 and 20.6%), so this is not a disagreement with their data. In Figure 5 category leads for intact images and aspect ratio for silhouettes by the mean beta in all 32 listed readings, but the order and times of the best models hold only in part. `fig5-aspect-first` is partial in 2 of 8 adopted readings, both with the deposited coding of the median images, which the criterion does not list; with the coding it lists the outcome would be not reproduced. `fig5b-category-absent-silhouette` is not reproduced, with evidence at 45 to 50% of the time points, and `fig5b-pixel-silhouette` fails under every reading, on silhouettes rebuilt from the intact images. Without the mean reference, which is in the code but not in the Methods, `fig4-below-chance-at-offset` would be reproduced and `fig3b-animacy-silhouette-time-course` partial. Round 1 found that the full matches of the two changed claims rest on readings the deposited files contradict, that the searchlight did not use the biosemi64 layout, that the image format was untested and that the 10% cut-offs needed explaining; in reply the deposited files were checked for all 20 participants, Figure 5 was judged on the 8 readings they support, and the searchlight was rerun with the layout, which changed no outcome. Round 2 found statements the outputs did not support, among them that category evidence in silhouettes with three classes falls mainly after 200 ms, where it is about half, which were corrected. One question went to a reader in `questions/kidder-2025.yaml`, on the claims file's words that the images followed each other without a gap. The notebook ran in 37 minutes with four processes at first and 47 at the end. The first full run failed on a variable used before it was defined and the second printed a stray `nan`, both fixed.""",
"""The images were on for 100 ms, not the 200 ms per image that the paper describes (major): the logged duration is 0.100 s and the triggers put image offset 100.1 ms after onset in all 20 recordings, with 200.2 ms from one onset to the next, so the offset at 200 ms from which the paper dates effects is the onset of the next image. The deposited category model matrix has three classes, 13 bodies, 13 faces and all 26 inanimate objects, where the paper describes four categories, and nothing in the dataset says so (major). With it category has evidence in silhouettes at 12 to 23% of the time points, closer to the near absence the paper reports, so Figure 5 may have been made with three classes, though its other times do not improve. 15 of the 34 preprocessed epoch files in `derivatives/cosmomvpa` are cut off and cannot be opened, among them 6 of the 20 with the paper's epoch length, and nine temporary files lie beside them (major). The stimulus images, their silhouettes, the pixel model matrix, the betas that include the pixel model and the searchlight and cross-decoding results are not in the dataset (major); the intact images are on OSF as PNG files, where the events files name JPG files, and the silhouettes are not public. The other findings on the data are minor. The `duration` column of the events files holds 204 for every event, which is samples and not seconds, and `onset` marks the end of the trigger pulse, 8.8 ms after its start. The recording of sub-03 is a stub of 1.2 MB with no events file, and nothing is deposited for sub-17. `participants.tsv` gives sub-08 an age of 62 and marks it removed, but it has complete data and is among the 20 with results, and an age of 28 would give the paper's mean and SD exactly (23.65 and 4.04); the table has 11 women among the 20, and the paper 13. No table states which images are stubby, spiky or of median aspect ratio, which can be recovered only from a model matrix without a description. In the deposited results, the Bayes factors of temporal generalization are one-sided where the Methods describe a two-tailed range, and the script `linearModel_aspcat.m` fits each model by itself, while a later set of betas is from a joint model. The Methods say that no additional preprocessing was done, but the code re-references to the mean of the 64 channels, and the deposited accuracies are closest to data with that reference and without the code's filters in 19 of 20 participants. The Jaccard distance on the intact images does not measure pixel overlap, as the Methods say, but the share of the picture that either object covers (r 0.99998). The questions put to the paper's authors are which category matrix was used for Figure 5, how the pixel model and the regression with it were set up, what counts as an onset, an offset, a period or a peak, and what almost no generalization means and to which stimulus type and dimension the sentence on almost no off-diagonal classification refers.""",
"""The author's points on the protocol: a claim counts as reproduced if any listed reading matches, which is lenient with 128 readings, and the number of matching readings was given; it is unclear when to set `assumed` for cut-offs set by the claims file, and it was set where readings disagree, where the paper judges by eye and where a cut-off decides the outcome; the entry check rejects `Image.open` even for stimulus images, which were decoded with `imagecodecs`; it does not say how to use authors' results held in the dataset, and they were used for labels, comparison and findings, never to decide an outcome; it has no rule for a deposited file that disagrees with the paper on a method, and the paper's four categories were kept with the deposited matrix as a variant; and any edit after a run, even to a print statement, forces a full rerun, so the notebook was first tried on cached results."""]
out="# kidder-2025, Kidder et al. 2025\n\n"+"\n\n".join(textwrap.fill(p,80,break_on_hyphens=False,break_long_words=False) for p in P)+"\n"
open('docs/pilot-notes/kidder-2025-01.md','w').write(out)
S="""The paper's main decoding findings held up in this data: aspect ratio, category and animacy can all be read from EEG, aspect ratio peaks first, and it is decoded better from silhouettes, the other two better from intact images. Aspect ratio was also the least stable signal over time for intact images and the most stable for silhouettes. In the model comparison, category dominated for intact images and aspect ratio for silhouettes, but the reported order and timing of the best models held only in part. The near absence of category information in silhouettes did not reproduce, probably because the authors' deposited category model has three classes, not the four the paper describes. Pixel model timings for silhouettes, which had to be rebuilt, did not reproduce either."""
open('summaries/kidder-2025-01.md','w').write(S+"\n")
print(len(S.split()),[len(p.split()) for p in P]); t=out+S
print(re.findall(r'—|–|\brather\b|\*\*',t))
E
python $TMPDIR/w.py; wc -w docs/pilot-notes/{abramson,adams,agarwal,aimon,aksenov}-20*-01.md; git status --short docs summaries; tail -c 50 summaries/abramson-2023-01.md | xxd | tail -1; cat docs/pilot-notes/kidder-2025-01.md
```

```
127 [709, 527, 159]
[]
 1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1227 docs/pilot-notes/agarwal-2018-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 6325 total
?? docs/pilot-notes/kidder-2025-01.md
?? summaries/kidder-2025-01.md
00000030: 2e0a                                     ..
# kidder-2025, Kidder et al. 2025

Twenty-one claims reproduced on the dataset, four partially and two not
reproduced; the 12 claims on Figure 5, which also need the stimulus images from
OSF (`with_inputs`), are counted apart, with six reproduced, four partially and
two not reproduced, and none is blocked. 28 of the 39 outcomes rest on an
assumption, mostly on which Bayes factor counts as evidence, how onsets, ends
and peaks are read, cut-offs set by the registry and, for Figure 5, the set-up
of the linear model. The first verification round agreed with 37 of the 39
[... 103 more lines not kept]
```

**Agent**

The notes are drafted and the counts match the record. The summary is over 120 words, so I'm trimming it and fixing two ambiguous sentences in the notes.

**Agent calls Bash**

```bash
cd $PWD; python - <<'E'
import os
p=os.environ['TMPDIR']+'/w.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("and `fig2-searchlight-posterior` partly because its measure is at its ceiling in three of six maps","and so is `fig2-searchlight-posterior`, in part because its measure is already at its ceiling in three of six maps")
r("The Jaccard distance on the intact images does not measure pixel overlap, as the Methods say, but the share","The Methods say that the Jaccard distance identifies the pixel overlap between images, but for the intact images it equals the share")
r("can all be read from EEG, aspect ratio peaks first, and it is decoded better from silhouettes, the other two better from intact images","can all be decoded from EEG, aspect ratio peaks first and is stronger in silhouettes, and the other two are stronger in intact images")
r("Aspect ratio was also the least stable signal over time for intact images and the most stable for silhouettes.","Aspect ratio was also the least stable over time for intact images and the most stable for silhouettes.")
r("but the reported order and timing of the best models held only in part","but the reported timing held only in part")
r(" Pixel model timings for silhouettes, which had to be rebuilt, did not reproduce either."," Pixel model timings for silhouettes, rebuilt here, also failed.")
open(p,'w').write(s)
E
python $TMPDIR/w.py; git status --short docs summaries; cat summaries/kidder-2025-01.md; grep -n -A3 'searchlight-posterior`\|Jaccard' docs/pilot-notes/kidder-2025-01.md
```

```
115 [713, 530, 159]
[]
?? docs/pilot-notes/kidder-2025-01.md
?? summaries/kidder-2025-01.md
The paper's main decoding findings held up in this data: aspect ratio, category and animacy can all be decoded from EEG, aspect ratio peaks first and is stronger in silhouettes, and the other two are stronger in intact images. Aspect ratio was also the least stable over time for intact images and the most stable for silhouettes. In the model comparison, category dominated for intact images and aspect ratio for silhouettes, but the reported timing held only in part. The near absence of category information in silhouettes did not reproduce, probably because the authors' deposited category model has three classes, not the four the paper describes. Pixel model timings for silhouettes, rebuilt here, also failed.
32:`fig2-searchlight-posterior`, in part because its measure is already at its
33-ceiling in three of six maps. The two Figure 4 claims that are not reproduced
34-miss the registry's 10% cut-off for almost no generalization, with 13.5% of
35-cells for intact aspect ratio and 15.3% and 20.0% for animacy and category in
--
93:code's filters in 19 of 20 participants. The Methods say that the Jaccard
94-distance identifies the pixel overlap between images, but for the intact images
95-it equals the share of the picture that either object covers (r 0.99998). The
96-questions put to the paper's authors are which category matrix was used for
```

**Agent**

# kidder-2025, Kidder et al. 2025

Twenty-one claims reproduced on the dataset, four partially and two not reproduced; the 12 claims on Figure 5, which also need the stimulus images from OSF (`with_inputs`), are counted apart, with six reproduced, four partially and two not reproduced, and none is blocked. 28 of the 39 outcomes rest on an assumption, mostly on which Bayes factor counts as evidence, how onsets, ends and peaks are read, cut-offs set by the registry and, for Figure 5, the set-up of the linear model. The first verification round agreed with 37 of the 39 outcomes and gave `fig5-aspect-first` and `fig5a-category-best-intact` as partially reproduced where the record had reproduced; the author took both. The second round agreed with all 39, the first of these two weakly, and nothing was proposed after it, so there was no third round. It pins version 1.0.3. The paper, Kidder, Quek and Grootswagers, "Mapping object space dimensions: New insights from temporal dynamics" (Imaging Neuroscience, doi:10.1162/imag.a.1051), records 64-channel EEG from 20 participants who see 52 images of bodies, faces, manmade and natural objects, intact and as silhouettes, at 5 Hz, and reports that aspect ratio, category and animacy can all be decoded, that aspect ratio peaks first and is stronger and more stable in silhouettes, and that category and animacy are stronger and more stable in intact images. The claims were written from the full text and the authors' code (commit 604c30b), without the figure images; the code lacks the searchlight, the cross-decoding, the pixel model and the linear model of Figure 5. Every claim could be tested, those on Figure 5 on the assumption that the OSF images are the ones shown and that the silhouettes are their masks. The numbers come from the raw EEG, and the decoding time courses correlate with the authors' deposited ones at 0.87 to 1.00 per participant. Aspect ratio peaks at 95 ms, with 62.3% accuracy for silhouettes and 57.1% for intact images, animacy reaches 60.8% and 55.8% and category 35.1% and 31.4% (intact, silhouettes), and both cross-decoding directions reproduce. `fig2-decoding-offset` is partial, with at most three of six offsets within tolerance under any reading, and so is `fig2-searchlight-posterior`, in part because its measure is already at its ceiling in three of six maps. The two Figure 4 claims that are not reproduced miss the registry's 10% cut-off for almost no generalization, with 13.5% of cells for intact aspect ratio and 15.3% and 20.0% for animacy and category in silhouettes; the authors' deposited accuracies miss it too (12.8%, and 16.4 and 20.6%), so this is not a disagreement with their data. In Figure 5 category leads for intact images and aspect ratio for silhouettes by the mean beta in all 32 listed readings, but the order and times of the best models hold only in part. `fig5-aspect-first` is partial in 2 of 8 adopted readings, both with the deposited coding of the median images, which the criterion does not list; with the coding it lists the outcome would be not reproduced. `fig5b-category-absent-silhouette` is not reproduced, with evidence at 45 to 50% of the time points, and `fig5b-pixel-silhouette` fails under every reading, on silhouettes rebuilt from the intact images. Without the mean reference, which is in the code but not in the Methods, `fig4-below-chance-at-offset` would be reproduced and `fig3b-animacy-silhouette-time-course` partial. Round 1 found that the full matches of the two changed claims rest on readings the deposited files contradict, that the searchlight did not use the biosemi64 layout, that the image format was untested and that the 10% cut-offs needed explaining; in reply the deposited files were checked for all 20 participants, Figure 5 was judged on the 8 readings they support, and the searchlight was rerun with the layout, which changed no outcome. Round 2 found statements the outputs did not support, among them that category evidence in silhouettes with three classes falls mainly after 200 ms, where it is about half, which were corrected. One question went to a reader in `questions/kidder-2025.yaml`, on the claims file's words that the images followed each other without a gap. The notebook ran in 37 minutes with four processes at first and 47 at the end. The first full run failed on a variable used before it was defined and the second printed a stray `nan`, both fixed.

The images were on for 100 ms, not the 200 ms per image that the paper describes (major): the logged duration is 0.100 s and the triggers put image offset 100.1 ms after onset in all 20 recordings, with 200.2 ms from one onset to the next, so the offset at 200 ms from which the paper dates effects is the onset of the next image. The deposited category model matrix has three classes, 13 bodies, 13 faces and all 26 inanimate objects, where the paper describes four categories, and nothing in the dataset says so (major). With it category has evidence in silhouettes at 12 to 23% of the time points, closer to the near absence the paper reports, so Figure 5 may have been made with three classes, though its other times do not improve. 15 of the 34 preprocessed epoch files in `derivatives/cosmomvpa` are cut off and cannot be opened, among them 6 of the 20 with the paper's epoch length, and nine temporary files lie beside them (major). The stimulus images, their silhouettes, the pixel model matrix, the betas that include the pixel model and the searchlight and cross-decoding results are not in the dataset (major); the intact images are on OSF as PNG files, where the events files name JPG files, and the silhouettes are not public. The other findings on the data are minor. The `duration` column of the events files holds 204 for every event, which is samples and not seconds, and `onset` marks the end of the trigger pulse, 8.8 ms after its start. The recording of sub-03 is a stub of 1.2 MB with no events file, and nothing is deposited for sub-17. `participants.tsv` gives sub-08 an age of 62 and marks it removed, but it has complete data and is among the 20 with results, and an age of 28 would give the paper's mean and SD exactly (23.65 and 4.04); the table has 11 women among the 20, and the paper 13. No table states which images are stubby, spiky or of median aspect ratio, which can be recovered only from a model matrix without a description. In the deposited results, the Bayes factors of temporal generalization are one-sided where the Methods describe a two-tailed range, and the script `linearModel_aspcat.m` fits each model by itself, while a later set of betas is from a joint model. The Methods say that no additional preprocessing was done, but the code re-references to the mean of the 64 channels, and the deposited accuracies are closest to data with that reference and without the code's filters in 19 of 20 participants. The Methods say that the Jaccard distance identifies the pixel overlap between images, but for the intact images it equals the share of the picture that either object covers (r 0.99998). The questions put to the paper's authors are which category matrix was used for Figure 5, how the pixel model and the regression with it were set up, what counts as an onset, an offset, a period or a peak, and what almost no generalization means and to which stimulus type and dimension the sentence on almost no off-diagonal classification refers.

The author's points on the protocol: a claim counts as reproduced if any listed reading matches, which is lenient with 128 readings, and the number of matching readings was given; it is unclear when to set `assumed` for cut-offs set by the claims file, and it was set where readings disagree, where the paper judges by eye and where a cut-off decides the outcome; the entry check rejects `Image.open` even for stimulus images, which were decoded with `imagecodecs`; it does not say how to use authors' results held in the dataset, and they were used for labels, comparison and findings, never to decide an outcome; it has no rule for a deposited file that disagrees with the paper on a method, and the paper's four categories were kept with the deposited matrix as a variant; and any edit after a run, even to a print statement, forces a full rerun, so the notebook was first tried on cached results.

---

**Summary (`summaries/kidder-2025-01.md`)**

The paper's main decoding findings held up in this data: aspect ratio, category and animacy can all be decoded from EEG, aspect ratio peaks first and is stronger in silhouettes, and the other two are stronger in intact images. Aspect ratio was also the least stable over time for intact images and the most stable for silhouettes. In the model comparison, category dominated for intact images and aspect ratio for silhouettes, but the reported timing held only in part. The near absence of category information in silhouettes did not reproduce, probably because the authors' deposited category model has three classes, not the four the paper describes. Pixel model timings for silhouettes, rebuilt here, also failed.

---

I used two sources outside your list:
- **Dataset entry:** ds005648 is not in `targets/dandisets.json`. I took its entry, and the paper's title, from `targets/openneuro.json`. Its `catalystneuro` field is empty, so the notes have no conversion sentence.
- **Reader question:** I also opened `questions/kidder-2025.yaml` to confirm the question to a reader that the reports mention.

## End of run

14 turns, 1 minutes, $1.30 at API prices, result: success.
