# gregory-2021 · recorder · run 52723451179

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py gregory-2021; ls -la transcripts/gregory-2021 summaries | head -40; wc attempts/gregory-2021-01.yaml claims/gregory-2021.yaml transcripts/gregory-2021/*; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds003702' in v for v in x.values()): print(json.dumps(x,indent=1))
        else:
            for k,v in x.items():
                if 'ds003702' in k: print(k,json.dumps(v,indent=1))
                w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/gregory-2021.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/gregory-2021-01.yaml"
}
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8f4b2bf-2a27-48be-b329-a3f77c9cc0c0/tool-results/b7m7oova1.txt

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
1	schema_version: 3
2	id: gregory-2021-01
3	datasets:
4	- archive: openneuro
5	  id: ds003702
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds003702.v1.0.2
8	  relation: primary
9	paper: doi:10.1093/scan/nsab123
10	date: 2026-12-30
11	entry: gregory-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1089 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/gregory-2021/*report.md
```

```
<persisted-output>
Output too large (51.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8f4b2bf-2a27-48be-b329-a3f77c9cc0c0/tool-results/b6tvet5rd.txt

Preview (first 2KB):
# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
# flattened to text), with Methods and figure legends, and the supplement
# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
# checked against text extracted from the docx; they are not in the main text file. The
# preregistration the paper links (https://osf.io/s4rm9) was read as well.
#
# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
# read. Where a detail is called open below, it is open in the paper, supplement and
# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (35.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8f4b2bf-2a27-48be-b329-a3f77c9cc0c0/tool-results/bmlrz53uj.txt

Preview (first 2KB):
The attempt on Gregory et al. (2021) is finished: of 30 claims, 24 are reproduced, 4 partially reproduced, 2 not reproduced and none blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is built. I have not verified my own work, committed or pushed.

## 1. Outcomes

P values for the EEG claims come from the cluster permutation tests; printed values are in brackets.

| Claim | Outcome | Main result |
|---|---|---|
| `fig2a-location-*` (5 claims) | Reproduced | The authors' collated table gives the printed ANOVA values. |
| `fig2b-status-*` (3) | Reproduced | Validity F = 5.96, p = 0.018. |
| `supp-location-rt-no-effects`, `supp-status-rt-no-effects` | Partial | No effects, but means are 0.15 to 0.21 s above the printed ones. Medians match within 0.003 s. |
| `fig2c-exp2-better-valid`, `supp-exp2-no-cue-type-or-interaction` | Reproduced | F = 33.33, 2.612 and 2.666, as printed. |
| `table1-avatars-humanlike` | Reproduced | All six means match. |
| `fig3-encoding-theta-up-alpha-down` | Partial | Alpha falls, but anterior theta averages -0.03 and -0.06 dB. |
| `fig4a-cue-shift-theta-lower-social` | Reproduced | P = 0.021 (0.023) |
| `cue-shift-alpha-no-difference` | Reproduced | Smallest P = 0.083, or 0.073 with the other averaging |
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8f4b2bf-2a27-48be-b329-a3f77c9cc0c0/tool-results/b7m7oova1.txt"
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
[... 594 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8f4b2bf-2a27-48be-b329-a3f77c9cc0c0/tool-results/b6tvet5rd.txt"
}
```

```
1	# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
2	# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
7	# flattened to text), with Methods and figure legends, and the supplement
8	# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
9	# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
10	# checked against text extracted from the docx; they are not in the main text file. The
11	# preregistration the paper links (https://osf.io/s4rm9) was read as well.
12	#
13	# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
14	# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
15	# read. Where a detail is called open below, it is open in the paper, supplement and
16	# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
17	# them (protocol, Reader, step 2). The OSF project https://osf.io/s9xmu holds the Unity and
18	# PsychoPy experiments, example stimuli, ERP data and the Experiment 2 data; its file list
19	# and read-me files were read, and it lists no EEG analysis script.
20	#
[... 823 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8f4b2bf-2a27-48be-b329-a3f77c9cc0c0/tool-results/bmlrz53uj.txt"
}
```

```
1	The attempt on Gregory et al. (2021) is finished: of 30 claims, 24 are reproduced, 4 partially reproduced, 2 not reproduced and none blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is built. I have not verified my own work, committed or pushed.
2	
3	## 1. Outcomes
4	
5	P values for the EEG claims come from the cluster permutation tests; printed values are in brackets.
6	
7	| Claim | Outcome | Main result |
8	|---|---|---|
9	| `fig2a-location-*` (5 claims) | Reproduced | The authors' collated table gives the printed ANOVA values. |
10	| `fig2b-status-*` (3) | Reproduced | Validity F = 5.96, p = 0.018. |
11	| `supp-location-rt-no-effects`, `supp-status-rt-no-effects` | Partial | No effects, but means are 0.15 to 0.21 s above the printed ones. Medians match within 0.003 s. |
12	| `fig2c-exp2-better-valid`, `supp-exp2-no-cue-type-or-interaction` | Reproduced | F = 33.33, 2.612 and 2.666, as printed. |
13	| `table1-avatars-humanlike` | Reproduced | All six means match. |
14	| `fig3-encoding-theta-up-alpha-down` | Partial | Alpha falls, but anterior theta averages -0.03 and -0.06 dB. |
15	| `fig4a-cue-shift-theta-lower-social` | Reproduced | P = 0.021 (0.023) |
16	| `cue-shift-alpha-no-difference` | Reproduced | Smallest P = 0.083, or 0.073 with the other averaging |
17	| `eye-contact-no-difference` | Reproduced | Smallest P = 0.111, or 0.081 with the other averaging |
18	| `fig4b-encoding-theta-social-lower-valid` | Reproduced | P = 0.012 (0.012) |
19	| `fig4b-encoding-theta-nonsocial-higher-valid` | Reproduced, assumed | P = 0.043 (0.044) |
20	| `encoding-theta-topography` | Reproduced, assumed | The non-social cluster is posterior only; the social one is wider. |
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B8 -A25 'ds003702' targets/dandisets.json | head -80; ls targets; grep -rln ds003702 targets; cat summaries/README.md; for f in abramson-2023 adams-2017 aimon-2019 aksenov-2026 alasfour-2024; do echo "== $f"; cat summaries/$f-01.md; done; grep -n -i 'elsewhere\|apart' tools/readme_row.py; grep -l 'CatalystNeuro' docs/pilot-notes/*.md | head; git status --short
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
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), len(d))
if isinstance(d,dict):
    for k,v in list(d.items())[:6]: print(k, str(v)[:400])
else: print(json.dumps(d[0])[:800])
E
grep -n -i 'authors\b\|first author\|surname' transcripts/gregory-2021/claims.md | head -20
```

```
<class 'dict'> 5
schema_version 1
generated 2026-12-21T00:16:19+00:00
source https://api.dandiarchive.org/api
counts {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}
targets [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '1
396:#    threshold is given. Readings: (a) the authors' own cleaned data or lists of removed trials
1184:| Rejected trials and ICA components | authors' own cleaned data or lists; a new cleaning held against the printed averages |
1188:| EEG participants (47, inferred from the ERP tests) | the 47 the authors used; everyone with usable EEG |
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/gregory-2021-01.md <<'E'
# gregory-2021, Gregory et al. 2021

Twenty-one claims reproduced on the dataset, four partially and two not
reproduced; none is blocked. The three claims on data elsewhere, two on the
online Experiment 2 and one on the avatar ratings, both on OSF, are counted
apart and reproduced. Two outcomes rest on an assumption, that the P of a
cluster's own tail is held against 0.05:
`fig4b-encoding-theta-nonsocial-higher-valid` and `encoding-theta-topography`.
Both verification rounds agreed with all 30 outcomes and nothing was proposed
after the second, so there was no third round. It pins version 1.0.2. The paper,
Gregory and colleagues, "EEG alpha and theta signatures of socially and
non-socially cued working memory in virtual reality"
(doi:10.1093/scan/nsab123), has 49 participants remember items on a table after
a social avatar or a non-social stick cues the right side or the wrong one, and
reports that valid cues improve memory for an item's status with both cues, that
theta falls more for the social cue during the cue shift, and that at encoding
valid cues lower alpha with both cues but lower theta with the social cue and
raise it with the non-social one. The claims were written from the version of
record, the supplement and the preregistration, without the images of Figures 2
to 4 and without the analysis scripts, which sit inside the dataset; the author
read the scripts and followed them where the paper leaves a detail open. Every
claim could be tested, the EEG ones on the authors' cleaned epochs of 47
participants. The accuracy claims all reproduce, status being better on valid
trials (0.6848 against 0.664, F(1,48) = 5.96, p = 0.018), and the authors'
collated table gives the printed ANOVA values. Theta in the cue shift is lower
for the social cue (P = 0.0206, printed 0.023), in a cluster at 3.30 to 3.50 s
whose wavelets reach past the onset of the items at 3.5 s. At encoding the
social theta effect (P = 0.0122, printed 0.012) and both alpha effects (P =
0.0004 each) hold in every rerun without suspect trials or participants. The
non-social theta effect (P = 0.0432, printed 0.044) is fragile: with one
participant left out it is not below 0.05 in 13 of 47 cases, and the assumed
rule lets a cluster pass in 10.0% of 400 simulated data sets without an effect.
`fig3-encoding-theta-up-alpha-down` is partial because theta averaged over 3.5
to 4 s is above baseline at posterior electrodes and not at anterior ones (-0.03
and -0.06 dB), though it rises briefly near 3.75 s at both. The two reaction
time claims are partial because the criterion judges on means, which are 0.15 to
0.21 s above the printed values, where medians match within 0.003 s.
`supp-edan-absent` is partial for a large cue type effect the paper does not
report (F = 62.6 and 65.2), and `supp-adan-cue-type` and
`supp-adan-laterality-reversed` are not reproduced, as both effects are
significant in the opposite direction. With time zero at 2.5 s, 500 ms before
the cue shift, both take the printed direction, but the ADAN and EDAN
interactions become significant; this variant was chosen after comparison with
the paper and decides nothing. Round 1 asked for the cost of the one-tail rule
to be stated, held that the paper's ERP windows very probably fell 500 ms too
early, and asked for reruns without miscoded trials, cut-off blocks and noisy
trials, which showed that one absence rests on a single participant. Round 2
found that the EDAN note gave only the part of the 2.5 s variant that moves
toward the paper, that the record and the claims file disagreed on whether OSF
holds the ERP data, and that four other claims of absence had not been rerun; in
reply the notes were corrected, the OSF folder was shown to be empty and the
reruns were added, with no outcome changed. FieldTrip was not run, as it needs
MATLAB, so its cluster and wavelet routines were rewritten in Python and
compared with MNE-Python where the two can be compared. The author asked a
reader no questions. The author's work ran from 06:06 to about 07:03 UTC, and
the notebook ran in 281 s at first and 389 s at the end. All full runs passed; a
few commands failed on relative paths or missing arguments and were rerun.

The cleaned epochs (`data_ica.mat`) differ between valid and invalid trials
before the items appear at 3.5 s, when validity could not be known (major): at
3.3 to 3.5 s the left minus right frontal signal, signed toward the cued side,
is 0.23 uV on valid and 4.19 uV on invalid trials (p = 7e-07). In the raw
recordings of eight participants the two are alike until 3.5 s, and the scripts'
0.5 to 36 Hz filter, run forward and backward, creates the difference in all
eight, so analyses of the cue period in these epochs, such as ERPs or decoding,
are affected and the raw recordings are not. The other findings on the data are
minor. In seven participants the first main trial of the stick block has a wrong
condition code in the cleaned epochs, and in three of them (sub-20, sub-32,
sub-48) the validity is wrong too; the other 10,392 of 10,399 trials agree with
the behaviour. Three participants lack the last trials of one block, which the
README does not say: sub-02 has 84 of 112 stick trials, sub-07 has 64 of 112
avatar trials and sub-36 has 59 of 112 stick trials, the last because 53 were
rejected by eye. sub-08 and sub-47 have behaviour and no EEG, also unmentioned.
All 47 raw BrainVision headers name the original recording's data file, not the
file in the dataset, and there are no BIDS events files. The collated behaviour
table rounds most accuracies to two decimals without saying so, and the printed
ANOVA values come from it. PO5 and PO6 have no neighbours in
`code/neighbours.mat`, so no cluster can hold them, though the Figure 4 legend
lists both. The script of the ERP analysis is not deposited, and the OSF folder
"ADAN EDAN ERP Data" was empty when read on 2026-12-30. The deposited script
sets cfg.alpha = 0.025 where the paper gives 0.05, and tests 19 posterior
electrodes where the text names those of the Figure 4 legend. In the paper, the
absence of an interaction in theta over all electrodes rests on one participant,
as P is 0.119 with all 47 and 0.006 without sub-02, and four other results
reported as no difference each have a rerun with P below 0.05, down to 0.023 for
the alpha interaction without the three participants with cut-off blocks. The
Methods give 221 trials per participant on average after artefact removal, while
44 of 47 participants keep all 224 and the average comes from the three with
missing ends of blocks. Two printed statistics disagree with their own P values,
t(48) = 1.102 with P = 0.315 and F(1,48) = 0.142 with P = 0.798. Three questions
are put to the paper's authors: what event was time zero in the ERP analysis,
with a request to add the ERP data to the empty folder, whether the printed
cluster P values are those of one tail held against 0.05, and whether reaction
times were summarised by each participant's median.

The author's points on the protocol: the task says to start from `*_events.tsv`
and the dataset has none, so the `.vmrk` markers, `trialinfo` and the behaviour
tables were used; the reaction time criterion decides on means though the data
point to medians, and it was applied as written; the Methods use an alpha of
0.05 and the script 0.025, and the Methods were followed with the outcome marked
as assumed where it matters; the claims file, following the supplement, says the
ERP data are on OSF, where they were not found, so the cleaned epochs were used;
it does not say how to pin OSF inputs, and file id, version and SHA-256 were
recorded; it has no category for a failure that an undocumented setting may
explain, and "not reproduced" was kept with the variant in the notes; the Figure
3 criterion takes the mean over 3.5 to 4 s, which hides a short theta rise near
3.75 s, and it was applied with the rise described; it has no seed rule for
claims with several tests, and 0 to 3 was added to the claim's seed, one per
test; and it has no rule for an authors' file that conflicts with the paper's
figure, as with PO5 and PO6, so the file was kept for the main result and added
links were shown as a variant.
E
cat > summaries/gregory-2021-01.md <<'E'
The paper's main findings largely held up in this data: valid cues improved memory for item status with both the social avatar and the stick, theta power fell more for the avatar during the cue shift, and alpha at encoding fell more on valid trials with both cues. Valid cues also lowered encoding theta with the avatar and raised it with the stick, but the stick effect is fragile and depends on a lenient significance threshold. The general theta increase at encoding held only at posterior electrodes, as averaging over the window hides a brief rise. In the supplement, two event-related potential effects came out reversed, probably because the paper's analysis used a different time zero from the one described. Reaction times matched the printed values only as medians.
E
wc -w summaries/gregory-2021-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/gregory-2021-01.md summaries/gregory-2021-01.md; awk 'length>80' docs/pilot-notes/gregory-2021-01.md; git status --short docs summaries attempts claims entries
grep -n -i 'every rerun\|suspect' attempts/gregory-2021-01.yaml | head
```

```
129 summaries/gregory-2021-01.md
?? docs/pilot-notes/gregory-2021-01.md
?? summaries/gregory-2021-01.md
221:    the social and -0.82 dB for the non-social cue. The absence does not hold in every rerun. Without
241:    not hold in every rerun. P is 0.043 and 0.044 (pooled, mean) without trials over 50 uV s.d., 0.051
243:    participant it is 0.055 or more. For theta P is 0.107 or more in every rerun.
404:    is below the printed bound of 0.20. The absence does not hold in every rerun. P is 0.023 without the
422:    has a value at every time in the window. The absence does not hold in every rerun. For theta with
424:    any other single participant. For the other three tests it is 0.053 or more in every rerun.
645:    P 0.073 to 0.114) and not in every rerun. The smallest cluster P is 0.038 for alpha in the cue shift
775:    response: No change of outcome. The reruns without suspect trials and participants were added, and
811:    response: No change of outcome. The reruns without suspect trials and participants were added, and
817:    response: No change of outcome. The reruns without suspect trials and participants were added, and
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/gregory-2021-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""early, and asked for reruns without miscoded trials, cut-off blocks and noisy
trials, which showed that one absence rests on a single participant.""","""early, and noted that no run was shown with the miscoded trials corrected or
without the cut-off blocks and noisy trials; the reruns added in reply showed
that one absence rests on a single participant.""")
r("""the notebook ran in 281 s at first and 389 s at the end. All full runs passed; a
few commands failed on relative paths or missing arguments and were rerun.""","""the notebook ran in 281 s at the end of it and 389 s after round 2. All full
runs passed; a few commands failed on relative paths or missing arguments and
were rerun.""")
open(p,'w').write(s)
open('summaries/gregory-2021-01.md','w').write("""The paper's main findings largely held up in this data: valid cues improved memory for item status with both the social avatar and the stick, theta power fell more for the avatar during the cue shift, and alpha at encoding fell more on valid trials with both cues. Valid cues also lowered encoding theta with the avatar and raised it with the stick, but the stick effect is fragile and needs a lenient significance threshold. The general theta increase at encoding held only at posterior electrodes, as averaging over the window hides a brief rise. Two supplementary event-related potential effects came out reversed, probably because the paper used a different time zero from the one described. Reaction times matched only as medians.
""")
E
wc -w summaries/gregory-2021-01.md; awk 'length>80' docs/pilot-notes/gregory-2021-01.md; cat docs/pilot-notes/gregory-2021-01.md summaries/gregory-2021-01.md
```

```
122 summaries/gregory-2021-01.md
# gregory-2021, Gregory et al. 2021

Twenty-one claims reproduced on the dataset, four partially and two not
reproduced; none is blocked. The three claims on data elsewhere, two on the
online Experiment 2 and one on the avatar ratings, both on OSF, are counted
apart and reproduced. Two outcomes rest on an assumption, that the P of a
cluster's own tail is held against 0.05:
`fig4b-encoding-theta-nonsocial-higher-valid` and `encoding-theta-topography`.
Both verification rounds agreed with all 30 outcomes and nothing was proposed
after the second, so there was no third round. It pins version 1.0.2. The paper,
Gregory and colleagues, "EEG alpha and theta signatures of socially and
non-socially cued working memory in virtual reality"
(doi:10.1093/scan/nsab123), has 49 participants remember items on a table after
a social avatar or a non-social stick cues the right side or the wrong one, and
reports that valid cues improve memory for an item's status with both cues, that
theta falls more for the social cue during the cue shift, and that at encoding
valid cues lower alpha with both cues but lower theta with the social cue and
raise it with the non-social one. The claims were written from the version of
record, the supplement and the preregistration, without the images of Figures 2
[... 95 more lines not kept]
```

**Agent**

The notes are written. I'm trimming the summary, which is a few words over the limit, and rewrapping one uneven paragraph.

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/gregory-2021-01.md'
s=open(p).read()
P=s.split('\n\n')
P[1]=textwrap.fill(' '.join(P[1].split()),80,break_long_words=False,break_on_hyphens=False)
open(p,'w').write('\n\n'.join(P))
q='summaries/gregory-2021-01.md'
t=open(q).read()
for a,b in [("largely held up","mostly held up"),("theta power fell more for the avatar during the cue shift","theta fell more for the avatar during the cue shift"),("and alpha at encoding fell more on valid trials with both cues","and alpha at encoding fell more on valid trials with both"),(" from the one described"," from the one it describes"),("The general theta increase","The overall theta increase"),("as averaging over the window hides a brief rise","as averaging hides a brief rise")]:
    assert t.count(a)==1,a
    t=t.replace(a,b)
open(q,'w').write(t)
E
wc -w summaries/gregory-2021-01.md; cat summaries/gregory-2021-01.md; awk 'length>80' docs/pilot-notes/gregory-2021-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/gregory-2021-01.md summaries/gregory-2021-01.md; sed -n 1,62p docs/pilot-notes/gregory-2021-01.md; git status --short docs summaries attempts claims entries
```

```
118 summaries/gregory-2021-01.md
The paper's main findings mostly held up in this data: valid cues improved memory for item status with both the social avatar and the stick, theta fell more for the avatar during the cue shift, and alpha at encoding fell more on valid trials with both. Valid cues also lowered encoding theta with the avatar and raised it with the stick, but the stick effect is fragile and needs a lenient significance threshold. The overall theta increase at encoding held only at posterior electrodes, as averaging hides a brief rise. Two supplementary event-related potential effects came out reversed, probably because the paper used a different time zero from the one it describes. Reaction times matched only as medians.
# gregory-2021, Gregory et al. 2021

Twenty-one claims reproduced on the dataset, four partially and two not
reproduced; none is blocked. The three claims on data elsewhere, two on the
online Experiment 2 and one on the avatar ratings, both on OSF, are counted
apart and reproduced. Two outcomes rest on an assumption, that the P of a
cluster's own tail is held against 0.05:
`fig4b-encoding-theta-nonsocial-higher-valid` and `encoding-theta-topography`.
Both verification rounds agreed with all 30 outcomes and nothing was proposed
after the second, so there was no third round. It pins version 1.0.2. The paper,
Gregory and colleagues, "EEG alpha and theta signatures of socially and
non-socially cued working memory in virtual reality" (doi:10.1093/scan/nsab123),
has 49 participants remember items on a table after a social avatar or a
non-social stick cues the right side or the wrong one, and reports that valid
cues improve memory for an item's status with both cues, that theta falls more
for the social cue during the cue shift, and that at encoding valid cues lower
alpha with both cues but lower theta with the social cue and raise it with the
non-social one. The claims were written from the version of record, the
[... 46 more lines not kept]
```

**Agent**

# gregory-2021, Gregory et al. 2021

Twenty-one claims reproduced on the dataset, four partially and two not reproduced; none is blocked. The three claims on data elsewhere, two on the online Experiment 2 and one on the avatar ratings, both on OSF, are counted apart and reproduced. Two outcomes rest on an assumption, that the P of a cluster's own tail is held against 0.05: `fig4b-encoding-theta-nonsocial-higher-valid` and `encoding-theta-topography`. Both verification rounds agreed with all 30 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.2. The paper, Gregory and colleagues, "EEG alpha and theta signatures of socially and non-socially cued working memory in virtual reality" (doi:10.1093/scan/nsab123), has 49 participants remember items on a table after a social avatar or a non-social stick cues the right side or the wrong one, and reports that valid cues improve memory for an item's status with both cues, that theta falls more for the social cue during the cue shift, and that at encoding valid cues lower alpha with both cues but lower theta with the social cue and raise it with the non-social one. The claims were written from the version of record, the supplement and the preregistration, without the images of Figures 2 to 4 and without the analysis scripts, which sit inside the dataset; the author read the scripts and followed them where the paper leaves a detail open. Every claim could be tested, the EEG ones on the authors' cleaned epochs of 47 participants. The accuracy claims all reproduce, status being better on valid trials (0.6848 against 0.664, F(1,48) = 5.96, p = 0.018), and the authors' collated table gives the printed ANOVA values. Theta in the cue shift is lower for the social cue (P = 0.0206, printed 0.023), in a cluster at 3.30 to 3.50 s whose wavelets reach past the onset of the items at 3.5 s. At encoding the social theta effect (P = 0.0122, printed 0.012) and both alpha effects (P = 0.0004 each) hold in every rerun without suspect trials or participants. The non-social theta effect (P = 0.0432, printed 0.044) is fragile: with one participant left out it is not below 0.05 in 13 of 47 cases, and the assumed rule lets a cluster pass in 10.0% of 400 simulated data sets without an effect. `fig3-encoding-theta-up-alpha-down` is partial because theta averaged over 3.5 to 4 s is above baseline at posterior electrodes and not at anterior ones (-0.03 and -0.06 dB), though it rises briefly near 3.75 s at both. The two reaction time claims are partial because the criterion judges on means, which are 0.15 to 0.21 s above the printed values, where medians match within 0.003 s. `supp-edan-absent` is partial for a large cue type effect the paper does not report (F = 62.6 and 65.2), and `supp-adan-cue-type` and `supp-adan-laterality-reversed` are not reproduced, as both effects are significant in the opposite direction. With time zero at 2.5 s, 500 ms before the cue shift, both take the printed direction, but the ADAN and EDAN interactions become significant; this variant was chosen after comparison with the paper and decides nothing. Round 1 asked for the cost of the one-tail rule to be stated, held that the paper's ERP windows very probably fell 500 ms too early, and noted that no run was shown with the miscoded trials corrected or without the cut-off blocks and noisy trials; the reruns added in reply showed that one absence rests on a single participant. Round 2 found that the EDAN note gave only the part of the 2.5 s variant that moves toward the paper, that the record and the claims file disagreed on whether OSF holds the ERP data, and that four other claims of absence had not been rerun; in reply the notes were corrected, the OSF folder was shown to be empty and the reruns were added, with no outcome changed. FieldTrip was not run, as it needs MATLAB, so its cluster and wavelet routines were rewritten in Python and compared with MNE-Python where the two can be compared. The author asked a reader no questions. The author's work ran from 06:06 to about 07:03 UTC, and the notebook ran in 281 s at the end of it and 389 s after round 2. All full runs passed; a few commands failed on relative paths or missing arguments and were rerun.

The cleaned epochs (`data_ica.mat`) differ between valid and invalid trials before the items appear at 3.5 s, when validity could not be known (major): at 3.3 to 3.5 s the left minus right frontal signal, signed toward the cued side, is 0.23 uV on valid and 4.19 uV on invalid trials (p = 7e-07). In the raw recordings of eight participants the two are alike until 3.5 s, and the scripts' 0.5 to 36 Hz filter, run forward and backward, creates the difference in all eight, so analyses of the cue period in these epochs, such as ERPs or decoding, are affected and the raw recordings are not. The other findings on the data are minor. In seven participants the first main trial of the stick block has a wrong condition code in the cleaned epochs, and in three of them (sub-20, sub-32, sub-48) the validity is wrong too; the other 10,392 of 10,399 trials agree with the behaviour. Three participants lack the last trials of one block, which the README does not say: sub-02 has 84 of 112 stick trials, sub-07 has 64 of 112 avatar trials and sub-36 has 59 of 112 stick trials, the last because 53 were rejected by eye. sub-08 and sub-47 have behaviour and no EEG, also unmentioned. All 47 raw BrainVision headers name the original recording's data file, not the file in the dataset, and there are no BIDS events files. The collated behaviour table rounds most accuracies to two decimals without saying so, and the printed ANOVA values come from it. PO5 and PO6 have no neighbours in `code/neighbours.mat`, so no cluster can hold them, though the Figure 4 legend lists both. The script of the ERP analysis is not deposited, and the OSF folder "ADAN EDAN ERP Data" was empty when read on 2026-12-30. The deposited script sets cfg.alpha = 0.025 where the paper gives 0.05, and tests 19 posterior electrodes where the text names those of the Figure 4 legend. In the paper, the absence of an interaction in theta over all electrodes rests on one participant, as P is 0.119 with all 47 and 0.006 without sub-02, and four other results reported as no difference each have a rerun with P below 0.05, down to 0.023 for the alpha interaction without the three participants with cut-off blocks. The Methods give 221 trials per participant on average after artefact removal, while 44 of 47 participants keep all 224 and the average comes from the three with missing ends of blocks. Two printed statistics disagree with their own P values, t(48) = 1.102 with P = 0.315 and F(1,48) = 0.142 with P = 0.798. Three questions are put to the paper's authors: what event was time zero in the ERP analysis, with a request to add the ERP data to the empty folder, whether the printed cluster P values are those of one tail held against 0.05, and whether reaction times were summarised by each participant's median.

The author's points on the protocol: the task says to start from `*_events.tsv` and the dataset has none, so the `.vmrk` markers, `trialinfo` and the behaviour tables were used; the reaction time criterion decides on means though the data point to medians, and it was applied as written; the Methods use an alpha of 0.05 and the script 0.025, and the Methods were followed with the outcome marked as assumed where it matters; the claims file, following the supplement, says the ERP data are on OSF, where they were not found, so the cleaned epochs were used; it does not say how to pin OSF inputs, and file id, version and SHA-256 were recorded; it has no category for a failure that an undocumented setting may explain, and "not reproduced" was kept with the variant in the notes; the Figure 3 criterion takes the mean over 3.5 to 4 s, which hides a short theta rise near 3.75 s, and it was applied with the rise described; it has no seed rule for claims with several tests, and 0 to 3 was added to the claim's seed, one per test; and it has no rule for an authors' file that conflicts with the paper's figure, as with PO5 and PO6, so the file was kept for the main result and added links were shown as a variant.

---

The paper's main findings mostly held up in this data: valid cues improved memory for item status with both the social avatar and the stick, theta fell more for the avatar during the cue shift, and alpha at encoding fell more on valid trials with both. Valid cues also lowered encoding theta with the avatar and raised it with the stick, but the stick effect is fragile and needs a lenient significance threshold. The overall theta increase at encoding held only at posterior electrodes, as averaging hides a brief rise. Two supplementary event-related potential effects came out reversed, probably because the paper used a different time zero from the one it describes. Reaction times matched only as medians.

## End of run

13 turns, 1 minutes, $1.22 at API prices, result: success.
