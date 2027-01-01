# gaston-2023 · recorder · run 52870307038

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
F=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); for f in $F; do echo "== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md | head -5; python tools/readme_row.py gaston-2023; ls -la transcripts/gaston-2023 summaries entries/gaston-2023; for f in $(ls -t summaries/*.md | head -3); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (93.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d98a4c49-8296-4801-9603-ace6cdececd2/tool-results/brx1k03sk.txt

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

**Agent calls Bash**

```bash
cat attempts/gaston-2023-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds004276' in v for v in x.values()): print(json.dumps(x,indent=1))
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/gaston-2023.yaml
```

```
<persisted-output>
Output too large (71.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d98a4c49-8296-4801-9603-ace6cdececd2/tool-results/b97ebzu42.txt

Preview (first 2KB):
schema_version: 3
id: gaston-2023-01
datasets:
- archive: openneuro
  id: ds004276
  version: 1.1.0
  doi: 10.18112/openneuro.ds004276.v1.1.0
  relation: primary
paper: doi:10.1162/nol_a_00084
date: '2026-12-30'
entry: gaston-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 39 more lines not kept]
```

```
<persisted-output>
Output too large (45KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d98a4c49-8296-4801-9603-ace6cdececd2/tool-results/bctv96hy7.txt

Preview (first 2KB):
# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
# not read.
#
# Code read. The article points to https://osf.io/u56ea/ for its analysis code. That page holds the
# stimulus table (item_data_from_MALD.txt), the probe list (probes.txt) and the two Presentation
# scripts. Its wiki sends the reader for the analysis code to
# https://github.com/christianbrodbeck/TRF-Tools, read at commit
# 238081a43f05d333b723bca9d3f5373c3c1c8a0a (2022-06-17, the state of the default branch when the wiki
# was last edited, 2022-09-23). TRF-Tools is a general toolbox. It holds no script of this study: no
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
wc transcripts/gaston-2023/*.md; cat transcripts/gaston-2023/author-report.md
```

```
84     959    5994 transcripts/gaston-2023/author-report.md
     32     422    2734 transcripts/gaston-2023/author-revise-1-report.md
   4797   35609  289347 transcripts/gaston-2023/author-revise-1.md
     23     464    2940 transcripts/gaston-2023/author-revise-2-report.md
   2578   22763  174894 transcripts/gaston-2023/author-revise-2.md
     21     363    2244 transcripts/gaston-2023/author-revise-3-report.md
   1163    8856   73007 transcripts/gaston-2023/author-revise-3.md
   6370   43877  381812 transcripts/gaston-2023/author.md
     22     359    2287 transcripts/gaston-2023/claims-check-report.md
    455    3110   23651 transcripts/gaston-2023/claims-check.md
     42     452    2626 transcripts/gaston-2023/claims-report.md
   1222    9191   64894 transcripts/gaston-2023/claims.md
     98    1830   11319 transcripts/gaston-2023/verifier-1-report.md
    752    5373   39723 transcripts/gaston-2023/verifier-1.md
    138    2156   12409 transcripts/gaston-2023/verifier-2-report.md
    649    5347   37008 transcripts/gaston-2023/verifier-2.md
     48     799    4451 transcripts/gaston-2023/verifier-3-report.md
    295    2397   16869 transcripts/gaston-2023/verifier-3.md
  18789  144327 1148209 total
The attempt on Gaston et al. (2023) is complete: of 30 claims, 17 reproduced, 5 partially reproduced, 6 not reproduced and 2 blocked. `entry.py check` reports 0 errors, both notebooks passed the clean run, and the handover is built.
[... 83 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d98a4c49-8296-4801-9603-ace6cdececd2/tool-results/b97ebzu42.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: gaston-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004276
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds004276.v1.1.0
8	  relation: primary
9	paper: doi:10.1162/nol_a_00084
10	date: '2026-12-30'
11	entry: gaston-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1155 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/gaston-2023; for f in author-revise-1 author-revise-2 author-revise-3 claims claims-check; do echo "=== $f"; cat $f-report.md; done
```

