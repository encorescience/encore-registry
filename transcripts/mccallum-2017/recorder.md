# mccallum-2017 · recorder · run 51986436021

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py mccallum-2017; ls -la transcripts/mccallum-2017 summaries | head -40
```

```
<persisted-output>
Output too large (38.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/blxqrs7c8.txt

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
cat attempts/mccallum-2017-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'mccallum' in v.lower() or v=='SPARC:48' for v in o.values()): print(json.dumps(o,indent=1)); return
        for k,v in o.items():
            if k in('SPARC:48','mccallum-2017'): print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (63.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/b9zt2req3.txt

Preview (first 2KB):
schema_version: 3
id: mccallum-2017-01
datasets:
- archive: sparc
  id: '48'
  version: '1'
  doi: 10.26275/t4ng-2zm6
  relation: primary
paper: doi:10.1038/s41598-017-10639-w
date: 2026-12-26
entry: mccallum-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mccallum-2017.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/mccallum-2017/*-report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/bbctucewd.txt

Preview (first 2KB):
# Claims for McCallum, Sui, Qiu, Marmerstein, Zheng, Eggers, Hu, Dai & Durand (2017), Scientific
# Reports, on SPARC dataset 48 (same title, version 1, doi:10.26275/t4ng-2zm6).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as open-access JATS from Europe PMC (PMC5601469), with main
# text, Methods, legends and Tables 1 and 2, and the text of the Supplementary Information PDF
# (Supplementary Figures 1 to 7), both in paper/10.1038-s41598-017-10639-w.txt. No PDF or image
# was supplied, and attempts to fetch the figures from the publisher, PMC and Europe PMC were
# refused, so NO FIGURE WAS SEEN. What only an image holds is therefore missing here: the table
# inside Figure 3d (firing rate of each group before, at the end of and after hypoxia, with
# standard deviations), and the plotted values of Figures 2a, 4, 5 and 8. No expected value
# below stands for them.
#
# Code: the paper links no code of its own. Its MATLAB clustering algorithm (fuzzy c-means) is
# described in the Methods and not published there. It names the public package UltraMegaSort2000
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/bb47mztg0.txt

Preview (first 2KB):
=== transcripts/mccallum-2017/author-report.md
The attempt on McCallum et al. (2017) is finished. Of 30 claims, 7 are reproduced, 3 partially reproduced, 6 not reproduced and 14 blocked. The entry passes its checks and runs from a clean environment, and the handover package is built. I have not verified my own work, and nothing is committed.

**Main result.** The response to hypoxia is clear on all three days. The two spike groups are not distinct clusters, though: spike amplitudes form one continuous distribution, which fuzzy c-means (fcm) cuts in half. During hypoxia the total spike rate stays the same (13.31 and 13.15 per second), while the median spike height rises from 10.05 to 13.10 µV.

## 1. Outcomes

"Assumed" marks an outcome that rests on a choice the paper leaves open.

| Claim | Outcome | Leading reading |
|---|---|---|
| fig3c-two-groups | Not reproduced (assumed) | 0 of 3 days within the overlap limits |
| fig3d-group1-falls | Reproduced (assumed) | −6.00 spikes/s, p = 3.3e-05 |
| fig3d-group1-recovers | Reproduced (assumed) | +4.40, p = 9.7e-05 |
| fig3d-group1-returns-to-baseline | Not reproduced (assumed) | −0.93, p = 0.030; fragile, as 13 of 16 readings find no difference |
| fig3d-group2-rises | Reproduced | +5.65, p = 0.0005 |
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/blxqrs7c8.txt",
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
[... 531 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/b9zt2req3.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: mccallum-2017-01
3	datasets:
4	- archive: sparc
5	  id: '48'
6	  version: '1'
7	  doi: 10.26275/t4ng-2zm6
8	  relation: primary
9	paper: doi:10.1038/s41598-017-10639-w
10	date: 2026-12-26
11	entry: mccallum-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 991 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/bbctucewd.txt",
 "allow_large": true
}
```

```
1	# Claims for McCallum, Sui, Qiu, Marmerstein, Zheng, Eggers, Hu, Dai & Durand (2017), Scientific
2	# Reports, on SPARC dataset 48 (same title, version 1, doi:10.26275/t4ng-2zm6).
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
5	#
6	# Text read: the version of record as open-access JATS from Europe PMC (PMC5601469), with main
7	# text, Methods, legends and Tables 1 and 2, and the text of the Supplementary Information PDF
8	# (Supplementary Figures 1 to 7), both in paper/10.1038-s41598-017-10639-w.txt. No PDF or image
9	# was supplied, and attempts to fetch the figures from the publisher, PMC and Europe PMC were
10	# refused, so NO FIGURE WAS SEEN. What only an image holds is therefore missing here: the table
11	# inside Figure 3d (firing rate of each group before, at the end of and after hypoxia, with
12	# standard deviations), and the plotted values of Figures 2a, 4, 5 and 8. No expected value
13	# below stands for them.
14	#
15	# Code: the paper links no code of its own. Its MATLAB clustering algorithm (fuzzy c-means) is
16	# described in the Methods and not published there. It names the public package UltraMegaSort2000
17	# (UMS2000; Hill et al., reference 41) and the functions of it that gave Tables 1 and 2. The
18	# copy at github.com/danamics/UMS2K, commit 07e99b11e12a874d044e1367e548baeeb63e507b, was read
19	# for what those functions compute and for the package defaults. The paper does not say which
20	# version or parameters it used. The package's default correlation bin (2 ms) and maximum lag
[... 593 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0e48a22c-f645-47b7-96b6-6949b381ff88/tool-results/bb47mztg0.txt",
 "allow_large": true
}
```

```
1	=== transcripts/mccallum-2017/author-report.md
2	The attempt on McCallum et al. (2017) is finished. Of 30 claims, 7 are reproduced, 3 partially reproduced, 6 not reproduced and 14 blocked. The entry passes its checks and runs from a clean environment, and the handover package is built. I have not verified my own work, and nothing is committed.
3	
4	**Main result.** The response to hypoxia is clear on all three days. The two spike groups are not distinct clusters, though: spike amplitudes form one continuous distribution, which fuzzy c-means (fcm) cuts in half. During hypoxia the total spike rate stays the same (13.31 and 13.15 per second), while the median spike height rises from 10.05 to 13.10 µV.
5	
6	## 1. Outcomes
7	
8	"Assumed" marks an outcome that rests on a choice the paper leaves open.
9	
10	| Claim | Outcome | Leading reading |
11	|---|---|---|
12	| fig3c-two-groups | Not reproduced (assumed) | 0 of 3 days within the overlap limits |
13	| fig3d-group1-falls | Reproduced (assumed) | −6.00 spikes/s, p = 3.3e-05 |
14	| fig3d-group1-recovers | Reproduced (assumed) | +4.40, p = 9.7e-05 |
15	| fig3d-group1-returns-to-baseline | Not reproduced (assumed) | −0.93, p = 0.030; fragile, as 13 of 16 readings find no difference |
16	| fig3d-group2-rises | Reproduced | +5.65, p = 0.0005 |
17	| fig3d-group2-recovers | Reproduced | −3.99, p = 0.00049 |
18	| fig3d-group2-above-baseline | Partially reproduced (assumed) | +0.71, p = 0.063 |
19	| fig3-hypoxia-repeatable-days | Reproduced | 3 of 3 days, 11 of 11 events |
20	| table1-refractory-below-017 | Not reproduced (assumed) | 2 of 6 values below 0.17 |
[... 352 more lines not kept]
```

**Agent**

The dataset entry did not print, so I'll look it up directly, along with the summaries' conventions.

**Agent calls Bash**

```bash
grep -n -i -B12 -A12 't4ng-2zm6\|SPARC:48"\|10639' targets/dandisets.json | head -80; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
cat summaries/README.md summaries/a{dams-2017,imon-2019,lasfour-2024,llen-2026,lonso-2020}-01.md; ls questions/mccallum-2017.yaml docs/pilot-notes/mccallum* summaries/mccallum*; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la targets; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(d['source'],d['counts'])
t=d['targets']; it=list(t.items()) if isinstance(t,dict) else list(enumerate(t))
print(len(it)); print(json.dumps(it[0])[:1500])
for k,v in it:
    s=json.dumps(v).lower()
    if 'sparc' in s or 'mccallum' in s or 's41598-017-10639' in s: print(k,json.dumps(v)[:3000])
E
grep -rln -i 'sparc:48\b\|mccallum\|t4ng-2zm6' --include=* . --exclude-dir=.git | head -30
```

**Agent calls Bash**

```bash
grep -il sparc docs/pilot-notes/*.md | head; grep -n -i 'catalystneuro\|dandisets.json' docs/agents/recorder.md docs/archives/*parc* 2>/dev/null | head -20
```

```
total 6252
drwxr-xr-x  2 runner runner    4096 Dec 26 18:02 .
drwxr-xr-x 19 runner runner    4096 Dec 26 18:02 ..
-rw-r--r--  1 runner runner  237365 Dec 26 18:02 contributors.yaml
-rw-r--r--  1 runner runner  102352 Dec 26 18:02 crcns.json
-rw-r--r--  1 runner runner  327650 Dec 26 18:02 dandisets.json
-rw-r--r--  1 runner runner   45619 Dec 26 18:02 description_papers.yaml
-rw-r--r--  1 runner runner  225038 Dec 26 18:02 dryad.json
-rw-r--r--  1 runner runner  568070 Dec 26 18:02 ebrains.json
-rw-r--r--  1 runner runner   20402 Dec 26 18:02 ebrains_choices.yaml
-rw-r--r--  1 runner runner   57052 Dec 26 18:02 figshare.json
-rw-r--r--  1 runner runner  115428 Dec 26 18:02 openneuro.json
-rw-r--r--  1 runner runner 1553148 Dec 26 18:02 osf.json
-rw-r--r--  1 runner runner 1371306 Dec 26 18:02 physionet.json
-rw-r--r--  1 runner runner    2620 Dec 26 18:02 pilot.yaml
-rw-r--r--  1 runner runner   40389 Dec 26 18:02 reuse.yaml
-rw-r--r--  1 runner runner    3454 Dec 26 18:02 reuse_datasets.json
-rw-r--r--  1 runner runner 1611235 Dec 26 18:02 sparc.json
-rw-r--r--  1 runner runner   91188 Dec 26 18:02 zenodo.json
https://api.dandiarchive.org/api {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}
[... 34 more lines not kept]
```

```
docs/pilot-notes/lohani-2022-01.md
docs/pilot-notes/pelot-2020-01.md
docs/pilot-notes/pelot-2020-02.md
docs/pilot-notes/xia-2021-01.md
docs/agents/recorder.md:3:1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
docs/agents/recorder.md:5:   - Second paragraph: the findings about the dataset, the most consequential first. If the `catalystneuro` field is not empty, open with "The dataset was converted by CatalystNeuro (<repository>)." Keep every number you give exactly as the record states it.
```

**Agent**

SPARC:48 has no entry in `targets/dandisets.json`, which lists only DANDI datasets, so the notes will leave out the CatalystNeuro sentence.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/mccallum-2017-01.md <<'E'
# mccallum-2017, McCallum et al. 2017

Seven claims reproduced on the dataset, four partially, five not reproduced and
14 blocked, all for missing data. Twelve outcomes rest on an assumption, most
on the spike threshold, which the paper calls "user-specified" and does not
give (3.9 SD, the default of UltraMegaSort2000, was used), or on the quality
measures being those of the fuzzy c-means clusters and not of clusters
separated by hand in that package. The first verification round agreed with 29
of the 30 outcomes and gave `fig4a-pc-stable` as partially reproduced where the
record had reproduced; the author took it. The second round agreed with all 30,
and nothing was proposed after it, so there was no third round. It pins version
1, the only version. The paper, McCallum, Sui, Qiu et al. (Scientific Reports,
doi:10.1038/s41598-017-10639-w), implants carbon nanotube (CNT) yarn electrodes
in rat nerves and reports two distinct groups of spikes in the glossopharyngeal
nerve that respond to hypoxia in opposite directions on days 7, 10 and 16,
vagus recordings up to 16 weeks, stable impedance and SNR over 10 weeks, thin
encapsulation and sciatic stimulation thresholds. Only the glossopharyngeal
claims could be tested. The claims were written from the version of record and
the text of its supplement; no figure was seen, so the firing rates in the
table inside Figure 3d could not be compared. The response to hypoxia
reproduces: over 11 events Group 1 falls from 9.93 to 3.93 spikes/s (p =
3.3e-05) and Group 2 rises from 3.38 to 9.03 (p = 0.0005), in these directions
on all three days, and both move back during recovery. The rise and recovery of
Group 2 hold in every reading, but with the threshold matched to Table 2 the
fall of Group 1 has p = 0.12 to 0.23. `fig3d-group1-returns-to-baseline` is not
reproduced on the leading reading (p = 0.030), a fragile result, as 13 of 16
readings find no difference, and `fig3d-group2-above-baseline` is partial (p =
0.063). The two groups are not distinct: no day has both within the overlap
limits, and the amplitudes form one continuous distribution that the clustering
cuts in two. With all spikes together the rate does not change (13.31 and 13.15
per second) while the median height rises from 10.05 to 13.10 uV, so the
opposite changes can come from spikes growing across the boundary between the
groups. The refractory claims of Table 1 and Figure 4 also fail, with 2 of 6
fractions below 0.17 and, on day 10, 96 violations in Group 1 against 13 in
Group 2, and the first five principal components hold 0.965 to 0.980 of the
variance per day, not above 99%. These cluster results do not show that
clusters separated by hand would fail. The upward trend of the day-10
cross-correlation reproduces with weak support (p = 0.0066, but 0.74 with the
matched threshold), and `snr-above-10db` is partial because there is no vagus
recording. Round 1 found an error in the port of the undetected-spike measure,
that repeat detections had not been checked, that the text did not mention the
hand separation, and that centring each day's scores makes the test of Figure
4a pass almost by construction; in reply the port was corrected, variants with a
dead time were added and uncentred scores were adopted. Round 2 found two
assumptions not stated and sentences the outputs did not support, which were
corrected, and `fig3-hypoxia-repeatable-days` was then marked as resting on the
threshold. The author asked a reader no questions. The author's work finished
at 16:12 UTC, and the notebook took about 2 minutes at first; the later runs of
the entry took 187 s and 136 s.

The dataset holds only the hypoxia recordings of the glossopharyngeal nerve of
one rat (major): the vagus recordings, the 10 week impedance and SNR series, the
sciatic stimulation thresholds, the bench tests and the histology are not in it,
which blocks 14 of the 30 claims, and the spike times, thresholds, clustering
code and blood oxygen values of the hypoxia experiment are also missing, though
the readme and the description call the dataset complete. The other findings are
minor. Each file has two sets of eight amplifier channels, and only a comment in
`run_Intan_postProcess.m` says that channels 1 to 8 are the nerve and 9 to 16 a
control electrode just outside it, which the paper does not mention. The hypoxia
trigger drops below 3 V within an event or flickers at its edges in four of
seven recordings, for up to 0.59 s, so the rule of the authors' script alone
gives more than the 11 events; joining drops shorter than 1 s gives 11. The
source manifest gives 15:05:59 as the start of a recording whose file name gives
13:05:59, and the readme says that the primary folder includes MATLAB files
where it holds only Intan .rhd files. Every recording is deposited twice, under
`files/primary` and `files/source`, with the same name and checksum (7
recordings in 14 files). Three questions are put to the paper's authors: which
spike threshold was used on each day and which clusters are behind Tables 1 and
2 and Figure 4; which recovery interval, 2 s window, rate measure and unit of
clustering were used; and whether the principal components of Figure 4a were
computed for each day or for all days together, and on centred waveforms.

The author's points on the protocol: it does not say what happens to a claim
whose `depends_on` claim is not reproduced, and all were tested; the claims file
gives no search range for the threshold matched to Table 2, and the match is not
unique, so 2.5 to 8 SD was searched; a further threshold, from the spike counts
that Table 2's censored fractions imply, was shown as a variant that decides
nothing; it does not rank code found in the dataset, and the authors' filtering
script was used only for details the paper leaves open; the claims file judges
the return to baseline on the leading readings alone though most others
disagree, which was followed and the result called fragile; it is unclear when
to mark `assumed` if all tested readings agree but an untestable one remains,
and those outcomes were marked; and the severity table lists one recording
deposited as two as critical, but these copies share a name and checksum and
were rated minor.
E
cat > summaries/mccallum-2017-01.md <<'E'
The paper's finding that hypoxia lowers the firing of one group of spikes in the rat glossopharyngeal nerve and raises that of another, on all three recording days, held up in this data, though the fall depends on a spike threshold the paper does not give. That the two groups are distinct did not reproduce: spike amplitudes formed one continuous distribution, though the paper may have used clusters separated by hand. Both groups moved back towards their earlier rates after hypoxia. The wider case for carbon nanotube yarn electrodes, including stable impedance and signal quality over 10 weeks, vagus recordings, thin encapsulation and stimulation thresholds, could not be tested, because the dataset holds only the hypoxia recordings of one rat.
E
wc -w summaries/mccallum-2017-01.md; wc docs/pilot-notes/mccallum-2017-01.md; grep -niE '—|–|rather|\*\*' docs/pilot-notes/mccallum-2017-01.md summaries/mccallum-2017-01.md; git status --short docs summaries attempts claims entries targets
```

```
120 summaries/mccallum-2017-01.md
  85 1064 6232 docs/pilot-notes/mccallum-2017-01.md
?? docs/pilot-notes/mccallum-2017-01.md
?? summaries/mccallum-2017-01.md
```

**Agent**

The summary is exactly 120 words, so I'll trim it to get under the limit.

**Agent calls Bash**

```bash
cat > summaries/mccallum-2017-01.md <<'E'
The paper's finding that hypoxia lowers the firing of one group of spikes in the rat glossopharyngeal nerve and raises that of another, on all three recording days, held up in this data, though the fall depends on a spike threshold the paper does not give. That the two groups are distinct did not reproduce: spike amplitudes formed one continuous distribution, but the paper may have used clusters separated by hand. Both groups moved back towards their earlier rates after hypoxia. The wider case for carbon nanotube yarn electrodes, including stable impedance and signal quality over 10 weeks, vagus recordings, thin encapsulation and stimulation thresholds, could not be tested, as the dataset holds only one rat's hypoxia recordings.
E
wc -w summaries/mccallum-2017-01.md; cat docs/pilot-notes/mccallum-2017-01.md
```

```
118 summaries/mccallum-2017-01.md
# mccallum-2017, McCallum et al. 2017

Seven claims reproduced on the dataset, four partially, five not reproduced and
14 blocked, all for missing data. Twelve outcomes rest on an assumption, most
on the spike threshold, which the paper calls "user-specified" and does not
give (3.9 SD, the default of UltraMegaSort2000, was used), or on the quality
measures being those of the fuzzy c-means clusters and not of clusters
separated by hand in that package. The first verification round agreed with 29
of the 30 outcomes and gave `fig4a-pc-stable` as partially reproduced where the
record had reproduced; the author took it. The second round agreed with all 30,
and nothing was proposed after it, so there was no third round. It pins version
1, the only version. The paper, McCallum, Sui, Qiu et al. (Scientific Reports,
doi:10.1038/s41598-017-10639-w), implants carbon nanotube (CNT) yarn electrodes
in rat nerves and reports two distinct groups of spikes in the glossopharyngeal
nerve that respond to hypoxia in opposite directions on days 7, 10 and 16,
vagus recordings up to 16 weeks, stable impedance and SNR over 10 weeks, thin
encapsulation and sciatic stimulation thresholds. Only the glossopharyngeal
claims could be tested. The claims were written from the version of record and
the text of its supplement; no figure was seen, so the firing rates in the
[... 66 more lines not kept]
```

**Agent**

I wrote the notes and the summary, and changed no other files. SPARC:48 has no entry in `targets/dandisets.json`, which lists only DANDI datasets. With no `catalystneuro` field to read, the notes don't say whether CatalystNeuro converted the dataset.

**`docs/pilot-notes/mccallum-2017-01.md`**

# mccallum-2017, McCallum et al. 2017

Seven claims reproduced on the dataset, four partially, five not reproduced and
14 blocked, all for missing data. Twelve outcomes rest on an assumption, most
on the spike threshold, which the paper calls "user-specified" and does not
give (3.9 SD, the default of UltraMegaSort2000, was used), or on the quality
measures being those of the fuzzy c-means clusters and not of clusters
separated by hand in that package. The first verification round agreed with 29
of the 30 outcomes and gave `fig4a-pc-stable` as partially reproduced where the
record had reproduced; the author took it. The second round agreed with all 30,
and nothing was proposed after it, so there was no third round. It pins version
1, the only version. The paper, McCallum, Sui, Qiu et al. (Scientific Reports,
doi:10.1038/s41598-017-10639-w), implants carbon nanotube (CNT) yarn electrodes
in rat nerves and reports two distinct groups of spikes in the glossopharyngeal
nerve that respond to hypoxia in opposite directions on days 7, 10 and 16,
vagus recordings up to 16 weeks, stable impedance and SNR over 10 weeks, thin
encapsulation and sciatic stimulation thresholds. Only the glossopharyngeal
claims could be tested. The claims were written from the version of record and
the text of its supplement; no figure was seen, so the firing rates in the
table inside Figure 3d could not be compared. The response to hypoxia
reproduces: over 11 events Group 1 falls from 9.93 to 3.93 spikes/s (p =
3.3e-05) and Group 2 rises from 3.38 to 9.03 (p = 0.0005), in these directions
on all three days, and both move back during recovery. The rise and recovery of
Group 2 hold in every reading, but with the threshold matched to Table 2 the
fall of Group 1 has p = 0.12 to 0.23. `fig3d-group1-returns-to-baseline` is not
reproduced on the leading reading (p = 0.030), a fragile result, as 13 of 16
readings find no difference, and `fig3d-group2-above-baseline` is partial (p =
0.063). The two groups are not distinct: no day has both within the overlap
limits, and the amplitudes form one continuous distribution that the clustering
cuts in two. With all spikes together the rate does not change (13.31 and 13.15
per second) while the median height rises from 10.05 to 13.10 uV, so the
opposite changes can come from spikes growing across the boundary between the
groups. The refractory claims of Table 1 and Figure 4 also fail, with 2 of 6
fractions below 0.17 and, on day 10, 96 violations in Group 1 against 13 in
Group 2, and the first five principal components hold 0.965 to 0.980 of the
variance per day, not above 99%. These cluster results do not show that
clusters separated by hand would fail. The upward trend of the day-10
cross-correlation reproduces with weak support (p = 0.0066, but 0.74 with the
matched threshold), and `snr-above-10db` is partial because there is no vagus
recording. Round 1 found an error in the port of the undetected-spike measure,
that repeat detections had not been checked, that the text did not mention the
hand separation, and that centring each day's scores makes the test of Figure
4a pass almost by construction; in reply the port was corrected, variants with a
dead time were added and uncentred scores were adopted. Round 2 found two
assumptions not stated and sentences the outputs did not support, which were
corrected, and `fig3-hypoxia-repeatable-days` was then marked as resting on the
threshold. The author asked a reader no questions. The author's work finished
at 16:12 UTC, and the notebook took about 2 minutes at first; the later runs of
the entry took 187 s and 136 s.

The dataset holds only the hypoxia recordings of the glossopharyngeal nerve of
one rat (major): the vagus recordings, the 10 week impedance and SNR series, the
sciatic stimulation thresholds, the bench tests and the histology are not in it,
which blocks 14 of the 30 claims, and the spike times, thresholds, clustering
code and blood oxygen values of the hypoxia experiment are also missing, though
the readme and the description call the dataset complete. The other findings are
minor. Each file has two sets of eight amplifier channels, and only a comment in
`run_Intan_postProcess.m` says that channels 1 to 8 are the nerve and 9 to 16 a
control electrode just outside it, which the paper does not mention. The hypoxia
trigger drops below 3 V within an event or flickers at its edges in four of
seven recordings, for up to 0.59 s, so the rule of the authors' script alone
gives more than the 11 events; joining drops shorter than 1 s gives 11. The
source manifest gives 15:05:59 as the start of a recording whose file name gives
13:05:59, and the readme says that the primary folder includes MATLAB files
where it holds only Intan .rhd files. Every recording is deposited twice, under
`files/primary` and `files/source`, with the same name and checksum (7
recordings in 14 files). Three questions are put to the paper's authors: which
spike threshold was used on each day and which clusters are behind Tables 1 and
2 and Figure 4; which recovery interval, 2 s window, rate measure and unit of
clustering were used; and whether the principal components of Figure 4a were
computed for each day or for all days together, and on centred waveforms.

The author's points on the protocol: it does not say what happens to a claim
whose `depends_on` claim is not reproduced, and all were tested; the claims file
gives no search range for the threshold matched to Table 2, and the match is not
unique, so 2.5 to 8 SD was searched; a further threshold, from the spike counts
that Table 2's censored fractions imply, was shown as a variant that decides
nothing; it does not rank code found in the dataset, and the authors' filtering
script was used only for details the paper leaves open; the claims file judges
the return to baseline on the leading readings alone though most others
disagree, which was followed and the result called fragile; it is unclear when
to mark `assumed` if all tested readings agree but an untestable one remains,
and those outcomes were marked; and the severity table lists one recording
deposited as two as critical, but these copies share a name and checksum and
were rated minor.

**`summaries/mccallum-2017-01.md`** (118 words)

The paper's finding that hypoxia lowers the firing of one group of spikes in the rat glossopharyngeal nerve and raises that of another, on all three recording days, held up in this data, though the fall depends on a spike threshold the paper does not give. That the two groups are distinct did not reproduce: spike amplitudes formed one continuous distribution, but the paper may have used clusters separated by hand. Both groups moved back towards their earlier rates after hypoxia. The wider case for carbon nanotube yarn electrodes, including stable impedance and signal quality over 10 weeks, vagus recordings, thin encapsulation and stimulation thresholds, could not be tested, as the dataset holds only one rat's hypoxia recordings.

## End of run

14 turns, 1 minutes, $1.08 at API prices, result: success.
