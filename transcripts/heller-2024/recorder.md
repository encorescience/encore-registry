# heller-2024 · recorder · run 52499056513

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py heller-2024; ls -la transcripts/heller-2024 summaries | head -40; wc attempts/heller-2024-01.yaml claims/heller-2024.yaml transcripts/heller-2024/*.md; grep -n -B8 -A25 z08kprrp4 targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/heller-2024-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/heller-2024.yaml"
}
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/69ec982c-4978-499d-ade5-17959e7bc02d/tool-results/bhe1h06av.txt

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
1	# Claims for Heller, Hamersky & David (2024), "Task-specific invariant representation in auditory
2	# cortex" (eLife), doi:10.7554/elife.89936 (heller-2024), whose data are in DRYAD:z08kprrp4.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read. The version of record from PubMed Central (PMC11341091, JATS flattened, in
7	# paper/10.7554-elife.89936.txt): main text, Methods, and the legends of Figures 1 to 5 and of all
8	# their figure supplements, which are the paper's whole supplement. No PDF was supplied. The images
9	# of Figures 1 to 5, Figure 2-S2, 3-S1, 3-S2, 4-S1, 5-S1 and 5-S2 were viewed on eLife's image
10	# server (version 1 files) for the counts, directions and significance marks printed in the panels
11	# only. "Figure 3-S1" below means Figure 3, figure supplement 1, and so on.
12	#
13	# Code read. https://github.com/crheller/eLife2024_Task, commit
14	# 1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a (cache scripts for the analyses, one script per figure,
15	# helpers), and the package it uses for dimensionality reduction and d-prime,
16	# https://github.com/crheller/dDR (master branch, dDR/dDR.py and dDR/utils/decoding.py; the paper's
17	# environment file does not pin a commit). The repository holds no data and no printed outputs.
18	#
19	# The dataset, by its archive title and description only: spike-sorted data of all the
20	# electrophysiology experiments as spike counts at 10 Hz and 50 Hz, in the NEMS recording format,
[... 631 more lines not kept]
```

```
1	schema_version: 3
2	id: heller-2024-01
3	datasets:
4	- archive: dryad
5	  id: z08kprrp4
6	  version: '307094'
7	  doi: 10.5061/dryad.z08kprrp4
8	  relation: primary
9	paper: doi:10.7554/elife.89936
10	date: 2026-12-29
11	entry: heller-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1211 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/heller-2024/author-report.md"
}
```

```
1	The heller-2024 attempt is finished and handed over for verification. Of 31 claims, 18 are reproduced, 4 partially reproduced, 8 not reproduced and 1 blocked. The checks pass with 0 errors. I have not verified my own work, committed or pushed.
2	
3	## 1. Outcomes
4	
5	"A" marks an outcome that rests on an assumption. "S" marks one that is not the same under all five seeds.
6	
7	| Claim | Outcome | Main result |
8	|---|---|---|
9	| fig1b-psychometric-dependence | Reproduced | d-prime 0.146, 0.334, 0.594, 0.858 from -10 to Inf dB |
10	| fig2bc-a1-discriminable-neurons | Not reproduced | 138 and 143 of 481 (paper 123 and 116) |
11	| fig2s2-dpeg-discriminable-neurons | Partial, S | 113 and 153 of 377 (paper 103 and 116) |
12	| fig2d-a1-dprime-change | Not reproduced | 54 neurons (paper 40) |
13	| fig2e-dpeg-dprime-change | Not reproduced | 57 neurons (paper 33) |
14	| fig2de-bidirectional | Reproduced | Decreases are near the chance count |
15	| fig3bc-a1-general-enhancement | Reproduced, A | All three categories rise |
16	| fig3c-a1-not-selective | Reproduced | p = 0.83 and 0.14 |
17	| fig3c-a1-distractor-smaller-than-target | Partial, A, S | p = 0.054 (paper 0.048) |
18	| fig3e-dpeg-target-catch-enhanced | Reproduced | p = 0.009 |
19	| fig3f-dpeg-selective-enhancement | Partial, A, S | p = 0.043 and 0.077 |
20	| fig3s2-dpeg-selective-without-pupil-correction | Not reproduced, A, S | p = 0.052 and 0.23 (spike counts: 0.012 for both) |
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/69ec982c-4978-499d-ade5-17959e7bc02d/tool-results/bhe1h06av.txt | head -n 230
```

```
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py heller-2024; ls -la transcripts/heller-2024; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        s={k:v for k,v in o.items() if not isinstance(v,(dict,list))}
        if any('z08kprrp4' in str(v) for v in s.values()): print(json.dumps(o,indent=1)[:3000]); return
        for k,v in o.items():
            if 'z08kprrp4' in str(k): print(k,json.dumps(v,indent=1)[:3000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
| [DRYAD:z08kprrp4](https://datadryad.org/dataset/doi:10.5061/dryad.z08kprrp4) | [Heller et al. 2024](https://doi.org/10.7554/elife.89936) | 18 | 2 | 10 | 1 | [`heller-2024`](entries/heller-2024) |
total 828
drwxr-xr-x   2 runner runner   4096 Dec 29 10:16 .
drwxr-xr-x 680 runner runner  20480 Dec 29 10:16 ..
-rw-r--r--   1 runner runner   7342 Dec 29 10:16 author-report.md
-rw-r--r--   1 runner runner   2640 Dec 29 10:16 author-revise-1-report.md
-rw-r--r--   1 runner runner 136717 Dec 29 10:16 author-revise-1.md
-rw-r--r--   1 runner runner   2335 Dec 29 10:16 author-revise-2-report.md
-rw-r--r--   1 runner runner 101863 Dec 29 10:16 author-revise-2.md
-rw-r--r--   1 runner runner   1771 Dec 29 10:16 author-revise-3-report.md
-rw-r--r--   1 runner runner  31797 Dec 29 10:16 author-revise-3.md
-rw-r--r--   1 runner runner 293408 Dec 29 10:16 author.md
-rw-r--r--   1 runner runner   2583 Dec 29 10:16 claims-check-report.md
-rw-r--r--   1 runner runner  25366 Dec 29 10:16 claims-check.md
-rw-r--r--   1 runner runner   3244 Dec 29 10:16 claims-report.md
-rw-r--r--   1 runner runner  65955 Dec 29 10:16 claims.md
-rw-r--r--   1 runner runner  11553 Dec 29 10:16 verifier-1-report.md
-rw-r--r--   1 runner runner  32603 Dec 29 10:16 verifier-1.md
-rw-r--r--   1 runner runner   9804 Dec 29 10:16 verifier-2-report.md
-rw-r--r--   1 runner runner  26589 Dec 29 10:16 verifier-2.md
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/69ec982c-4978-499d-ade5-17959e7bc02d/tool-results/bhe1h06av.txt | sed -n '231,480p'; grep -o -i '.\{300\}z08kprrp4.\{900\}' targets/dandisets.json | head -c 3000; grep -n -i 'heller\|z08k\|89936' targets/dandisets.json | cut -c1-600 | head
```

```
this mixes treated and untreated cells and decides nothing. Round 1 found that
the bars of Supplementary Figure 3C and 3D were an untried route to the
labels, that the shares of label choices with p below 0.05 are close to what
random labels give and support no claim of absence, that leaving out two
Epac2-camps cells was not stated as an assumption and that the text search for
the treatment was incomplete; in reply the bars were compared with every
allowed choice of cells under 192 ways of reading a response, none of which
gives them back within the precision of the drawing, and the search was
extended to every byte of the 45 recordings, with no label found. Round 2
found that the 5 percent benchmark does not apply to the test across probes
and that some statements had no printed output behind them, which were
corrected; in reply the author also found that the word search had skipped the
copy of the paper deposited with the dataset, which names the treatment but no
recording, and corrected the statement that no document mentions it. The
author asked a reader no questions. The author's session took about 25
minutes, and the notebook ran in 141 s at first and 133 s at the end. During
development a check with ranged reads took nearly 7 minutes and two loads
failed on a second image layout, both fixed, and `tools/claims_check.py`
printed only its usage text, so the quote check was not run after the link
claim, which has no quote, was added.
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/heller-2024; for f in claims-report claims-check-report author-revise-1-report author-revise-2-report author-revise-3-report; do echo "=== $f"; cat $f.md; done
```

```
=== claims-report
I wrote `claims/heller-2024.yaml`. The quote checker passes with 0 problems, and nothing was committed.

**Text read**
- I read the eLife version of record from PubMed Central (PMC11341091): main text, Methods, and the legends of all figures and figure supplements, which are the whole supplement. No PDF was supplied.
- I viewed the images of Figures 1 to 5 and six supplements on eLife's public server, for counts, directions and significance marks only.
- I read the paper's code at commit `1e9dea8` and the authors' dDR package, which the paper doesn't pin to a version.
- I read the dataset's title and description only, and opened no data.

**Claims**

| | Number |
|---|---|
| Claims | 31 |
| With a quote | 30 |
| Marked `inferred` (read from the marks in Figure 5D) | 1 |
| With statistics | 11 (18 p-values) |
| With expected values | 4 |
| With a criterion | 31 |

[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/heller-2024; for f in verifier-1-report verifier-2-report verifier-3-report; do echo "=== $f"; cat $f.md; done
```

```
/bin/bash: line 1: cd: transcripts/heller-2024: No such file or directory
=== verifier-1-report
## A. Outcomes

`docs/protocol.md` and `docs/archives/` were not in my materials, so I applied the claims file's criteria directly. For a positive claim with open readings, I count it as reproduced if it holds under a reading the claims file allows, and I say when it depends on that reading. Medians are over the notebook's five seeds. "z" is D3 reading (a), z-scored. "Raw" is D3 reading (b), spike counts.

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-psychometric-dependence | reproduced | Means over animals rise 0.146, 0.334, 0.594, 0.858. Inf dB is highest and above 0 in all four animals (cell 15). The -10 dB point rests on two animals; those two alone also rise at each step. |
| fig2bc-a1-discriminable-neurons | not_reproduced | Reading (a) gives 137–142 passive (limit 135.3) and 143–145 active (limit 127.6). Reading (b) fractions of about 0.30 and 0.31 are also out. Only the code variant fits (claim seed 127 and 119) (cell 19). |
| fig2s2-dpeg-discriminable-neurons | not_reproduced | Active is 142–153 under both readings (limit 127.6). Passive has a median of 114 (limit 113.3), just out. The code variant fits (cell 21). |
| fig2d-a1-dprime-change | not_reproduced | 52–54 of 481 against 40±4; reading (b) is 0.116 against 0.083. The code variant gives 37–41 (cell 23). |
| fig2e-dpeg-dprime-change | not_reproduced | 57–64 of 377 against 33±3.3. The code variant gives 29–36 (cell 25). |
| fig2de-bidirectional | reproduced | Both directions occur in both areas (cell 27). This is weak evidence: decreases (A1 11–17, dPEG 11–15) are close to the 12 and 9 expected by chance. |
| fig3bc-a1-general-enhancement | reproduced | All three categories hold under z (a), z (b) and raw (a). Under raw (b), D vs. D fails (p = 0.054–0.081) (cell 31). |
| fig3c-a1-not-selective | reproduced | z: T vs. C against T vs. T has median p = 0.61; against D vs. D, 0.14 (cell 33). With hit and c
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && ls targets; grep -rl -i 'z08kprrp4\|89936' targets | head; head -c 1200 targets/dandisets.json; python - <<'E'
import json
s=open('targets/dandisets.json').read(); d=json.loads(s)
print(type(d), len(d), s.count('catalystneuro'), s.lower().count('dryad'), list(d)[:5] if isinstance(d,dict) else '')
E
git status --short; head -8 docs/pilot-notes/knierim-2000-02.md; cat .github/scripts/* 2>/dev/null | grep -n -i catalystneuro | head
grep -l DRYAD -r docs/pilot-notes | head -3; grep -il "catalystneuro" docs/pilot-notes/*.md | wc -l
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
targets/dryad.json
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for t in json.load(open('targets/dryad.json'))['targets']:
    if 'z08kprrp4' in json.dumps(t): print(json.dumps(t,indent=1)[:2500])
E
grep -c -i catalystneuro targets/dryad.json; awk '{print length}' docs/pilot-notes/a*-01.md | sort -n | tail -1; wc -w docs/pilot-notes/{abramson-2023,adams-2017,agarwal-2018,aimon-2019,aksenov-2026}-01.md; tail -45 docs/pilot-notes/aksenov-2026-01.md; ls docs/pilot-notes/heller* summaries/heller*; tail -c 20 summaries/zhu-2022-01.md | xxd | tail -1
```

```
{
 "id": "z08kprrp4",
 "name": "Task-specific invariant representation in auditory cortex",
 "url": "https://datadryad.org/dataset/doi:10.5061/dryad.z08kprrp4",
 "doi": "10.5061/dryad.z08kprrp4",
 "published_version": "307094",
 "version_number": 3,
 "published": "2024-07-27",
 "license": "https://spdx.org/licenses/CC0-1.0.html",
 "asset_count": 2,
 "size_gb": 0.7773,
 "data_standards": [
  "zip"
 ],
 "files": [
  {
   "path": "elife2024.zip",
   "size": 777338334,
   "file_id": 3348767,
   "sha256": "f32c23fd56ee1dad4e2d2e475aa56baebc69a9da84041896d49778f42c02db47"
[... 85 more lines not kept]
```

**Agent**

The dataset's entry is in `targets/dryad.json`, not `targets/dandisets.json`; its `catalystneuro` field is empty, so the notes will not carry the conversion sentence. I'm writing both files now.

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Eighteen claims reproduced on the dataset, two partially and ten not reproduced, and one is blocked, as `methods_underspecified`. Five outcomes rest on an assumption, that each neuron is z-scored over all its responses in the session, active and passive together: the Methods decode "z-scored population activity" without saying over which trials, and the published code decodes spike counts that are not z-scored. Six are marked seed sensitive. The first verification round agreed with 26 of the 31 outcomes. The author took its not reproduced for `fig2s2-dpeg-discriminable-neurons`, which had been partial, and kept the other four, as the verifier had not seen the protocol and counted a claim as reproduced when any reading held. The second round agreed with 30 and held that `fig3c-a1-distractor-smaller-than-target`, then partial, was not reproduced, since its criterion has no partial outcome; the author proposed the change, and a third round reviewed that one claim and agreed. It pins version 307094. The paper, Heller, Hamersky and David, "Task-specific invariant representation in auditory cortex" (eLife, doi:10.7554/elife.89936), records single units in primary (A1) and non-primary (dPEG) auditory cortex of four ferrets that detect tones in noise or listen passively, and reports that engagement improves population coding of all sound categories in A1 but selectively that of target against catch in dPEG, that only the dPEG change correlates with behavior, and that a change in response gain is enough to produce the dPEG selectivity. The claims were written from the version of record, with figure images viewed for counts, directions and significance marks, and the authors' code was read for method details but not run. Every claim could be tested but `choice-gain-sufficient`, that gain alone recapitulates the choice information, for which the paper gives no figure, number or test and the repository lacks the loading function; one construction was run under two readings, which disagree in both areas. The A1 enhancement reproduces for all three categories (p = 0.0040, 0.0001 and 0.0016) and does not differ between target against catch and the other two. In dPEG the gain for target against catch reproduces (p = 0.0093), but its selectivity is partial: it exceeds that for distractor pairs (p = 0.0425) and not that for target pairs (p = 0.0771), where spike counts give p = 0.021 for both. Without pupil correction the dPEG selectivity is not reproduced when z-scored (p = 0.0522 and 0.2334) and holds with spike counts (p = 0.0122 for both). The smaller A1 gain for distractor than for target pairs fails very narrowly (p = 0.0539 against the paper's 0.048), which the record calls inconclusive. Change in decoding correlates with behavior in dPEG (r = 0.453, 40 targets) and not in A1 (r = 0.199, p = 0.053, 60 targets). The pupil claims reproduce on 36 sites. The four counts of significant neurons in Figure 2 are above the paper's, with 138 and 143 of 481 in A1 against 123 and 116, and 54 neurons changed by engagement against 40. The rise in alignment of covariability with the discrimination axis in A1 is not reproduced (p = 0.1964 over 18 sites), and its absence in dPEG only just is (p = 0.0522). The lower loading similarity during engagement holds in dPEG (p = 0.0093) and not in A1 (p = 0.0987). In the simulations gain alone gives a dPEG selectivity of 0.039 (sem 0.043) against an actual 0.114, and shared covariability improves the dPEG prediction where the paper reports no improvement. Round 1 found that choice probability was compared with a wrong chance level, that duplicate units had been left in the factor analysis and that the exact combination of the authors' Figure 5B script had not been run; in reply these runs were added, an error in the recomputed behavior was fixed, and the simulations, which had differed between processors under the same seeds, were made stable. Round 2 found sentences the outputs did not support, among them that no Figure 3 outcome depends on the pupil correction of the catch, which were corrected, and runs without the duplicate units were added for the claims that lacked them. The author asked a reader no questions. The notebook ran in 6.8 minutes at first and 432 s at the end. Before the first full run the author fixed a type error that stopped the simulation tables from printing and a merge that counted nine A1 targets twice, which changed `fig4-a1-no-behavior-correlation` from not reproduced to reproduced.

In nine pairs of units, one pair at each of nine sites, one unit's spikes are contained in another's (critical): 0.846 to 0.985 of the smaller unit's spikes fall within 0.1 ms of a spike of the other, against at most 0.016 when one train is shifted by 0.5 s. Seven pairs look like one neuron deposited as two, while in JLY023d and CRD010b the larger unit also has many spikes the smaller lacks. Nothing in the files marks the pairs, and eight of them are in the paper's counts of 481 and 377 neurons. The deposited factor models are not the fitted ones (major), as the authors' code scales the first factor of all 270 models to unit length before it stores the shared covariance, and the deposited simulations are built on them; the files named as pupil corrected also hold catch models fitted to uncorrected responses. The other findings on the data are minor. Spike times are out of order in 1157 of 1180 units. Six of the 36 sites have the area codes BRD and BS, which neither the README nor the paper explains, and the `good_trials.pickle` files are not described. The README names a file `tarvscat.csv` that is `tar_vs_cat.csv`, and shows another table under that name. The dataset holds 36 sites with pupil where the paper has 39 sessions, and 40 dPEG targets where Figure 4 has 44. The outcome labels of catch trials and the reminder targets that follow them are not explained, and 120 of 526 correct reject trials have no reminder, where the Methods say every catch trial ends with one. The published code departs from the Methods in four places. Its test for single neurons uses hit and correct reject trials only and draws with replacement before shuffling, which gives counts near the paper's (127 and 119 in A1). Its simulations differ in three ways, and with them the three simulation claims that fail here hold under every seed when responses are z-scored, which the code does not do; with spike counts only `fig5cd-dpeg-gain-sufficient` does. Its Figure 5B script uses the active state's discrimination axis for both states, with which the A1 rise is significant over sites (p = 0.0159), and the whole script gives p = 0.00063 on the deposited files; it also gives a fall in alignment in dPEG there (p = 0.039 over 40 pairs, 0.11 over the 12 sites). Its pupil correction leaves out the catch responses, which moves one Figure 3 test across 0.05. In the paper, the p = 6.9e-5 for loading similarity in dPEG cannot come from a two-sided signed-rank test on 12 sessions. Choice probability is compared with 0.5, though labels shuffled before the plane is found give 0.705 in A1 and 0.709 in dPEG against the recorded 0.736 and 0.728; with the left-out trial kept out of the plane it is 0.564 and 0.577, above chance but not well above it. The missing correlation with behavior in A1 depends on the deposited behavioral d-prime, as values recomputed from the trials give r = 0.368, above the null. The questions put to the paper's authors are whether the activity was z-scored and over which trials, which shuffle procedure is the intended one for Figure 2, how the choice simulation was built and judged and whether `load_choice_FA_model` can be shared, from which trials the deposited behavioral d-prime was computed, and whether the fall in dPEG alignment was seen and is part of the finding.

The author's points on the protocol: the Dryad guide says notebooks read `/tmp/dryad/...` but the entry check rejects a quoted path of that kind, so it was built from its parts; the claims file asks for the median over seeds and the protocol for the claim's own seed, and the protocol was followed with most medians printed; there is no rule for a claim with two expected values of which one matches, and it was first counted as partial; nor is there one for a criterion that defines no partial outcome, where partial was first used for `fig3c-a1-distractor-smaller-than-target`; "reproduced under any reading" and "adopt the best supported reading" can both seem to apply, and the first was used for counts and the second for z-scoring, a rule fixed after exploratory results had been seen and applied to every claim; the criterion of `fig4s1-choice-above-chance` passes against 0.5 although the shuffled baseline is about 0.7, so the outcome was kept and the problem recorded as a finding; the protocol covers claims that depend on a blocked claim but not on one that was not reproduced, and `fig2de-bidirectional` was tested anyway; and the header must say which claims are blocked, so the first verifier sees the block before judging it.
E
python - <<'E'
import os,textwrap
p=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
open('docs/pilot-notes/heller-2024-01.md','w').write('# heller-2024, Heller et al. 2024\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in p)+'\n')
E
cat > summaries/heller-2024-01.md <<'E'
The paper's main findings hold up only in part in this data. Task engagement improved population coding of all sound categories in primary auditory cortex (A1), and in non-primary cortex (dPEG) coding changes tracked behavior, as reported. The selective gain for target against catch sounds in dPEG held against distractor pairs but not target pairs (p = 0.0771), and the paper does not say how responses were z-scored. Neither the finding that gain changes alone explain this selectivity nor the closer alignment of shared variability with the sound discrimination axis in A1 reproduced, most likely because the published code departs from the described methods. The claim that gain alone accounts for choice information could not be tested, as its simulation is not described.
E
wc -w summaries/heller-2024-01.md docs/pilot-notes/heller-2024-01.md; grep -n -i 'rather\|—\|\*\*' summaries/heller-2024-01.md docs/pilot-notes/heller-2024-01.md; git status --short docs summaries; cat docs/pilot-notes/heller-2024-01.md
```

```
123 summaries/heller-2024-01.md
1531 docs/pilot-notes/heller-2024-01.md
1654 total
?? docs/pilot-notes/heller-2024-01.md
?? summaries/heller-2024-01.md
# heller-2024, Heller et al. 2024

Eighteen claims reproduced on the dataset, two partially and ten not
reproduced, and one is blocked, as `methods_underspecified`. Five outcomes rest
on an assumption, that each neuron is z-scored over all its responses in the
session, active and passive together: the Methods decode "z-scored population
activity" without saying over which trials, and the published code decodes
spike counts that are not z-scored. Six are marked seed sensitive. The first
verification round agreed with 26 of the 31 outcomes. The author took its not
reproduced for `fig2s2-dpeg-discriminable-neurons`, which had been partial, and
kept the other four, as the verifier had not seen the protocol and counted a
claim as reproduced when any reading held. The second round agreed with 30 and
held that `fig3c-a1-distractor-smaller-than-target`, then partial, was not
reproduced, since its criterion has no partial outcome; the author proposed the
change, and a third round reviewed that one claim and agreed. It pins version
[... 109 more lines not kept]
```

**Agent**

The content holds up against the record. The summary is over the word limit and a few phrases in the notes are loose, so I'm fixing those.

**Agent calls Bash**

```bash
cat > summaries/heller-2024-01.md <<'E'
The paper's main findings hold up only in part in this data. Task engagement improved coding of all sound categories in primary auditory cortex (A1), and coding changes tracked behavior in non-primary cortex (dPEG) but not in A1, as reported. In dPEG the gain for target against catch sounds exceeded that for distractor pairs but not target pairs (p = 0.0771), with a z-scoring step the paper does not fully describe. That gain changes alone explain this selectivity, and that shared variability aligns with sound discrimination in A1, did not reproduce, most likely because the published code departs from the described methods. Whether gain alone accounts for choice information could not be tested, as that simulation is not described.
E
python - <<'E'
import os,textwrap
s=open(os.environ['TMPDIR']+'/n.txt').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("and its absence in dPEG only just is (p = 0.0522)","and the absence of a change in dPEG reproduces only just (p = 0.0522)")
r("Before the first full run the author fixed","Before the final run of the first session the author fixed")
r("The A1 enhancement reproduces","Behavioral d-prime rises with target SNR as in the paper. The A1 enhancement reproduces")
r("; the files named as pupil corrected also hold catch models fitted to uncorrected responses","")
r(", with figure images viewed for counts, directions and significance marks,","")
r(", and runs without the duplicate units were added for the claims that lacked them","")
r(" Without pupil correction the dPEG selectivity is not reproduced when z-scored (p = 0.0522 and 0.2334) and holds with spike counts (p = 0.0122 for both)."," Without pupil correction it is not reproduced (p = 0.0522 and 0.2334), though it holds with spike counts.")
r("The four counts of significant neurons in Figure 2 are above","The counts of significant neurons in Figure 2 are above")
p=s.strip().split('\n\n'); assert len(p)==3
open('docs/pilot-notes/heller-2024-01.md','w').write('# heller-2024, Heller et al. 2024\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in p)+'\n')
E
wc -w summaries/heller-2024-01.md docs/pilot-notes/heller-2024-01.md; grep -n -i 'rather\|—' summaries/heller-2024-01.md docs/pilot-notes/heller-2024-01.md; git status --short docs summaries attempts claims entries; cat docs/pilot-notes/heller-2024-01.md
```

```
119 summaries/heller-2024-01.md
1500 docs/pilot-notes/heller-2024-01.md
1619 total
?? docs/pilot-notes/heller-2024-01.md
?? summaries/heller-2024-01.md
# heller-2024, Heller et al. 2024

Eighteen claims reproduced on the dataset, two partially and ten not
reproduced, and one is blocked, as `methods_underspecified`. Five outcomes rest
on an assumption, that each neuron is z-scored over all its responses in the
session, active and passive together: the Methods decode "z-scored population
activity" without saying over which trials, and the published code decodes
spike counts that are not z-scored. Six are marked seed sensitive. The first
verification round agreed with 26 of the 31 outcomes. The author took its not
reproduced for `fig2s2-dpeg-discriminable-neurons`, which had been partial, and
kept the other four, as the verifier had not seen the protocol and counted a
claim as reproduced when any reading held. The second round agreed with 30 and
held that `fig3c-a1-distractor-smaller-than-target`, then partial, was not
reproduced, since its criterion has no partial outcome; the author proposed the
change, and a third round reviewed that one claim and agreed. It pins version
[... 107 more lines not kept]
```

**Agent**

# heller-2024, Heller et al. 2024

Eighteen claims reproduced on the dataset, two partially and ten not reproduced, and one is blocked, as `methods_underspecified`. Five outcomes rest on an assumption, that each neuron is z-scored over all its responses in the session, active and passive together: the Methods decode "z-scored population activity" without saying over which trials, and the published code decodes spike counts that are not z-scored. Six are marked seed sensitive. The first verification round agreed with 26 of the 31 outcomes. The author took its not reproduced for `fig2s2-dpeg-discriminable-neurons`, which had been partial, and kept the other four, as the verifier had not seen the protocol and counted a claim as reproduced when any reading held. The second round agreed with 30 and held that `fig3c-a1-distractor-smaller-than-target`, then partial, was not reproduced, since its criterion has no partial outcome; the author proposed the change, and a third round reviewed that one claim and agreed. It pins version 307094. The paper, Heller, Hamersky and David, "Task-specific invariant representation in auditory cortex" (eLife, doi:10.7554/elife.89936), records single units in primary (A1) and non-primary (dPEG) auditory cortex of four ferrets that detect tones in noise or listen passively, and reports that engagement improves population coding of all sound categories in A1 but selectively that of target against catch in dPEG, that only the dPEG change correlates with behavior, and that a change in response gain is enough to produce the dPEG selectivity. The claims were written from the version of record and the authors' code was read for method details but not run. Every claim could be tested but `choice-gain-sufficient`, that gain alone recapitulates the choice information, for which the paper gives no figure, number or test and the repository lacks the loading function; one construction was run under two readings, which disagree in both areas. Behavioral d-prime rises with target SNR as in the paper. The A1 enhancement reproduces for all three categories (p = 0.0040, 0.0001 and 0.0016) and does not differ between target against catch and the other two. In dPEG the gain for target against catch reproduces (p = 0.0093), but its selectivity is partial: it exceeds that for distractor pairs (p = 0.0425) and not that for target pairs (p = 0.0771), where spike counts give p = 0.021 for both. Without pupil correction it is not reproduced (p = 0.0522 and 0.2334), though it holds with spike counts. The smaller A1 gain for distractor than for target pairs fails very narrowly (p = 0.0539 against the paper's 0.048), which the record calls inconclusive. Change in decoding correlates with behavior in dPEG (r = 0.453, 40 targets) and not in A1 (r = 0.199, p = 0.053, 60 targets). The pupil claims reproduce on 36 sites. The counts of significant neurons in Figure 2 are above the paper's, with 138 and 143 of 481 in A1 against 123 and 116, and 54 neurons changed by engagement against 40. The rise in alignment of covariability with the discrimination axis in A1 is not reproduced (p = 0.1964 over 18 sites), and the absence of a change in dPEG reproduces only just (p = 0.0522). The lower loading similarity during engagement holds in dPEG (p = 0.0093) and not in A1 (p = 0.0987). In the simulations gain alone gives a dPEG selectivity of 0.039 (sem 0.043) against an actual 0.114, and shared covariability improves the dPEG prediction where the paper reports no improvement. Round 1 found that choice probability was compared with a wrong chance level, that duplicate units had been left in the factor analysis and that the exact combination of the authors' Figure 5B script had not been run; in reply these runs were added, an error in the recomputed behavior was fixed, and the simulations, which had differed between processors under the same seeds, were made stable. Round 2 found sentences the outputs did not support, among them that no Figure 3 outcome depends on the pupil correction of the catch, which were corrected. The author asked a reader no questions. The notebook ran in 6.8 minutes at first and 432 s at the end. Before the final run of the first session the author fixed a type error that stopped the simulation tables from printing and a merge that counted nine A1 targets twice, which changed `fig4-a1-no-behavior-correlation` from not reproduced to reproduced.

In nine pairs of units, one pair at each of nine sites, one unit's spikes are contained in another's (critical): 0.846 to 0.985 of the smaller unit's spikes fall within 0.1 ms of a spike of the other, against at most 0.016 when one train is shifted by 0.5 s. Seven pairs look like one neuron deposited as two, while in JLY023d and CRD010b the larger unit also has many spikes the smaller lacks. Nothing in the files marks the pairs, and eight of them are in the paper's counts of 481 and 377 neurons. The deposited factor models are not the fitted ones (major), as the authors' code scales the first factor of all 270 models to unit length before it stores the shared covariance, and the deposited simulations are built on them. The other findings on the data are minor. Spike times are out of order in 1157 of 1180 units. Six of the 36 sites have the area codes BRD and BS, which neither the README nor the paper explains, and the `good_trials.pickle` files are not described. The README names a file `tarvscat.csv` that is `tar_vs_cat.csv`, and shows another table under that name. The dataset holds 36 sites with pupil where the paper has 39 sessions, and 40 dPEG targets where Figure 4 has 44. The outcome labels of catch trials and the reminder targets that follow them are not explained, and 120 of 526 correct reject trials have no reminder, where the Methods say every catch trial ends with one. The published code departs from the Methods in four places. Its test for single neurons uses hit and correct reject trials only and draws with replacement before shuffling, which gives counts near the paper's (127 and 119 in A1). Its simulations differ in three ways, and with them the three simulation claims that fail here hold under every seed when responses are z-scored, which the code does not do; with spike counts only `fig5cd-dpeg-gain-sufficient` does. Its Figure 5B script uses the active state's discrimination axis for both states, with which the A1 rise is significant over sites (p = 0.0159), and the whole script gives p = 0.00063 on the deposited files; it also gives a fall in alignment in dPEG there (p = 0.039 over 40 pairs, 0.11 over the 12 sites). Its pupil correction leaves out the catch responses, which moves one Figure 3 test across 0.05. In the paper, the p = 6.9e-5 for loading similarity in dPEG cannot come from a two-sided signed-rank test on 12 sessions. Choice probability is compared with 0.5, though labels shuffled before the plane is found give 0.705 in A1 and 0.709 in dPEG against the recorded 0.736 and 0.728; with the left-out trial kept out of the plane it is 0.564 and 0.577, above chance but not well above it. The missing correlation with behavior in A1 depends on the deposited behavioral d-prime, as values recomputed from the trials give r = 0.368, above the null. The questions put to the paper's authors are whether the activity was z-scored and over which trials, which shuffle procedure is the intended one for Figure 2, how the choice simulation was built and judged and whether `load_choice_FA_model` can be shared, from which trials the deposited behavioral d-prime was computed, and whether the fall in dPEG alignment was seen and is part of the finding.

The author's points on the protocol: the Dryad guide says notebooks read `/tmp/dryad/...` but the entry check rejects a quoted path of that kind, so it was built from its parts; the claims file asks for the median over seeds and the protocol for the claim's own seed, and the protocol was followed with most medians printed; there is no rule for a claim with two expected values of which one matches, and it was first counted as partial; nor is there one for a criterion that defines no partial outcome, where partial was first used for `fig3c-a1-distractor-smaller-than-target`; "reproduced under any reading" and "adopt the best supported reading" can both seem to apply, and the first was used for counts and the second for z-scoring, a rule fixed after exploratory results had been seen and applied to every claim; the criterion of `fig4s1-choice-above-chance` passes against 0.5 although the shuffled baseline is about 0.7, so the outcome was kept and the problem recorded as a finding; the protocol covers claims that depend on a blocked claim but not on one that was not reproduced, and `fig2de-bidirectional` was tested anyway; and the header must say which claims are blocked, so the first verifier sees the block before judging it.

---

The paper's main findings hold up only in part in this data. Task engagement improved coding of all sound categories in primary auditory cortex (A1), and coding changes tracked behavior in non-primary cortex (dPEG) but not in A1, as reported. In dPEG the gain for target against catch sounds exceeded that for distractor pairs but not target pairs (p = 0.0771), with a z-scoring step the paper does not fully describe. That gain changes alone explain this selectivity, and that shared variability aligns with sound discrimination in A1, did not reproduce, most likely because the published code departs from the described methods. Whether gain alone accounts for choice information could not be tested, as that simulation is not described.

---

Not part of either file: this dataset has no entry in `targets/dandisets.json`. I took its `catalystneuro` field, which is empty, from `targets/dryad.json`, so the notes have no conversion sentence.

## End of run

14 turns, 2 minutes, $1.27 at API prices, result: success.