```
=== author-revise-1
The round-1 handover for `gaston-2023-01` is written, but the full re-run didn't finish. `region_of_interest.ipynb` (45 min) and `single_words.ipynb` (58 min) ran to the end. My time limit stopped `continuous_speech.ipynb` partway. `entry.py check` gives 0 errors, and nothing is committed or pushed.

**The entry must be run again before round 2:**
- **Audiobook notebook:** its map results (two `fig3d` claims and `fig3-continuous-surprisal-entropy-equal`) are still round-1 numbers, and the record says so. I did run its preparation, fitting and timing cells on one real listener (04), without errors.
- **Conclusions:** I wrote these after the run. The code cells are unchanged since then, but the executed copies hold the old text.

## Outcomes
The totals are 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked, the same as the verifier's.
- **One outcome changed:** `fig3a-surprisal-in-stg` goes from reproduced to partially reproduced, as the verifier said. In the new run the map's peak lies in precentral cortex.
- **Five more outcomes now marked as resting on an assumption:** another reasonable reading could change them.
  - `fig3a-entropy-no-improvement`
  - `fig3b-effect-size-entropy-single`
  - `fig3b-ratio-single-words`
  - `fig3bc-ratio-higher-continuous`
  - `fig4-effect-sizes-matched`

## Corrected
- **Solver error, which the verifier did not find:** my l1 solver (the paper's error measure) searched only part of the candidate steps. I replaced it with an exact one and withdrew the round-1 l1 numbers.
- **Main estimate in the region of interest:** this is now the squared error at all sources. The exact l1 error is shown beside it at about a quarter of the sources.
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/gaston-2023; cat verifier-1-report.md verifier-3-report.md
```

**Agent calls Bash**

```bash
cd transcripts/gaston-2023; cat verifier-2-report.md
```

```
/bin/bash: line 1: cd: transcripts/gaston-2023: No such file or directory
## 1. Outcomes

SW = `single_words.ipynb`, ROI = `region_of_interest.ipynb`, CS = `continuous_speech.ipynb`; numbers in brackets are cell indices. The claims file and the attempt record both hold 30 claims: 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked. I agree with 29 outcomes and disagree with one.

**Main problem: the conclusions and the record's notes were not written from the outputs now in the notebooks.** Most quoted p, d and t values differ from the printed ones. Usually the difference is small, but several statements are false and one outcome no longer follows. I found no misreading of the paper in the claims file that changes a test.

| Claim | Stated | Agree? | Basis in the printed output |
|---|---|---|---|
| behavior-probe-accuracy-all | blocked | yes | 18 participants archived (SW [12]) |
| behavior-probe-accuracy-included | reproduced | yes | 69.1%, 82.9% (SW [8]) |
| methods-full-model-performance | partial | yes | r = 0.249; 3.71% and 6.78% (SW [25]) |
| methods-first-phoneme-not-separate | reproduced | yes | p ≥ 0.996 one-tailed (SW [28]) |
| fig3a-surprisal-improves-model | reproduced | yes | p ≤ 0.0008 everywhere (SW [31]) |
| **fig3a-surprisal-in-stg** | partial | **no: reproduced, assumed** | The main reading peaks in Heschl's gyrus, 0 mm away, so both (a) and (b) hold (SW [35]). They hold in 4 of 6 readings. They fail for power/l1 norm (precentral) and stress/squares (middle temporal). |
| fig3a-entropy-no-improvement | reproduced | yes | p = 0.176 to 0.181; no reading ≤ 0.05, closest 0.054 (SW [38]) |
| fig3-surprisal-greater-than-entropy | reproduced | yes | p = 0.0185 one-tailed, 0.037 two-tailed (SW [41]) |
| results-exclusions-do-not-matter | blocked | yes | Excluded participants absent |
| results-predictor-correlation-single-words | reproduced | yes | 0.389, 0.399 (SW [14]) |
| results-predictor-correlation-continuous | not reproduced | yes
[... 119 more lines not kept]
```

