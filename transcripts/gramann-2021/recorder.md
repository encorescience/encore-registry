# gramann-2021 · recorder · run 53233033328

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; ls transcripts/gramann-2021 summaries | tail -n 40; python tools/readme_row.py gramann-2021
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/b25f8dbep.txt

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
cat attempts/gramann-2021-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds004460' in str(v) for v in o.values() if isinstance(v,str)): print(json.dumps(o,indent=1))
        else:
            for k,v in o.items():
                if 'ds004460' in k: print(k,json.dumps(v,indent=1))
                else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (127.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/bc5bddixn.txt

Preview (first 2KB):
schema_version: 3
id: gramann-2021-01
datasets:
- archive: openneuro
  id: ds004460
  version: 1.1.0
  doi: 10.18112/openneuro.ds004460.v1.1.0
  relation: primary
paper: doi:10.1038/s41598-021-97749-8
date: '2027-01-01'
entry: gramann-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/gramann-2021.yaml
```

**Agent calls Bash**

```bash
cd transcripts/gramann-2021 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (66.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/b7rj4ck48.txt

Preview (first 2KB):
# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
# quote checker needs its extracted text (pypdf was used) next to the main text.
#
# Code read. The paper links no code and has no code or data availability statement. Methods, Data
# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
# the paper names and not as its analysis scripts.
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/b5gjh6uid.txt

Preview (first 2KB):
=== author-report.md
The attempt is finished: of 43 claims, 14 are reproduced, 9 partially reproduced, 13 not reproduced and 7 blocked. The behaviour matches the paper closely. The EEG outcomes are much weaker evidence, because the authors' cleaned data and decomposition are not available. The entry passes its checks and its clean run, and the handover package is built. I have not committed or verified anything.

## 1. Outcomes

"(a)" means the outcome rests on an assumption. "(s)" means it changes between the five seeds.

| Claim | Outcome |
|---|---|
| fig1d-physr-smaller-error, -eccentricity-effect, -interaction, -error-by-eccentricity, -physr-135-only, -physr-45-90-same | reproduced |
| fig1d-joyr-increases | reproduced (a) |
| supp-relative-direction, supp-relative-joyr-larger | reproduced |
| supp-relative-eccentricity, supp-relative-interactions | reproduced (a) |
| supp-relative-flip-110 | partially reproduced |
| supp-reaction-time | reproduced |
| supp-reaction-time-no-direction | reproduced (a) |
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/b25f8dbep.txt"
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
[... 529 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/b5gjh6uid.txt"
}
```

```
1	=== author-report.md
2	The attempt is finished: of 43 claims, 14 are reproduced, 9 partially reproduced, 13 not reproduced and 7 blocked. The behaviour matches the paper closely. The EEG outcomes are much weaker evidence, because the authors' cleaned data and decomposition are not available. The entry passes its checks and its clean run, and the handover package is built. I have not committed or verified anything.
3	
4	## 1. Outcomes
5	
6	"(a)" means the outcome rests on an assumption. "(s)" means it changes between the five seeds.
7	
8	| Claim | Outcome |
9	|---|---|
10	| fig1d-physr-smaller-error, -eccentricity-effect, -interaction, -error-by-eccentricity, -physr-135-only, -physr-45-90-same | reproduced |
11	| fig1d-joyr-increases | reproduced (a) |
12	| supp-relative-direction, supp-relative-joyr-larger | reproduced |
13	| supp-relative-eccentricity, supp-relative-interactions | reproduced (a) |
14	| supp-relative-flip-110 | partially reproduced |
15	| supp-reaction-time | reproduced |
16	| supp-reaction-time-no-direction | reproduced (a) |
17	| supp-velocity-bins | not reproduced (durations match, none of the ten bin edges do) |
18	| supp-presence, supp-sickness-increase, supp-sickness-same | blocked, `data_missing` |
19	| fig1e-rsc-cluster | partially reproduced (a, s) |
20	| fig1e-parietal-occipital-clusters | not reproduced (a) |
[... 467 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/bc5bddixn.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: gramann-2021-01
3	datasets:
4	- archive: openneuro
5	  id: ds004460
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds004460.v1.1.0
8	  relation: primary
9	paper: doi:10.1038/s41598-021-97749-8
10	date: '2027-01-01'
11	entry: gramann-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1892 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7c4de917-cf94-4361-a97c-d9d607008fb0/tool-results/b7rj4ck48.txt",
 "allow_large": true
}
```

```
1	# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
2	# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
3	# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
8	# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
9	# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
10	# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
11	# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
12	# quote checker needs its extracted text (pypdf was used) next to the main text.
13	#
14	# Code read. The paper links no code and has no code or data availability statement. Methods, Data
15	# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
16	# the paper names and not as its analysis scripts.
17	#   BP  github.com/BeMoBIL/bemobil-pipeline, commit 4161fd5f (2024-12-11), the authors' toolbox. Its
18	#       misc/bemobil_detect_motion_startstops.m says it is the movement detector of this paper, and
19	#       misc/bemobil_load_time_frequency_data_of_cluster.m has this study's folder (Spot_Rotation) in
20	#       it. It also holds the repeated clustering. It is later than the paper and may differ from what
[... 1108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A25 'ds004460' targets/dandisets.json | head -60; ls targets; grep -rlE 'ds004460' targets | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));x=d if isinstance(d,list) else list(d.items());print(str(x[0])[:900]);print(str(x[-1])[:900])"; git status --short; ls summaries | tail -3; head -c 900 summaries/aimon-2019-01.md; echo; cat summaries/abramson-2023-01.md; grep -L 'converted by CatalystNeuro' $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); git log --oneline | wc -l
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
targets/openneuro.json
<class 'dict'> 5
('schema_version', 1)
('targets', [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}, {'dandiset': '000004', 'name': 'A NWB-based dataset and processing pipeline of human single-neuron activity during a declarative memory task', 'published_version': '0.220126.1852', 'asset_count': 87, '
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/gramann-2021-01.md <<'E'
# gramann-2021, Gramann et al. 2021

Sixteen claims reproduced on the dataset, eleven partially and thirteen not
reproduced; three are blocked for missing data. Twenty-nine outcomes rest on an
assumption, all 25 on EEG sources and four on behaviour, and ten are marked
seed sensitive. The first verification round agreed with 34 of the 43 outcomes;
seven outcomes changed after it, when the parietal and occipital clusters were
chosen anew, and the author kept three others against the verifier. The second
round agreed with 42 and judged `fig3-parietal-joyr` not reproduced where the
record has partially reproduced, which the author kept with the disagreement
recorded; nothing was proposed after it, so there was no third round. It pins
version 1.1.0. The paper, Gramann, Hohlefeld, Gehrke and Klug, "Human cortical
dynamics during full-body heading changes" (Scientific Reports 11:18186),
compares 19 participants who rotated with the whole body in virtual reality
(physR) or turned the view with a joystick (joyR), and reports smaller heading
errors after physical rotation, and source clusters in or near the
retrosplenial complex (RSC), parietal and occipital cortex whose activity
varies with rotation velocity, with wide-band synchronization in physR and
alpha desynchronization only in joyR. The claims were written from the version
of record, its supplement and Figures 1 to 3; the paper links no code, and two
toolboxes it relies on were read for method details. The behavioural claims
could be tested directly, except the three on the sickness and presence
questionnaires, which are blocked. The claims on EEG sources could be tested
only with a substitute for the authors' decomposition, as the dataset holds raw
EEG only: automatic rejection for the cleaning by hand and extended infomax for
AMICA. The mean absolute heading error is 8.87 degrees in physR and 18.90 in
joyR, smaller in physR in all 19 participants (F(1,18) = 30.41, against 33.78
in the paper), and all six means by eccentricity are within tolerance. Reaction
times are 0.479 and 1.134 s, against 0.48 and 1.12 s. Of the behavioural claims
tested, `supp-relative-flip-110` is partial, with two of four crossings within
11 degrees of 110, and `supp-velocity-bins` is not reproduced: the durations
match, but none of the ten bin edges is within tolerance. All ten would be if
the joyR velocity were multiplied by 1.5, as if its 60 Hz data had been taken
as 90 Hz, which the record calls a conjecture. The RSC cluster has 15
participants and lies 14.1 units from the paper's centroid, inside the limit of
17.2, but the parietal and occipital clusters used for the later claims are
24.8 and 35.7 units away, and no seed has both inside, so the claims on them
say little about the paper's sources. Amplitudes fall with velocity in all nine
bands in all three brain clusters and both conditions. The claims on
velocity-graded distances are weak evidence, as shuffled velocity bins often
give the same outcomes (18 of 40 draws for `fig2-physr-narrow-distance`). Most
Figure 3 claims fail for lack of detection with a test of low power. In RSC the
8 to 30 Hz difference between conditions has the paper's sign (-0.96 dB, joyR
minus physR) and misses FDR 0.01 (smallest corrected p 0.034), while at FDR
0.05 and with a cluster-based permutation test, which is not the paper's, it is
significant in all five seeds. `fig3-no-alpha-desync-physr` reproduces, but for
occipital cortex only as a lack of detection. Round 1 found that the parietal
and neck clusters were the same one in the main seed, that the rule for
blocking untestable claims ignored FDR, that the 10 degree categories had an
edge at odds with the paper's figure and that ICLabel cleaning was run under
one reading only; in reply each source got a cluster of its own, by a rule
revised when participant counts were known, and the other three were fixed.
The copy that verifier read had other clusters than the record, as clustering
changes with the rounding of the machine, and the processor instructions are
now fixed. Round 2 found that the random draw of permutations alone decides
`fig3-parietal-joyr`: of 200 draws 38% give partially reproduced and 62% not,
the exact test gives partially reproduced with no bin to spare, and all four
check seeds give not reproduced. It also found sentences the outputs did not
support, which were corrected. The check seeds use 1,000 clusterings where the
main seed uses 10,000, as five full searches would not fit the time limit, and
the ICA of sub-06 and sub-12 stopped before its tolerance; without these two
participants `supp-rsa-eye` and `fig3-parietal-occipital-difference` would not
be reproduced. The author asked a reader no questions. `behaviour.ipynb` ran in
55 s and `eeg.ipynb` in about 36 min at first, and in 102 s and 45 min at the
end. No run failed.

In `participants.tsv` the age, sex and handedness of sub-11 to sub-20 are an
exact repeat of those of sub-01 to sub-10, in versions 1.0.0 and 1.1.0
(critical): the file gives 12 women and a mean age of 26.00 (SD 3.89, 21 to
34), where the paper and the README give 11 women and 30.25 (SD 7.68, 20 to
46), so the rows of at least ten participants are not their own. The EEG
recordings are not repeated, and no claim depends on these columns. The answers
to the Simulator Sickness Questionnaire and the Igroup Presence Questionnaire
are not in the dataset, which blocks three claims of the supplement (major).
The other findings on the data are minor. Head tracking frames are missing in
physR, up to 27% of them (sub-16), and sub-06 has a gap of 26.3 s, so time has
to be taken from the latency column and not from the stated 90 Hz. The README
says the original recordings are in `/sourcedata`, which the snapshot does not
hold, and BIDSVersion is "n/a". The PhaseSpace body tracking of physR is absent
for sub-06, sub-13, sub-16, sub-19 and sub-20. The events of sub-01 and sub-02
do not log position and orientation at the markers, so the alignment of their
motion and EEG cannot be checked as in the other 18. The marker strings in
`events.tsv` are not documented. The HTCVive motion file of sub-06 in physR is
stored twice, once outside any session. Channels N29, N30 and N31 are typed EEG
in every recording and hold no signal. The motion `channels.tsv` files give
quaternion components in rad, where they are unitless, and the joyR position in
vm, which is not defined. In the paper, the supplement's text places the larger
signed error in joyR at anti-clockwise 45 and clockwise 135 degrees and its
Figure 1 at clockwise 45 and anti-clockwise 135; the data agree with the figure
(p = 0.0056 and 0.0019, against 0.24 and 0.54). The questions put to the
paper's authors are whether the cleaned EEG or the lists of rejected channels
and segments, the AMICA decomposition and the cluster memberships can be
shared; how the clusters other than RSC were picked, how the ICLabel threshold
of 0.7 was applied and whether the eye and neck clusters were cleaned too; how
the joyR velocity was computed for the bins; whether heading errors were taken
modulo 360 degrees, whether the 3 SD rule applied to absolute or signed errors
and how many comparisons each correction counted; and whether the fine
threshold of the movement detector was that of the Methods or of the toolbox.

The author's points on the protocol: it does not say what to do when one seed
of an expensive step takes minutes, and the check seeds were run with 1,000
clusterings; it does not say which seed applies to a random step upstream of
several claims, and the cluster claim's seed was used for the clustering and
each claim's own for its tests; it covers claims that depend on a blocked claim
but not on one that was not reproduced, and these were tested with a fallback
cluster rule; the claims file's rule of the nearest qualifying cluster can
select a different source, up to 47 units away in the first run; it does not
cover tests that cannot reach significance, for which a blocking rule was added
after the first full run and dropped after round 1; it does not say whether a
claim can be both seed sensitive and blocked; it asks about seeds only, though
a change at the level of rounding also moved the clusters; `measured` does not
fit several values for one expected value, and it was left out for
`supp-relative-flip-110`; the README is part of the run hash, so correcting one
word there forces a full rerun; and `entry.py` needs packages the default
Python lacks, so it was run through `uv run --with`.
E
cat > summaries/gramann-2021-01.md <<'E'
The paper's behavioural finding held up in this data: people reproduced a heading more accurately after turning their whole body than after turning the view with a joystick, with mean errors of 8.9 against 18.9 degrees. The brain findings held up only in part. Activity in retrosplenial, parietal and occipital sources fell with faster rotation, and alpha desynchronization was absent during physical rotation, as reported. The wide-band synchronization during physical rotation and the alpha desynchronization during joystick rotation did not reach significance, most likely because the authors' cleaned EEG and source decomposition are not in the dataset and an automatic substitute had to be used. Questionnaire results on sickness and presence could not be tested, as the answers are missing.
E
wc -w summaries/gramann-2021-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/gramann-2021-01.md summaries/gramann-2021-01.md; awk 'length>80' docs/pilot-notes/gramann-2021-01.md; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/gramann-2021-01.yaml'))
o=d['outcomes'];print(len(o),sum(bool(x.get('assumed')) for x in o),sum(bool(x.get('seed_sensitive')) for x in o))
for v in d['verifications']: print(sum(r['agrees'] for r in v['results']),len(v['results']))
E
git status --short docs summaries; python - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if 'ds004460' in [v for v in o.values() if isinstance(v,str)]: print(json.dumps(o)[:1500])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/openneuro.json')))
E
```

```
120 summaries/gramann-2021-01.md
43 29 10
34 43
42 43
?? docs/pilot-notes/gramann-2021-01.md
?? summaries/gramann-2021-01.md
{"id": "ds004460", "name": "EEG and motion capture data set for a full-body/joystick rotation task", "url": "https://openneuro.org/datasets/ds004460/versions/1.1.0", "doi": "10.18112/openneuro.ds004460.v1.1.0", "published_version": "1.1.0", "git_commit": "d35d0a4fe71cbe4aca9dec77dbb16e714bbb0d20", "versions": 2, "latest": true, "published": "2024-02-08", "license": "CC0", "bids_version": "n/a", "modalities": ["eeg"], "subjects": 20, "sessions": ["body", "joy"], "tasks": ["Rotation"], "asset_count": 599, "size_gb": 65.8813, "snapshot_size_gb": 63.4287, "data_standards": ["BIDS", "BrainVision"], "validation": {"errors": 0, "warnings": 2443, "codes": ["JSON_KEY_RECOMMENDED", "SIDECAR_KEY_RECOMMENDED", "UNKNOWN_BIDS_VERSION"]}, "events": 40, "derivatives": [], "layout": {"CHANGES": {"files": 1, "size": 119}, "README": {"files": 1, "size": 8924}, "channels.json": {"files": 45, "size": 13815}, "channels.tsv": {"files": 96, "size": 403266}, "coordsystem.json": {"files": 40, "size": 6080}, "dataset_description.json": {"files": 1, "size": 1335}, "eeg.eeg": {"files": 40, "size": 63345587200}, "eeg.json": {"files": 40, "size": 24795}, "eeg.vhdr": {"files": 40, "size": 202200}, "eeg.vmrk": {"files": 40, "size": 17380}, "electrodes.tsv": {"files": 40, "size": 169570}, "events.json": {"files": 1, "size": 424}, "events.tsv": {"files": 40, "size": 82334321}, "motion.json": {"files": 56, "size": 49166}, "motion.tsv": {"files": 56, "size": 2452496166}, "participants.json": {"files": 1, "size":
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/gramann-2021-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""seven outcomes changed after it, when the parietal and occipital clusters were
chosen anew, and the author kept three others against the verifier. The second
""","""seven outcomes changed after it, when the parietal and occipital clusters were
chosen anew, three of them to another outcome than the verifier's, and the
author kept three others against the verifier. The second
""")
r("revised when participant counts were known, and the other three were fixed.","revised when participant counts were known, the blocking rule was dropped, the\nedge was changed and two other ICLabel readings were run.")
r("end. No run failed.","end. The author reports no failed run.")
import textwrap
h,*ps=s.strip().split("\n\n")
s="\n\n".join([h]+[textwrap.fill(" ".join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in ps])+"\n"
open(p,'w').write(s)
open('summaries/gramann-2021-01.md','w').write("""The paper's behavioural finding held up in this data: people reproduced a heading more accurately after turning their whole body than after turning the view with a joystick, with mean errors of 8.9 against 18.9 degrees. The brain findings held up only in part. Activity in retrosplenial, parietal and occipital sources fell with faster rotation, and physical rotation showed no significant alpha desynchronization, as reported. The wide-band synchronization in physical rotation and the alpha desynchronization in joystick rotation were not significant, most likely because the test had little power and the authors' source decomposition, missing from the dataset, had to be replaced. Questionnaire results on sickness and presence could not be tested, as the answers are missing.
""")
E
wc -w summaries/gramann-2021-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/gramann-2021-01.md summaries/gramann-2021-01.md; cat docs/pilot-notes/gramann-2021-01.md; git status --short docs summaries
```

```
117 summaries/gramann-2021-01.md
# gramann-2021, Gramann et al. 2021

Sixteen claims reproduced on the dataset, eleven partially and thirteen not
reproduced; three are blocked for missing data. Twenty-nine outcomes rest on an
assumption, all 25 on EEG sources and four on behaviour, and ten are marked
seed sensitive. The first verification round agreed with 34 of the 43 outcomes;
seven outcomes changed after it, when the parietal and occipital clusters were
chosen anew, three of them to another outcome than the verifier's, and the
author kept three others against the verifier. The second round agreed with 42
and judged `fig3-parietal-joyr` not reproduced where the record has partially
reproduced, which the author kept with the disagreement recorded; nothing was
proposed after it, so there was no third round. It pins version 1.1.0. The
paper, Gramann, Hohlefeld, Gehrke and Klug, "Human cortical dynamics during
full-body heading changes" (Scientific Reports 11:18186), compares 19
participants who rotated with the whole body in virtual reality (physR) or
turned the view with a joystick (joyR), and reports smaller heading errors
after physical rotation, and source clusters in or near the retrosplenial
complex (RSC), parietal and occipital cortex whose activity varies with
rotation velocity, with wide-band synchronization in physR and alpha
[... 100 more lines not kept]
```

**Agent**

# gramann-2021, Gramann et al. 2021

Sixteen claims reproduced on the dataset, eleven partially and thirteen not reproduced; three are blocked for missing data. Twenty-nine outcomes rest on an assumption, all 25 on EEG sources and four on behaviour, and ten are marked seed sensitive. The first verification round agreed with 34 of the 43 outcomes; seven outcomes changed after it, when the parietal and occipital clusters were chosen anew, three of them to another outcome than the verifier's, and the author kept three others against the verifier. The second round agreed with 42 and judged `fig3-parietal-joyr` not reproduced where the record has partially reproduced, which the author kept with the disagreement recorded; nothing was proposed after it, so there was no third round. It pins version 1.1.0. The paper, Gramann, Hohlefeld, Gehrke and Klug, "Human cortical dynamics during full-body heading changes" (Scientific Reports 11:18186), compares 19 participants who rotated with the whole body in virtual reality (physR) or turned the view with a joystick (joyR), and reports smaller heading errors after physical rotation, and source clusters in or near the retrosplenial complex (RSC), parietal and occipital cortex whose activity varies with rotation velocity, with wide-band synchronization in physR and alpha desynchronization only in joyR. The claims were written from the version of record, its supplement and Figures 1 to 3; the paper links no code, and two toolboxes it relies on were read for method details. The behavioural claims could be tested directly, except the three on the sickness and presence questionnaires, which are blocked. The claims on EEG sources could be tested only with a substitute for the authors' decomposition, as the dataset holds raw EEG only: automatic rejection for the cleaning by hand and extended infomax for AMICA. The mean absolute heading error is 8.87 degrees in physR and 18.90 in joyR, smaller in physR in all 19 participants (F(1,18) = 30.41, against 33.78 in the paper), and all six means by eccentricity are within tolerance. Reaction times are 0.479 and 1.134 s, against 0.48 and 1.12 s. Of the behavioural claims tested, `supp-relative-flip-110` is partial, with two of four crossings within 11 degrees of 110, and `supp-velocity-bins` is not reproduced: the durations match, but none of the ten bin edges is within tolerance. All ten would be if the joyR velocity were multiplied by 1.5, as if its 60 Hz data had been taken as 90 Hz, which the record calls a conjecture. The RSC cluster has 15 participants and lies 14.1 units from the paper's centroid, inside the limit of 17.2, but the parietal and occipital clusters used for the later claims are 24.8 and 35.7 units away, and no seed has both inside, so the claims on them say little about the paper's sources. Amplitudes fall with velocity in all nine bands in all three brain clusters and both conditions. The claims on velocity-graded distances are weak evidence, as shuffled velocity bins often give the same outcomes (18 of 40 draws for `fig2-physr-narrow-distance`). Most Figure 3 claims fail for lack of detection with a test of low power. In RSC the 8 to 30 Hz difference between conditions has the paper's sign (-0.96 dB, joyR minus physR) and misses FDR 0.01 (smallest corrected p 0.034), while at FDR 0.05 and with a cluster-based permutation test, which is not the paper's, it is significant in all five seeds. `fig3-no-alpha-desync-physr` reproduces, but for occipital cortex only as a lack of detection. Round 1 found that the parietal and neck clusters were the same one in the main seed, that the rule for blocking untestable claims ignored FDR, that the 10 degree categories had an edge at odds with the paper's figure and that ICLabel cleaning was run under one reading only; in reply each source got a cluster of its own, by a rule revised when participant counts were known, the blocking rule was dropped, the edge was changed and two other ICLabel readings were run. The copy that verifier read had other clusters than the record, as clustering changes with the rounding of the machine, and the processor instructions are now fixed. Round 2 found that the random draw of permutations alone decides `fig3-parietal-joyr`: of 200 draws 38% give partially reproduced and 62% not, the exact test gives partially reproduced with no bin to spare, and all four check seeds give not reproduced. It also found sentences the outputs did not support, which were corrected. The check seeds use 1,000 clusterings where the main seed uses 10,000, as five full searches would not fit the time limit, and the ICA of sub-06 and sub-12 stopped before its tolerance; without these two participants `supp-rsa-eye` and `fig3-parietal-occipital-difference` would not be reproduced. The author asked a reader no questions. `behaviour.ipynb` ran in 55 s and `eeg.ipynb` in about 36 min at first, and in 102 s and 45 min at the end. The author reports no failed run.

In `participants.tsv` the age, sex and handedness of sub-11 to sub-20 are an exact repeat of those of sub-01 to sub-10, in versions 1.0.0 and 1.1.0 (critical): the file gives 12 women and a mean age of 26.00 (SD 3.89, 21 to 34), where the paper and the README give 11 women and 30.25 (SD 7.68, 20 to 46), so the rows of at least ten participants are not their own. The EEG recordings are not repeated, and no claim depends on these columns. The answers to the Simulator Sickness Questionnaire and the Igroup Presence Questionnaire are not in the dataset, which blocks three claims of the supplement (major). The other findings on the data are minor. Head tracking frames are missing in physR, up to 27% of them (sub-16), and sub-06 has a gap of 26.3 s, so time has to be taken from the latency column and not from the stated 90 Hz. The README says the original recordings are in `/sourcedata`, which the snapshot does not hold, and BIDSVersion is "n/a". The PhaseSpace body tracking of physR is absent for sub-06, sub-13, sub-16, sub-19 and sub-20. The events of sub-01 and sub-02 do not log position and orientation at the markers, so the alignment of their motion and EEG cannot be checked as in the other 18. The marker strings in `events.tsv` are not documented. The HTCVive motion file of sub-06 in physR is stored twice, once outside any session. Channels N29, N30 and N31 are typed EEG in every recording and hold no signal. The motion `channels.tsv` files give quaternion components in rad, where they are unitless, and the joyR position in vm, which is not defined. In the paper, the supplement's text places the larger signed error in joyR at anti-clockwise 45 and clockwise 135 degrees and its Figure 1 at clockwise 45 and anti-clockwise 135; the data agree with the figure (p = 0.0056 and 0.0019, against 0.24 and 0.54). The questions put to the paper's authors are whether the cleaned EEG or the lists of rejected channels and segments, the AMICA decomposition and the cluster memberships can be shared; how the clusters other than RSC were picked, how the ICLabel threshold of 0.7 was applied and whether the eye and neck clusters were cleaned too; how the joyR velocity was computed for the bins; whether heading errors were taken modulo 360 degrees, whether the 3 SD rule applied to absolute or signed errors and how many comparisons each correction counted; and whether the fine threshold of the movement detector was that of the Methods or of the toolbox.

The author's points on the protocol: it does not say what to do when one seed of an expensive step takes minutes, and the check seeds were run with 1,000 clusterings; it does not say which seed applies to a random step upstream of several claims, and the cluster claim's seed was used for the clustering and each claim's own for its tests; it covers claims that depend on a blocked claim but not on one that was not reproduced, and these were tested with a fallback cluster rule; the claims file's rule of the nearest qualifying cluster can select a different source, up to 47 units away in the first run; it does not cover tests that cannot reach significance, for which a blocking rule was added after the first full run and dropped after round 1; it does not say whether a claim can be both seed sensitive and blocked; it asks about seeds only, though a change at the level of rounding also moved the clusters; `measured` does not fit several values for one expected value, and it was left out for `supp-relative-flip-110`; the README is part of the run hash, so correcting one word there forces a full rerun; and `entry.py` needs packages the default Python lacks, so it was run through `uv run --with`.

---

The paper's behavioural finding held up in this data: people reproduced a heading more accurately after turning their whole body than after turning the view with a joystick, with mean errors of 8.9 against 18.9 degrees. The brain findings held up only in part. Activity in retrosplenial, parietal and occipital sources fell with faster rotation, and physical rotation showed no significant alpha desynchronization, as reported. The wide-band synchronization in physical rotation and the alpha desynchronization in joystick rotation were not significant, most likely because the test had little power and the authors' source decomposition, missing from the dataset, had to be replaced. Questionnaire results on sickness and presence could not be tested, as the answers are missing.

---

One thing to know about the sources: `targets/dandisets.json` has no entry for ds004460. The dataset is listed only in `targets/openneuro.json`, so the notes carry no sentence about a CatalystNeuro conversion.

## End of run

12 turns, 1 minutes, $1.45 at API prices, result: success.
