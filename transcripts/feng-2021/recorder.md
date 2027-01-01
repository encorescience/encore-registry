# feng-2021 · recorder · run 53123676364

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | xargs tail -n +1; python tools/readme_row.py feng-2021; ls transcripts/feng-2021 summaries | head -50; wc -c transcripts/feng-2021/* attempts/feng-2021-01.yaml claims/feng-2021.yaml; grep -n -A25 -B5 'ds003764' targets/dandisets.json | cut -c1-1500
```

**Agent calls Bash**

```bash
cat claims/feng-2021.yaml; cat transcripts/feng-2021/author-report.md
```

**Agent calls Read**

```json
{
 "file_path": "attempts/feng-2021-01.yaml"
}
```

```
<persisted-output>
Output too large (37.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c16e478b-0f03-41e0-a64f-75fe94f3ea2a/tool-results/bfyv4chus.txt

Preview (first 2KB):
==> docs/pilot-notes/abramson-2023-01.md <==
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
[... 13 more lines not kept]
```

```
1	schema_version: 3
2	id: feng-2021-01
3	datasets:
4	- archive: openneuro
5	  id: ds003764
6	  version: "1.0.5"
7	  doi: 10.18112/openneuro.ds003764.v1.0.5
8	  relation: primary
9	paper: doi:10.1016/j.neuroimage.2021.118565
10	date: 2026-12-31
11	entry: feng-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1705 more lines not kept]
```

```
<persisted-output>
Output too large (64KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c16e478b-0f03-41e0-a64f-75fe94f3ea2a/tool-results/bc0p5jq6q.txt

Preview (first 2KB):
# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
# underlying the acquisition of distinct auditory category structures", NeuroImage,
# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
# those of the main figures.
#
# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c16e478b-0f03-41e0-a64f-75fe94f3ea2a/tool-results/bfyv4chus.txt",
 "allow_large": true
}
```

```
1	==> docs/pilot-notes/abramson-2023-01.md <==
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
[... 564 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c16e478b-0f03-41e0-a64f-75fe94f3ea2a/tool-results/bc0p5jq6q.txt",
 "allow_large": true
}
```

```
1	# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
2	# underlying the acquisition of distinct auditory category structures", NeuroImage,
3	# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-31, protocol as stated in docs/protocol.md.
7	#
8	# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
9	# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
10	# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
11	# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
12	# those of the main figures.
13	#
14	# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
15	# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
16	# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
17	# sound maps (S5) and the inverted-U variants (S6). The main findings, their statistics and the Methods
18	# are in the main text, so claims were written. The claims whose maps are only in the supplement
19	# (figs4a, figs4b, figs5a, figs5b, figs5cd) and brsa-increases-over-blocks rest on the sentences of the
20	# Results. The results of the inverted-U variants (Figure S6B) are not stated in the text and have no
[... 1138 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/feng-2021; cat transcripts/feng-2021/verifier-1-report.md | head -c 28000
```

```
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
verifier-3-report.md
verifier-3.md
**Round 1 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/feng-2021/verifier-2-report.md transcripts/feng-2021/verifier-3-report.md | head -c 29000; for f in $(ls -t summaries/*.md | head -4); do echo "== $f"; cat $f; done
```

```
**Round 2 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims. The attempt record has 39 outcomes: 18 reproduced, 11 partially reproduced, 10 not reproduced, 0 blocked. Cell numbers are 0-based indices in the current notebook.

## 1. Outcomes and assumptions

**I agree with all 39 stated outcomes.** The four I disputed in round 1 now match mine: `fig3b-feedback-group-by-block`, `fig4b-rsa-profiles`, `fig4c-ii-brain-behaviour` and `fig4c-rb-no-brain-behaviour`. I have a reservation about how two outcomes are justified.

- **`fig3b-feedback-group-by-block` (partially reproduced).**
  - The five-degree F test finds 3/9 regions, or at most 4/9. Under the region rule that alone is *not reproduced*. The line at the random-field extent finds 9/9, which is *reproduced*.
  - "Partial" comes from the permutation extent (5/9, cell 86), and the conclusion should say so.
  - The result is stable. The five seeds give extents of 183 to 296 voxels, which leave 8/9 to 5/9 regions, all partial.
- **`fig4c-ii-correlation-grows` (partially reproduced).**
  - The RB claim is judged on the one reading that supports the II claim. In that same reading r grows in both regions (0.125→0.472 and 0.303→0.411, cell 138), which would be *reproduced*.
  - "Partial" is a defensible, cautious choice because other readings disagree. The different rule must be stated.

**Assumptions.** Fifteen outcomes carry `assumed: true`. Each assumption is stated, and each is reasonable:

| Assumption | Outcomes | Support |
|---|---|---|
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/feng-2021/author-revise-*-report.md transcripts/feng-2021/claims-report.md transcripts/feng-2021/claims-check-report.md; grep -rlE '003764' targets | head; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
L=d if isinstance(d,list) else next((v for v in d.values() if isinstance(v,list)),d)
print(type(d),len(L))
for e in (L if isinstance(L,list) else L.items()):
    if '003764' in json.dumps(e): print(json.dumps(e)[:5000])
E
cat summaries/README.md; wc -w docs/pilot-notes/a*-0?.md | tail -12
```

```
The round 1 revision of `feng-2021-01` is finished. All 39 outcomes now match the verifier's: 18 reproduced, 11 partially reproduced and 10 not reproduced. The full run and the entry check both passed with 0 errors. A second full run gave the same numbers apart from timings, and nothing is committed.

**Outcomes changed**

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3b-feedback-group-by-block` | reproduced | partially reproduced | The five-degree F test finds 3 of 9 regions. The straight-line contrast finds all 9, but its weights were my assumption and 20% of null datasets pass it. |
| `fig4b-rsa-profiles` | reproduced | partially reproduced | In the left IFG the result depends on how the region's fit is computed. |
| `fig4c-ii-brain-behaviour` | not reproduced | partially reproduced | The criterion accepts any combination of readings, and one supports three of the four correlations. |
| `fig4c-rb-no-brain-behaviour` | reproduced | not reproduced | Under that same reading, RB learners also show a significant correlation (r = 0.429, p = 0.018). |

**Added**
- **Cluster correction:** null datasets made by permutation. They show that the group clusters for sound activation are not evidence of a group difference.
- **Regions:** voxel counts for every region hit, coverage of the deposited clusters, and whole-atlas regions for Figures 4B and 4C.
- **Readings not run before:** the 80-trial RDM, single blocks, and the ROI model with block as a number.
- **Other checks:** registration overlays and Dice values, separate intensity and movement outlier counts, and a comparison of the strategy models with the deposited fits.
- **New finding:** the paper's one-degree contrasts over blocks give false clusters in 20 to 27% of null datasets.

**Corrected**
- The "% signal" axis label now says arbitrary units.
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -l "OPENNEURO\|openneuro" targets/* ; grep -rn "critical\|counted apart" docs/protocol.md | head -10; git status --short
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
targets/contributors.yaml
targets/dandisets.json
targets/openneuro.json
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
d=json.load(open('targets/openneuro.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and '003764' in v for v in o.values()): print(p,{k:(str(v)[:200]) for k,v in o.items()})
        for k,v in o.items():
            if '003764' in k: print(p,k,str(v)[:800])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'[%d]'%i)
w(d)
print('catalystneuro' in json.dumps(d))
a=yaml.safe_load(open('attempts/feng-2021-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')],sum(1 for o in a['outcomes'] if o.get('assumed')))
for v in a['verifications']: print(len(v['results']),[r['claim'] for r in v['results'] if not r['agrees']])
E
ls entries/feng-2021; ls scripts
```

```
/targets[100] {'id': 'ds003764', 'name': 'Functional magnetic resonance imaging data for the neural dynamics underlying the acquisition of distinct auditory categories', 'url': 'https://openneuro.org/datasets/ds003764/versions/1.0.5', 'doi': '10.18112/openneuro.ds003764.v1.0.5', 'published_version': '1.0.5', 'git_commit': '4355c14361aa084965bcaf86217a18e1ca216e93', 'versions': '6', 'latest': 'True', 'published': '2023-02-15', 'license': 'CC0', 'bids_version': '1.6.0', 'modalities': "['mri']", 'subjects': '60', 'sessions': "['01']", 'tasks': "['categorization']", 'asset_count': '1457', 'size_gb': '18.5382', 'snapshot_size_gb': '14.6417', 'data_standards': "['BIDS', 'NIfTI']", 'validation': "{'errors': 360, 'warnings': 19562, 'codes': ['JSON_KEY_RECOMMENDED', 'REPETITION_TIME_AND_ACQUISITION_DURATION_MUTUALLY_EXCLUSIVE', 'SIDECAR_KEY_RECOMMENDED', 'TSV_COLUMN_TYPE_REDEFINED']}", 'events': '408', 'derivatives': "['Brain_maps', 'RDM', 'bound_modeling', 'stRSA_codes']", 'layout': "{'CHANGES': {'files': 1, 'size': 362}, 'Participant_info.xlsx': {'files': 1, 'size': 11123}, 'Participants_behav.xlsx': {'files': 1, 'size': 1354999}, 'README': {'files': 1, 'size': 1991}, 'T1w.nii': ", 'files': "[{'path': 'CHANGES', 'size': 362, 'id': 'cde5f365d8cdd2123e55d3d3f770becc98a8e79a', 'git_sha1': 'cde5f365d8cdd2123e55d3d3f770becc98a8e79a'}, {'path': 'README', 'size': 1991, 'id': '69178e0cbd107a85532", 'readme': 'True', 'species': "['Human']", 'approaches': '[]', 'keywords': '[]', 'papers': "[{'doi': '10.1016/j.neuroimage.2021.118565', 'title': 'Neural dynamics underlying the acquisition of distinct auditory category structures', 'relation': 'given', 'resource_type': 'JournalArticle', 'pr", 'catalystneuro': '[]'}
True
Counter({'reproduced': 19, 'not_reproduced': 10, 'partially_reproduced': 10}) ['fig3a-ii-learners-use-ii-strategies', 'fig3a-rb-learners-use-rb-strategies', 'fig3a-strategy-group-difference', 'figs4a-feedback-activation', 'fig3b-feedback-group-by-block', 'fig3c-roi-main-
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/feng-2021-01.md <<'E'
# feng-2021, Feng et al. 2021

Nineteen claims reproduced on the dataset, ten partially and ten not
reproduced; none is blocked. Fifteen outcomes rest on an assumption, among them
the form of the strategy models, the mixed model for the ROI tests, the contrast
weights of Figure 3B and the regions of Figures 4B and 4C. The first
verification round agreed with 35 of the 39 outcomes and gave
`fig3b-feedback-group-by-block` and `fig4b-rsa-profiles` as partially reproduced
where the record had reproduced, `fig4c-ii-brain-behaviour` as partially
reproduced where it had not reproduced, and `fig4c-rb-no-brain-behaviour` as not
reproduced where it had reproduced; the author took all four. The second round
agreed with all 39; after it the author proposed `fig4c-ii-correlation-grows` as
reproduced in place of partially, and a third round reviewed that one claim and
agreed. It pins version 1.0.5. The paper, Feng, Gan, Yi, Ell, Roark, Wang, Wong
and Chandrasekaran, "Neural dynamics underlying the acquisition of distinct
auditory category structures" (NeuroImage,
doi:10.1016/j.neuroimage.2021.118565), scans 60 adults while they learn
information-integration (II) or rule-based (RB) sound categories over six
blocks, 30 per group, and reports that feedback activation of a corticostriatal
network changes differently in the two groups and that the neural representation
of the perceptual distances between sounds, measured by searchlight RSA, emerges
in the left STG and left IFG in II learners and fades there in RB learners. The
claims were written from the author manuscript, without figure images and without
the supplement (Figures S1 to S6), which was not served. Every claim could be
tested from the raw images and events, but with the entry's own code in place of
SPM12, and the group tests use the 30,111 of 68,870 voxels where all 60
participants have data, which leaves out much of the putamen, pallidum and
superior parietal cortex. Accuracy gives the paper's means and F values (0.314
to 0.460 in II and 0.282 to 0.450 in RB learners, block effect F(5,348) = 26.64)
when trials without a response count as wrong. Response time does not rise over
blocks (1278 to 1238 ms, p = 0.147). The strategies go the paper's way with
smaller effects: II learners use II strategies in 86 of 180 blocks and RB
learners RB strategies in 84, with chi-squares of 20.9 and 14.9 against 25.733
and 70.533, and on log frequencies RB strategies are the most frequent in II
learners too. Feedback activates the regions the paper names, and correct
feedback the striatum more than incorrect. The group-by-block interaction of
Figure 3B is partial by the permutation extent, which leaves five of nine
regions; the F test with five degrees of freedom finds three and a line over the
blocks all nine. In the ROIs the block effect holds in the STG only and the
interaction in the IPL, PreCG and putamen, and a model with group and block
cells only would change three ROI outcomes. In the RSA maps the stronger fit in
II learners in the left PreCG and left IPL reproduces, also with a t-test on
participants' means (p = 0.023), while the block effect, the interaction, the
slope difference and the II and RB patterns of Figures 5A and 6 do not survive
correction; inside the complete mask only 2% of the voxels of the deposited
Figure 5A map pass p 0.005. The absence of other patterns in II learners
reproduces but says little, as the increasing one is not found either. In the
deposited interaction clusters, which were chosen on the same participants,
three of four correlations with accuracy are significant in II learners (r =
0.377 to 0.473), and one is in RB learners too (left IFG, blocks 3-4, r =
0.429, p = 0.018). That the II correlation grows is a match of direction only:
the bootstrap interval of the change includes 0 in both regions, and r grows in
both in 31 of 48 readings. `sound-activation-no-group-difference` fails because
the criterion names the paper's ANOVA, which finds nine group clusters; with
group labels permuted every null dataset has one, and the t-test finds none, so
the record does not read it as a group difference. Round 1 found that the ROI
model and the linear weights decide outcomes, that the group effect is tested on
the wrong error and that the regions of Figure 4 favour the claims; in reply
permutation checks, whole AAL2 regions, readings not run before, overlays and a
coverage section were added. Round 2 found 12 sentences the outputs did not
support and numbers left from an earlier run, which were corrected, and that the
wider mask fills missing participants with their group's mean, which is now
stated and was checked with only the participants who have data, with no outcome
changed. The author asked a reader no questions. The author's final run took 46
minutes, 35 of them imaging, and the reruns of the second and third revisions 21
and 16 minutes. ANTs was too slow for 60 participants, so the registration was
written by hand, and a first coregistration was wrong and was fixed before any
group analysis. The last rerun differs from the one before in late digits though
no code changed, likely because the compiled code depends on the processor,
which could not be confirmed.

The findings on the data are all minor. `stim.RT` and `stim.ACC` are 0 for the
693 trials without a response, and the sidecar explains only the 0 of
`stim.RESP`; averaged as they stand they lower the mean response time, most in
the first block, which has 237 of them. Every event has a duration of 0 in all
360 events files, where the paper gives 0.5 s and 0.75 s. The image headers give
a slice spacing of 3.5 mm, where the paper's 3.5 mm slices with a 1.1 mm gap make
4.6 mm; a fit to the T1 in six participants supports the headers, and no sidecar
gives the thickness or spacing. There is no `participants.tsv`; group, sex and
age are only in `sourcedata/Participant_info.xlsx`, and the group also in the
events files. The folder `metadata/` holds the same 17 files as `derivatives/`,
with nothing to say which is meant. In the paper, the response times (1146 and
1200 ms in blocks 1 and 6) come out exactly when trials without a response are
averaged in as 0 ms, so the reported rise reflects fewer missed responses. The
deposited stRSA maps are thresholded at 60 or 80 voxels and described as
cluster-level FWER 0.05, where random-field theory asks for 234 to 341 voxels at
the smoothness found here and 23 to 79% of null datasets have a cluster of the
deposited extent in the tests of blocks, interaction and patterns; the
smoothness of the authors' own maps could differ. The factorial model tests the
group effect on an error that is not between participants, and the contrasts over
blocks with one degree of freedom pass a false cluster in 20 to 27% of null
datasets. The standard error printed as 0.391 for II against random strategies is
0.350 from the deposited counts. In the deposited code and derivatives, the
perceptual RDMs use raw modulation frequencies where the Methods say
log-transformed, and the paper's correlation of 0.97 between them matches raw
(0.965) and not log (0.997); the table of strategy fits gives the minimum
distance model five parameters where the Methods give six, and names both
unidimensional models for one dimension. The questions put to the paper's authors
are which correction and mask gave the extents of 60, 70 and 80 voxels, how
feedback after no response was modelled, which contrasts over the blocks Figures
3B and 4A show, which model and error term gave the ROI ANOVAs, which mask and
model gave the block effects within one group and the patterns of Figures 5 and
6, whether the fits of Figures 4B and 4C are one RDM per region or the mean of
the searchlight map, in which voxels, over which blocks accuracy is taken and
which coefficient is reported, and in which stimulus space, with which start
values and with which model forms the strategy models were fitted.

The author's points on the protocol: the OpenNeuro API lists files of other
directories for this snapshot, so the file list was taken from the git tag and
matched to the S3 versions by size and MD5; it does not say whether deposited
derivatives may settle open methods, and they were used for that, as references
and as the regions of Figures 4B and 4C, but never as an outcome; it is unclear
whether "under one combination of readings" also covers a partial outcome, and
one reading was used at first for all four ROI claims of Figure 4; the claims
file has no reading for F tests with one degree of freedom, which the deposited
maps show, and both were run; a claim of absence is judged on the paper's test
even when its error term is wrong, which was followed with the cleaner test
shown; there is no rule for replacing SPM12, which needs MATLAB, so equivalents
were written and the normalization recorded as a substitution; any text edit in
an entry forces a full rerun; and the example entry uses bold labels, which the
author's brief forbids, and the brief was followed.
E
cat > summaries/feng-2021-01.md <<'E'
The behavioural findings mostly held up in this data, the feedback findings held in part, and most findings on how neural representations change with training did not reproduce. Accuracy rose similarly in both groups, and each group favoured the strategy suited to its categories, though less strongly than reported. Feedback activation in frontoparietal and striatal regions diverged between rule-based and information-integration learners, but not in every region named. Information-integration learners represented the sounds more robustly in left precentral and parietal cortex, but the opposite changes in left temporal and frontal cortex did not survive correction, likely because the deposited maps use smaller clusters than correction requires here. Representations tracked accuracy in information-integration learners, but once in rule-based learners too.
E
wc -w docs/pilot-notes/feng-2021-01.md summaries/feng-2021-01.md
grep -nwi 'rather\|—\|–' docs/pilot-notes/feng-2021-01.md summaries/feng-2021-01.md; grep -n '—\|\*\*' docs/pilot-notes/feng-2021-01.md; awk 'length>81' docs/pilot-notes/feng-2021-01.md
git status --short docs summaries entries attempts claims
grep -n "chi-square\|14.9" entries/feng-2021/README.md | head
```

```
1547 docs/pilot-notes/feng-2021-01.md
 119 summaries/feng-2021-01.md
1666 total
?? docs/pilot-notes/feng-2021-01.md
?? summaries/feng-2021-01.md
```

**Agent**

The dataset has no entry in `targets/dandisets.json`. I read its entry in `targets/openneuro.json` instead, where the `catalystneuro` field is empty, so the notes have no conversion sentence. Both files are written, no other file is changed, and nothing is committed.

# feng-2021, Feng et al. 2021

Nineteen claims reproduced on the dataset, ten partially and ten not reproduced; none is blocked. Fifteen outcomes rest on an assumption, among them the form of the strategy models, the mixed model for the ROI tests, the contrast weights of Figure 3B and the regions of Figures 4B and 4C. The first verification round agreed with 35 of the 39 outcomes and gave `fig3b-feedback-group-by-block` and `fig4b-rsa-profiles` as partially reproduced where the record had reproduced, `fig4c-ii-brain-behaviour` as partially reproduced where it had not reproduced, and `fig4c-rb-no-brain-behaviour` as not reproduced where it had reproduced; the author took all four. The second round agreed with all 39; after it the author proposed `fig4c-ii-correlation-grows` as reproduced in place of partially, and a third round reviewed that one claim and agreed. It pins version 1.0.5. The paper, Feng, Gan, Yi, Ell, Roark, Wang, Wong and Chandrasekaran, "Neural dynamics underlying the acquisition of distinct auditory category structures" (NeuroImage, doi:10.1016/j.neuroimage.2021.118565), scans 60 adults while they learn information-integration (II) or rule-based (RB) sound categories over six blocks, 30 per group, and reports that feedback activation of a corticostriatal network changes differently in the two groups and that the neural representation of the perceptual distances between sounds, measured by searchlight RSA, emerges in the left STG and left IFG in II learners and fades there in RB learners. The claims were written from the author manuscript, without figure images and without the supplement (Figures S1 to S6), which was not served. Every claim could be tested from the raw images and events, but with the entry's own code in place of SPM12, and the group tests use the 30,111 of 68,870 voxels where all 60 participants have data, which leaves out much of the putamen, pallidum and superior parietal cortex. Accuracy gives the paper's means and F values (0.314 to 0.460 in II and 0.282 to 0.450 in RB learners, block effect F(5,348) = 26.64) when trials without a response count as wrong. Response time does not rise over blocks (1278 to 1238 ms, p = 0.147). The strategies go the paper's way with smaller effects: II learners use II strategies in 86 of 180 blocks and RB learners RB strategies in 84, with chi-squares of 20.9 and 14.9 against 25.733 and 70.533, and on log frequencies RB strategies are the most frequent in II learners too. Feedback activates the regions the paper names, and correct feedback the striatum more than incorrect. The group-by-block interaction of Figure 3B is partial by the permutation extent, which leaves five of nine regions; the F test with five degrees of freedom finds three and a line over the blocks all nine. In the ROIs the block effect holds in the STG only and the interaction in the IPL, PreCG and putamen, and a model with group and block cells only would change three ROI outcomes. In the RSA maps the stronger fit in II learners in the left PreCG and left IPL reproduces, also with a t-test on participants' means (p = 0.023), while the block effect, the interaction, the slope difference and the II and RB patterns of Figures 5A and 6 do not survive correction; inside the complete mask only 2% of the voxels of the deposited Figure 5A map pass p 0.005. The absence of other patterns in II learners reproduces but says little, as the increasing one is not found either. In the deposited interaction clusters, which were chosen on the same participants, three of four correlations with accuracy are significant in II learners (r = 0.377 to 0.473), and one is in RB learners too (left IFG, blocks 3-4, r = 0.429, p = 0.018). That the II correlation grows is a match of direction only: the bootstrap interval of the change includes 0 in both regions, and r grows in both in 31 of 48 readings. `sound-activation-no-group-difference` fails because the criterion names the paper's ANOVA, which finds nine group clusters; with group labels permuted every null dataset has one, and the t-test finds none, so the record does not read it as a group difference. Round 1 found that the ROI model and the linear weights decide outcomes, that the group effect is tested on the wrong error and that the regions of Figure 4 favour the claims; in reply permutation checks, whole AAL2 regions, readings not run before, overlays and a coverage section were added. Round 2 found 12 sentences the outputs did not support and numbers left from an earlier run, which were corrected, and that the wider mask fills missing participants with their group's mean, which is now stated and was checked with only the participants who have data, with no outcome changed. The author asked a reader no questions. The author's final run took 46 minutes, 35 of them imaging, and the reruns of the second and third revisions 21 and 16 minutes. ANTs was too slow for 60 participants, so the registration was written by hand, and a first coregistration was wrong and was fixed before any group analysis. The last rerun differs from the one before in late digits though no code changed, likely because the compiled code depends on the processor, which could not be confirmed.

The findings on the data are all minor. `stim.RT` and `stim.ACC` are 0 for the 693 trials without a response, and the sidecar explains only the 0 of `stim.RESP`; averaged as they stand they lower the mean response time, most in the first block, which has 237 of them. Every event has a duration of 0 in all 360 events files, where the paper gives 0.5 s and 0.75 s. The image headers give a slice spacing of 3.5 mm, where the paper's 3.5 mm slices with a 1.1 mm gap make 4.6 mm; a fit to the T1 in six participants supports the headers, and no sidecar gives the thickness or spacing. There is no `participants.tsv`; group, sex and age are only in `sourcedata/Participant_info.xlsx`, and the group also in the events files. The folder `metadata/` holds the same 17 files as `derivatives/`, with nothing to say which is meant. In the paper, the response times (1146 and 1200 ms in blocks 1 and 6) come out exactly when trials without a response are averaged in as 0 ms, so the reported rise reflects fewer missed responses. The deposited stRSA maps are thresholded at 60 or 80 voxels and described as cluster-level FWER 0.05, where random-field theory asks for 234 to 341 voxels at the smoothness found here and 23 to 79% of null datasets have a cluster of the deposited extent in the tests of blocks, interaction and patterns; the smoothness of the authors' own maps could differ. The factorial model tests the group effect on an error that is not between participants, and the contrasts over blocks with one degree of freedom pass a false cluster in 20 to 27% of null datasets. The standard error printed as 0.391 for II against random strategies is 0.350 from the deposited counts. In the deposited code and derivatives, the perceptual RDMs use raw modulation frequencies where the Methods say log-transformed, and the paper's correlation of 0.97 between them matches raw (0.965) and not log (0.997); the table of strategy fits gives the minimum distance model five parameters where the Methods give six, and names both unidimensional models for one dimension. The questions put to the paper's authors are which correction and mask gave the extents of 60, 70 and 80 voxels, how feedback after no response was modelled, which contrasts over the blocks Figures 3B and 4A show, which model and error term gave the ROI ANOVAs, which mask and model gave the block effects within one group and the patterns of Figures 5 and 6, whether the fits of Figures 4B and 4C are one RDM per region or the mean of the searchlight map, in which voxels, over which blocks accuracy is taken and which coefficient is reported, and in which stimulus space, with which start values and with which model forms the strategy models were fitted.

The author's points on the protocol: the OpenNeuro API lists files of other directories for this snapshot, so the file list was taken from the git tag and matched to the S3 versions by size and MD5; it does not say whether deposited derivatives may settle open methods, and they were used for that, as references and as the regions of Figures 4B and 4C, but never as an outcome; it is unclear whether "under one combination of readings" also covers a partial outcome, and one reading was used at first for all four ROI claims of Figure 4; the claims file has no reading for F tests with one degree of freedom, which the deposited maps show, and both were run; a claim of absence is judged on the paper's test even when its error term is wrong, which was followed with the cleaner test shown; there is no rule for replacing SPM12, which needs MATLAB, so equivalents were written and the normalization recorded as a substitution; any text edit in an entry forces a full rerun; and the example entry uses bold labels, which the author's brief forbids, and the brief was followed.

**Summary (`summaries/feng-2021-01.md`)**

The behavioural findings mostly held up in this data, the feedback findings held in part, and most findings on how neural representations change with training did not reproduce. Accuracy rose similarly in both groups, and each group favoured the strategy suited to its categories, though less strongly than reported. Feedback activation in frontoparietal and striatal regions diverged between rule-based and information-integration learners, but not in every region named. Information-integration learners represented the sounds more robustly in left precentral and parietal cortex, but the opposite changes in left temporal and frontal cortex did not survive correction, likely because the deposited maps use smaller clusters than correction requires here. Representations tracked accuracy in information-integration learners, but once in rule-based learners too.

## End of run

12 turns, 1 minutes, $1.33 at API prices, result: success.