```
/bin/bash: line 1: cd: transcripts/gaston-2023: No such file or directory
## A. Outcomes

SW = `single_words.ipynb`, CS = `continuous_speech.ipynb`; numbers in brackets are cell indices. The claims file holds 30 claims. My outcomes are 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-probe-accuracy-all | blocked (data_missing) | Needs 23 scored participants. The archive holds sub-001 to sub-018 only, in both 1.1.0 and 1.0.0. |
| behavior-probe-accuracy-included | reproduced | Lowest 69.1%, mean 82.9% (SW [8]). |
| methods-full-model-performance | partially_reproduced | r = 0.249 is within tolerance. Explained variability is 3.70% (l1 norm) or 6.78% (squares), against a 2.61 to 3.19% range. The l1 fits already reach 3.21% inside the ROI, and a maximum over all sources cannot be lower (SW [20]). |
| methods-first-phoneme-not-separate | reproduced | One-tailed p = 0.999 (SW [22]). The split model is significantly *worse* (two-tailed p ≤ 0.0004), which the paper does not report. |
| fig3a-surprisal-improves-model | reproduced | p ≤ 0.0006 in all six readings and both tails (SW [24]). |
| fig3a-surprisal-in-stg | partially_reproduced | STG sources are significant in every reading. The map's peak lies in Heschl's gyrus in 3 of 6 readings, including the main one, and in precentral cortex in the other 3 (SW [27]). Borderline: the main reading alone gives "reproduced". |
| fig3a-entropy-no-improvement | reproduced | Deciding one-tailed test p = 0.22 (SW [29]). The closest reading (power scale, squares) gives p = 0.0502. |
| fig3-surprisal-greater-than-entropy | reproduced | Main p = 0.013 to 0.017 one-tailed, 0.028 to 0.034 two-tailed. Only power/squares two-tailed fails, p = 0.09 (SW [31]). |
| results-exclusions-do-not-matter | blocked (data_missing) | The three participants excluded for accuracy are not archived. |
| results-predictor-correlation-single-words | reproduced | r = 0.389 or 0.399, 4,
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); wc -w $F; cat $(echo "$F" | head -3)
```

```
0
```

**Agent calls Bash**

```bash
F=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); cat $(echo "$F" | tail -2); head -5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py gaston-2023; ls summaries | tail -5; for f in $(ls summaries/*.md | head -3); do echo "== $f"; cat $f; done; git status --short
```

```
head: cannot open 'docs/pilot-notes/knierim-2000-02.md' for reading: No such file or directory
python: can't open file 'transcripts/gaston-2023/tools/readme_row.py': [Errno 2] No such file or directory
ls: cannot access 'summaries': No such file or directory
ls: cannot access 'summaries/*.md': No such file or directory
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
?? ../../.ripgreprc
?? ../../.vscode
?? ../../.zprofile
?? ../../.zshrc
?? ../../scripts
```

**Agent calls Read**

```json
{
 "file_path": "claims/gaston-2023.yaml"
}
```

```
1	# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
2	# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
7	# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
8	# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
9	# not read.
10	#
11	# Code read. The article points to https://osf.io/u56ea/ for its analysis code. That page holds the
12	# stimulus table (item_data_from_MALD.txt), the probe list (probes.txt) and the two Presentation
13	# scripts. Its wiki sends the reader for the analysis code to
14	# https://github.com/christianbrodbeck/TRF-Tools, read at commit
15	# 238081a43f05d333b723bca9d3f5373c3c1c8a0a (2022-06-17, the state of the default branch when the wiki
16	# was last edited, 2022-09-23). TRF-Tools is a general toolbox. It holds no script of this study: no
17	# experiment definition, no list of model names or parameters, no participant list, no ICA selection,
18	# no cohort calculation and no stored result. Its defaults are cited below as "the code". Also read:
19	# Eelbrain v0.34 (commit dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the version the Methods name, and
20	# the Methods of Brodbeck et al. (2022b, eLife 11:e72056, PMC8830882), to which this paper refers
[... 703 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); wc -w $F; cat $(echo "$F" | head -3)
```

```
1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1227 docs/pilot-notes/agarwal-2018-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 6325 total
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
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); cat $(echo "$F" | tail -2); head -5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py gaston-2023; python tools/readme_row.py gaston-2023 | wc -c
```

```
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
that one claim and agreed. CRCNS has one published state of fly-1, recorded as
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls attempts | grep gaston; ls -t summaries | wc -l; for f in $(ls summaries/*.md | head -4); do echo "== $f"; cat $f; done; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds004276' in v for v in x.values()): print(json.dumps(x,indent=1)[:6000])
        for k,v in x.items():
            if 'ds004276' in k: print(k, json.dumps(v,indent=1)[:6000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
gaston-2023-01.yaml
815
== summaries/README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/abramson-2023-01.md
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== summaries/agarwal-2018-01.md
None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "ds004276" -r targets docs README.md | cut -c1-300 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -n -B1 -A3 "^| Dataset\|^| Dandiset" README.md | cut -c1-300; grep -c "assumed: true" attempts/gaston-2023-01.yaml; ls entries/gaston-2023 questions | grep -i -n "ipynb\|gaston\|README"; grep -n -i "catalystneuro" docs/agents/recorder.md; git status --short
```

