# peng-2018 · recorder · run 52815782197

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; ls docs/pilot-notes summaries transcripts/peng-2018; python tools/readme_row.py peng-2018; for f in $(ls summaries/*.md | tail -n 3); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (68.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20766e75-b87c-4d31-a154-079c70a498c5/tool-results/bfy90rfrs.txt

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
cat attempts/peng-2018-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if 'ds005777' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o,indent=1)); return
        for k,v in o.items():
            if 'ds005777' in k: print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/peng-2018.yaml
```

```
<persisted-output>
Output too large (126.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20766e75-b87c-4d31-a154-079c70a498c5/tool-results/bxv0ecids.txt

Preview (first 2KB):
schema_version: 3
id: peng-2018-01
datasets:
- archive: openneuro
  id: ds005777
  version: 1.0.1
  doi: 10.18112/openneuro.ds005777.v1.0.1
  relation: primary
paper: doi:10.3389/fnhum.2018.00394
date: 2026-12-30
entry: peng-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20766e75-b87c-4d31-a154-079c70a498c5/tool-results/bkkzivc2o.txt

Preview (first 2KB):
# Claims for Peng et al. (2018), "Morphine Attenuates fNIRS Signal Associated With Painful Stimuli
# in the Medial Frontopolar Cortex (medial BA 10)", Frontiers in Human Neuroscience 12:394,
# doi:10.3389/fnhum.2018.00394, tested on OPENNEURO:ds005777.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC6186992, open access JATS,
# flattened), main text with Methods and legends, and the supplement (Data_Sheet_1.docx,
# Supplementary Figures 1 to 21 and Supplementary Table 1). The stored text holds no main figures
# and no PDF was stored, so Figures 1 to 9 were read from the publisher's open PDF of the same
# article (frontiersin.org). The dataset's data and file list were not looked at. No analysis had
# been run when these criteria were written.
#
# Code. The paper links no analysis code. It names toolboxes only: HOMER2 (Huppert et al., 2009) for
# pre-processing and the HRF, nirs10 (Peng et al., 2014; built on SPM8 and NIRS-SPM) for the GLM, and
# G*Power 3.1 for power. No repository or commit was read. The Methods refer to Peng et al. (2018b)
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/peng-2018 && wc *; cat author-report.md; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20766e75-b87c-4d31-a154-079c70a498c5/tool-results/b8hdo1bov.txt

Preview (first 2KB):
    87   1091   6540 author-report.md
    32    539   3131 author-revise-1-report.md
  1867  19189 135190 author-revise-1.md
    27    425   2538 author-revise-2-report.md
  1409  11935  83062 author-revise-2.md
  4259  33966 256046 author.md
    25    369   2436 claims-check-report.md
   558   3627  25116 claims-check.md
    48    514   2846 claims-report.md
  1212   9992  65306 claims.md
   102   1954  11624 verifier-1-report.md
   647   5212  38315 verifier-1.md
    85   1235   7245 verifier-2-report.md
   550   4314  28376 verifier-2.md
 10908  94362 667771 total
The attempt on Peng et al. (2018) is finished. Of 31 claims, 14 are reproduced, 9 partially reproduced, 5 not reproduced and 3 blocked. The entry, the record (`attempts/peng-2018-01.yaml`) and the verifier handover are written, `tools/entry.py check` gives 0 errors, and nothing is committed.
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20766e75-b87c-4d31-a154-079c70a498c5/tool-results/b8hdo1bov.txt",
 "allow_large": true
}
```

```
1	    87   1091   6540 author-report.md
2	    32    539   3131 author-revise-1-report.md
3	  1867  19189 135190 author-revise-1.md
4	    27    425   2538 author-revise-2-report.md
5	  1409  11935  83062 author-revise-2.md
6	  4259  33966 256046 author.md
7	    25    369   2436 claims-check-report.md
8	   558   3627  25116 claims-check.md
9	    48    514   2846 claims-report.md
10	  1212   9992  65306 claims.md
11	   102   1954  11624 verifier-1-report.md
12	   647   5212  38315 verifier-1.md
13	    85   1235   7245 verifier-2-report.md
14	   550   4314  28376 verifier-2.md
15	 10908  94362 667771 total
16	The attempt on Peng et al. (2018) is finished. Of 31 claims, 14 are reproduced, 9 partially reproduced, 5 not reproduced and 3 blocked. The entry, the record (`attempts/peng-2018-01.yaml`) and the verifier handover are written, `tools/entry.py check` gives 0 errors, and nothing is committed.
17	
18	The main finding, a weaker medial BA 10 response 60 min after morphine, holds with a smaller effect (p = 0.043, paper 0.006). It depends on choices the paper does not state. Against placebo at 60 min it just misses (p = 0.0506, paper 0.03).
19	
20	## 1. Outcomes
[... 408 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20766e75-b87c-4d31-a154-079c70a498c5/tool-results/bfy90rfrs.txt",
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
[... 2145 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/peng-2018-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: peng-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds005777
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005777.v1.0.1
8	  relation: primary
9	paper: doi:10.3389/fnhum.2018.00394
10	date: 2026-12-30
11	entry: peng-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1739 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/peng-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for Peng et al. (2018), "Morphine Attenuates fNIRS Signal Associated With Painful Stimuli
2	# in the Medial Frontopolar Cortex (medial BA 10)", Frontiers in Human Neuroscience 12:394,
3	# doi:10.3389/fnhum.2018.00394, tested on OPENNEURO:ds005777.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by PubMed Central (PMC6186992, open access JATS,
8	# flattened), main text with Methods and legends, and the supplement (Data_Sheet_1.docx,
9	# Supplementary Figures 1 to 21 and Supplementary Table 1). The stored text holds no main figures
10	# and no PDF was stored, so Figures 1 to 9 were read from the publisher's open PDF of the same
11	# article (frontiersin.org). The dataset's data and file list were not looked at. No analysis had
12	# been run when these criteria were written.
13	#
14	# Code. The paper links no analysis code. It names toolboxes only: HOMER2 (Huppert et al., 2009) for
15	# pre-processing and the HRF, nirs10 (Peng et al., 2014; built on SPM8 and NIRS-SPM) for the GLM, and
16	# G*Power 3.1 for power. No repository or commit was read. The Methods refer to Peng et al. (2018b)
17	# for details of the HRF and short separation regression; that paper was not supplied or read.
18	#
19	# Data the paper used. 14 healthy right-handed men (22 to 37 years) in a double blind, randomized
20	# crossover of oral morphine (15 mg) and placebo, two visits 3 weeks to 2 months apart. 11 subjects
[... 645 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/readme_row.py peng-2018; git status --short; grep -n -B12 -A25 'ds005777' targets/dandisets.json | cut -c1-1500 | head -n 90
```

```
| [OPENNEURO:ds005777](https://openneuro.org/datasets/ds005777/versions/1.0.1) | [Peng et al. 2018](https://doi.org/10.3389/fnhum.2018.00394) | 16 | 8 | 4 | 3 | [`peng-2018`](entries/peng-2018) |
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
```

**Agent calls Bash**

```bash
cd  grep -n -m5 -o '.\{0,200\}005777.\{0,1500\}' targets/dandisets.json; head -c 1500 targets/dandisets.json; echo; ls targets; grep -rlE '005777' targets; grep -c openneuro -i targets/dandisets.json; cat summaries/README.md; git status --short docs summaries
```

**Agent calls Bash**

```bash
cd  tail -n 12 docs/pilot-notes/knierim-2000-02.md; grep -l 'ds00' docs/pilot-notes/*.md | head -3; wc -w $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)
```

```
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 698,
  "with_a_paper": 425,
  "with_a_published_version": 376,
  "papers": 411,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
[... 59 more lines not kept]
```

```
for the flat track and the EEG during the final revision, after round 2 had
read it, so the record still lists both; the next attempt will see the new
text.

The earlier attempt's transcripts are now in `transcripts/001754/attempt-01/`,
since the workflow writes every attempt's transcripts to the same paths. The
author's points on the protocol: the attempt schema has no field for an
earlier finding's status, so it marked each statement "Still present",
"Partly fixed" or "New" and listed the fixed ones in a comment; pinning
`draft` does not stop the attempt if the draft changes during it, which
happened here; and the protocol has no rule for an outcome that changes
because the data owner changed the data.
docs/pilot-notes/anjum-2024-01.md
docs/pilot-notes/capurro-2026-01.md
docs/pilot-notes/dimakopoulos-2022-01.md
 1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1227 docs/pilot-notes/agarwal-2018-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/n.txt <<'E'
Sixteen claims reproduced on the dataset, eight partially and four not reproduced, and three are blocked for missing data. All 28 tested outcomes rest on assumptions, at least on which subjects and channels of the files are those of the paper. The first verification round agreed with all 31 outcomes as they then stood; correcting the problems it reported changed three of them, `fig3b-lateral-pfc-no-response` and `fig4c-morphine-vs-placebo-60min` from not reproduced to reproduced and `fig8c-s1-morphine-attenuation` from partially reproduced to not reproduced. The second round agreed with all 31, the three changes included, and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Peng et al., "Morphine Attenuates fNIRS Signal Associated With Painful Stimuli in the Medial Frontopolar Cortex (medial BA 10)" (Frontiers in Human Neuroscience 12:394), gives 14 healthy men oral morphine (15 mg) and placebo in a double blind crossover, records fNIRS during noxious and innocuous electrical stimuli to the left thumb before the pill and 30, 60 and 90 min after it, and reports from 11 of them that the HbO decrease to noxious stimuli in medial BA 10 is attenuated by morphine, most at 60 min, and from five that the increase in right S1 is attenuated too. The claims were written from the version of record and the supplement, with the main figures read in the publisher's open PDF; the paper links no analysis code and leaves open, among other things, the artifact thresholds, the three discarded subjects, how a response is normalized and how the areas of the t-maps are bounded. Every fNIRS claim could be tested, and the three claims on pain ratings could not. The main finding holds with a smaller effect: the normalized BA 10 response goes from -0.50 before morphine to -0.19 at 60 min (one-tailed p = 0.044, paper 0.006). It holds under every artifact reading with the window mean and the larger extreme as divisor, and fails with the pre-scan nadir as divisor, with sub-017 in place of sub-018 (p = 0.24) and with all 14 subjects (p = 0.34). Against placebo at 60 min p = 0.047 (paper 0.03), where a threshold of 100, one step from the adopted 95, gives 0.051 and no reading passes a two-tailed test. The attenuation is largest at 60 min, placebo visits show the decrease in all four scans and no attenuation, and the response before morphine is nearly twice that before placebo (two-tailed p = 0.089), which makes the fall at 60 min easier to find. The group maps have no BA 10 cluster at 60 min after morphine, a result that several other choices turn to partial, and the placebo maps have one in three of four scans, one of them a single pixel. The minimum t-scores differ from the pre-scan at 60 min (p = 0.021) but not at 90 min (p = 0.139), and not between morphine and placebo (one-tailed p = 0.207). Post hoc power is 54.8% and 53.1% against 89% and 62%, and `fig6-innocuous-no-modulation` fails on one of 16 uncorrected pairs (p = 0.039). In S1, C18 and C19 are the strongest channels, but the fall after morphine misses significance at 30 min (p = 0.066) and 60 min (p = 0.074) in five subjects, though the means are close to the paper's and thresholds of 95 and 100 and the three readings the claims file lists would reproduce it; no reading gives five subjects with a clear S1 increase. `table1-trial-counts` is a weak test, as the threshold and the subjects were both fitted to Table 1. Round 1 found that a stimulus of sub-010 stored at 36 s was used without correction, that the threshold of 100 was not the one the stated rule selects and that the edges of the GLM filter needed checking; in reply the stimulus was taken as 360 s, the threshold became 95, which beats 100 by one stimulus (46 against 47), and every outcome was tabulated under the other choices, where seven claims never change. The record says that the files cannot show that the rule was fixed before the responses at 95 were seen. Round 2 found that the S1 analysis ignored the files' -1 marks without saying so, which was stated and run both ways with no outcome changed, and sentences the outputs did not support, which were corrected. The author asked a reader no questions. The notebook took 173 s at first and the final clean run 264 s. Three analysis cells failed once on an indexing bug, since fixed, and during development the author cached the raw recordings on disk against its instructions, and deleted the cache.

The dataset holds no pain ratings, which the paper collected from five subjects, and does not say which subjects gave them, so three claims cannot be tested (major). The files hold 14 subjects and do not say which 11 the paper analysed or which paper number each has (major): the counts in Table 1 point to sub-002, sub-011 and sub-017 as the ones left out, but some main results change when sub-017 takes the place of sub-018. Eight noxious stimuli in seven recordings carry the value -1 where all others carry 1, and the sidecar calls the column only a generic marker value (major); they look like exclusion marks, and in the three marked scans of subjects matched to the paper Table 1 counts 5, 5 and 2 stimuli out of 6, which fits. The files name channels by source and detector only, with no link to the paper's C1 to C24 (major); the probe layout fits two numberings, and the one by detector and then source gives three of the paper's four significant BA 10 channels and both of its S1 channels. sub-018 has a fifth recording, run-00, in its morphine visit with no description (major), and with it as the pre-scan the main within-visit comparison goes from p = 0.044 to 0.082. The other findings on the data are minor. In sub-010 session 1 run-02 a noxious stimulus is stored at 36 s, most likely 360 s with a digit lost, in both the SNIRF file and the events table, while the other 112 recordings have stimuli at 30, 60, up to 360 s; taken as stored it moves one S1 comparison from p = 0.066 to 0.034. Eight recordings are named task-TactilePerception and the others task-Electrical, and the stimulus types are spelled in two ways, mixed within two files. The README is a placeholder, the recording date in every SNIRF file is 2020-09-29, after the paper appeared, and the participants table has no age or sex. In the paper, the text counts 247 innocuous stimuli in placebo visits where Table 1 sums to 248, the Figure 6 legend places BA 10 responses over S1, and the panel titles of Supplementary Figure 15 conflict with its legend; Supplementary Table 1 counts fewer noxious stimuli than Table 1 for the same scans in total (184 against 218). Six questions are put to the paper's authors: which artifact thresholds were used and what the manual review changed, which three subjects were discarded and which dataset subject is each numbered one, how the nadir was measured and an increase told from a decrease when normalizing, which tests stand behind the comparisons that name none, how the maps were made and whether the nirs10 code can be shared, and what made an S1 increase clear and which artifact list was used for S1.

The author's points on the protocol: two criteria for morphine against placebo give no outcome for a result in the right direction that is not significant, and it was recorded as not reproduced, as a sibling criterion says; it does not cover tuning a free parameter to numbers that are also a claim, as was done with Table 1 and the artifact threshold; it does not say whether one attempt may use different readings for different claims, and S1 was given its own threshold by a rule fixed beforehand; the stored paper lacks the main figures, which were read in the publisher's open PDF and listed under `inputs`; the paper names a toolbox without a version, and with no HOMER2 source found to pin, the defaults were read in Homer3 at a fixed commit; the link-claim rule covers outside data only, so matching subjects to the paper's own table was given no link claim; and the suggested contrast for checking the clock did not settle it for this slow signal, so the timing was reported as consistent with a shared clock, not shown.
E
{ printf '# peng-2018, Peng et al. 2018\n\n'; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/peng-2018-01.md
cat > summaries/peng-2018-01.md <<'E'
The paper's main finding held up in this data, with a smaller effect, but the matching finding in somatosensory cortex did not. The drop in oxygenated haemoglobin that painful stimuli cause in the medial frontopolar cortex was weaker 60 min after morphine, both against the pre-drug scan (p = 0.044) and, narrowly, against placebo. Both results depend on which subjects are kept, which the paper does not specify. In right S1 the response also fell after morphine but missed significance in five subjects, and the result turns on artifact settings the paper does not give. The effect of morphine on pain ratings could not be tested, because the ratings are not in the dataset.
E
wc -w docs/pilot-notes/peng-2018-01.md summaries/peng-2018-01.md
grep -nPi '\brather\b|[^\x00-\x7F]|\*\*' docs/pilot-notes/peng-2018-01.md summaries/peng-2018-01.md; git status --short docs summaries; head -5 docs/pilot-notes/peng-2018-01.md
```

```
1438 docs/pilot-notes/peng-2018-01.md
 114 summaries/peng-2018-01.md
1552 total
?? docs/pilot-notes/peng-2018-01.md
?? summaries/peng-2018-01.md
# peng-2018, Peng et al. 2018

Sixteen claims reproduced on the dataset, eight partially and four not
reproduced, and three are blocked for missing data. All 28 tested outcomes
rest on assumptions, at least on which subjects and channels of the files are
```

**Agent**

# peng-2018, Peng et al. 2018

Sixteen claims reproduced on the dataset, eight partially and four not reproduced, and three are blocked for missing data. All 28 tested outcomes rest on assumptions, at least on which subjects and channels of the files are those of the paper. The first verification round agreed with all 31 outcomes as they then stood; correcting the problems it reported changed three of them, `fig3b-lateral-pfc-no-response` and `fig4c-morphine-vs-placebo-60min` from not reproduced to reproduced and `fig8c-s1-morphine-attenuation` from partially reproduced to not reproduced. The second round agreed with all 31, the three changes included, and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Peng et al., "Morphine Attenuates fNIRS Signal Associated With Painful Stimuli in the Medial Frontopolar Cortex (medial BA 10)" (Frontiers in Human Neuroscience 12:394), gives 14 healthy men oral morphine (15 mg) and placebo in a double blind crossover, records fNIRS during noxious and innocuous electrical stimuli to the left thumb before the pill and 30, 60 and 90 min after it, and reports from 11 of them that the HbO decrease to noxious stimuli in medial BA 10 is attenuated by morphine, most at 60 min, and from five that the increase in right S1 is attenuated too. The claims were written from the version of record and the supplement, with the main figures read in the publisher's open PDF; the paper links no analysis code and leaves open, among other things, the artifact thresholds, the three discarded subjects, how a response is normalized and how the areas of the t-maps are bounded. Every fNIRS claim could be tested, and the three claims on pain ratings could not. The main finding holds with a smaller effect: the normalized BA 10 response goes from -0.50 before morphine to -0.19 at 60 min (one-tailed p = 0.044, paper 0.006). It holds under every artifact reading with the window mean and the larger extreme as divisor, and fails with the pre-scan nadir as divisor, with sub-017 in place of sub-018 (p = 0.24) and with all 14 subjects (p = 0.34). Against placebo at 60 min p = 0.047 (paper 0.03), where a threshold of 100, one step from the adopted 95, gives 0.051 and no reading passes a two-tailed test. The attenuation is largest at 60 min, placebo visits show the decrease in all four scans and no attenuation, and the response before morphine is nearly twice that before placebo (two-tailed p = 0.089), which makes the fall at 60 min easier to find. The group maps have no BA 10 cluster at 60 min after morphine, a result that several other choices turn to partial, and the placebo maps have one in three of four scans, one of them a single pixel. The minimum t-scores differ from the pre-scan at 60 min (p = 0.021) but not at 90 min (p = 0.139), and not between morphine and placebo (one-tailed p = 0.207). Post hoc power is 54.8% and 53.1% against 89% and 62%, and `fig6-innocuous-no-modulation` fails on one of 16 uncorrected pairs (p = 0.039). In S1, C18 and C19 are the strongest channels, but the fall after morphine misses significance at 30 min (p = 0.066) and 60 min (p = 0.074) in five subjects, though the means are close to the paper's and thresholds of 95 and 100 and the three readings the claims file lists would reproduce it; no reading gives five subjects with a clear S1 increase. `table1-trial-counts` is a weak test, as the threshold and the subjects were both fitted to Table 1. Round 1 found that a stimulus of sub-010 stored at 36 s was used without correction, that the threshold of 100 was not the one the stated rule selects and that the edges of the GLM filter needed checking; in reply the stimulus was taken as 360 s, the threshold became 95, which beats 100 by one stimulus (46 against 47), and every outcome was tabulated under the other choices, where seven claims never change. The record says that the files cannot show that the rule was fixed before the responses at 95 were seen. Round 2 found that the S1 analysis ignored the files' -1 marks without saying so, which was stated and run both ways with no outcome changed, and sentences the outputs did not support, which were corrected. The author asked a reader no questions. The notebook took 173 s at first and the final clean run 264 s. Three analysis cells failed once on an indexing bug, since fixed, and during development the author cached the raw recordings on disk against its instructions, and deleted the cache.

The dataset holds no pain ratings, which the paper collected from five subjects, and does not say which subjects gave them, so three claims cannot be tested (major). The files hold 14 subjects and do not say which 11 the paper analysed or which paper number each has (major): the counts in Table 1 point to sub-002, sub-011 and sub-017 as the ones left out, but some main results change when sub-017 takes the place of sub-018. Eight noxious stimuli in seven recordings carry the value -1 where all others carry 1, and the sidecar calls the column only a generic marker value (major); they look like exclusion marks, and in the three marked scans of subjects matched to the paper Table 1 counts 5, 5 and 2 stimuli out of 6, which fits. The files name channels by source and detector only, with no link to the paper's C1 to C24 (major); the probe layout fits two numberings, and the one by detector and then source gives three of the paper's four significant BA 10 channels and both of its S1 channels. sub-018 has a fifth recording, run-00, in its morphine visit with no description (major), and with it as the pre-scan the main within-visit comparison goes from p = 0.044 to 0.082. The other findings on the data are minor. In sub-010 session 1 run-02 a noxious stimulus is stored at 36 s, most likely 360 s with a digit lost, in both the SNIRF file and the events table, while the other 112 recordings have stimuli at 30, 60, up to 360 s; taken as stored it moves one S1 comparison from p = 0.066 to 0.034. Eight recordings are named task-TactilePerception and the others task-Electrical, and the stimulus types are spelled in two ways, mixed within two files. The README is a placeholder, the recording date in every SNIRF file is 2020-09-29, after the paper appeared, and the participants table has no age or sex. In the paper, the text counts 247 innocuous stimuli in placebo visits where Table 1 sums to 248, the Figure 6 legend places BA 10 responses over S1, and the panel titles of Supplementary Figure 15 conflict with its legend; Supplementary Table 1 counts fewer noxious stimuli than Table 1 for the same scans in total (184 against 218). Six questions are put to the paper's authors: which artifact thresholds were used and what the manual review changed, which three subjects were discarded and which dataset subject is each numbered one, how the nadir was measured and an increase told from a decrease when normalizing, which tests stand behind the comparisons that name none, how the maps were made and whether the nirs10 code can be shared, and what made an S1 increase clear and which artifact list was used for S1.

The author's points on the protocol: two criteria for morphine against placebo give no outcome for a result in the right direction that is not significant, and it was recorded as not reproduced, as a sibling criterion says; it does not cover tuning a free parameter to numbers that are also a claim, as was done with Table 1 and the artifact threshold; it does not say whether one attempt may use different readings for different claims, and S1 was given its own threshold by a rule fixed beforehand; the stored paper lacks the main figures, which were read in the publisher's open PDF and listed under `inputs`; the paper names a toolbox without a version, and with no HOMER2 source found to pin, the defaults were read in Homer3 at a fixed commit; the link-claim rule covers outside data only, so matching subjects to the paper's own table was given no link claim; and the suggested contrast for checking the clock did not settle it for this slow signal, so the timing was reported as consistent with a shared clock, not shown.

---

The paper's main finding held up in this data, with a smaller effect, but the matching finding in somatosensory cortex did not. The drop in oxygenated haemoglobin that painful stimuli cause in the medial frontopolar cortex was weaker 60 min after morphine, both against the pre-drug scan (p = 0.044) and, narrowly, against placebo. Both results depend on which subjects are kept, which the paper does not specify. In right S1 the response also fell after morphine but missed significance in five subjects, and the result turns on artifact settings the paper does not give. The effect of morphine on pain ratings could not be tested, because the ratings are not in the dataset.

---

`targets/dandisets.json` has no entry for ds005777 (the dataset is listed in `targets/openneuro.json`), so there was no `catalystneuro` field to read and the notes say nothing about conversion.

## End of run

13 turns, 1 minutes, $1.43 at API prices, result: success.
