# reinke-2026 · recorder · run 52881785874

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; python tools/readme_row.py reinke-2026; ls -la transcripts/reinke-2026 summaries | head -40; wc attempts/reinke-2026-01.yaml claims/reinke-2026.yaml transcripts/reinke-2026/*report.md; grep -n -B8 -A25 'ds007172' targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/reinke-2026-01.yaml"
}
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d38698b1-cd01-4f5f-8b5b-bad7bf481bb7/tool-results/b8me283rj.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/reinke-2026.yaml"
}
```

```
1	# Claims for the Reinke 2026 paper "Hemispheric segregation is evident in early perception, not
2	# just higher cognition", Frontiers in Psychology (2026), 1879495, on OPENNEURO:ds007172.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-30, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by PubMed Central (PMC13627375, JATS
7	# flattened to paper/10.3389-fpsyg.2026.1879495.txt), with Methods, Results, Tables 1 to 5 and
8	# legends, and both supplements: Supplement A (Data_Sheet_1.docx, the P1 analysis) and Supplement B
9	# (Data_Sheet_2.docx, other amplitude measures), text and figures. No PDF was supplied, so main
10	# Figures 1 to 7 were not seen. Nothing rests on them alone. Figures 2 to 7 are printed as numbers in
11	# the text and Tables 1 to 5; the emotional faces and faces rows of Figure 1 are repeated in
12	# Supplementary Figure 1 of Supplement B, and its words row in Supplementary Figure 4 there.
13	# Quotes from the supplements are in the two .docx files, not in the .txt. To check them, extract the
14	# text of each .docx and give it to tools/claims_check.py after the paper's text.
15	# The dataset's page on OpenNeuro could not be reached from this run; what it holds is taken from
16	# the paper's own Dataset section.
17	#
18	# Code read: the paper links no code for its own analysis. The OSF project it links for the
19	# preprocessed data (osf.io/g74vq) has a folder 00_Code with one file,
20	# Statistical_Analyses_EEG_Asymmetries.R (version 1, 2025-02-27, md5
[... 1644 more lines not kept]
```

```
1	schema_version: 3
2	id: reinke-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds007172
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds007172.v1.0.0
8	  relation: primary
9	paper: doi:10.3389/fpsyg.2026.1879495
10	date: '2026-12-30'
11	entry: reinke-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1512 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/reinke-2026/author-report.md; for f in $(ls transcripts/reinke-2026/*-report.md | grep -v author-report); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (45.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d38698b1-cd01-4f5f-8b5b-bad7bf481bb7/tool-results/bddwlv0pq.txt

Preview (first 2KB):
The attempt is finished: of the paper's 57 claims, 31 are reproduced, 19 partially reproduced, 6 not reproduced and 1 blocked. The link claim I added is also reproduced. The entry passes its checks, the final locked run passed, and the handover package is built. I have not verified my own work.

## 1. Outcomes
Outcomes come from the raw recordings, which I preprocessed again. Two comparisons sit beside every claim:

| Basis | Reproduced | Partial | Not |
|---|---|---|---|
| **Raw recordings, claims file's handedness rule (recorded)** | 31 | 19 | 6 |
| Raw recordings, paper's group sizes | 35 | 16 | 5 |
| Authors' own amplitudes, paper's group sizes | 56 | 0 | 0 |

| Outcome | Claims |
|---|---|
| Reproduced | `link-osf-participants` (added), `fig1-typical-most-common`, `fig1-no-group-difference`, `fig1-faces-mixed-male-residual`, `fig1-no-other-group-above-chance`, `fig2-tfs-most-common`, `fig2-crowding-common`, `fig2-rtfs-not-rarest`, `fig2-two-reversals-not-rarer`, `disc-language-faces-same-hemisphere`, `disc-emotional-faces-left`, `fig3-two-handedness-no-difference`, `fig3-tfs-share-two-handedness`, `table1-left-no-pattern-difference`, `table1-right-rtfs-rarer`, `fig4-three-handedness-no-difference`, `table2-left-no-pattern-difference`, `table2-right-rtfs-rarer`, `fig5-sex-no-difference`, `fig5-shares-by-sex`, `table3-females-pattern-difference`, `table3-males-pattern-difference`, `fig6-males-handedness-no-difference`, `fig6-males-tfs-by-handedness`, `table4-mixed-females-tfs-over-rtfs`, `table4-other-groups-no-pattern-difference`, `fig7-language-reversal-most-common-1rfs`, `fig7-males-eight-patterns-no-difference`, `supa-p1-handedness-no-difference`, `supb-p2p-words-no-lateralization`, `supb-mean-faces-reversal`, `supb-mean-mixed-ma
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d38698b1-cd01-4f5f-8b5b-bad7bf481bb7/tool-results/b8me283rj.txt"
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
[... 548 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d38698b1-cd01-4f5f-8b5b-bad7bf481bb7/tool-results/bddwlv0pq.txt"
}
```

```
1	The attempt is finished: of the paper's 57 claims, 31 are reproduced, 19 partially reproduced, 6 not reproduced and 1 blocked. The link claim I added is also reproduced. The entry passes its checks, the final locked run passed, and the handover package is built. I have not verified my own work.
2	
3	## 1. Outcomes
4	Outcomes come from the raw recordings, which I preprocessed again. Two comparisons sit beside every claim:
5	
6	| Basis | Reproduced | Partial | Not |
7	|---|---|---|---|
8	| **Raw recordings, claims file's handedness rule (recorded)** | 31 | 19 | 6 |
9	| Raw recordings, paper's group sizes | 35 | 16 | 5 |
10	| Authors' own amplitudes, paper's group sizes | 56 | 0 | 0 |
11	
12	| Outcome | Claims |
13	|---|---|
14	| Reproduced | `link-osf-participants` (added), `fig1-typical-most-common`, `fig1-no-group-difference`, `fig1-faces-mixed-male-residual`, `fig1-no-other-group-above-chance`, `fig2-tfs-most-common`, `fig2-crowding-common`, `fig2-rtfs-not-rarest`, `fig2-two-reversals-not-rarer`, `disc-language-faces-same-hemisphere`, `disc-emotional-faces-left`, `fig3-two-handedness-no-difference`, `fig3-tfs-share-two-handedness`, `table1-left-no-pattern-difference`, `table1-right-rtfs-rarer`, `fig4-three-handedness-no-difference`, `table2-left-no-pattern-difference`, `table2-right-rtfs-rarer`, `fig5-sex-no-difference`, `fig5-shares-by-sex`, `table3-females-pattern-difference`, `table3-males-pattern-difference`, `fig6-males-handedness-no-difference`, `fig6-males-tfs-by-handedness`, `table4-mixed-females-tfs-over-rtfs`, `table4-other-groups-no-pattern-difference`, `fig7-language-reversal-most-common-1rfs`, `fig7-males-eight-patterns-no-difference`, `supa-p1-handedness-no-difference`, `supb-p2p-words-no-lateralization`, `supb-mean-faces-reversal`, `supb-mean-mixed-males-unchanged` |
15	| Partially reproduced | `fig1-words-typical-two-groups`, `disc-atypical-majority-groups`, `fig2-pattern-distribution`, `disc-faces-emotional-faces-same-hemisphere`, `fig4-tfs-share
[... 489 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/reinke-2026-01.yaml",
 "offset": 1531,
 "limit": 870
}
```

```
1531	- claim: fig7-language-reversal-most-common-1rfs
1532	  outcome: reproduced
1533	  notebook: reproduce_reinke_2026.ipynb
1534	  output: claim:fig7-language-reversal-most-common-1rfs
1535	  measured:
1536	  - 9.09
1537	  - 20.0
1538	  - 23.08
1539	  - 22.22
1540	  - 0.0
1541	  - 14.29
1542	  notes: 'The outcome is undetermined at this precision. It is the one under the first seed, and three
1543	    of the five seeds give another. 6 of 6 values are within tolerance. In percent, language reversed,
1544	    right-handed males 9.09 (paper 9.1); language reversed, mixed-handed males 20 (paper 20); language
1545	    reversed, left-handed males 23.08 (paper 23.1); language reversed, right-handed females 22.22 (paper
1546	    27); language reversed, mixed-handed females 0 (paper 4.8); language reversed, left-handed females
1547	    14.29 (paper 7.1). M language 7, faces 2, emotional 4; F language 6, faces 2, emotional 5. 2 of the
1548	    2 further conditions of the criterion hold. Of the 16 readings of the open details, it is reproduced
1549	    under 9, partially reproduced under 7, and the main reading decides. By seed the outcome is reproduced,
1550	    reproduced, partially reproduced, partially reproduced, partially reproduced (ranges 4.5 to 9.1, 20.0
[... 850 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/reinke-2026-01.yaml",
 "offset": 2401,
 "limit": 858
}
```

```
2401	    reason: 34.7/36.7%, the most common pattern. Readings 10/16.
2402	    response: No change of outcome. The criterion was repeated without sub-084, with the same outcome.
2403	  - claim: fig2-pattern-distribution
2404	    agrees: true
2405	    outcome: partially_reproduced
2406	    reason: 5 of 7 values are within tolerance.
2407	    response: The conclusion now opens by saying that the outcome is not firm, because the seeds disagree.
2408	      With the classes fixed, the five simulation seeds agree, so the disagreement comes from the preprocessing.
2409	  - claim: fig2-crowding-common
2410	    agrees: true
2411	    outcome: reproduced
2412	    reason: Ranks 2 and 3. Readings 16/16.
2413	    response: No change of outcome. The criterion was repeated without sub-084, with the same outcome.
2414	  - claim: fig2-rtfs-not-rarest
2415	    agrees: true
2416	    outcome: reproduced
2417	    reason: 6.1%, and both split patterns are rarer (4.1 and 3.1%).
2418	    response: No change of outcome. The criterion was repeated without sub-084, with the same outcome.
2419	  - claim: fig2-two-reversals-not-rarer
2420	    agrees: true
[... 838 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in aksenov-2026 adams-2017 abramson-2023 alasfour-2024; do echo "== $f"; cat summaries/$f-01.md; done; ls targets; grep -rln 'ds007172' targets questions docs 2>/dev/null; grep -rn -m3 'ds007172' targets | cut -c1-600; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:3] if isinstance(d,dict) else d[0])
def walk(o,p=''):
    if isinstance(o,dict):
        if any('7172' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,json.dumps(o)[:1500])
        for k,v in o.items():
            if '7172' in str(k): print(p,k,json.dumps(v)[:1500])
            walk(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+f'[{i}]')
walk(d)
E
cat questions/reinke-2026.yaml
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== aksenov-2026
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.
== adams-2017
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== abramson-2023
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, 
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 28855,28905p targets/openneuro.json; grep -c catalystneuro targets/openneuro.json; grep -l 'OPENNEURO\|OpenNeuro\|openneuro' docs/pilot-notes/*.md | head -5; grep -n -i 'surname\|authors' claims/reinke-2026.yaml | head; git status --short
```

```
"preprint": false,
     "pmid": "37910588",
     "pmcid": "PMC10619979"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds007172",
   "name": "EEG-Asymmetries Dataset",
   "url": "https://openneuro.org/datasets/ds007172/versions/1.0.0",
   "doi": "10.18112/openneuro.ds007172.v1.0.0",
   "published_version": "1.0.0",
   "git_commit": "4e14f82634da2b134a623fb1c98093b841e57417",
   "versions": 1,
   "latest": true,
   "published": "2026-01-06",
   "license": "CC0",
   "bids_version": "1.7.0",
   "modalities": [
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='ds007172': return o
        o=o.values()
    if isinstance(o,(list,type({}.values()))):
        for v in o:
            r=f(v)
            if r: return r
e=f(d); e=dict(e); e.pop('layout',None)
print('catalystneuro:',e.get('catalystneuro'))
print(json.dumps(e.get('papers'),indent=1)[:2500]); print({k:v for k,v in e.items() if k not in('papers',)}.keys())
E
```

```
catalystneuro: []
[
 {
  "doi": "10.3389/fpsyg.2026.1879495",
  "title": "Hemispheric segregation is evident in early perception, not just higher cognition",
  "relation": "given",
  "resource_type": "JournalArticle",
  "preprint": false,
  "pmid": "42824387",
  "pmcid": "PMC13627375"
 }
]
dict_keys(['id', 'name', 'url', 'doi', 'published_version', 'git_commit', 'versions', 'latest', 'published', 'license', 'bids_version', 'modalities', 'subjects', 'sessions', 'tasks', 'asset_count', 'size_gb', 'snapshot_size_gb', 'data_standards', 'validation', 'events', 'derivatives', 'files', 'readme', 'species', 'approaches', 'keywords', 'catalystneuro'])
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/reinke-2026-01.md <<'E'
# reinke-2026, Reinke et al. 2026

Thirty-five claims reproduced on the dataset, 16 partially and five not
reproduced, and one, `task-compliance`, blocked for missing data; the link claim
`link-osf-participants`, which the author added to show that the participants
are those of the authors' table on the OSF (osf.io/g74vq), is counted apart and
reproduced. All 56 tested claims and the link claim rest on an assumption: the
study the paper cites for its preprocessing chose ICA components and corrected
peaks partly by hand without describing how, and only the automatic part was
run. Of 16 readings of the open details, the one nearest to the authors' own
amplitudes decides. Both verification rounds agreed with all 58 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 1.0.0. The paper, Reinke et al., "Hemispheric segregation is evident in
early perception, not just higher cognition" (Frontiers in Psychology,
doi:10.3389/fpsyg.2026.1879495), takes the side of the larger early ERP response
to words, faces and emotional faces in 98 people, and reports that typical
segregation (language left, both face tasks right) is the most common pattern,
at 36.7%, that crowding of all three functions in one hemisphere is common, and
that patterns do not differ by handedness or sex, except by handedness among
females. The claims were written from the version of record and both supplements,
without main Figures 1 to 7; the paper links no code for its own analysis. Every
claim on the EEG could be tested from the raw recordings, but the handedness
scores (EHI) had to come from the OSF table, and the claim on task errors could
not be tested. Typical segregation is the most common pattern at 34.7%, all left
and all right rank second and third, two reversals (32.7%) are no rarer than one
(26.5%), and neither three handedness groups (p = 0.5031) nor the sexes
(p = 0.7631) differ. The difference between handedness groups among females is
absent under every reading and seed (p = 0.2535 against 0.036); over all eight
patterns it is also absent in the main reading (p = 0.1388 against 0.007), but
present under 7 of the 16, among them the rejection rule as the cited text words
it (p = 0.0242). On the authors' own amplitudes all 56 tested claims reproduce,
so the failures are not evidence against the paper's analysis: sides are
assigned without a threshold, only 85 of 98 participants keep their pattern
after the new preprocessing, and one or two people decide many results in groups
of 10 to 22. The outcome changes with the seed in 24 of the 56 claims, and in
eight of them, and in the link claim, most seeds give another outcome than the
recorded one, so the record calls these undetermined; 11 outcomes hold under
fewer than half of the readings. The author asked a reader one question, whether
EHI scores of exactly 60 and -60 belong in the right and left groups, since the
claims file put them in the mixed group against the paper's printed group sizes.
The claims file was changed to the reading that gives those sizes, which moves
three participants and changed six outcomes, the counts going from 31, 19 and
six to 35, 16 and five. Round 1 found the dependence on seeds and readings, that
sub-084 is kept with 87 valid epochs in the words task where the paper asks for
more than 100, and that the link claim passes narrowly (94 of 98 best matches,
where 94 are needed); in reply the criteria were repeated without sub-084, which
would change three outcomes, and the link claim was marked seed sensitive with
94, 96, 93, 92 and 92 matches over five seeds. Round 2 recomputed 52 of the 56
tested criteria, all in agreement, and found sentences the outputs did not
support, among them a count of 20 participants for 21 and ranges kept from an
earlier run, which were corrected; it also found that
`table3-females-pattern-difference` depends on the seed of the simulated p as
well as on the preprocessing. The author's final run took 28 minutes on 4 CPUs
and the full run of the first revision 76 minutes on a slower processor, over
the 60-minute limit, so it was run with the limit raised to 80. One earlier run
hit the 1-hour command limit because of thread oversubscription, which was
fixed, and a background job was lost and rerun.

The README swaps the sex of the open-mouth happy faces in the emotions task
(critical): it gives codes 113 and 213 as male and 123 and 223 as female, by
which 35% of the faces are female where the paper has 20% female targets, and
the response to targets shows the labels are the wrong way round, code 13
evoking 3.98 uV, like the other female codes (4.30 to 4.75), and code 23 0.53
uV, like the male ones (0.32 to 0.92), in 33 participants. An analysis of
targets or of the sex of the faces by these labels is wrong; the paper's claims
do not use them. Key presses are not in the dataset (major): the events and
marker files of the 300 recordings of the three tasks hold stimulus codes only,
beside segment and amplifier marks, so errors and response times cannot be
derived. The dataset has no EHI scores and no mixed-handed group, only a
self-reported R or L, and age, weight and height are n/a for all 100
participants; the scores and ages are in the authors' OSF table, which the
dataset does not mention (major). The other findings on the data are minor.
sub-044 has the same emotions recording twice, as task-emotions and as
task-emotios. sub-099 was recorded with 29 channels at 1000 Hz, against 32 at
500 Hz in the 99 others, and has no electrodes file; the OSF table leaves this
participant out, probably as the one excluded for bad data quality, though more
than 100 of 160 epochs stay valid in each task. The faces recording of sub-071
holds 144 of the 160 stimuli. Every event is listed twice at the same sample,
which doubles counts of trials unless the copies are dropped. The recordings
deposited as raw are already filtered, in line with the cutoffs of 0.1 and 40 Hz
in channels.tsv, while eeg.json gives SoftwareFilters as n/a. The questions put
to the paper's authors are whether EHI scores of exactly 60 and -60 were counted
as right- and left-handed, which ICA components were removed by hand and by what
rule, how the peaks were corrected, whether target trials entered the ERPs and
the emotional faces were averaged over all epochs, whether epochs with more than
four bad channels were rejected or that number was cross-validated, and whether
the row of sub-060 for the emotional faces in the OSF table is right, as its
amplitudes are 4.66 uV from those of the raw recording on average and no step of
the preprocessing explains it.

The author's points on the protocol: it is unclear whether the authors' OSF
project counts as a dataset of the paper or as outside data, and it was used for
the EHI scores, the link claim, comparison and the excluded participant with
each claim's `data` field unchanged; it does not cover a claims-file rule that
contradicts the group sizes in the same file, and the rule was applied, the
alternative shown and a question asked; preprocessing shared by all claims has
no seed rule, and the seed of the first claim that rests on it was used; five
seeds for a whole preprocessing pipeline take most of the runtime, and they were
run for the main reading only; it is unclear whether the preprint of a cited
study counts as the paper for method details, and it was used and listed under
`inputs`; the `critical` example of one recording deposited as two does not fit
an evident duplicate, and the sub-044 case was rated minor; and there is no
schema for questions files, so `questions/README.md` was followed.
E
cat > summaries/reinke-2026-01.md <<'E'
The paper's main findings mostly held up in this data: typical segregation, with words processed on the left and faces and emotional faces on the right, was the most common pattern, at 34.7% of participants against the paper's 36.7%. Crowding of all three functions in one hemisphere was also common, and patterns did not differ overall by handedness or sex. The reported difference between handedness groups among females did not reproduce, most likely because the manual steps of the EEG preprocessing are not described; it returned with the authors' own amplitudes. Many results for small groups by sex and handedness held only in part or changed with the random seed of the preprocessing. Task errors could not be tested, as key presses are not deposited.
E
wc -w summaries/reinke-2026-01.md; wc docs/pilot-notes/reinke-2026-01.md; grep -nEi 'rather|—|\*\*' docs/pilot-notes/reinke-2026-01.md summaries/reinke-2026-01.md; git status --short docs summaries claims attempts entries
```

```
125 summaries/reinke-2026-01.md
 103 1341 7656 docs/pilot-notes/reinke-2026-01.md
?? docs/pilot-notes/reinke-2026-01.md
?? summaries/reinke-2026-01.md
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/reinke-2026-01.md'; s=open(p).read()
a="""targets or of the sex of the faces by these labels is wrong; the paper's claims
do not use them. Key presses"""
assert a in s
s=s.replace(a,"""targets or of the sex of the faces by these labels is wrong; analyses that
ignore face sex are not affected. Key presses""")
open(p,'w').write(s)
p='summaries/reinke-2026-01.md'; s=open(p).read()
for a,b in [("typical segregation, with words processed on the left and faces and emotional faces on the right,","typical segregation (words left, faces and emotional faces right)"),("Task errors could not be tested, as key presses are not deposited.","Task errors could not be tested without key presses.")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
wc -w summaries/reinke-2026-01.md; cat docs/pilot-notes/reinke-2026-01.md summaries/reinke-2026-01.md
```

```
115 summaries/reinke-2026-01.md
# reinke-2026, Reinke et al. 2026

Thirty-five claims reproduced on the dataset, 16 partially and five not
reproduced, and one, `task-compliance`, blocked for missing data; the link claim
`link-osf-participants`, which the author added to show that the participants
are those of the authors' table on the OSF (osf.io/g74vq), is counted apart and
reproduced. All 56 tested claims and the link claim rest on an assumption: the
study the paper cites for its preprocessing chose ICA components and corrected
peaks partly by hand without describing how, and only the automatic part was
run. Of 16 readings of the open details, the one nearest to the authors' own
amplitudes decides. Both verification rounds agreed with all 58 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 1.0.0. The paper, Reinke et al., "Hemispheric segregation is evident in
early perception, not just higher cognition" (Frontiers in Psychology,
doi:10.3389/fpsyg.2026.1879495), takes the side of the larger early ERP response
to words, faces and emotional faces in 98 people, and reports that typical
segregation (language left, both face tasks right) is the most common pattern,
at 36.7%, that crowding of all three functions in one hemisphere is common, and
that patterns do not differ by handedness or sex, except by handedness among
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='docs/pilot-notes/reinke-2026-01.md'; s=open(p).read().strip()
ps=s.split('\n\n')
ps=[ps[0]]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps[1:]]
open(p,'w').write('\n\n'.join(ps)+'\n')
E
awk 'length>80' docs/pilot-notes/reinke-2026-01.md; wc -l docs/pilot-notes/reinke-2026-01.md; git status --short docs summaries claims attempts entries targets
```

```
103 docs/pilot-notes/reinke-2026-01.md
?? docs/pilot-notes/reinke-2026-01.md
?? summaries/reinke-2026-01.md
```

**Agent**

# reinke-2026, Reinke et al. 2026

Thirty-five claims reproduced on the dataset, 16 partially and five not reproduced, and one, `task-compliance`, blocked for missing data; the link claim `link-osf-participants`, which the author added to show that the participants are those of the authors' table on the OSF (osf.io/g74vq), is counted apart and reproduced. All 56 tested claims and the link claim rest on an assumption: the study the paper cites for its preprocessing chose ICA components and corrected peaks partly by hand without describing how, and only the automatic part was run. Of 16 readings of the open details, the one nearest to the authors' own amplitudes decides. Both verification rounds agreed with all 58 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Reinke et al., "Hemispheric segregation is evident in early perception, not just higher cognition" (Frontiers in Psychology, doi:10.3389/fpsyg.2026.1879495), takes the side of the larger early ERP response to words, faces and emotional faces in 98 people, and reports that typical segregation (language left, both face tasks right) is the most common pattern, at 36.7%, that crowding of all three functions in one hemisphere is common, and that patterns do not differ by handedness or sex, except by handedness among females. The claims were written from the version of record and both supplements, without main Figures 1 to 7; the paper links no code for its own analysis. Every claim on the EEG could be tested from the raw recordings, but the handedness scores (EHI) had to come from the OSF table, and the claim on task errors could not be tested. Typical segregation is the most common pattern at 34.7%, all left and all right rank second and third, two reversals (32.7%) are no rarer than one (26.5%), and neither three handedness groups (p = 0.5031) nor the sexes (p = 0.7631) differ. The difference between handedness groups among females is absent under every reading and seed (p = 0.2535 against 0.036); over all eight patterns it is also absent in the main reading (p = 0.1388 against 0.007), but present under 7 of the 16, among them the rejection rule as the cited text words it (p = 0.0242). On the authors' own amplitudes all 56 tested claims reproduce, so the failures are not evidence against the paper's analysis: sides are assigned without a threshold, only 85 of 98 participants keep their pattern after the new preprocessing, and one or two people decide many results in groups of 10 to 22. The outcome changes with the seed in 24 of the 56 claims, and in eight of them, and in the link claim, most seeds give another outcome than the recorded one, so the record calls these undetermined; 11 outcomes hold under fewer than half of the readings. The author asked a reader one question, whether EHI scores of exactly 60 and -60 belong in the right and left groups, since the claims file put them in the mixed group against the paper's printed group sizes. The claims file was changed to the reading that gives those sizes, which moves three participants and changed six outcomes, the counts going from 31, 19 and six to 35, 16 and five. Round 1 found the dependence on seeds and readings, that sub-084 is kept with 87 valid epochs in the words task where the paper asks for more than 100, and that the link claim passes narrowly (94 of 98 best matches, where 94 are needed); in reply the criteria were repeated without sub-084, which would change three outcomes, and the link claim was marked seed sensitive with 94, 96, 93, 92 and 92 matches over five seeds. Round 2 recomputed 52 of the 56 tested criteria, all in agreement, and found sentences the outputs did not support, among them a count of 20 participants for 21 and ranges kept from an earlier run, which were corrected; it also found that `table3-females-pattern-difference` depends on the seed of the simulated p as well as on the preprocessing. The author's final run took 28 minutes on 4 CPUs and the full run of the first revision 76 minutes on a slower processor, over the 60-minute limit, so it was run with the limit raised to 80. One earlier run hit the 1-hour command limit because of thread oversubscription, which was fixed, and a background job was lost and rerun.

The README swaps the sex of the open-mouth happy faces in the emotions task (critical): it gives codes 113 and 213 as male and 123 and 223 as female, by which 35% of the faces are female where the paper has 20% female targets, and the response to targets shows the labels are the wrong way round, code 13 evoking 3.98 uV, like the other female codes (4.30 to 4.75), and code 23 0.53 uV, like the male ones (0.32 to 0.92), in 33 participants. An analysis of targets or of the sex of the faces by these labels is wrong; analyses that ignore face sex are not affected. Key presses are not in the dataset (major): the events and marker files of the 300 recordings of the three tasks hold stimulus codes only, beside segment and amplifier marks, so errors and response times cannot be derived. The dataset has no EHI scores and no mixed-handed group, only a self-reported R or L, and age, weight and height are n/a for all 100 participants; the scores and ages are in the authors' OSF table, which the dataset does not mention (major). The other findings on the data are minor. sub-044 has the same emotions recording twice, as task-emotions and as task-emotios. sub-099 was recorded with 29 channels at 1000 Hz, against 32 at 500 Hz in the 99 others, and has no electrodes file; the OSF table leaves this participant out, probably as the one excluded for bad data quality, though more than 100 of 160 epochs stay valid in each task. The faces recording of sub-071 holds 144 of the 160 stimuli. Every event is listed twice at the same sample, which doubles counts of trials unless the copies are dropped. The recordings deposited as raw are already filtered, in line with the cutoffs of 0.1 and 40 Hz in channels.tsv, while eeg.json gives SoftwareFilters as n/a. The questions put to the paper's authors are whether EHI scores of exactly 60 and -60 were counted as right- and left-handed, which ICA components were removed by hand and by what rule, how the peaks were corrected, whether target trials entered the ERPs and the emotional faces were averaged over all epochs, whether epochs with more than four bad channels were rejected or that number was cross-validated, and whether the row of sub-060 for the emotional faces in the OSF table is right, as its amplitudes are 4.66 uV from those of the raw recording on average and no step of the preprocessing explains it.

The author's points on the protocol: it is unclear whether the authors' OSF project counts as a dataset of the paper or as outside data, and it was used for the EHI scores, the link claim, comparison and the excluded participant with each claim's `data` field unchanged; it does not cover a claims-file rule that contradicts the group sizes in the same file, and the rule was applied, the alternative shown and a question asked; preprocessing shared by all claims has no seed rule, and the seed of the first claim that rests on it was used; five seeds for a whole preprocessing pipeline take most of the runtime, and they were run for the main reading only; it is unclear whether the preprint of a cited study counts as the paper for method details, and it was used and listed under `inputs`; the `critical` example of one recording deposited as two does not fit an evident duplicate, and the sub-044 case was rated minor; and there is no schema for questions files, so `questions/README.md` was followed.

---

The paper's main findings mostly held up in this data: typical segregation (words left, faces and emotional faces right) was the most common pattern, at 34.7% of participants against the paper's 36.7%. Crowding of all three functions in one hemisphere was also common, and patterns did not differ overall by handedness or sex. The reported difference between handedness groups among females did not reproduce, most likely because the manual steps of the EEG preprocessing are not described; it returned with the authors' own amplitudes. Many results for small groups by sex and handedness held only in part or changed with the random seed of the preprocessing. Task errors could not be tested without key presses.

## End of run

15 turns, 1 minutes, $2.04 at API prices, result: success.