```
targets/openneuro.json:13881:   "id": "ds004276",
targets/openneuro.json:13883:   "url": "https://openneuro.org/datasets/ds004276/versions/1.1.0",
targets/openneuro.json:13884:   "doi": "10.18112/openneuro.ds004276.v1.1.0",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
13
1:entries/gaston-2023:
2:README.md
5:continuous_speech.ipynb
8:region_of_interest.ipynb
11:single_words.ipynb
12:single_words_variants.ipynb
17:README.md
3:1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
5:   - Second paragraph: the findings about the dataset, the most consequential first. If the `catalystneuro` field is not empty, open with "The dataset was converted by CatalystNeuro (<repository>)." Keep every number you give exactly as the record states it.
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=open('targets/dandisets.json').read()
d=json.loads(s)
for k in ('4276','gaston','Gaston'):
    i=s.find(k); print(k,i, s[max(0,i-600):i+1200] if i>=0 else '')
E
ls targets
```

```
4276 -1 
gaston -1 
Gaston -1 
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
```

**Agent calls Bash**

```bash
sed -n 13875,13925p targets/openneuro.json; grep -c catalystneuro targets/openneuro.json; python - <<'E'
import yaml,collections
c={x['id']:x for x in yaml.safe_load(open('claims/gaston-2023.yaml'))['claims']}
a=yaml.safe_load(open('attempts/gaston-2023-01.yaml'))
t=collections.defaultdict(list)
for o in a['outcomes']: t[c[o['claim']]['data'],o['outcome']].append(o['claim']+('*' if o.get('assumed') else ''))
for k,v in t.items(): print(k,len(v),v)
E
head -60 README.md | grep "^|" | head -4 | cut -c1-400
```

```
"pmcid": "PMC12489785"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds004276",
   "name": "Auditory single word recognition in MEG",
   "url": "https://openneuro.org/datasets/ds004276/versions/1.1.0",
   "doi": "10.18112/openneuro.ds004276.v1.1.0",
   "published_version": "1.1.0",
   "git_commit": "1d0c822c8d993db90ceccda2bfa97343d7d2a9c4",
   "versions": 2,
   "latest": true,
   "published": "2026-08-18",
   "license": "CC0",
   "bids_version": "1.9.0",
   "modalities": [
    "meg",
    "beh"
[... 41 more lines not kept]
```

**Agent**

The dataset is catalogued in `targets/openneuro.json`; `targets/dandisets.json` has no entry for it. I'll check its `catalystneuro` field there, then write the two files.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for x in d['targets']:
    if x['id']=='ds004276': print({k:v for k,v in x.items() if k in('catalystneuro','name','versions')})
E
cat > docs/pilot-notes/gaston-2023-01.md <<'E'
# gaston-2023, Gaston et al. 2023

