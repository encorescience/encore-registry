# washington-2024 · recorder · run 52036047776

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py washington-2024; ls -la transcripts/washington-2024 summaries | head -60; wc attempts/washington-2024-01.yaml claims/washington-2024.yaml transcripts/washington-2024/*.md; grep -n -B5 -A25 ds005233 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/washington-2024.yaml
```

```
<persisted-output>
Output too large (41.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b45b18d-519b-47cc-81cb-60bec4e8fa99/tool-results/bvl08ug9i.txt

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

```
<persisted-output>
Output too large (63.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b45b18d-519b-47cc-81cb-60bec4e8fa99/tool-results/btkbkbf8o.txt

Preview (first 2KB):
# Claims for Washington, ... & Keliris (2024), "Auditory cortical
# regions show resting-state functional connectivity with the default mode-like network in
# echolocating bats", PNAS, doi:10.1073/pnas.2306029121, tested on OpenNeuro ds005233.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, open access JATS from Europe PMC (PMC11228507), in
# paper/10.1073-pnas.2306029121.txt (Results, Discussion, Materials and Methods, legends of Figures 1
# to 4), and its supplement, SI Appendix (39 pages, Figures S1 to S33, Tables S1 to S3), in the same
# file. The figures S1, S2, S6 to S10, S12 to S14, S20, S23 to S26 and S29 to S31 were read as images
# from the supplement's PDF. No PDF of the main text was supplied, so main Figures 1 to 4 were read
# from their legends only; the values of Figure 3 are in the table of Figure S19. The reference list
# is empty in the text supplied, so methods given only by citation (refs. 26, 27, 45, 49, 50) were
# not followed to the papers cited.
#
# Code. The paper links no analysis code. It names the software: SPM12, the Geodesic Shooting
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/washington-2024-01.yaml
```

**Agent calls Bash**

```bash
cd transcripts/washington-2024 && for f in *report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (120.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b45b18d-519b-47cc-81cb-60bec4e8fa99/tool-results/b3hnu3b9c.txt

Preview (first 2KB):
schema_version: 3
id: washington-2024-01
datasets:
- archive: openneuro
  id: ds005233
  version: 1.0.2
  doi: 10.18112/openneuro.ds005233.v1.0.2
  relation: primary
paper: doi:10.1073/pnas.2306029121
date: 2026-12-26
entry: washington-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 25 more lines not kept]
```

```
<persisted-output>
Output too large (53.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b45b18d-519b-47cc-81cb-60bec4e8fa99/tool-results/b0axgmvn3.txt

Preview (first 2KB):
=== author-report.md
The attempt on Washington et al. (2024) is finished and ready for verification. Of 40 claims, 1 is reproduced, 10 are partially reproduced, 5 are not reproduced and 24 are blocked. `entry.py all` passes with 0 errors, and `handover` has been built. I committed nothing.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main result |
|---|---|---|
| fig2a-fifteen-networks | Partial (A) | ACC and PCC-RSC-IC-Hpc have the two highest peaks; 9 of 15 labels found |
| results-top-three-midline-bilateral | Partial (A) | Holds against LAPC; RAPC not available |
| figs18-penetrance | Not reproduced (A) | 8 or 12 networks reached by all bats; paper 10 |
| tables1-tsnr | Not reproduced | Mean 46; paper 139.74 |
| fig3-correlation-counts | Not reproduced (A) | 8 positive, 3 negative, none after FDR; paper 24, 13, 10 and 6 |
| fig3-acc-pcc-rsc-connectivity | **Reproduced** (A) | Z 0.256, P 0.036; paper 0.303 |
| fig3-acc-lapc-connectivity | Partial (A) | Z 0.258, P 0.0013, fails FDR |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b45b18d-519b-47cc-81cb-60bec4e8fa99/tool-results/bvl08ug9i.txt",
 "allow_large": true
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
[... 572 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b45b18d-519b-47cc-81cb-60bec4e8fa99/tool-results/b0axgmvn3.txt",
 "allow_large": true
}
```

```
1	=== author-report.md
2	The attempt on Washington et al. (2024) is finished and ready for verification. Of 40 claims, 1 is reproduced, 10 are partially reproduced, 5 are not reproduced and 24 are blocked. `entry.py all` passes with 0 errors, and `handover` has been built. I committed nothing.
3	
4	## 1. Outcomes
5	
6	"(A)" marks an outcome that rests on a stated assumption.
7	
8	| Claim | Outcome | Main result |
9	|---|---|---|
10	| fig2a-fifteen-networks | Partial (A) | ACC and PCC-RSC-IC-Hpc have the two highest peaks; 9 of 15 labels found |
11	| results-top-three-midline-bilateral | Partial (A) | Holds against LAPC; RAPC not available |
12	| figs18-penetrance | Not reproduced (A) | 8 or 12 networks reached by all bats; paper 10 |
13	| tables1-tsnr | Not reproduced | Mean 46; paper 139.74 |
14	| fig3-correlation-counts | Not reproduced (A) | 8 positive, 3 negative, none after FDR; paper 24, 13, 10 and 6 |
15	| fig3-acc-pcc-rsc-connectivity | **Reproduced** (A) | Z 0.256, P 0.036; paper 0.303 |
16	| fig3-acc-lapc-connectivity | Partial (A) | Z 0.258, P 0.0013, fails FDR |
17	| fig3-strongest-correlations | Not reproduced (A) | Z 0.12 and 0.10; paper 0.48 and 0.41 |
18	| fig3-pcc-rsc-lapc | Partial (A) | Z 0.101, P 0.34 |
19	| fig3-midcc-amy-correlations | Not reproduced (A) | LAPC pair not significant; IC-SC pair has the opposite sign |
20	| figs23a-seed-pcc-rsc | Partial (A) | Z 3.59, 5 of 8 bats; paper 2.83, 5 of 9 |
[... 558 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/washington-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: washington-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005233
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds005233.v1.0.2
8	  relation: primary
9	paper: doi:10.1073/pnas.2306029121
10	date: 2026-12-26
11	entry: washington-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1661 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/washington-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Washington, ... & Keliris (2024), "Auditory cortical
2	# regions show resting-state functional connectivity with the default mode-like network in
3	# echolocating bats", PNAS, doi:10.1073/pnas.2306029121, tested on OpenNeuro ds005233.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, open access JATS from Europe PMC (PMC11228507), in
8	# paper/10.1073-pnas.2306029121.txt (Results, Discussion, Materials and Methods, legends of Figures 1
9	# to 4), and its supplement, SI Appendix (39 pages, Figures S1 to S33, Tables S1 to S3), in the same
10	# file. The figures S1, S2, S6 to S10, S12 to S14, S20, S23 to S26 and S29 to S31 were read as images
11	# from the supplement's PDF. No PDF of the main text was supplied, so main Figures 1 to 4 were read
12	# from their legends only; the values of Figure 3 are in the table of Figure S19. The reference list
13	# is empty in the text supplied, so methods given only by citation (refs. 26, 27, 45, 49, 50) were
14	# not followed to the papers cited.
15	#
16	# Code. The paper links no analysis code. It names the software: SPM12, the Geodesic Shooting
17	# Toolbox in SPM, and GIFT (https://icatb.sourceforge.net/) under MATLAB R2022b with default
18	# parameters. The GIFT version is not given.
19	#
20	# The dataset. OpenNeuro ds005233, "Bat rsfMRI", by its archive description holds resting-state and
[... 1078 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,yaml,collections
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds005233' in v for v in o.values()): print(p,json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds005233' in str(k): print(p,k,json.dumps(v,indent=1)[:3000])
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
a=yaml.safe_load(open('attempts/washington-2024-01.yaml'))
print(collections.Counter((o['outcome'],o.get('blocked_by')) for o in a['outcomes']))
print('assumed',sum(bool(o.get('assumed')) for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o['outcome']!='blocked' and not o.get('assumed')])
print('seed',sum(bool(o.get('seed_sensitive')) for o in a['outcomes']))
for v in a['verifications']: print(len(v['results']),[r['claim'] for r in v['results'] if not r['agrees']])
E
cat summaries/README.md; for f in adams-2017 aimon-2019 allen-2026 alonso-2020; do echo "--$f"; cat summaries/$f-01.md; done; git status --short; grep -n "ds005233" -r targets | cut -c1-300 | head
```

```
Counter({('blocked', 'data_missing'): 18, ('partially_reproduced', None): 11, ('not_reproduced', None): 6, ('blocked', 'other'): 4, ('reproduced', None): 1})
assumed 17 ['tables1-tsnr']
seed 13
40 ['fig3-acc-pcc-rsc-connectivity', 'fig3-dmln-auditory-networks', 'fig3-left-networks-not-interconnected', 'fig3-cgcn-mgb-negative', 'figs24-seed-occipital-control']
40 ['fig3-correlation-counts', 'fig3-dmln-auditory-networks', 'fig3-pcc-rsc-lapc', 'fig3-left-networks-not-interconnected', 'fig3-cgcn-mgb-negative']
4 ['fig3-acc-lapc-connectivity']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
--adams-2017
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
--aimon-2019
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3745,3800p targets/openneuro.json; ls -la scripts; ls docs/agents; sed -n 1,200p docs/agents/recorder.md; grep -ln "openneuro\|OpenNeuro" docs/pilot-notes/* | head
```

```
"resource_type": "JournalArticle",
     "preprint": false,
     "pmid": "26852071",
     "pmcid": "PMC5770190"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds005233",
   "name": "Bat rsfMRI",
   "url": "https://openneuro.org/datasets/ds005233/versions/1.0.2",
   "doi": "10.18112/openneuro.ds005233.v1.0.2",
   "published_version": "1.0.2",
   "git_commit": "eebcfa62177c55c0e113b4d02971b88d473d4bdf",
   "versions": 3,
   "latest": true,
   "published": "2024-06-05",
   "license": "CC0",
   "bids_version": "1.8.0",
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "UTC\|Runtime\|minutes\|[0-9] min\b" transcripts/washington-2024/*-report.md | head -30
```

```
transcripts/washington-2024/author-report.md:77:## 4. Runtime and failures
transcripts/washington-2024/author-report.md:79:- The final notebook run took 1,093 s (about 18 minutes), above the ten-minute aim and within the limit. The work ended around 16:00 UTC, before the 17:35 cut-off.
transcripts/washington-2024/author-revise-1-report.md:1:I've revised the attempt to answer the round-1 report. The final `entry.py all` run passed in 23 minutes with no errors, and the conclusions match its output. Nothing is committed or pushed.
transcripts/washington-2024/author-revise-2-report.md:1:Round 2 is answered. No stated outcome changed, and I propose changes to four of them for a third round. The entry was re-run in full with `python tools/entry.py all`: it passes with 0 errors in about 28 minutes. All the numbers match the previous run on this machine.
transcripts/washington-2024/author-revise-3-report.md:1:Round 3 is recorded: three outcomes changed and one proposal stands. The final full run passed in 37 minutes with 0 errors, and every earlier result matches the previous run. Nothing was committed or pushed.
transcripts/washington-2024/author-revise-3-report.md:23:- **Runtime:** the README and `entry.yaml` now give the longer time, 30 to 40 minutes and 37 minutes.
transcripts/washington-2024/verifier-2-report.md:94:- README: "about 24 minutes" against 1085 s, or 18 minutes, printed.
```

**Agent calls Bash**

```bash
python - <<'E'
import json
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='ds005233': print({k:v for k,v in o.items() if k in('catalystneuro','contributors','authors')})
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(json.load(open('targets/openneuro.json')))
E
cat > docs/pilot-notes/washington-2024-01.md <<'E'
# washington-2024, Washington et al. 2024

One claim reproduced on the dataset, eleven partially, six not reproduced and 22
blocked, 18 for missing data and four (`other`) because a network the claim
needs does not emerge reliably in this attempt's ICA. 17 of the 18 outcomes that
are not blocked rest on an assumption, all but `tables1-tsnr`, and 13 outcomes
are marked seed-sensitive. The first verification round agreed with 35 of the 40
outcomes; in reply six outcomes changed, four of them from blocked to the
outcomes the verifier proposed, and `fig3-acc-pcc-rsc-connectivity` was kept as
reproduced where the verifier had partially reproduced. The second round, which
accepted that outcome, also agreed with 35, and the author kept three of the
five disputed outcomes (`fig3-correlation-counts`, `fig3-dmln-auditory-networks`
and `fig3-left-networks-not-interconnected`) with the disagreement recorded. The
author then proposed four changes, and a third round reviewed those claims and
agreed with three: `fig2a-fifteen-networks` became not reproduced, and
`fig3-pcc-rsc-lapc` and `fig3-cgcn-mgb-negative` became blocked.
`fig3-acc-lapc-connectivity` stays partially reproduced, as the verifier held,
with the proposal to block it on record. It pins version 1.0.2. The paper,
Washington and colleagues, "Auditory cortical regions show resting-state
functional connectivity with the default mode-like network in echolocating bats"
(PNAS, doi:10.1073/pnas.2306029121), scans nine lightly sedated pale spear-nosed
bats at 7 T, finds 15 resting-state networks by group ICA, and reports that two
midline networks, ACC and PCC-RSC-IC-Hpc, form a default mode-like network whose
anterior node correlates with the left auditory and parietal network LAPC and
not with its right counterpart RAPC, and that ultrasonic noise activates the
auditory brainstem and deactivates cortex. The claims were written from the
version of record and its supplement, with main Figures 1 to 4 read from their
legends only; the paper links no code. The correlations between networks, the
seed analysis, the tSNR and the noise contrasts could be tested, on eight bats
at rest and six with noise. The nine claims on overlap with named regions, the
two on RAPC, the five on the jack-knife runs and the two on echolocation and on
scanner sound could not. ACC with PCC-RSC-IC-Hpc reproduces at mean Fisher Z
0.350, P = 0.030, against 0.3029 and 0.01, and ACC with LAPC is partial at Z
0.248, P = 0.0042, against 0.2803 and 0.0008, as it does not survive FDR. 26
pairs are positive and 4 negative, and 1 and 0 after FDR, against 24, 13, 10 and
6. ACC with PCC-PPC-RAC has Z 0.171 against 0.4086, and the whole-brain tSNR is
46.20 against 139.74, a gap that is not explained. The seed claims are partial,
and so are the noise claims: noise raises the signal in two midbrain clusters
(peak T 8.2 and 7.1) and lowers it in lateral cortex on both sides (6.9 and
6.5), but the regions cannot be named, and the direction rests on the assumption
that the first block starts after 16 s of silence, which was tried after the two
placements the claims file names had been seen to reverse the paper's contrasts.
Round 1 found that the main analysis placed the runs by their headers alone,
without the paper's nonlinear normalization, and had been chosen after both
versions were seen, that four claims were wrongly blocked, and that cluster
P-values at T = 1 are not valid; in reply the main analysis became the paper's
route, on a template rebuilt from the T2 scans of 13 bats, and the outcomes no
longer use those P-values. Round 2 found that the text described another
execution than the one printed: rounding differed between two processors by
about 1e-7 mm, the registration enlarged it, and the ICA settled on different
networks. The arithmetic was then pinned and the route run seven times, the main
run and six repeats; the runs find 7 to 10 of the 15 labels, and only ACC, BG
and L-Hpc-MGB in all. The one reproduced claim holds in 4 of the 7 runs, not all
on the same component. The `fig2a-fifteen-networks` outcome is a close call: the
two highest peaks lie on the midline in every run, but the label rule, the
attempt's own, gives PCC-RSC-IC-Hpc to a weaker component in five, two of them
by 0.11 mm of total distance. The author asked a reader no questions. The
notebook ran in 1,093 s at first, and the final full run took 37 minutes, after
one run in the last revision failed when a worker process was killed, most
likely for lack of memory in the noise fit.

The resting-state run of Bat 4 (sub-10) and the noise runs of Bats 3, 7 and 9
(sub-9, sub-13 and sub-1) are not in the dataset, which the README does not say,
and the echolocation runs are absent too, so the group ICA cannot be made on the
paper's sample and eight of its nine jack-knife runs cannot be formed (major).
The study template and the authors' delineations of cortical regions,
subcortical structures and auditory subfields are not deposited, which blocks
nine claims, and the paper does not say where they are (major). The noise runs
have no events files or onsets and last 32 s longer than the 100 blocks of 16 s,
and where that time falls reverses the sign of every contrast; the data fit a
first noise block after 16 s of silence best, by log likelihood gains of 9.9 and
17.1 over the other two placements (major). The noise runs are not raw, though
the dataset is labelled raw: they are realigned, resampled to an 81 x 101 x 71
grid from an acquisition of 64 x 64 x 10 and masked, with no file saying which
steps were applied (major). The axial and coronal labels of the T2 scans of
sub-2 are swapped, and the axial and coronal T2 files of sub-6 are the same
image, so its axial scan is missing (both major). Voxel sizes in the headers are
ten times too large (minor). In the paper, the data statement names OpenNeuro
ds005229, which refused anonymous access on 2026-12-26, and the preprocessing
section counts eight bats where the rest of the paper counts nine. Eight
questions are put to the paper's authors: when the first noise block started and
what filled the extra 32 s, where the template and delineations can be had, the
GIFT version and settings with the rule for labels, the map thresholds behind
the overlap percentages and penetrance maps, the seed ROI size, Z method and ROI
positions, the group model, cluster threshold and haemodynamic model of Figure
4, how tSNR was computed, and at what stage the noise runs were normalized and
smoothed.

The author's points on the protocol: no blocking reason covers a network that
fails to emerge, and `other` was used, or `data_missing` where the paper says
the network needs Bat 4; a claim that depends on a blocked one is blocked by
rule even when its own criterion could still give partial; it does not say how
to judge a criterion that is only half testable, and partial was used for the
midline claim; it does not cover data that favour a reading the claims file does
not list, as with the noise timing, which was adopted as an assumption with the
file's two readings shown; `measured` cannot be given when one expected value
cannot be obtained, and it was left out; the severity examples suggest critical
for the T2 label problems where the definition does not, as the headers and
checksums show them, and major was used; it does not say how to handle a choice
between variants made after seeing both, which was disclosed; and it does not
cover seeds inside third-party tools, where the registration seed was fixed.
E
cat > summaries/washington-2024-01.md <<'E'
The paper's proposed default mode-like network in bats held up only in part in this data: its anterior and posterior midline nodes were correlated as reported, but in only 4 of 7 repeats of the analysis. The anterior node's link to the left auditory and parietal network was positive but did not survive correction. The set of 15 networks did not reproduce, as the posterior network could not be identified reliably and the paper gives no labelling rule. Its preference for left over right auditory networks could not be tested, because one bat's resting scan is missing. Ultrasonic noise activated the midbrain and deactivated lateral cortex, partly matching the paper, but the direction rests on an assumed stimulus onset.
E
grep -nE "—|–|rather|\*\*" docs/pilot-notes/washington-2024-01.md summaries/washington-2024-01.md; wc -w summaries/washington-2024-01.md; awk 'length>80' docs/pilot-notes/washington-2024-01.md; git status --short docs summaries; grep -n "sedat\|medetomidine" claims/washington-2024.yaml | head
```

```
{'catalystneuro': []}
119 summaries/washington-2024-01.md
?? docs/pilot-notes/washington-2024-01.md
?? summaries/washington-2024-01.md
29:#   medetomidine (0.025 mg/kg bolus, 0.050 mg/kg/h infusion). Bats 1 to 4 are male and 5 to 9 female
```

**Agent**

Both files are drafted. A check against the record turned up a few wording fixes, which I'm making now.

**Agent calls Bash**

```bash
python - <<'E'
import re,textwrap
p='docs/pilot-notes/washington-2024-01.md'
s=open(p).read()
def r(a,b):
    global s
    pat=r'\s+'.join(map(re.escape,a.split()))
    s,n=re.subn(pat,lambda m:b,s); assert n==1,(a,n)
r("scans nine lightly sedated pale spear-nosed bats at 7 T","scans nine pale spear-nosed bats under medetomidine at 7 T")
r("scanner sound could not.","scanner sound could not, nor could four that need networks the runs do not find reliably.")
h,*ps=s.strip().split('\n\n')
s=h+'\n\n'+'\n\n'.join(textwrap.fill(' '.join(x.split()),80,break_on_hyphens=False,break_long_words=False) for x in ps)+'\n'
open(p,'w').write(s)
open('summaries/washington-2024-01.md','w').write("The paper's proposed default mode-like network in bats held up only in part in this data: its anterior and posterior midline nodes were correlated as reported, but in only 4 of 7 runs of the analysis. The anterior node's link to the left auditory and parietal network was positive but did not survive correction. Its preference for that network over the right one could not be tested, because one bat's resting scan is missing. The full set of networks did not reproduce, as the posterior node could not be identified reliably and the paper gives no labelling rule. Ultrasonic noise activated the midbrain and deactivated lateral cortex, partly matching the paper, but the direction rests on an assumed stimulus onset.\n")
E
wc -w summaries/washington-2024-01.md; grep -nE "—|–|rather|\*\*" docs/pilot-notes/washington-2024-01.md summaries/washington-2024-01.md; cat docs/pilot-notes/washington-2024-01.md summaries/washington-2024-01.md; git status --short docs summaries
```

```
120 summaries/washington-2024-01.md
# washington-2024, Washington et al. 2024

One claim reproduced on the dataset, eleven partially, six not reproduced and 22
blocked, 18 for missing data and four (`other`) because a network the claim
needs does not emerge reliably in this attempt's ICA. 17 of the 18 outcomes that
are not blocked rest on an assumption, all but `tables1-tsnr`, and 13 outcomes
are marked seed-sensitive. The first verification round agreed with 35 of the 40
outcomes; in reply six outcomes changed, four of them from blocked to the
outcomes the verifier proposed, and `fig3-acc-pcc-rsc-connectivity` was kept as
reproduced where the verifier had partially reproduced. The second round, which
accepted that outcome, also agreed with 35, and the author kept three of the
five disputed outcomes (`fig3-correlation-counts`, `fig3-dmln-auditory-networks`
and `fig3-left-networks-not-interconnected`) with the disagreement recorded. The
author then proposed four changes, and a third round reviewed those claims and
agreed with three: `fig2a-fifteen-networks` became not reproduced, and
`fig3-pcc-rsc-lapc` and `fig3-cgcn-mgb-negative` became blocked.
`fig3-acc-lapc-connectivity` stays partially reproduced, as the verifier held,
with the proposal to block it on record. It pins version 1.0.2. The paper,
Washington and colleagues, "Auditory cortical regions show resting-state
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/washington-2024-01.md'
h,*ps=open(p).read().strip().split('\n\n')
ps=[' '.join(x.split()) for x in ps]
for a,b in [("against 24, 13, 10 and 6. ACC","against 24, 13, 10 and 6 in the paper. ACC"),("The seed claims are partial, and so","Four of the five seed claims are partial and one is blocked, and the noise claims are partial too: noise raises"),]:
    if a.startswith("The seed"):
        a="The seed claims are partial, and so are the noise claims: noise raises"
    assert ps[0].count(a)==1; ps[0]=ps[0].replace(a,b)
open(p,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(x,80,break_on_hyphens=False,break_long_words=False) for x in ps)+'\n')
q='summaries/washington-2024-01.md'
s=open(q).read(); a="in only 4 of 7 runs of the analysis"; assert a in s
s=s.replace(a,"in only 4 of 7 analysis runs"); open(q,'w').write(s)
E
wc -w summaries/washington-2024-01.md; sed -n 34,50p docs/pilot-notes/washington-2024-01.md; grep -nE '^[0-9]+\. ' docs/pilot-notes/washington-2024-01.md
```

```
118 summaries/washington-2024-01.md
Z 0.350, P = 0.030, against 0.3029 and 0.01, and ACC with LAPC is partial at Z
0.248, P = 0.0042, against 0.2803 and 0.0008, as it does not survive FDR. 26
pairs are positive and 4 negative, and 1 and 0 after FDR, against 24, 13, 10 and
6 in the paper. ACC with PCC-PPC-RAC has Z 0.171 against 0.4086, and the
whole-brain tSNR is 46.20 against 139.74, a gap that is not explained. Four of
the five seed claims are partial and one is blocked, and the noise claims are
partial too: noise raises the signal in two midbrain clusters (peak T 8.2 and
7.1) and lowers it in lateral cortex on both sides (6.9 and 6.5), but the
regions cannot be named, and the direction rests on the assumption that the
first block starts after 16 s of silence, which was tried after the two
placements the claims file names had been seen to reverse the paper's contrasts.
Round 1 found that the main analysis placed the runs by their headers alone,
without the paper's nonlinear normalization, and had been chosen after both
versions were seen, that four claims were wrongly blocked, and that cluster
P-values at T = 1 are not valid; in reply the main analysis became the paper's
route, on a template rebuilt from the T2 scans of 13 bats, and the outcomes no
longer use those P-values. Round 2 found that the text described another
```

**Agent**

I've written the notes and the summary, in `docs/pilot-notes/washington-2024-01.md` and `summaries/washington-2024-01.md`. I changed nothing else and committed nothing. `targets/dandisets.json` has no entry for ds005233, so I read `targets/openneuro.json` instead. Its `catalystneuro` field is empty, so the notes leave out the conversion sentence.

# washington-2024, Washington et al. 2024

One claim reproduced on the dataset, eleven partially, six not reproduced and 22 blocked, 18 for missing data and four (`other`) because a network the claim needs does not emerge reliably in this attempt's ICA. 17 of the 18 outcomes that are not blocked rest on an assumption, all but `tables1-tsnr`, and 13 outcomes are marked seed-sensitive. The first verification round agreed with 35 of the 40 outcomes; in reply six outcomes changed, four of them from blocked to the outcomes the verifier proposed, and `fig3-acc-pcc-rsc-connectivity` was kept as reproduced where the verifier had partially reproduced. The second round, which accepted that outcome, also agreed with 35, and the author kept three of the five disputed outcomes (`fig3-correlation-counts`, `fig3-dmln-auditory-networks` and `fig3-left-networks-not-interconnected`) with the disagreement recorded. The author then proposed four changes, and a third round reviewed those claims and agreed with three: `fig2a-fifteen-networks` became not reproduced, and `fig3-pcc-rsc-lapc` and `fig3-cgcn-mgb-negative` became blocked. `fig3-acc-lapc-connectivity` stays partially reproduced, as the verifier held, with the proposal to block it on record. It pins version 1.0.2. The paper, Washington and colleagues, "Auditory cortical regions show resting-state functional connectivity with the default mode-like network in echolocating bats" (PNAS, doi:10.1073/pnas.2306029121), scans nine pale spear-nosed bats under medetomidine at 7 T, finds 15 resting-state networks by group ICA, and reports that two midline networks, ACC and PCC-RSC-IC-Hpc, form a default mode-like network whose anterior node correlates with the left auditory and parietal network LAPC and not with its right counterpart RAPC, and that ultrasonic noise activates the auditory brainstem and deactivates cortex. The claims were written from the version of record and its supplement, with main Figures 1 to 4 read from their legends only; the paper links no code. The correlations between networks, the seed analysis, the tSNR and the noise contrasts could be tested, on eight bats at rest and six with noise. The nine claims on overlap with named regions, the two on RAPC, the five on the jack-knife runs and the two on echolocation and on scanner sound could not, nor could four that need networks the runs do not find reliably. ACC with PCC-RSC-IC-Hpc reproduces at mean Fisher Z 0.350, P = 0.030, against 0.3029 and 0.01, and ACC with LAPC is partial at Z 0.248, P = 0.0042, against 0.2803 and 0.0008, as it does not survive FDR. 26 pairs are positive and 4 negative, and 1 and 0 after FDR, against 24, 13, 10 and 6 in the paper. ACC with PCC-PPC-RAC has Z 0.171 against 0.4086, and the whole-brain tSNR is 46.20 against 139.74, a gap that is not explained. Four of the five seed claims are partial and one is blocked, and the noise claims are partial too: noise raises the signal in two midbrain clusters (peak T 8.2 and 7.1) and lowers it in lateral cortex on both sides (6.9 and 6.5), but the regions cannot be named, and the direction rests on the assumption that the first block starts after 16 s of silence, which was tried after the two placements the claims file names had been seen to reverse the paper's contrasts. Round 1 found that the main analysis placed the runs by their headers alone, without the paper's nonlinear normalization, and had been chosen after both versions were seen, that four claims were wrongly blocked, and that cluster P-values at T = 1 are not valid; in reply the main analysis became the paper's route, on a template rebuilt from the T2 scans of 13 bats, and the outcomes no longer use those P-values. Round 2 found that the text described another execution than the one printed: rounding differed between two processors by about 1e-7 mm, the registration enlarged it, and the ICA settled on different networks. The arithmetic was then pinned and the route run seven times, the main run and six repeats; the runs find 7 to 10 of the 15 labels, and only ACC, BG and L-Hpc-MGB in all. The one reproduced claim holds in 4 of the 7 runs, not all on the same component. The `fig2a-fifteen-networks` outcome is a close call: the two highest peaks lie on the midline in every run, but the label rule, the attempt's own, gives PCC-RSC-IC-Hpc to a weaker component in five, two of them by 0.11 mm of total distance. The author asked a reader no questions. The notebook ran in 1,093 s at first, and the final full run took 37 minutes, after one run in the last revision failed when a worker process was killed, most likely for lack of memory in the noise fit.

The resting-state run of Bat 4 (sub-10) and the noise runs of Bats 3, 7 and 9 (sub-9, sub-13 and sub-1) are not in the dataset, which the README does not say, and the echolocation runs are absent too, so the group ICA cannot be made on the paper's sample and eight of its nine jack-knife runs cannot be formed (major). The study template and the authors' delineations of cortical regions, subcortical structures and auditory subfields are not deposited, which blocks nine claims, and the paper does not say where they are (major). The noise runs have no events files or onsets and last 32 s longer than the 100 blocks of 16 s, and where that time falls reverses the sign of every contrast; the data fit a first noise block after 16 s of silence best, by log likelihood gains of 9.9 and 17.1 over the other two placements (major). The noise runs are not raw, though the dataset is labelled raw: they are realigned, resampled to an 81 x 101 x 71 grid from an acquisition of 64 x 64 x 10 and masked, with no file saying which steps were applied (major). The axial and coronal labels of the T2 scans of sub-2 are swapped, and the axial and coronal T2 files of sub-6 are the same image, so its axial scan is missing (both major). Voxel sizes in the headers are ten times too large (minor). In the paper, the data statement names OpenNeuro ds005229, which refused anonymous access on 2026-12-26, and the preprocessing section counts eight bats where the rest of the paper counts nine. Eight questions are put to the paper's authors: when the first noise block started and what filled the extra 32 s, where the template and delineations can be had, the GIFT version and settings with the rule for labels, the map thresholds behind the overlap percentages and penetrance maps, the seed ROI size, Z method and ROI positions, the group model, cluster threshold and haemodynamic model of Figure 4, how tSNR was computed, and at what stage the noise runs were normalized and smoothed.

The author's points on the protocol: no blocking reason covers a network that fails to emerge, and `other` was used, or `data_missing` where the paper says the network needs Bat 4; a claim that depends on a blocked one is blocked by rule even when its own criterion could still give partial; it does not say how to judge a criterion that is only half testable, and partial was used for the midline claim; it does not cover data that favour a reading the claims file does not list, as with the noise timing, which was adopted as an assumption with the file's two readings shown; `measured` cannot be given when one expected value cannot be obtained, and it was left out; the severity examples suggest critical for the T2 label problems where the definition does not, as the headers and checksums show them, and major was used; it does not say how to handle a choice between variants made after seeing both, which was disclosed; and it does not cover seeds inside third-party tools, where the registration seed was fixed.

**Summary**

The paper's proposed default mode-like network in bats held up only in part in this data: its anterior and posterior midline nodes were correlated as reported, but in only 4 of 7 analysis runs. The anterior node's link to the left auditory and parietal network was positive but did not survive correction. Its preference for that network over the right one could not be tested, because one bat's resting scan is missing. The full set of networks did not reproduce, as the posterior node could not be identified reliably and the paper gives no labelling rule. Ultrasonic noise activated the midbrain and deactivated lateral cortex, partly matching the paper, but the direction rests on an assumed stimulus onset.

## End of run

15 turns, 2 minutes, $1.60 at API prices, result: success.
