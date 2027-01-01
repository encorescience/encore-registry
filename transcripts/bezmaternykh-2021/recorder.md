# bezmaternykh-2021 · recorder · run 53099805101

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py bezmaternykh-2021; ls -la transcripts/bezmaternykh-2021/ summaries | head -60; wc attempts/bezmaternykh-2021-01.yaml claims/bezmaternykh-2021.yaml transcripts/bezmaternykh-2021/*.md
```

**Agent calls Bash**

```bash
cat claims/bezmaternykh-2021.yaml; grep -n -B3 -A25 -E 'ds003007|ds002748|bezmaternykh' targets/dandisets.json | head -150
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/baj12cqc4.txt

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
cat attempts/bezmaternykh-2021-01.yaml
```

```
<persisted-output>
Output too large (78.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/b25ayiup4.txt

Preview (first 2KB):
# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
# number used here is printed in the text or a table. Table numbers below follow the order of the
# tables in the text file, which agrees with the citations in the Results.
#
# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
# default values (visited 2026-12-31).
[... 13 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cd transcripts/bezmaternykh-2021 && for f in *-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/bs54dzyy7.txt

Preview (first 2KB):
=== author-report.md
The attempt on bezmaternykh-2021 has been through steps 1 to 6. The full run from the archive passes, the entry check gives 0 errors with the attempt record in place, and the handover is in `executed/bezmaternykh-2021/handover/`. I committed and pushed nothing.

## 1. Outcomes
Of 47 claims, 5 are reproduced, 7 partially reproduced, 35 not reproduced and none blocked. `*` marks an outcome that differs between readings of a detail the paper leaves open, so it rests on an assumption (23 claims).

| Outcome | Claims |
|---|---|
| **Reproduced** | `s1-components`, `s1-no-correlation-within-groups`\*, `s2-tr-ic1-ic3`\*, `s2-untreated-mostly-improve`, `s2-symptoms-improve-both-conditions` |
| **Partially reproduced** | `s1-visual-language-ic5-ic17`\*, `s1-zsrds-dmn-lfr-combined`\*, `s2-components`, `s2-cbt-ic1-ic3`\*, `s2-decrease-untreated-increase-treated`\*, `s2-nfb-baseline-correlations`\*, `s2-tr-baseline-correlations`\* |
| **Not reproduced, study 1** | `s1-seven-pairs-five-after-motion`, `s1-dmn-lfr-ic1-ic9`\*, `s1-within-dmn-ic1-ic16`\*, `s1-dmn-lfr-ic9-ic16`, `s1-dmn-ecn-ic11-ic13`\*, `s1-visual-audial-ic5-ic8`, `s1-rfr-cerebellum-ic2-ic20`, `s1-dmn-language-ic11-ic17`\*, `s1-dmn-lfr-most-discriminating` |
| **Not reproduced, no treatment** | `s2-nt-ic3-ic17`, `s2-nt-ic7-ic11`, `s2-nt-ic7-ic17`, `s2-nt-ic10-ic12`\*, `s2-nt-ic10-ic14`, `s2-nt-change-correlations`\*, `s2-nt-baseline-correlations`\* |
| **Not reproduced, combined treatment** | `s2-tr-ic5-ic13`\*, `s2-tr-ic11-ic16`, `s2-tr-ic14-ic16`, `s2-tr-ic15-ic17`, `s2-tr-change-correlations`\*, `s2-dmn-ecn-unrelated-to-outcome`\* |
| **Not reproduced, CBT** | `s2-cbt-ic5-ic11`, `s2-cbt-ic5-ic13`\*, `s2-cbt-ic14-ic16`, `s2-cbt-ic15-ic17`, `s2-cbt-baseline-correla
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  d=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results; wc -c $d/*; grep -n '^===' $d/baj12cqc4.txt; wc attempts/bezmaternykh-2021-01.yaml claims/bezmaternykh-2021.yaml
```

```
80116 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/b25ayiup4.txt
 41990 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/baj12cqc4.txt
 38334 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/bs54dzyy7.txt
160440 total
1:=== docs/pilot-notes/abramson-2023-01.md
103:=== docs/pilot-notes/adams-2017-01.md
197:=== docs/pilot-notes/aerts-2018-01.md
308:=== docs/pilot-notes/agarwal-2018-01.md
408:=== docs/pilot-notes/aimon-2019-01.md
  2472  28430 176322 attempts/bezmaternykh-2021-01.yaml
  1650  12503  80116 claims/bezmaternykh-2021.yaml
  4122  40933 256438 total
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/baj12cqc4.txt"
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
[... 566 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/bs54dzyy7.txt"
}
```

```
1	=== author-report.md
2	The attempt on bezmaternykh-2021 has been through steps 1 to 6. The full run from the archive passes, the entry check gives 0 errors with the attempt record in place, and the handover is in `executed/bezmaternykh-2021/handover/`. I committed and pushed nothing.
3	
4	## 1. Outcomes
5	Of 47 claims, 5 are reproduced, 7 partially reproduced, 35 not reproduced and none blocked. `*` marks an outcome that differs between readings of a detail the paper leaves open, so it rests on an assumption (23 claims).
6	
7	| Outcome | Claims |
8	|---|---|
9	| **Reproduced** | `s1-components`, `s1-no-correlation-within-groups`\*, `s2-tr-ic1-ic3`\*, `s2-untreated-mostly-improve`, `s2-symptoms-improve-both-conditions` |
10	| **Partially reproduced** | `s1-visual-language-ic5-ic17`\*, `s1-zsrds-dmn-lfr-combined`\*, `s2-components`, `s2-cbt-ic1-ic3`\*, `s2-decrease-untreated-increase-treated`\*, `s2-nfb-baseline-correlations`\*, `s2-tr-baseline-correlations`\* |
11	| **Not reproduced, study 1** | `s1-seven-pairs-five-after-motion`, `s1-dmn-lfr-ic1-ic9`\*, `s1-within-dmn-ic1-ic16`\*, `s1-dmn-lfr-ic9-ic16`, `s1-dmn-ecn-ic11-ic13`\*, `s1-visual-audial-ic5-ic8`, `s1-rfr-cerebellum-ic2-ic20`, `s1-dmn-language-ic11-ic17`\*, `s1-dmn-lfr-most-discriminating` |
12	| **Not reproduced, no treatment** | `s2-nt-ic3-ic17`, `s2-nt-ic7-ic11`, `s2-nt-ic7-ic17`, `s2-nt-ic10-ic12`\*, `s2-nt-ic10-ic14`, `s2-nt-change-correlations`\*, `s2-nt-baseline-correlations`\* |
13	| **Not reproduced, combined treatment** | `s2-tr-ic5-ic13`\*, `s2-tr-ic11-ic16`, `s2-tr-ic14-ic16`, `s2-tr-ic15-ic17`, `s2-tr-change-correlations`\*, `s2-dmn-ecn-unrelated-to-outcome`\* |
14	| **Not reproduced, CBT** | `s2-cbt-ic5-ic11`, `s2-cbt-ic5-ic13`\*, `s2-cbt-ic14-ic16`, `s2-cbt-ic15-ic17`, `s2-cbt-baseline-correlation`\*, `s2-cbt-no-change-correlations` |
15	| **Not reproduced, neurofeedback** | `s2-nfb-ic1-ic3`, `s2-nfb-ic11-ic16`, `s2-nfb-ic13-ic14`, `s2-nfb-change-correlations`\*, `s2-nfb-smn-unrelated-to-ou
[... 391 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd41981c-c95e-4051-aab6-df8c1b8e75a1/tool-results/b25ayiup4.txt"
}
```

```
1	# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
2	# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
3	# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
8	# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
9	# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
10	# number used here is printed in the text or a table. Table numbers below follow the order of the
11	# tables in the text file, which agrees with the citations in the Results.
12	#
13	# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
14	# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
15	# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
16	# default values (visited 2026-12-31).
17	#
18	# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. ds002748
19	# (snapshot 1.0.5) is described as 51 subjects with mild depression and 21 healthy controls;
20	# ds003007 (snapshot 1.0.1) as two sessions in three groups (no treatment, CBT, NFB). Both say 100
[... 1631 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/bezmaternykh-2021-01.yaml"
}
```

```
1	schema_version: 3
2	id: bezmaternykh-2021-01
3	datasets:
4	- archive: openneuro
5	  id: ds002748
6	  version: 1.0.5
7	  doi: 10.18112/openneuro.ds002748.v1.0.5
8	  relation: primary
9	- archive: openneuro
10	  id: ds003007
11	  version: 1.0.1
12	  doi: 10.18112/openneuro.ds003007.v1.0.1
13	  relation: primary
14	paper: doi:10.1155/2021/8846097
15	date: 2026-12-31
16	entry: bezmaternykh-2021
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 1566 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/bezmaternykh-2021-01.yaml",
 "offset": 1586,
 "limit": 300
}
```

```
1586	  - Assumed, p-values of the rank correlations from the t approximation (O10 a), which by the claims file fits
1587	    the paper's printed stars. The outcome with exact permutation p-values (O10 b) is printed in the notebook
1588	    and given in the notes.
1589	- claim: s2-untreated-mostly-improve
1590	  outcome: reproduced
1591	  notebook: reproduce_bezmaternykh_2021.ipynb
1592	  output: claim:s2-untreated-mostly-improve
1593	  notes: 10 of 14 patients improve on BDI, 10 of 14 on ZSRDS and 8 of 14 on both, so readings (a) and (b) both
1594	    hold. One of the 15 untreated patients has no second scores.
1595	- claim: s2-symptoms-improve-both-conditions
1596	  outcome: reproduced
1597	  notebook: reproduce_bezmaternykh_2021.ipynb
1598	  output: claim:s2-symptoms-improve-both-conditions
1599	  notes: Every mean score falls. Untreated, BDI -4.1 (95% CI -9.1 to 0.8, N = 14) and ZSRDS -3.3 (95% CI -8.1
1600	    to 1.5, N = 14); treated, BDI -10.1 (95% CI -18.3 to -1.9, N = 11), ZSRDS -4.3 (95% CI -9.5 to 0.9, N =
1601	    10), MADRS -13.0 (95% CI -17.3 to -8.7, N = 9). The criterion asks for the direction only. The intervals
1602	    of both scales in the untreated group and of ZSRDS in the treated group include zero.
1603	  deviations:
1604	  - The paper reports no test or post-course score. The means are over patients with both scores.
1605	- claim: two-pairs-shared-between-studies
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -E '^[a-z_]+:|^- (round|date|kind|cell|severity|target|about|what)|agrees: false|proposed' attempts/bezmaternykh-2021-01.yaml | tail -80; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        s=[v for v in o.values() if isinstance(v,(str,list))]
        if any(x in str(s) for x in('ds003007','ds002748')) and ('catalystneuro' in o): print(json.dumps(o)[:2500])
        for k,v in o.items():
            if k in('ds003007','ds002748') or 'ds003007' in k: print(k,json.dumps(v)[:2500])
            w(v)
    elif isinstance(o,list):
        for x in o:w(x)
w(d)
E
cat summaries/README.md summaries/aimon-2019-01.md summaries/aerts-2018-01.md
```

```
1:schema_version: 3
2:id: bezmaternykh-2021-01
3:datasets:
14:paper: doi:10.1155/2021/8846097
15:date: 2026-12-31
16:entry: bezmaternykh-2021
17:provenance:
28:inputs:
29:- what: Ten resting state network maps of Smith et al. 2009 (PNAS_Smith09_rsn10.nii.gz), the FMRIB set the
32:- what: The EPI template (toolbox/OldNorm/EPI.nii), the tissue maps used as masks (toolbox/OldSeg, grey, white
36:- what: MNI152NLin6Asym template at 2 mm, T1-weighted image and brain mask, the target of the anatomical normalisation.
38:- what: Source code, read and not run, for the defaults of the ICA, the data reduction, back-reconstruction,
41:outcomes:
1676:findings:
1677:- kind: metadata_error
1692:- kind: identifier_missing
1704:- kind: metadata_error
1714:- kind: data_missing
1722:- kind: data_missing
1731:- kind: metadata_insufficient
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2085,2172p attempts/bezmaternykh-2021-01.yaml; grep -n -A22 -iE 'ds003007|ds002748' targets/dandisets.json | head -60; grep -rlE 'ds003007|ds002748' targets | head; grep -c catalystneuro targets/dandisets.json; ls entries/bezmaternykh-2021; git status --short
```

```
agrees: true
    outcome: not_reproduced
    reason: None of four significant. MADRS has n = 3.
    response: No change of outcome. Outcomes with exact p-values were added, and the conclusion says that the
      two MADRS coefficients rest on a component that was not recovered.
  - claim: s2-nfb-baseline-correlations
    agrees: false
    outcome: not_reproduced
    reason: 'The notebook''s rule prints "partially", from one coefficient: 10-12, n = 3, r = 1, exact p =
      0.333, on a cerebellar "IC12" (B1, B3). Problem 3: with n = 3, r = +/-1 returns p = 0, although the smallest
      possible exact p is 0.333.'
    response: Changed from partially reproduced to not reproduced. The one coefficient that met the criterion
      lies on IC12, which was not recovered, and it rests on 3 patients. A stated rule, applied to every claim
      of an effect, now counts a significant result only where both components were recovered (match of 0.1
      or more). The notebook prints the outcome without the rule and with exact p-values, which also give not
      reproduced.
  - claim: s2-nfb-smn-unrelated-to-outcome
    agrees: true
    outcome: not_reproduced
    reason: '13-14 change with BDI: r = -0.928, exact p = 0.017. Low confidence: "IC14" is not SMA, and without
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
grep -liE 'with_inputs|other inputs|outside' docs/pilot-notes/*.md | wc -l; grep -h -A6 -E '^(No claim|All|Two|Three|Every|None).*(alone|inputs)' docs/pilot-notes/*.md | head -50; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])" | cut -c1-1200
```

```
488
No claim rests on the dandisets alone: the eleven claims that also use outside
inputs (`with_inputs`), chiefly the paper's per-cell contamination scores from
its code repository and the human recordings of DANDI:000023, are counted
apart, with ten reproduced and one partially reproduced. The 18 claims on data
elsewhere (`data: elsewhere`), the transcriptomes, the paper's scores and
metadata and the Scala et al. data, are left out of the counts, with 12
reproduced and six blocked, and of the two link claims `link-gouwens-dandi` is
--
No claim reproduced on the dandiset alone, one partially, two not reproduced
and one blocked; with the paper's curated spike sortings from its GitHub
repository (`with_inputs`), six more reproduced, five partially, six not
reproduced and one blocked. The link claim the author added,
`sorting-dandiset-link` (partially reproduced, 6 of 8 recordings found), and
the simulation of Extended Data Fig. 12 (`data: elsewhere`, blocked as
not_runnable) are counted apart. Two outcomes, `ext3-onset-spectral-signature`
--
No claim could be tested. The one claim on the dataset alone, `figs4-myelin-a1`,
is blocked for missing data, and the 28 claims that also use the stimulus
sounds the paper deposited at Dryad (doi:10.5061/dryad.np4hs, `with_inputs`)
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c 'assumed: true' attempts/bezmaternykh-2021-01.yaml; grep -c 'seed_sensitive' attempts/bezmaternykh-2021-01.yaml; grep -n -B8 -A12 -E 'ds003007|ds002748' targets/openneuro.json | cut -c1-400 | head -70; sed -n 2172,2472p attempts/bezmaternykh-2021-01.yaml | grep -c 'agrees: true'; sed -n 2172,2472p attempts/bezmaternykh-2021-01.yaml | grep -c 'agrees: false'
```

```
27
0
38437-     "preprint": false,
38438-     "pmid": "30247123",
38439-     "pmcid": "PMC6199131"
38440-    }
38441-   ],
38442-   "catalystneuro": []
38443-  },
38444-  {
38445:   "id": "ds002748",
38446-   "name": "Resting state with closed eyes for patients with depression and healthy participants",
38447:   "url": "https://openneuro.org/datasets/ds002748/versions/1.0.5",
38448:   "doi": "10.18112/openneuro.ds002748.v1.0.5",
38449-   "published_version": "1.0.5",
38450-   "git_commit": "57a3ca94101bce6172164729a1dcff39d9d938f8",
38451-   "versions": 6,
38452-   "latest": true,
38453-   "published": "2021-08-03",
38454-   "license": "CC0",
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']),sum(bool(o.get('assumed')) for o in d['outcomes']))
print([o['claim'] for o in d['outcomes'] if 'is missing here' in o.get('notes','')])
for v in d['verifications']: print(len(v['results']),collections.Counter(r['agrees'] for r in v['results']))
E
grep -n -iE 'minutes|missing|not recovered' entries/bezmaternykh-2021/README.md
```

```
Counter({'not_reproduced': 37, 'reproduced': 5, 'partially_reproduced': 5}) 25
['s2-nt-ic3-ic17', 's2-nt-ic7-ic17', 's2-nt-ic10-ic12', 's2-nt-ic10-ic14', 's2-tr-ic14-ic16', 's2-tr-ic15-ic17', 's2-cbt-ic14-ic16', 's2-cbt-ic15-ic17', 's2-nfb-ic13-ic14', 's2-cbt-baseline-correlation']
47 Counter({True: 45, False: 2})
47 Counter({True: 47})
70:not recovered, and one more of study 2 (IC3) and two of the 11 of study 1 (IC11, IC16) have only poor
71:counterparts. By the direct route IC12 was not recovered either, and IC14 and IC17 have weak counterparts. "Not reproduced" for a claim on a component that was not
72:recovered means that the component is missing here. It is not evidence against the paper's effect, and a
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/bezmaternykh-2021-01.md <<'E'
# bezmaternykh-2021, Bezmaternykh et al. 2021

Two claims reproduced on the datasets alone, none partially, none not
reproduced and none blocked; the 45 claims that also use outside brain maps to
name the components (`with_inputs`) are counted apart, with three reproduced,
five partially reproduced and 37 not reproduced. Twenty-five outcomes rest on an
assumption, mostly the normalisation through the anatomical image, GIFT's
default detrending and a time shift of up to 3 s, which the paper leaves open.
The first verification round agreed with 45 of the 47 outcomes and gave
`s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations` as not
reproduced where the record had partially reproduced; the author took both. The
second round agreed with all 47 and nothing was proposed after it, so there was
no third round. It pins versions 1.0.5 of ds002748 and 1.0.1 of ds003007; the
paper cites none. The paper, "Brain Networks Connectivity in Mild to Moderate
Depression: Resting State fMRI Study with Implications to Nonpharmacological
Treatment" (doi:10.1155/2021/8846097), compares connectivity between
independent components in 51 patients and 21 healthy controls (study 1) and
before and after cognitive behavioral therapy (CBT), fMRI neurofeedback or no
treatment in 29 of the patients (study 2), and reports weaker connectivity
within the default mode network (DMN) and stronger connectivity of the DMN with
the left frontoparietal network in depression, and mostly falls without
treatment and mostly rises with it. The claims were written from the full text,
without the figures; the paper links no code. Every claim was run, but with the
steps of SPM12, GIFT and the FNC toolbox re-implemented in Python, as they need
MATLAB, and three components of study 2 (IC12, IC14 and IC17) were not recovered
by the main route, so for the ten claims on a single pair with one of them "not
reproduced" means that the component is missing here and is not evidence against
the paper. In study 1, 4 of 36 pairs differ between the groups and 3 still do
after the motion rule, with 1.8 expected by chance, against 7 of 55 and 5 in the
paper. Neither DMN to left frontoparietal pair differs (p = 0.157 and 0.289),
nor does the pair within the DMN (p = 0.579), whose IC16 is a poor match
(template r 0.20, paper 0.57). The rise within the visual system over treatment
reproduces (0.12 to 0.49, p = 0.012, against 0.17 to 0.5), though with a weak
match for IC3 (0.28, paper 0.36), only with detrending, and not by the main
route without a time shift (p = 0.065). Three claims, `s1-dmn-ecn-ic11-ic13`,
`s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13`, would be reproduced with the functional
images normalised directly. The two claims on scores alone hold: 10 of 14
untreated patients improve on BDI and 10 of 14 on ZSRDS, and every mean score
falls in both groups, though three of the five confidence intervals include
zero. `s2-dmn-ecn-unrelated-to-outcome` fails only on a perfect correlation over
3 patients (exact p = 0.333), and `no-result-survives-correction` would pass
under the paper's own bounds. Round 1 found that several matched components are
not the paper's, that the normalisation route decides three claims and that rank
correlations over 3 patients give p = 0; in reply a significant result counts as
support only where both components match at 0.1 or more, a rule added after the
results had been seen, as the record states, and exact p-values, registration
checks and maps of all components were added. Round 2 found that the signed
tissue rule was not listed as an assumption, though it decides
`s2-decrease-untreated-increase-treated`, and some sentences the outputs did not
support, which were corrected. The detrending was also settled after results
without it had been seen: with it the motion rule keeps 84.0% of the data units
and without it 9.0%, where the paper kept 85.8%. The author asked a reader no
questions. The author's final run took 46 minutes, about 39 of them
preprocessing, and the run after round 2 took 57 minutes. The FNC toolbox and
the Stanford maps could not be downloaded, and the reading with 49 patients
could not be run, as the patient excluded for artifacts cannot be identified.

ds002748 sub-51 and ds003007 sub-28 have identical values in 15 of the 16
participant columns the two tables share, among them all questionnaire scores,
but their images are of different people (critical): their anatomical images
correlate at 0.41 and 0.36, where two sessions of one person give 0.72 to 0.96
and different people 0.21 to 0.47. Either the scores or the images are filed
under the wrong number, and which could not be told; without the scores of
sub-28 one correlation in the combined treatment group goes from p = 0.034 to
0.128 and one in the neurofeedback group from 0.008 to 0.054. 26 first-session
runs of ds003007 are byte-identical to runs of ds002748 and two more hold the
same voxels, under different subject numbers for all but sub-06, and neither
dataset says so, so someone who pools the two counts these people twice (major).
The other findings on the data are minor. Two shared recordings have different
position headers, moved by up to 0.4 mm and 0.2 mm. The 15 untreated patients
have no anatomical image of the second session. Only 3 of the 6 neurofeedback
patients have MADRS scores at both times, where the paper's Table 9 has 4 to 6
patients, and 9 patients do in the combined treatment group, where Table 10 has
10 to 11. The anatomical images are skull-stripped, which neither README says.
Each run lasts 250 s, where the paper says 6 minutes, and the diagnosis differs
from the paper in two of 51 patients. In the paper, the tissue rule applied to
the printed values of Tables 2 and 5 accepts 14 components in each study, not 11
and 13; Table 3 lists eight pairs where the text counts seven, and the printed
means and SDs of pair 11-17 give t near -1.7, not -2.13; the Discussion
contradicts Tables 3 and 6 on the direction of two effects, and the abstract
relates the baseline within the DMN to MADRS in the untreated group, which had
no MADRS. Table 9 marks perfect correlations with p < 0.01, where the exact p
for 4 patients is 0.083. The questions put to the paper's authors are by which
route and with which slice order the images were normalised, whether the time
courses were detrended or filtered, what the largest time shift and its step
were, which tissue masks, sign rule and ICA settings were used, whether the 51
patients are those left after the two exclusions and how head movement was
measured, how the p-values of the rank correlations in the small groups were
computed and on which patients, and whether the group maps can be shared.

The author's points on the protocol: it wants one seed per claim, but one ICA
serves all claims of a study, and the seed of the component claim was used with
its four variants; image registration belongs to no claim, and its seed was
fixed at 1; neither the protocol nor the claims file says whether to test or
block a claim on a component with no counterpart, and the best match was tested
with its quality flagged; the component and pair-count claims pass if any
reading matches while other claims use the adopted one, so `s1-components` is
reproduced only by the route that is not the main one; readings are not supposed
to decide claims of absence, yet these still need choices the paper leaves open,
and the main reading was used and an assumption marked where readings differ;
the usual test gives p = 0 for a perfect correlation over 3 patients, and the
criterion was followed with the exact p printed beside it; `versions` allows
only one dataset, so it was left out of findings across two; and any change to
the entry forces a full rerun, which cost 46 minutes for a wording fix and an
extra check in two finding cells.
E
cat > summaries/bezmaternykh-2021-01.md <<'E'
Most of the paper's main findings did not hold up in this data: neither weaker connectivity within the default mode network nor its stronger coupling with the left frontoparietal network in depression was found. Most changes reported over treatment or waiting, and their links with symptom change, did not reproduce either. The likeliest reason is that several of the paper's brain components were not recovered with a re-implemented pipeline, as key settings and the component maps are not published. Connectivity within the visual system did rise with treatment (0.12 to 0.49), though this depends on processing choices the paper does not describe. Depression scores improved on average both with and without treatment, as reported.
E
wc -w summaries/bezmaternykh-2021-01.md; grep -nE '—|–|rather|\*\*' summaries/bezmaternykh-2021-01.md docs/pilot-notes/bezmaternykh-2021-01.md; awk 'length>80' docs/pilot-notes/bezmaternykh-2021-01.md; git status --short docs summaries
```

```
114 summaries/bezmaternykh-2021-01.md
?? docs/pilot-notes/bezmaternykh-2021-01.md
?? summaries/bezmaternykh-2021-01.md
```

**Agent**

# bezmaternykh-2021, Bezmaternykh et al. 2021

Two claims reproduced on the datasets alone, none partially, none not reproduced and none blocked; the 45 claims that also use outside brain maps to name the components (`with_inputs`) are counted apart, with three reproduced, five partially reproduced and 37 not reproduced. Twenty-five outcomes rest on an assumption, mostly the normalisation through the anatomical image, GIFT's default detrending and a time shift of up to 3 s, which the paper leaves open. The first verification round agreed with 45 of the 47 outcomes and gave `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations` as not reproduced where the record had partially reproduced; the author took both. The second round agreed with all 47 and nothing was proposed after it, so there was no third round. It pins versions 1.0.5 of ds002748 and 1.0.1 of ds003007; the paper cites none. The paper, "Brain Networks Connectivity in Mild to Moderate Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment" (doi:10.1155/2021/8846097), compares connectivity between independent components in 51 patients and 21 healthy controls (study 1) and before and after cognitive behavioral therapy (CBT), fMRI neurofeedback or no treatment in 29 of the patients (study 2), and reports weaker connectivity within the default mode network (DMN) and stronger connectivity of the DMN with the left frontoparietal network in depression, and mostly falls without treatment and mostly rises with it. The claims were written from the full text, without the figures; the paper links no code. Every claim was run, but with the steps of SPM12, GIFT and the FNC toolbox re-implemented in Python, as they need MATLAB, and three components of study 2 (IC12, IC14 and IC17) were not recovered by the main route, so for the ten claims on a single pair with one of them "not reproduced" means that the component is missing here and is not evidence against the paper. In study 1, 4 of 36 pairs differ between the groups and 3 still do after the motion rule, with 1.8 expected by chance, against 7 of 55 and 5 in the paper. Neither DMN to left frontoparietal pair differs (p = 0.157 and 0.289), nor does the pair within the DMN (p = 0.579), whose IC16 is a poor match (template r 0.20, paper 0.57). The rise within the visual system over treatment reproduces (0.12 to 0.49, p = 0.012, against 0.17 to 0.5), though with a weak match for IC3 (0.28, paper 0.36), only with detrending, and not by the main route without a time shift (p = 0.065). Three claims, `s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13`, would be reproduced with the functional images normalised directly. The two claims on scores alone hold: 10 of 14 untreated patients improve on BDI and 10 of 14 on ZSRDS, and every mean score falls in both groups, though three of the five confidence intervals include zero. `s2-dmn-ecn-unrelated-to-outcome` fails only on a perfect correlation over 3 patients (exact p = 0.333), and `no-result-survives-correction` would pass under the paper's own bounds. Round 1 found that several matched components are not the paper's, that the normalisation route decides three claims and that rank correlations over 3 patients give p = 0; in reply a significant result counts as support only where both components match at 0.1 or more, a rule added after the results had been seen, as the record states, and exact p-values, registration checks and maps of all components were added. Round 2 found that the signed tissue rule was not listed as an assumption, though it decides `s2-decrease-untreated-increase-treated`, and some sentences the outputs did not support, which were corrected. The detrending was also settled after results without it had been seen: with it the motion rule keeps 84.0% of the data units and without it 9.0%, where the paper kept 85.8%. The author asked a reader no questions. The author's final run took 46 minutes, about 39 of them preprocessing, and the run after round 2 took 57 minutes. The FNC toolbox and the Stanford maps could not be downloaded, and the reading with 49 patients could not be run, as the patient excluded for artifacts cannot be identified.

ds002748 sub-51 and ds003007 sub-28 have identical values in 15 of the 16 participant columns the two tables share, among them all questionnaire scores, but their images are of different people (critical): their anatomical images correlate at 0.41 and 0.36, where two sessions of one person give 0.72 to 0.96 and different people 0.21 to 0.47. Either the scores or the images are filed under the wrong number, and which could not be told; without the scores of sub-28 one correlation in the combined treatment group goes from p = 0.034 to 0.128 and one in the neurofeedback group from 0.008 to 0.054. 26 first-session runs of ds003007 are byte-identical to runs of ds002748 and two more hold the same voxels, under different subject numbers for all but sub-06, and neither dataset says so, so someone who pools the two counts these people twice (major). The other findings on the data are minor. Two shared recordings have different position headers, moved by up to 0.4 mm and 0.2 mm. The 15 untreated patients have no anatomical image of the second session. Only 3 of the 6 neurofeedback patients have MADRS scores at both times, where the paper's Table 9 has 4 to 6 patients, and 9 patients do in the combined treatment group, where Table 10 has 10 to 11. The anatomical images are skull-stripped, which neither README says. Each run lasts 250 s, where the paper says 6 minutes, and the diagnosis differs from the paper in two of 51 patients. In the paper, the tissue rule applied to the printed values of Tables 2 and 5 accepts 14 components in each study, not 11 and 13; Table 3 lists eight pairs where the text counts seven, and the printed means and SDs of pair 11-17 give t near -1.7, not -2.13; the Discussion contradicts Tables 3 and 6 on the direction of two effects, and the abstract relates the baseline within the DMN to MADRS in the untreated group, which had no MADRS. Table 9 marks perfect correlations with p < 0.01, where the exact p for 4 patients is 0.083. The questions put to the paper's authors are by which route and with which slice order the images were normalised, whether the time courses were detrended or filtered, what the largest time shift and its step were, which tissue masks, sign rule and ICA settings were used, whether the 51 patients are those left after the two exclusions and how head movement was measured, how the p-values of the rank correlations in the small groups were computed and on which patients, and whether the group maps can be shared.

The author's points on the protocol: it wants one seed per claim, but one ICA serves all claims of a study, and the seed of the component claim was used with its four variants; image registration belongs to no claim, and its seed was fixed at 1; neither the protocol nor the claims file says whether to test or block a claim on a component with no counterpart, and the best match was tested with its quality flagged; the component and pair-count claims pass if any reading matches while other claims use the adopted one, so `s1-components` is reproduced only by the route that is not the main one; readings are not supposed to decide claims of absence, yet these still need choices the paper leaves open, and the main reading was used and an assumption marked where readings differ; the usual test gives p = 0 for a perfect correlation over 3 patients, and the criterion was followed with the exact p printed beside it; `versions` allows only one dataset, so it was left out of findings across two; and any change to the entry forces a full rerun, which cost 46 minutes for a wording fix and an extra check in two finding cells.

**Summary** (`summaries/bezmaternykh-2021-01.md`)

Most of the paper's main findings did not hold up in this data: neither weaker connectivity within the default mode network nor its stronger coupling with the left frontoparietal network in depression was found. Most changes reported over treatment or waiting, and their links with symptom change, did not reproduce either. The likeliest reason is that several of the paper's brain components were not recovered with a re-implemented pipeline, as key settings and the component maps are not published. Connectivity within the visual system did rise with treatment (0.12 to 0.49), though this depends on processing choices the paper does not describe. Depression scores improved on average both with and without treatment, as reported.

## End of run

17 turns, 1 minutes, $1.59 at API prices, result: success.