One claim reproduced on the dataset alone and one blocked for missing data; the
21 claims that also use outside inputs (`with_inputs`) are counted apart, with
12 reproduced, four partially, four not reproduced and one blocked for missing
data, and so are the seven on the audiobook recordings (`data: elsewhere`), with
four reproduced, one partially and two not reproduced. Over all 30 claims that
is 17, five, six and two. Thirteen outcomes rest on an assumption, mostly vowel
stress stripped from the lexicon, linear spectrograms, or the squared error in
place of the paper's l1 error. The first two verification rounds each agreed
with 29 of the 30 outcomes and differed on `fig3a-surprisal-in-stg`: round 1
gave it as partially reproduced and the author took that, round 2 gave it as
reproduced because the peak of the map was back in Heschl's gyrus, and a third
round reviewed that one claim and agreed with reproduced. The attempt pins
version 1.1.0, where the paper cites 1.0.0. The paper, Gaston, Brodbeck,
Phillips and Lau, "Auditory Word Comprehension Is Less Incremental in Isolated
Words" (Neurobiology of Language 4(1), 29-52), fits temporal response functions
to source-localized MEG of 18 participants hearing 1,000 isolated words and of
12 hearing 47 min of an audiobook, and reports that phoneme surprisal explains
responses in both, while cohort entropy does so in continuous speech only. The
claims were written from the article without its figure images; the code
repository it leads to is a general toolbox with no script of this study. The
two blocked claims, the probe accuracy before exclusions and the statement that
the exclusions do not change the outcomes, need participants who are not in the
dataset; every other claim could be tested. In single words surprisal improves
the model (p = 0.0001), entropy does not (p = 0.177, paper 0.260) and surprisal
exceeds entropy (p = 0.0185, paper 0.007), and in the audiobook both improve it
(p = 0.0002 each). The peak of the surprisal map is a near tie: t = 5.71 in
Heschl's gyrus against 5.46 outside it and the superior temporal gyrus, and it
stays in them in 14 of 18 maps made without one participant. The effect size of
surprisal in single words is 1.51 against 1.62, but below the tolerance in all
four readings on the l1 error; that of entropy is 0.54 against 0.39, which makes
the claim partial. The ratio of entropy to surprisal is not reproduced for
single words (mean 0.31, paper 0.10), a mean that small surprisal values
dominate, nor is its rise in continuous speech (0.44 against 0.30, p = 0.507;
paper 0.68, p = 0.009), while with the amount of data matched the rise holds
(1.11, p = 0.008), though in only two of four readings on the l1 error.
Surprisal and entropy differ in the audiobook (p = 0.0283, paper 0.720), where
the 0.6 power scale gives 0.0503 and would be reproduced, and the two correlate
over its phonemes at 0.476 against 0.41, although the same code gives the
printed value for the single words. Surprisal exceeds entropy in multisyllabic
words (p = 0.0006) but not in monosyllabic ones (p = 0.209). The response to
surprisal peaks at 90 and 360 ms (paper 100 and 350) with the reported current
directions, but at most one of its four maxima lies in the superior temporal or
Heschl's gyrus, the hemispheres differ (p = 0.025, paper 0.063), and the dipole
map peaks in auditory cortex on the right only. Round 1 found that the squared
error stood in for the paper's l1 error in the maps, syllable models and
response functions, that stress kept and the 0.6 power scale had not been run
where they could matter, and that the timing of audiobook segments 6 and 7 was
unresolved in three listeners; in reply the author ran most of these variants,
found that the first l1 solver searched only part of the steps, replaced it and
withdrew the round 1 l1 numbers. The l1 error was never run over the whole area,
as it would take many hours. Round 2 found that the conclusions and notes had
not been written from the printed outputs, with several false statements, which
were corrected, and three more outcomes were marked as assumed. The author asked
a reader no questions. The first clean run took 35 and 47 minutes for its two
notebooks. In the first revision the time limit stopped the audiobook notebook
partway, and in the second the four notebooks were not re-run in one command, as
that needs over 3 hours where commands stop at 2. In the third the re-run of
`single_words.ipynb` failed twice with a segmentation fault: `arithmetic.py`,
added in round 2 to stop results drifting between processors, forces an OpenBLAS
setting that crashes on an AMD EPYC 9V74. The numbers are therefore those of the
last complete run, with only text changed since, and the notebooks do not run as
they are on that processor.

The dataset holds only the 18 participants the paper included (major): the six
others of the 24 recorded, three of them excluded for low probe accuracy, are
missing, which blocks the two claims. Snapshot 1.0.0, the version the paper
cites, has no word, probe or response columns in the event tables of all 18
participants, so a trigger cannot be linked to the word that was played (major);
1.1.0 adds them. Its change log also says that corrupted MEG files were fixed,
and all 18 word recordings differ between the two, but what was wrong with the
earlier files was not examined. The other findings on the data are minor. The
participant the paper describes as having swapped hands (13 of 97 correct)
cannot be found, as nobody has 13 or 84 correct, and nothing says which button
means related or whether answers were recoded. The pause between the end of a
word and the next trigger is 286 ms in the median (266 to 308 ms over trials),
where the paper gives 267 ms between trials. The audiobook recordings were read
from OpenNeuro ds007870, snapshot 1.3.4, in place of the paper's Dryad deposit,
whose files need an account, and the phoneme counts equal the printed ones;
there one event of sub-11 has a digit missing from its sample number, and
segments 6 and 7 last up to 1.27 s longer by their triggers in listeners 04, 05
and 06, the extra time coming after the speech. The paper does not list the ICA
components removed or their number, the parameters of signal space separation,
the exponent of the spectrogram scale, how words missing from the frequency list
were treated, the units of Figure 5B to D or the depth weighting of the inverse
operator; the units decide where the largest weight of the dipole map lies. It
counts 453 monosyllabic words where its stimulus table has 436 and the CMU
dictionary gives 435, and it prints the syllable comparisons with 28 degrees of
freedom though they are within 18 participants, where p = 0.027 for t = 2.42
fits 17. Five questions are put to the paper's authors: which ICA components
were removed and how many were computed, whether the spectrograms were raised to
a power, how the 453 monosyllabic words were defined, how audiobook words
missing from SUBTLEX entered the lexicon, and how the maps in Figures 5B and 5D
were judged.

