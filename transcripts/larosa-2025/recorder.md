# larosa-2025 · recorder · run 52095203899

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; ls summaries | tail -n 5; ls -la transcripts/larosa-2025; python tools/readme_row.py larosa-2025
```

```
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/b1covaoqu.txt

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
cat attempts/larosa-2025-01.yaml; grep -n -B12 -A25 "14647059" targets/dandisets.json
```

```
<persisted-output>
Output too large (63.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/bm0r0ql9a.txt

Preview (first 2KB):
schema_version: 3
id: larosa-2025-01
datasets:
- archive: zenodo
  id: '14647059'
  version: '14647059'
  doi: 10.5281/zenodo.14647059
  relation: primary
paper: doi:10.1016/j.bpsgos.2025.100455
date: 2026-12-27
entry: larosa-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/larosa-2025.yaml
```

```
<persisted-output>
Output too large (67.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/b0n1dq5ec.txt

Preview (first 2KB):
# Claims for Larosa et al. (2025), Biol Psychiatry Glob Open Sci, "Diminished Social Memory and
# Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress Susceptibility".
# Its data are in ZENODO:14647059 ("Raw miniscope and behavioral data for the publication").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read. The version of record as open access JATS in PubMed Central (PMC11925529), with
# Methods, Results, Discussion and legends (paper/10.1016-j.bpsgos.2025.100455.txt), and the
# supplement: mmc1.pdf (Figures S1 to S4, seen), mmc2.xlsx (Raw Data and Statistical Analyses,
# below "mmc2") and mmc3.xlsx (Key Resources Table). No PDF of the main text was supplied, so
# Figures 1 to 5 were not seen; their legends and mmc2 were read instead. The legends give only
# asterisks, so nearly all p-values below come from mmc2, where the quote checker cannot find
# them; each such entry is marked "mmc2" with its sheet. From mmc2 the reader read the column
# titles and the summary and test rows (mean, N, SEM, ANOVA, post hoc). Its per-animal values were
# not displayed; for Figure 5 only, scripts tested which arithmetic links the raw columns to the
# index columns and printed match counts (used in the fig5 claims). The checker (see checks) also
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/larosa-2025 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/bu0uqmqa9.txt

Preview (first 2KB):
=== author-report.md
The larosa-2025 attempt is finished through step 6. The entry passes its check, the final clean run passed in 557 s, and the handover package is built in `executed/larosa-2025/handover/`. I did not verify my own work, and nothing is committed or pushed.

The new files are `entries/larosa-2025/` and `attempts/larosa-2025-01.yaml`. The claims file is unchanged.

## 1. Outcomes

The claims file has 38 claims: 22 reproduced, 2 partially reproduced, 5 not reproduced and 9 blocked. "(A)" marks the 10 outcomes that rest on a stated assumption.

| Claim | Outcome |
|---|---|
| figs1b-susceptible-less-interaction | Partially reproduced (A) |
| figs1c-susceptible-more-corner | Partially reproduced (A) |
| figs1d-similar-defeat-experience | Blocked, data_missing |
| fig1c-resilient-smaller-distance | Reproduced |
| fig1c-resilient-smaller-angle | Reproduced |
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/b1covaoqu.txt"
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
[... 499 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/bm0r0ql9a.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: larosa-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '14647059'
6	  version: '14647059'
7	  doi: 10.5281/zenodo.14647059
8	  relation: primary
9	paper: doi:10.1016/j.bpsgos.2025.100455
10	date: 2026-12-27
11	entry: larosa-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1085 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/bu0uqmqa9.txt",
 "allow_large": true
}
```

```
1	=== author-report.md
2	The larosa-2025 attempt is finished through step 6. The entry passes its check, the final clean run passed in 557 s, and the handover package is built in `executed/larosa-2025/handover/`. I did not verify my own work, and nothing is committed or pushed.
3	
4	The new files are `entries/larosa-2025/` and `attempts/larosa-2025-01.yaml`. The claims file is unchanged.
5	
6	## 1. Outcomes
7	
8	The claims file has 38 claims: 22 reproduced, 2 partially reproduced, 5 not reproduced and 9 blocked. "(A)" marks the 10 outcomes that rest on a stated assumption.
9	
10	| Claim | Outcome |
11	|---|---|
12	| figs1b-susceptible-less-interaction | Partially reproduced (A) |
13	| figs1c-susceptible-more-corner | Partially reproduced (A) |
14	| figs1d-similar-defeat-experience | Blocked, data_missing |
15	| fig1c-resilient-smaller-distance | Reproduced |
16	| fig1c-resilient-smaller-angle | Reproduced |
17	| fig1d-sit-resilient-closer | Reproduced |
18	| fig1d-sit-stressed-angle-drops | Reproduced |
19	| fig1d-sit-session2-group-effects | Reproduced |
20	| fig2a-stressed-more-close-time | Reproduced |
[... 391 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea81a941-658b-450d-b3e5-ea05ef04bd4a/tool-results/b0n1dq5ec.txt",
 "allow_large": true
}
```

```
1	# Claims for Larosa et al. (2025), Biol Psychiatry Glob Open Sci, "Diminished Social Memory and
2	# Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress Susceptibility".
3	# Its data are in ZENODO:14647059 ("Raw miniscope and behavioral data for the publication").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read. The version of record as open access JATS in PubMed Central (PMC11925529), with
8	# Methods, Results, Discussion and legends (paper/10.1016-j.bpsgos.2025.100455.txt), and the
9	# supplement: mmc1.pdf (Figures S1 to S4, seen), mmc2.xlsx (Raw Data and Statistical Analyses,
10	# below "mmc2") and mmc3.xlsx (Key Resources Table). No PDF of the main text was supplied, so
11	# Figures 1 to 5 were not seen; their legends and mmc2 were read instead. The legends give only
12	# asterisks, so nearly all p-values below come from mmc2, where the quote checker cannot find
13	# them; each such entry is marked "mmc2" with its sheet. From mmc2 the reader read the column
14	# titles and the summary and test rows (mean, N, SEM, ANOVA, post hoc). Its per-animal values were
15	# not displayed; for Figure 5 only, scripts tested which arithmetic links the raw columns to the
16	# index columns and printed match counts (used in the fig5 claims). The checker (see checks) also
17	# ran the paper's tests on the summary rows and ratio columns of mmc2, to learn which form of each
18	# test the paper used and to find misplaced entries. The bioRxiv preprint
19	# (doi:10.1101/2024.08.06.606823) was not read. On the archive only the title and description of
20	# the dataset were read.
[... 1159 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('14647059' in str(v) for v in o.values() if isinstance(v,(str,int))) or '14647059' in o: print(json.dumps(o if len(str(o))<5000 else o.get('14647059'),indent=1))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -c "assumed: true" attempts/larosa-2025-01.yaml; for f in zynudheen-2026-01 zhuang-2025-01 zhu-2023-02 adams-2017-01; do echo "== $f"; cat summaries/$f.md; done; git status --short
```

```
11
== zynudheen-2026-01
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
== zhuang-2025-01
Most of the behavioural findings held up, the firing findings could not be tested, and one correlation did not reproduce. Pramipexole and A77636 shifted parkinsonian mice toward smaller immediate rewards, and the chemogenetic shift held, though the K rise with hM4Di inhibition did not. Pramipexole lowered A and AUC, but the rise in K was not significant. The link between A and residual DMS dopamine did not reproduce (r = 0.32 against 0.51), and only 24 of the paper's 28 mice could be matched. All 14 dMSN and iMSN firing findings are untestable because the dandiset has no sorted, optically labelled units.
== zhu-2023-02
The time course of trial-type selectivity in cerebellar neurons held up in this data: sample selectivity fades, and delay selectivity ramps up and then collapses after the go cue. Fewer neurons were selective than reported (101 against 134 in the delay), likely because units were tested on trials when they were not recorded. Stronger delay selectivity in conjunction regions, and its loss after perturbing them, did not reproduce, but the dataset lacks unit positions, so regions were assigned by recording site. Purkinje simple spikes were delay-selective without the reported reversal on error trials, and complex spikes did not form six types. 
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i "14647059\|larosa" targets | cut -c1-600 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
ls targets; grep -rln "ZENODO:14647059\|zenodo.*14647059" --include=*.json --include=*.y*ml . | head
grep -L -i "converted by" docs/pilot-notes/*.md | wc -l; grep -n "ZENODO\|Zenodo" docs/pilot-notes/*.md | cut -c1-200 | head -8
```

```
targets/zenodo.json:1225:   "id": "14647059",
targets/zenodo.json:1227:   "url": "https://zenodo.org/records/14647059",
targets/zenodo.json:1228:   "doi": "10.5281/zenodo.14647059",
targets/zenodo.json:1229:   "published_version": "14647059",
targets/zenodo.json:1233:    "14647059"
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1215,1275p targets/zenodo.json; grep -c catalystneuro targets/zenodo.json targets/dandisets.json
```

```
"doi": "10.1038/s41467-024-51399-2",
     "title": "Existence of multiple transitions of the critical state due to anesthetics",
     "relation": "isSupplementTo",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "14647059",
   "name": "Diminished social memory and hippocampal correlates of social interactions in chronic social defeat stress susceptibility",
   "url": "https://zenodo.org/records/14647059",
   "doi": "10.5281/zenodo.14647059",
   "published_version": "14647059",
   "concept_id": "14647058",
   "concept_doi": "10.5281/zenodo.14647058",
   "version_ids": [
    "14647059"
   ],
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/larosa-2025-01.md <<'E'
# larosa-2025, Larosa et al. 2025

Of 38 claims, 22 reproduced on the dataset, two partially, six not reproduced
and eight blocked for missing data. Eleven outcomes rest on an assumption,
among them how reactivation is defined, how approaches and escapes are scored
and where the zones of the social interaction test (SIT) lie, none of which the
paper settles. The first verification round agreed with 37 of the 38 outcomes
and gave `fig4b-stressed-more-escapes` as not reproduced where the record had
blocked; the author took it. The second round agreed with all 38, and nothing
was proposed after it, so there was no third round. It pins record 14647059.
The paper, Larosa et al., "Diminished Social Memory and Hippocampal Correlates
of Social Interactions in Chronic Social Defeat Stress Susceptibility" (Biol
Psychiatry Glob Open Sci, doi:10.1016/j.bpsgos.2025.100455), images dorsal CA1
with miniscopes in control, resilient and susceptible mice during cohousing
after defeats 2, 5 and 8 and in the SIT, and reports that resilient mice stay
closer to the aggressor, that their social ensembles follow social interaction
more closely, that susceptible mice reactivate fewer ensemble neurons in the
SIT, and that stress impairs social memory. The claims were written from the
full text and the supplement, without the main figures, which were not
supplied; the paper's code was read and rewritten in Python, not run. The
behavior and ensemble claims of the imaging cohort could be tested; the attack
and weight data, the second cohort, the C57BL/6 target test and all social
memory claims could not. The measures match the paper's own values per
recording closely, mostly within 2%. In cohousing resilient mice keep a smaller
head distance than controls (18.6 against 22.5 cm, Tukey p = 0.0005), and the
similarity index (CSI) of ensemble and interaction is highest in them (0.210
against 0.141 and 0.152), though after subtracting each recording's shuffles
the groups do not differ (p = 0.51). The ensemble fires more at close than at
far distance (p = 7e-16), about half of which comes from choosing it on the
same bouts, and its CSI is above chance only narrowly, on average (0.173
against 0.1665), with 44 of 69 recordings passing. The 10% ensemble also fires
more when close (p = 3.8e-06), against the paper. Two outcomes turn on code
that differs from the Methods: ensemble size gives p = 0.066 with "at least
40%" of bouts and p = 0.029 with the code's stricter rule, and the lower
spatial information of stressed mice returns with `csi.m` as written (p =
0.0005) but not as the Methods define it (p = 0.10, controls lowest). Higher
spatial information in susceptible mice in the SIT reproduces, but
time-shifted activity gives the same difference. Stressed mice initiate fewer
approaches in all 16 variants, while no escape rule supports the claim; that
rule hardly follows the paper's scores (r = 0.24 to 0.43), so the failure is
weak evidence. Lower ensemble reactivation in susceptible mice does not
reproduce under any reading (p = 0.20 to 0.81). CellReg needs MATLAB and was
rewritten, and the matching follows the paper's values per mouse weakly, so the
three reactivation outcomes cannot be separated from it. The two SIT zone
claims are partial, and the zone times follow the paper's TopScan times weakly
(rank correlation 0.25 to 0.46). Several group effects, among them those on
path length and spike rate, are not significant with one value per mouse. Round
1 found that the SIT window differed between claims, that the rewrite of
CellReg was not validated, that the zones were not compared with TopScan and
that the authors' own rule reproduces the ensemble size figure; in reply every
SIT claim was run under both windows, and a test on made-up sessions, a wider
rotation search and comparisons per mouse were added. Round 2 found sentences
the outputs did not support, among them that no large rotations are seen, when
the search of 5 degrees cannot show them, which were corrected. The author
asked a reader no questions. The author's session ran from 05:15 to 07:31 UTC,
an hour of it lost to a hung development command, and the notebook ran in 557 s
at first and 771 s at the end.

The two SIT sessions are not 150 s long as the paper states, and their length
follows the groups (major): in 18 of 22 mice each lasts about 300 to 370 s, but
in three of six susceptible mice, one of seven controls and no resilient mouse
155 to 190 s. The lower number of bouts in susceptible mice reproduces on the
sessions as marked (p = 0.0094) and is confounded by this, as over the first
150 s p = 0.33. The dataset holds the imaging cohort only (major): the SIT of
resilient mouse 3472, the attack and weight data, the zone times, the second
cohort, the C57BL/6 target test, the social memory and social novelty tests,
the CellReg output and the approach and escape scores are missing. Nothing
describes the files (major): the columns of the tracking table, the SIT session
fields and the SI1 and SI2 files are unexplained and can be read only through
the paper's code, and the micron per pixel scale and the size of the footprint
images, which matching neurons across sessions needs, are not given. Every SIT
is deposited twice (major): for all 22 mice the SI1 and SI2 files are byte for
byte the same and each holds both sessions, so a user who takes them as one
session each would compare a recording with itself. The video clock has gaps in
7 recordings, with a jump of 8.6 s ahead and 8.5 s back in 1247 Def2, and four
SIT videos are at 16 or 20 Hz, not 30 Hz (minor). In the paper's code, `csi.m`
divides the occupancy of moving frames by the number of all frames and reads
spikes at misplaced indices, and `binning.m` puts bins without a video frame at
0, 0, which changes no result. The paper leaves out three cohousing recordings
and two controls' SIT bouts without stating a rule. In its supplementary table
the SIT head distances of the controls are on the wrong rows, the spatial
information of 1250 Def8 is ten times too large, probably a slipped decimal
point, Figure 3E lists three mice with no SIT in the dataset, and four
interaction times exceed the stated 150 s. The questions put to the paper's
authors are how a reactivated neuron is defined and with which CellReg settings
and pixel scale neurons were matched, how approaches and escapes were scored,
which window, body point and corner size gave the SIT zone times, which frames
enter the spatial information of a SIT session, how the CSI was compared across
vectors and whether every recording passed the shuffle test, and which test
supports the 10% ensemble being similar at both distances.

The author's points on the protocol: it does not say what to do when every
reading fails but clearly misses the paper's measure, as for escapes, which
were blocked at first; a natural reading of reactivation that the criterion
does not list would give a partial result, and it was reported without changing
the outcome; it does not say whether `assumed` applies when only one listed
reading holds, and it was set wherever the outcome depends on that choice;
sessions that differ from the paper's stated length were cut to 150 s where the
criterion says so and used as marked elsewhere, with both shown; for recordings
the paper leaves out without saying so, its n was followed and a finding
recorded; `measured` was given the first listed reading when none matches; the
severity table's example suggests critical for duplicated files, and major was
chosen because the session limits inside the files reveal the duplication; and
it does not cover using the paper's supplementary values for comparison, which
were listed under `inputs` and decide no outcome.
E
cat > summaries/larosa-2025-01.md <<'E'
Most behavioural findings from cohousing with the aggressor held up in this data, the hippocampal findings held only in part, and the social memory deficits could not be tested because those experiments are not in the dataset. Resilient mice stayed closer to their neighbour than controls did, and their CA1 social ensembles tracked social interaction best. Defeated mice initiated fewer approaches, but more frequent escapes did not reproduce, likely because the paper does not describe its scoring. Reduced ensemble reactivation in susceptible mice did not reproduce, likely because the paper does not define reactivation or give its cell-matching settings. Lower spatial information in defeated mice appeared only with the authors' code, which differs from the published Methods.
E
wc -w summaries/larosa-2025-01.md; wc docs/pilot-notes/larosa-2025-01.md docs/pilot-notes/a[dlgi]*-01.md | head; grep -n -i "rather\|—\|\*\*" docs/pilot-notes/larosa-2025-01.md summaries/larosa-2025-01.md; git status --short docs summaries attempts claims entries
```

```
117 summaries/larosa-2025-01.md
  105  1327  7740 docs/pilot-notes/larosa-2025-01.md
   93  1134  6600 docs/pilot-notes/adams-2017-01.md
   99  1227  7179 docs/pilot-notes/agarwal-2018-01.md
   99  1230  7293 docs/pilot-notes/aimon-2019-01.md
  102  1255  7429 docs/pilot-notes/alasfour-2024-01.md
   97  1260  7178 docs/pilot-notes/ali-2023-01.md
   99  1196  7247 docs/pilot-notes/allen-2026-01.md
  111  1459  8254 docs/pilot-notes/alonso-2020-01.md
   79   984  5690 docs/pilot-notes/alvarez-estevez-2022-01.md
  884 11072 64610 total
?? docs/pilot-notes/larosa-2025-01.md
?? summaries/larosa-2025-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/larosa-2025-01.md'
s=open(p).read()
for a,b in [("""spikes at misplaced indices, and `binning.m` puts bins without a video frame at
0, 0, which changes no result.""","""spikes at misplaced indices, on which the result of Figure 4C depends, and
`binning.m` puts bins without a video frame at 0, 0, a slip that changes no
result."""),("reproduce under any reading (p = 0.20 to 0.81)","reproduce under any listed reading (p = 0.20 to 0.81)"),("It pins record 14647059.","It pins record 14647059, the only version.")]:
    assert a in s; s=s.replace(a,b)
import textwrap
h,*ps=s.strip().split("\n\n")
s="\n\n".join([h]+[textwrap.fill(" ".join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in ps])+"\n"
open(p,'w').write(s)
E
cat docs/pilot-notes/larosa-2025-01.md; git status --short docs summaries attempts claims entries targets
```

```
# larosa-2025, Larosa et al. 2025

Of 38 claims, 22 reproduced on the dataset, two partially, six not reproduced
and eight blocked for missing data. Eleven outcomes rest on an assumption,
among them how reactivation is defined, how approaches and escapes are scored
and where the zones of the social interaction test (SIT) lie, none of which the
paper settles. The first verification round agreed with 37 of the 38 outcomes
and gave `fig4b-stressed-more-escapes` as not reproduced where the record had
blocked; the author took it. The second round agreed with all 38, and nothing
was proposed after it, so there was no third round. It pins record 14647059,
the only version. The paper, Larosa et al., "Diminished Social Memory and
Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress
Susceptibility" (Biol Psychiatry Glob Open Sci,
doi:10.1016/j.bpsgos.2025.100455), images dorsal CA1 with miniscopes in
control, resilient and susceptible mice during cohousing after defeats 2, 5 and
8 and in the SIT, and reports that resilient mice stay closer to the aggressor,
that their social ensembles follow social interaction more closely, that
susceptible mice reactivate fewer ensemble neurons in the SIT, and that stress
impairs social memory. The claims were written from the full text and the
supplement, without the main figures, which were not supplied; the paper's code
[... 89 more lines not kept]
```

**Agent**

# larosa-2025, Larosa et al. 2025

Of 38 claims, 22 reproduced on the dataset, two partially, six not reproduced and eight blocked for missing data. Eleven outcomes rest on an assumption, among them how reactivation is defined, how approaches and escapes are scored and where the zones of the social interaction test (SIT) lie, none of which the paper settles. The first verification round agreed with 37 of the 38 outcomes and gave `fig4b-stressed-more-escapes` as not reproduced where the record had blocked; the author took it. The second round agreed with all 38, and nothing was proposed after it, so there was no third round. It pins record 14647059, the only version. The paper, Larosa et al., "Diminished Social Memory and Hippocampal Correlates of Social Interactions in Chronic Social Defeat Stress Susceptibility" (Biol Psychiatry Glob Open Sci, doi:10.1016/j.bpsgos.2025.100455), images dorsal CA1 with miniscopes in control, resilient and susceptible mice during cohousing after defeats 2, 5 and 8 and in the SIT, and reports that resilient mice stay closer to the aggressor, that their social ensembles follow social interaction more closely, that susceptible mice reactivate fewer ensemble neurons in the SIT, and that stress impairs social memory. The claims were written from the full text and the supplement, without the main figures, which were not supplied; the paper's code was read and rewritten in Python, not run. The behavior and ensemble claims of the imaging cohort could be tested; the attack and weight data, the second cohort, the C57BL/6 target test and all social memory claims could not. The measures match the paper's own values per recording closely, mostly within 2%. In cohousing resilient mice keep a smaller head distance than controls (18.6 against 22.5 cm, Tukey p = 0.0005), and the similarity index (CSI) of ensemble and interaction is highest in them (0.210 against 0.141 and 0.152), though after subtracting each recording's shuffles the groups do not differ (p = 0.51). The ensemble fires more at close than at far distance (p = 7e-16), about half of which comes from choosing it on the same bouts, and its CSI is above chance only narrowly, on average (0.173 against 0.1665), with 44 of 69 recordings passing. The 10% ensemble also fires more when close (p = 3.8e-06), against the paper. Two outcomes turn on code that differs from the Methods: ensemble size gives p = 0.066 with "at least 40%" of bouts and p = 0.029 with the code's stricter rule, and the lower spatial information of stressed mice returns with `csi.m` as written (p = 0.0005) but not as the Methods define it (p = 0.10, controls lowest). Higher spatial information in susceptible mice in the SIT reproduces, but time-shifted activity gives the same difference. Stressed mice initiate fewer approaches in all 16 variants, while no escape rule supports the claim; that rule hardly follows the paper's scores (r = 0.24 to 0.43), so the failure is weak evidence. Lower ensemble reactivation in susceptible mice does not reproduce under any listed reading (p = 0.20 to 0.81). CellReg needs MATLAB and was rewritten, and the matching follows the paper's values per mouse weakly, so the three reactivation outcomes cannot be separated from it. The two SIT zone claims are partial, and the zone times follow the paper's TopScan times weakly (rank correlation 0.25 to 0.46). Several group effects, among them those on path length and spike rate, are not significant with one value per mouse. Round 1 found that the SIT window differed between claims, that the rewrite of CellReg was not validated, that the zones were not compared with TopScan and that the authors' own rule reproduces the ensemble size figure; in reply every SIT claim was run under both windows, and a test on made-up sessions, a wider rotation search and comparisons per mouse were added. Round 2 found sentences the outputs did not support, among them that no large rotations are seen, when the search of 5 degrees cannot show them, which were corrected. The author asked a reader no questions. The author's session ran from 05:15 to 07:31 UTC, an hour of it lost to a hung development command, and the notebook ran in 557 s at first and 771 s at the end.

The two SIT sessions are not 150 s long as the paper states, and their length follows the groups (major): in 18 of 22 mice each lasts about 300 to 370 s, but in three of six susceptible mice, one of seven controls and no resilient mouse 155 to 190 s. The lower number of bouts in susceptible mice reproduces on the sessions as marked (p = 0.0094) and is confounded by this, as over the first 150 s p = 0.33. The dataset holds the imaging cohort only (major): the SIT of resilient mouse 3472, the attack and weight data, the zone times, the second cohort, the C57BL/6 target test, the social memory and social novelty tests, the CellReg output and the approach and escape scores are missing. Nothing describes the files (major): the columns of the tracking table, the SIT session fields and the SI1 and SI2 files are unexplained and can be read only through the paper's code, and the micron per pixel scale and the size of the footprint images, which matching neurons across sessions needs, are not given. Every SIT is deposited twice (major): for all 22 mice the SI1 and SI2 files are byte for byte the same and each holds both sessions, so a user who takes them as one session each would compare a recording with itself. The video clock has gaps in 7 recordings, with a jump of 8.6 s ahead and 8.5 s back in 1247 Def2, and four SIT videos are at 16 or 20 Hz, not 30 Hz (minor). In the paper's code, `csi.m` divides the occupancy of moving frames by the number of all frames and reads spikes at misplaced indices, on which the result of Figure 4C depends, and `binning.m` puts bins without a video frame at 0, 0, a slip that changes no result. The paper leaves out three cohousing recordings and two controls' SIT bouts without stating a rule. In its supplementary table the SIT head distances of the controls are on the wrong rows, the spatial information of 1250 Def8 is ten times too large, probably a slipped decimal point, Figure 3E lists three mice with no SIT in the dataset, and four interaction times exceed the stated 150 s. The questions put to the paper's authors are how a reactivated neuron is defined and with which CellReg settings and pixel scale neurons were matched, how approaches and escapes were scored, which window, body point and corner size gave the SIT zone times, which frames enter the spatial information of a SIT session, how the CSI was compared across vectors and whether every recording passed the shuffle test, and which test supports the 10% ensemble being similar at both distances.

The author's points on the protocol: it does not say what to do when every reading fails but clearly misses the paper's measure, as for escapes, which were blocked at first; a natural reading of reactivation that the criterion does not list would give a partial result, and it was reported without changing the outcome; it does not say whether `assumed` applies when only one listed reading holds, and it was set wherever the outcome depends on that choice; sessions that differ from the paper's stated length were cut to 150 s where the criterion says so and used as marked elsewhere, with both shown; for recordings the paper leaves out without saying so, its n was followed and a finding recorded; `measured` was given the first listed reading when none matches; the severity table's example suggests critical for duplicated files, and major was chosen because the session limits inside the files reveal the duplication; and it does not cover using the paper's supplementary values for comparison, which were listed under `inputs` and decide no outcome.

---

Most behavioural findings from cohousing with the aggressor held up in this data, the hippocampal findings held only in part, and the social memory deficits could not be tested because those experiments are not in the dataset. Resilient mice stayed closer to their neighbour than controls did, and their CA1 social ensembles tracked social interaction best. Defeated mice initiated fewer approaches, but more frequent escapes did not reproduce, likely because the paper does not describe its scoring. Reduced ensemble reactivation in susceptible mice did not reproduce, likely because the paper does not define reactivation or give its cell-matching settings. Lower spatial information in defeated mice appeared only with the authors' code, which differs from the published Methods.

---

This dataset has no entry in `targets/dandisets.json`. I used its entry in `targets/zenodo.json` instead. I took its `catalystneuro` field as empty, so the notes carry no conversion sentence.

## End of run

14 turns, 1 minutes, $1.23 at API prices, result: success.