The author's points on the protocol: the checker rejects an attempt that lists
two datasets when the claims file names one, so ds007870 was listed under
`inputs`; findings about that second dataset then have no place in `findings`,
and went to a claim's notes, the notebook output and the report; the claims file
points to Dryad, which refuses anonymous downloads, and OpenNeuro ds007870 was
used in its place; any edit of the text invalidates a run, and the protocol does
not say what to do when there is no time to repeat it, so the texts were
corrected and this was disclosed; it covers random seeds but not numerical
differences between environments, and the affected claim was noted as fragile;
and a visual claim judged by the place of the peak can change on a 1% tie, where
the criterion was followed and the margins reported.
E
cat > summaries/gaston-2023-01.md <<'E'
The paper's central contrast largely held up in this data: phoneme surprisal explained brain responses to isolated words and cohort entropy did not, while both did in audiobook recordings from a separate dataset. Entropy's share relative to surprisal was higher in continuous speech only when the amount of data was matched; with the full audiobook the difference was not significant, most likely because small surprisal values make the ratio unstable. Surprisal also outweighed entropy in the audiobook, where the paper found no difference, a result that depends on a spectrogram scale it does not state. The response to surprisal had the two reported peaks, near 100 and 350 ms, but their strongest sources mostly fell outside the superior temporal gyrus.
E
wc -w docs/pilot-notes/gaston-2023-01.md summaries/gaston-2023-01.md; grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/gaston-2023-01.md summaries/gaston-2023-01.md; git status --short docs summaries
```

```
{'name': 'Auditory single word recognition in MEG', 'versions': 2, 'catalystneuro': []}
1388 docs/pilot-notes/gaston-2023-01.md
 120 summaries/gaston-2023-01.md
1508 total
?? docs/pilot-notes/gaston-2023-01.md
?? summaries/gaston-2023-01.md
```

**Agent calls Bash**

```bash
cat > summaries/gaston-2023-01.md <<'E'
The paper's central contrast held up in this data: phoneme surprisal explained brain responses to isolated words and cohort entropy did not, while both did in audiobook recordings from a separate dataset. Entropy's share relative to surprisal was significantly higher in continuous speech only with the amount of data matched, not with the full audiobook, most likely because small surprisal values make the ratio unstable. Surprisal also outweighed entropy in the audiobook, where the paper found no difference; this depends on a spectrogram scale the paper does not state. The response to surprisal had the two reported peaks, near 100 and 350 ms, but their strongest sources mostly fell outside the superior temporal gyrus, by a measure the paper does not give.
E
wc -w summaries/gaston-2023-01.md; cat summaries/gaston-2023-01.md docs/pilot-notes/gaston-2023-01.md | grep -c "—"
```

```
122 summaries/gaston-2023-01.md
0
```

**Agent calls Bash**

```bash
cat > summaries/gaston-2023-01.md <<'E'
The paper's central contrast held up in this data: phoneme surprisal explained brain responses to isolated words and cohort entropy did not, while both did in audiobook recordings from a separate dataset. Entropy's share relative to surprisal was significantly higher in continuous speech only with the amount of data matched, not with the full audiobook, most likely because small surprisal values make the ratio unstable. Surprisal also outweighed entropy in the audiobook, where the paper found no difference; this depends on a spectrogram scale the paper does not state. The response to surprisal had the two reported peaks, but their strongest sources mostly fell outside the superior temporal gyrus, where the paper judged the maps by eye.
E
wc -w summaries/gaston-2023-01.md; cat docs/pilot-notes/gaston-2023-01.md; git status --short docs summaries
```

```
117 summaries/gaston-2023-01.md
# gaston-2023, Gaston et al. 2023

One claim reproduced on the dataset alone and one blocked for missing data; the
21 claims that also use outside inputs (`with_inputs`) are counted apart, with
12 reproduced, four partially, four not reproduced and one blocked for missing
data, and so are the seven on the audiobook recordings (`data: elsewhere`), with
four reproduced, one partially and two not reproduced. Over all 30 claims that
is 17, five, six and two. Thirteen outcomes rest on an assumption, mostly vowel
stress stripped from the lexicon, linear spectrograms, or the squared error in
place of the paper's l1 error. The first two verification rounds each agreed
with 29 of the 30 outcomes and differed on `fig3a-surprisal-in-stg`: round 1
gave it as partially reproduced and the author took that, round 2 gave it as
reproduced because the peak of the map was back in Heschl's gyrus, and a third
round reviewed that one claim and agreed with reproduced. The attempt pins
version 1.1.0, where the paper cites 1.0.0. The paper, Gaston, Brodbeck,
Phillips and Lau, "Auditory Word Comprehension Is Less Incremental in Isolated
Words" (Neurobiology of Language 4(1), 29-52), fits temporal response functions
to source-localized MEG of 18 participants hearing 1,000 isolated words and of
12 hearing 47 min of an audiobook, and reports that phoneme surprisal explains
[... 90 more lines not kept]
```

**Agent**

# gaston-2023, Gaston et al. 2023

One claim reproduced on the dataset alone and one blocked for missing data; the 21 claims that also use outside inputs (`with_inputs`) are counted apart, with 12 reproduced, four partially, four not reproduced and one blocked for missing data, and so are the seven on the audiobook recordings (`data: elsewhere`), with four reproduced, one partially and two not reproduced. Over all 30 claims that is 17, five, six and two. Thirteen outcomes rest on an assumption, mostly vowel stress stripped from the lexicon, linear spectrograms, or the squared error in place of the paper's l1 error. The first two verification rounds each agreed with 29 of the 30 outcomes and differed on `fig3a-surprisal-in-stg`: round 1 gave it as partially reproduced and the author took that, round 2 gave it as reproduced because the peak of the map was back in Heschl's gyrus, and a third round reviewed that one claim and agreed with reproduced. The attempt pins version 1.1.0, where the paper cites 1.0.0. The paper, Gaston, Brodbeck, Phillips and Lau, "Auditory Word Comprehension Is Less Incremental in Isolated Words" (Neurobiology of Language 4(1), 29-52), fits temporal response functions to source-localized MEG of 18 participants hearing 1,000 isolated words and of 12 hearing 47 min of an audiobook, and reports that phoneme surprisal explains responses in both, while cohort entropy does so in continuous speech only. The claims were written from the article without its figure images; the code repository it leads to is a general toolbox with no script of this study. The two blocked claims, the probe accuracy before exclusions and the statement that the exclusions do not change the outcomes, need participants who are not in the dataset; every other claim could be tested. In single words surprisal improves the model (p = 0.0001), entropy does not (p = 0.177, paper 0.260) and surprisal exceeds entropy (p = 0.0185, paper 0.007), and in the audiobook both improve it (p = 0.0002 each). The peak of the surprisal map is a near tie: t = 5.71 in Heschl's gyrus against 5.46 outside it and the superior temporal gyrus, and it stays in them in 14 of 18 maps made without one participant. The effect size of surprisal in single words is 1.51 against 1.62, but below the tolerance in all four readings on the l1 error; that of entropy is 0.54 against 0.39, which makes the claim partial. The ratio of entropy to surprisal is not reproduced for single words (mean 0.31, paper 0.10), a mean that small surprisal values dominate, nor is its rise in continuous speech (0.44 against 0.30, p = 0.507; paper 0.68, p = 0.009), while with the amount of data matched the rise holds (1.11, p = 0.008), though in only two of four readings on the l1 error. Surprisal and entropy differ in the audiobook (p = 0.0283, paper 0.720), where the 0.6 power scale gives 0.0503 and would be reproduced, and the two correlate over its phonemes at 0.476 against 0.41, although the same code gives the printed value for the single words. Surprisal exceeds entropy in multisyllabic words (p = 0.0006) but not in monosyllabic ones (p = 0.209). The response to surprisal peaks at 90 and 360 ms (paper 100 and 350) with the reported current directions, but at most one of its four maxima lies in the superior temporal or Heschl's gyrus, the hemispheres differ (p = 0.025, paper 0.063), and the dipole map peaks in auditory cortex on the right only. Round 1 found that the squared error stood in for the paper's l1 error in the maps, syllable models and response functions, that stress kept and the 0.6 power scale had not been run where they could matter, and that the timing of audiobook segments 6 and 7 was unresolved in three listeners; in reply the author ran most of these variants, found that the first l1 solver searched only part of the steps, replaced it and withdrew the round 1 l1 numbers. The l1 error was never run over the whole area, as it would take many hours. Round 2 found that the conclusions and notes had not been written from the printed outputs, with several false statements, which were corrected, and three more outcomes were marked as assumed. The author asked a reader no questions. The first clean run took 35 and 47 minutes for its two notebooks. In the first revision the time limit stopped the audiobook notebook partway, and in the second the four notebooks were not re-run in one command, as that needs over 3 hours where commands stop at 2. In the third the re-run of `single_words.ipynb` failed twice with a segmentation fault: `arithmetic.py`, added in round 2 to stop results drifting between processors, forces an OpenBLAS setting that crashes on an AMD EPYC 9V74. The numbers are therefore those of the last complete run, with only text changed since, and the notebooks do not run as they are on that processor.

The dataset holds only the 18 participants the paper included (major): the six others of the 24 recorded, three of them excluded for low probe accuracy, are missing, which blocks the two claims. Snapshot 1.0.0, the version the paper cites, has no word, probe or response columns in the event tables of all 18 participants, so a trigger cannot be linked to the word that was played (major); 1.1.0 adds them. Its change log also says that corrupted MEG files were fixed, and all 18 word recordings differ between the two, but what was wrong with the earlier files was not examined. The other findings on the data are minor. The participant the paper describes as having swapped hands (13 of 97 correct) cannot be found, as nobody has 13 or 84 correct, and nothing says which button means related or whether answers were recoded. The pause between the end of a word and the next trigger is 286 ms in the median (266 to 308 ms over trials), where the paper gives 267 ms between trials. The audiobook recordings were read from OpenNeuro ds007870, snapshot 1.3.4, in place of the paper's Dryad deposit, whose files need an account, and the phoneme counts equal the printed ones; there one event of sub-11 has a digit missing from its sample number, and segments 6 and 7 last up to 1.27 s longer by their triggers in listeners 04, 05 and 06, the extra time coming after the speech. The paper does not list the ICA components removed or their number, the parameters of signal space separation, the exponent of the spectrogram scale, how words missing from the frequency list were treated, the units of Figure 5B to D or the depth weighting of the inverse operator; the units decide where the largest weight of the dipole map lies. It counts 453 monosyllabic words where its stimulus table has 436 and the CMU dictionary gives 435, and it prints the syllable comparisons with 28 degrees of freedom though they are within 18 participants, where p = 0.027 for t = 2.42 fits 17. Five questions are put to the paper's authors: which ICA components were removed and how many were computed, whether the spectrograms were raised to a power, how the 453 monosyllabic words were defined, how audiobook words missing from SUBTLEX entered the lexicon, and how the maps in Figures 5B and 5D were judged.

The author's points on the protocol: the checker rejects an attempt that lists two datasets when the claims file names one, so ds007870 was listed under `inputs`; findings about that second dataset then have no place in `findings`, and went to a claim's notes, the notebook output and the report; the claims file points to Dryad, which refuses anonymous downloads, and OpenNeuro ds007870 was used in its place; any edit of the text invalidates a run, and the protocol does not say what to do when there is no time to repeat it, so the texts were corrected and this was disclosed; it covers random seeds but not numerical differences between environments, and the affected claim was noted as fragile; and a visual claim judged by the place of the peak can change on a 1% tie, where the criterion was followed and the margins reported.

---

The paper's central contrast held up in this data: phoneme surprisal explained brain responses to isolated words and cohort entropy did not, while both did in audiobook recordings from a separate dataset. Entropy's share relative to surprisal was significantly higher in continuous speech only with the amount of data matched, not with the full audiobook, most likely because small surprisal values make the ratio unstable. Surprisal also outweighed entropy in the audiobook, where the paper found no difference; this depends on a spectrogram scale the paper does not state. The response to surprisal had the two reported peaks, but their strongest sources mostly fell outside the superior temporal gyrus, where the paper judged the maps by eye.

---

`targets/dandisets.json` has no entry for this dataset, so I read its `catalystneuro` field in `targets/openneuro.json`. It is empty there, so the notes carry no conversion sentence.

## End of run

21 turns, 2 minutes, $1.25 at API prices, result: success.
